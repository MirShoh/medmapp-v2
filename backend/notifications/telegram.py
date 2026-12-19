"""Instant Telegram alerts for the owner / staff group (TELEGRAM_BOT_TOKEN + TELEGRAM_CHAT_ID).

alert() is safe to call anywhere, also inside a transaction: the message leaves only after the data is really saved
(on_commit), from a background thread, so a visitor never waits for Telegram and a Telegram outage never breaks a form.
Failed sends are retried; the real outcome is written to DeliveryLog (/admin/integrations).

Two sources of alerts:
- explicit calls: new leads, chat messages, partner / patient actions, payments, reminders;
- audit_alert(), called by audit.service.log for the important staff actions listed there.
"""
import logging
import time
from concurrent.futures import ThreadPoolExecutor
from html import escape

import requests as http
from django.conf import settings
from django.core.cache import cache
from django.db import close_old_connections, connection, transaction

log = logging.getLogger(__name__)

RETRY_DELAYS = (0, 5, 30)  # seconds before each attempt
WINDOW = 600  # flood protection window, seconds
GROUP_LIMIT = 40  # alerts of one kind per window (chat, changes, ...)
THREAD_LIMIT = 15  # alerts of one conversation per window
UNLIMITED = {"new_lead", "payment_update"}  # never dropped (public forms have their own rate limit)

_pool = ThreadPoolExecutor(max_workers=1, thread_name_prefix="telegram")  # one worker keeps messages in order

ICONS = {"new_lead": "🆕", "chat": "💬", "new_document": "📎", "status_change": "🔄", "follow_up": "⏰", "hospital_response": "🏥",
         "new_quotation": "💰", "payment_update": "💳", "system": "🔔", "deleted": "🗑", "security": "🛡", "registered": "👤"}


def configured():
    cfg = settings.INTEGRATIONS
    return bool(cfg["telegram_bot_token"] and cfg["telegram_chat_id"])


def alert(event, title, lines=(), link="", actor=None, thread=""):
    """Queue one alert. `lines` are plain text (escaped here); `link` is a site path; `thread` groups one conversation."""
    if not configured():
        return
    from .service import user_label

    note = _limit(event, thread)
    if note is None:
        return
    prefix = settings.INTEGRATIONS.get("telegram_prefix", "")
    parts = [f"{ICONS.get(event, '🔔')} {escape(prefix + ' ') if prefix else ''}<b>{escape(_cut(title, 250))}</b>"]
    parts += [escape(_cut(x, 600)) for x in lines if x]
    if actor is not None:
        parts.append(f"<i>Kim: {escape(user_label(actor))}</i>")
    if note:
        parts.append(f"<i>{escape(note)}</i>")
    payload = {"text": "\n".join(parts), "parse_mode": "HTML", "disable_web_page_preview": True}
    if link and settings.FRONTEND_URL.startswith("https://"):  # Telegram refuses buttons to localhost
        payload["reply_markup"] = {"inline_keyboard": [[{"text": "Admin panelda ochish",
                                                         "url": settings.FRONTEND_URL.rstrip("/") + link}]]}
    transaction.on_commit(lambda: _submit(payload, event))


def _cut(text, n):
    text = str(text).strip()
    return text if len(text) <= n else text[:n - 1] + "…"


def _limit(event, thread):
    """"" = send, text = send with this note (the last one of the window), None = drop."""
    if event in UNLIMITED:
        return ""
    keys = [(f"tg-alert:{event}", GROUP_LIMIT)] + ([(f"tg-alert:{event}:{thread}", THREAD_LIMIT)] if thread else [])
    note = ""
    for key, limit in reversed(keys):  # a flooding conversation must not use up the limit of the others
        try:
            cache.add(key, 0, WINDOW)
            n = cache.incr(key)
        except Exception:  # noqa: BLE001 - cache down or key just expired: better one alert too many
            continue
        if n > limit:
            return None
        if n == limit:
            note = "Xabarlar juda ko‘p: keyingilarini 10 daqiqa davomida admin panelda ko‘ring."
    return note


def _submit(payload, event):
    _pool.submit(_run, payload, event)


def _run(payload, event):
    close_old_connections()
    try:
        for i, delay in enumerate(RETRY_DELAYS):
            time.sleep(delay)
            ok, detail, wait = post(payload)
            if ok or wait is None or i == len(RETRY_DELAYS) - 1:
                break
            time.sleep(wait)
        record(event, ok, detail)
    except Exception:
        log.exception("Telegram alert failed (%s)", event)
    finally:
        connection.close()


