"""Telegram alerts: what is sent, when, and that nothing sensitive or broken leaks out. No real network calls."""
from unittest.mock import Mock, patch

from django.conf import settings
from django.db import transaction
from django.test import override_settings
from rest_framework.test import APIClient

from accounts.models import Role
from audit.models import AuditLog
from audit.service import log as audit
from crm.models import Lead
from finance.models import Payment
from notifications import telegram
from notifications.models import DeliveryLog

from .test_platform import Base, pdf

TOKEN = "123456:test-token"
ON = {**settings.INTEGRATIONS, "telegram_bot_token": TOKEN, "telegram_chat_id": "42", "telegram_prefix": ""}
OFF = {**ON, "telegram_bot_token": ""}


@override_settings(INTEGRATIONS=ON, FRONTEND_URL="https://medmapp.uz")
class TelegramAlertTests(Base):
    def sent(self, fn):
        """Run fn, commit, return (result, queued payloads)."""
        with patch.object(telegram, "_submit") as submit, self.captureOnCommitCallbacks(execute=True):
            result = fn()
            submit.assert_not_called()  # nothing leaves before the commit
        return result, [c.args[0] for c in submit.call_args_list]

    def lead_form(self, **extra):
        return APIClient().post("/api/v2/forms/consultation/", {"full_name": "Malika", "phone": "+998901234567",
                                                                "consent": True, **extra}, format="json")

    def test_website_lead_sends_one_escaped_alert_with_button(self):
        self.user(Role.ADMIN)
        r, msgs = self.sent(lambda: self.lead_form(full_name="Ali <b> & Co", message="1 < 2", treatment=self.cabg.pk))
        self.assertEqual(r.status_code, 201, r.data)
        self.assertEqual(len(msgs), 1)
        self.assertIn("Ali &lt;b&gt; &amp; Co", msgs[0]["text"])
        self.assertIn("1 &lt; 2", msgs[0]["text"])
        self.assertIn("+998901234567", msgs[0]["text"])
        self.assertEqual(msgs[0]["reply_markup"]["inline_keyboard"][0][0]["url"], f"https://medmapp.uz/admin/crm?lead={r.data['id']}")

    def test_manual_lead_stage_change_and_delete(self):
        c = self.client_for(self.user(Role.SUPER_ADMIN))
        r, msgs = self.sent(lambda: c.post("/api/v2/admin/leads/", {"full_name": "Olim", "phone": "+998901112233"}, format="json"))
        self.assertEqual(r.status_code, 201, r.data)
        self.assertEqual(len(msgs), 1)
        url = f"/api/v2/admin/leads/{r.data['id']}/"
        r, msgs = self.sent(lambda: c.patch(url, {"stage": "contacted"}, format="json"))
        self.assertEqual(r.status_code, 200, r.data)
        self.assertEqual(len(msgs), 1)
        self.assertIn("Olim: Bog‘lanildi", msgs[0]["text"])
        r, msgs = self.sent(lambda: c.delete(url))
        self.assertEqual(r.status_code, 204)
        self.assertEqual(len(msgs), 1)
        self.assertIn("o‘chirildi", msgs[0]["text"])

    def test_visitor_chat_alerts_and_flood_limit(self):
        def send(token=""):
            return APIClient().post("/api/v2/live-chat/", {"token": token, "text": "Salom"}, format="json")

        r, msgs = self.sent(send)
        self.assertEqual(r.status_code, 201, r.data)
        self.assertEqual(len(msgs), 1)
        self.assertIn("Salom", msgs[0]["text"])
        _, msgs = self.sent(lambda: [send(r.data["token"]) for _ in range(telegram.THREAD_LIMIT + 5)])
        self.assertEqual(len(msgs), telegram.THREAD_LIMIT - 1)
        self.assertIn("juda ko‘p", msgs[-1]["text"])
        _, msgs = self.sent(send)  # another visitor still gets through
        self.assertEqual(len(msgs), 1)
        _, msgs = self.sent(self.lead_form)  # and leads are never limited
        self.assertEqual(len(msgs), 1)

    def test_patient_registration_chat_and_documents(self):
        c = APIClient()
        r, msgs = self.sent(lambda: c.post("/api/v2/auth/register/", {
            "first_name": "Aziz", "email": "aziz@x.uz", "phone": "+998901112233", "password": "Very-strong-9",
            "consent": True}, format="json"))
        self.assertEqual(r.status_code, 201, r.data)
        self.assertEqual(len(msgs), 1)
        self.assertNotIn("Very-strong-9", str(msgs))
        c.credentials(HTTP_AUTHORIZATION=f"Bearer {r.data['access']}")
        r, msgs = self.sent(lambda: c.post("/api/v2/me/chat/", {"text": "Savolim bor"}, format="json"))
        self.assertEqual((r.status_code, len(msgs)), (201, 1))
        r, msgs = self.sent(lambda: c.post("/api/v2/me/documents/", {"files": [pdf("HIV-result.pdf")]}, format="multipart"))
        self.assertEqual((r.status_code, len(msgs)), (201, 1))
        self.assertNotIn("HIV", msgs[0]["text"])  # file names can be medical data

    def test_payment_status(self):
        c = self.client_for(self.user(Role.FINANCE_MANAGER))
        p = Payment.objects.create(amount=100, currency="USD")
        r, msgs = self.sent(lambda: c.patch(f"/api/v2/admin/payments/{p.pk}/", {"status": "confirmed", "provider_reference": "B1"},
                                            format="json"))
        self.assertEqual(r.status_code, 200, r.data)
        self.assertEqual(len(msgs), 1)
        self.assertIn("Tasdiqlangan", msgs[0]["text"])

    def test_every_listed_audit_action_is_safe_and_routine_ones_are_silent(self):
        u = self.user(Role.ADMIN)
        for action in telegram.AUDIT_TITLES:
            if action != "case.created":  # needs a case object
                _, msgs = self.sent(lambda a=action: audit(None, a, u, summary="x", actor=u))
                self.assertEqual(len(msgs), 1, action)
        for action in ("auth.login", "patient.viewed", "file.downloaded", "task.updated", "lead.updated"):
            _, msgs = self.sent(lambda a=action: audit(None, a, u, actor=u))
            self.assertEqual(msgs, [], action)
        _, msgs = self.sent(lambda: audit(None, "lead.stage_changed", None, changes={}))  # broken input: logged only
        self.assertEqual(msgs, [])
        self.assertTrue(AuditLog.objects.filter(action="lead.stage_changed").exists())

    def test_rolled_back_change_sends_nothing(self):
        with patch.object(telegram, "_submit") as submit, self.captureOnCommitCallbacks(execute=True):
            try:
                with transaction.atomic():
                    telegram.alert("system", "x")
                    raise ValueError
            except ValueError:
                pass
        submit.assert_not_called()

    @override_settings(INTEGRATIONS=OFF)
    def test_not_configured_sends_nothing(self):
        _, msgs = self.sent(self.lead_form)
        self.assertEqual(msgs, [])
        self.assertEqual(Lead.objects.count(), 1)

    def run_worker(self, *responses):
        with patch.object(telegram.http, "post", side_effect=responses) as post, patch.object(telegram.time, "sleep"), \
                patch.object(telegram, "connection"), patch.object(telegram, "close_old_connections"):
            telegram._run({"text": "x"}, "system")
        return post.call_count, DeliveryLog.objects.latest("id")

    def test_worker_retries_and_never_stores_the_token(self):
        good = Mock(status_code=200, json=lambda: {"ok": True})
        bad = Mock(status_code=400, json=lambda: {"ok": False, "description": "chat not found"})
        busy = Mock(status_code=429, json=lambda: {"ok": False, "description": "slow down", "parameters": {"retry_after": 3}})
        down = telegram.http.ConnectionError(f"https://api.telegram.org/bot{TOKEN}/sendMessage")
        n, entry = self.run_worker(down, busy, good)
        self.assertEqual((n, entry.success), (3, True))
        n, entry = self.run_worker(bad)
        self.assertEqual((n, entry.success, entry.detail), (1, False, "chat not found"))
        n, entry = self.run_worker(down, down, down)
        self.assertEqual((n, entry.success), (3, False))
        self.assertNotIn(TOKEN, entry.detail)