def post(payload, chat_id=None):
    """One attempt: (ok, error detail, extra seconds to wait before a retry | None = retrying is pointless)."""
    cfg = settings.INTEGRATIONS
    token = cfg["telegram_bot_token"]
    try:
        r = http.post(f"https://api.telegram.org/bot{token}/sendMessage",
                      json={"chat_id": chat_id or cfg["telegram_chat_id"], **payload}, timeout=10)
        data = r.json()
    except Exception as exc:  # noqa: BLE001
        return False, str(exc).replace(token, "***")[:500], 0  # request errors contain the URL, i.e. the token
    if data.get("ok"):
        return True, "", None
    detail = str(data.get("description", r.status_code))[:500]
    if r.status_code == 429:
        return False, detail, min(int((data.get("parameters") or {}).get("retry_after", 5)), 60)
    return False, detail, 0 if r.status_code >= 500 else None


def record(event, ok, detail, chat_id=None):
    from .models import DeliveryLog

    DeliveryLog.objects.create(channel="telegram", target=str(chat_id or settings.INTEGRATIONS["telegram_chat_id"]),
                               event=event[:32], success=ok, detail=detail)


# ---- important staff / account actions, taken from the audit log ----

# audit action -> (event, title). Actions that already send their own alert (lead.created, partner.*, chat) are not here.
AUDIT_TITLES = {
    "lead.bulk_delete": ("deleted", "So‘rovlar o‘chirildi"),
    "lead.exported": ("security", "Mijozlar ro‘yxati yuklab olindi (CSV)"),
    "case.created": ("status_change", "Yangi holat (case) ochildi"),
    "consent.revoked": ("security", "Bemor roziligini bekor qildi"),
    "partner.approved": ("security", "Hamkor klinika tasdiqlandi"),
    "partner.profile_updated": ("hospital_response", "Klinika o‘z sahifasini o‘zgartirdi"),
    "user.created": ("security", "Yangi foydalanuvchi qo‘shildi"),
    "user.deactivated": ("security", "Foydalanuvchi o‘chirib qo‘yildi"),
    "sitesettings.updated": ("system", "Sayt sozlamalari o‘zgardi"),
}
DELETED = {"lead": "So‘rov", "patient": "Bemor", "case": "Holat", "quotation": "Narx taklifi", "payment": "To‘lov",
           "document": "Hujjat", "hospital": "Klinika", "doctor": "Shifokor", "treatment": "Davolash turi",
           "treatmentpackage": "Paket", "post": "Maqola", "page": "Sahifa"}


def audit_alert(action, obj=None, summary="", changes=None, actor=None):
    if not configured():
        return
    try:
        with transaction.atomic():  # a failed lookup here must not poison the caller's transaction
            found = _describe(action, obj, summary, changes or {}, actor)
        if found:
            event, title, lines, link = found
            alert(event, title, lines, link, actor=None if event == "registered" else actor)
    except Exception:
        log.exception("Telegram alert for %s failed", action)


def _describe(action, obj, summary, changes, actor):
    from .service import user_label
    from .texts import render

    name, _, verb = action.rpartition(".")
    if action == "auth.registered":
        patient = getattr(obj, "patient", None)
        return ("registered", f"Yangi bemor ro‘yxatdan o‘tdi: {user_label(obj)}",
                [getattr(getattr(obj, "account", None), "phone", "")], f"/admin/patients/{patient.pk}" if patient else "")
    if action == "lead.stage_changed":
        return ("status_change", render("lead_stage", {"name": obj.full_name, "stage": changes["to"]}, "uz"),
                [obj.reference], f"/admin/crm?lead={obj.pk}")
    if action == "case.status_changed":
        if changes["from"] == changes["to"]:
            return None
        return ("status_change", render("case_status", {"ref": obj.reference, "status": changes["to"]}, "uz"),
                [obj.patient.full_name], f"/admin/cases/{obj.pk}")
    if action == "case.created":
        return (*AUDIT_TITLES[action], [f"{obj.reference} · {obj.patient.full_name}"], f"/admin/cases/{obj.pk}")
    if action == "quotation.sent":
        return ("new_quotation", f"Bemorga narx taklifi yuborildi: {summary}", [obj.hospital.name], f"/admin/cases/{obj.case_id}")
    if action == "payment.created":
        return ("payment_update", f"Yangi to‘lov yozildi: {summary}", [obj.uid, str(obj.patient or "")], "/admin/finance")
    if action == "user.updated":
        fields = {"role": "rol", "is_active": "faollik", "is_approved": "tasdiq"}
        changed = [f"{label}: {changes[k]}" for k, label in fields.items() if k in changes]
        return ("security", f"Foydalanuvchi yangilandi: {user_label(obj)}", changed, "/admin/users") if changed else None
    if verb == "deleted" and name in DELETED:
        return ("deleted", f"{DELETED[name]} o‘chirildi", [summary], "")
    if action in AUDIT_TITLES:
        event, title = AUDIT_TITLES[action]
        who = user_label(obj) if action.startswith("user.") or action == "partner.approved" else ""
        return event, title, [who or (str(obj) if action == "partner.profile_updated" else ""), summary], ""
    return None
