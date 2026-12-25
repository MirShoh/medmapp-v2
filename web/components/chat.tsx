"use client";

import { useQuery, useQueryClient } from "@tanstack/react-query";
import { CheckCheck, Download, FileText, Globe, Loader2, MessageCircle, Paperclip, Pencil, Phone, Search, Send, Trash2, X } from "lucide-react";
import { useLocale, useTranslations } from "next-intl";
import { useEffect, useRef, useState } from "react";
import { toast } from "sonner";
import { PageTitle } from "@/components/portal/shell";
import { Button, Empty, Input, Modal } from "@/components/ui";
import { Link, usePathname, useRouter } from "@/i18n/navigation";
import { api } from "@/lib/api";
import { useAutosize } from "@/lib/use-autosize";
import { cn, date, fileSize, initials } from "@/lib/utils";

export type ChatAttachment = { name: string; size: number; type: string; is_image: boolean; url: string | null };
export type ChatMessage = { id: number; text: string; from_staff: boolean; author_name: string | null; created_at: string; read_at: string | null; attachment?: ChatAttachment | null;
  edited?: boolean; deleted?: boolean; can_edit?: boolean };

const ALLOWED = /\.(pdf|jpe?g|png|webp|dcm|docx?|txt|zip)$/i;
const MAX_MB = 25;

function time(iso: string) {
  const d = new Date(iso);
  return `${String(d.getHours()).padStart(2, "0")}:${String(d.getMinutes()).padStart(2, "0")}`;
}

/** Text and/or one file: JSON for plain text, multipart when a file is attached. */
export async function postMessage(url: string, text: string, file: File | null) {
  if (!file) return api(url, { body: { text } });
  const fd = new FormData();
  fd.append("text", text);
  fd.append("file", file);
  return api(url, { form: fd });
}

function Attachment({ a, own }: { a: ChatAttachment; own: boolean }) {
  if (!a.url) return null;
  if (a.is_image) {
    return (
      <a href={`${a.url}?inline=1`} target="_blank" rel="noopener noreferrer" className="mb-1 block overflow-hidden rounded-xl">
        <img src={`${a.url}?inline=1`} alt={a.name} className="max-h-64 w-full max-w-xs object-cover" loading="lazy" />
      </a>
    );
  }
  return (
    <a href={a.url} className={cn("mb-1 flex items-center gap-3 rounded-xl px-3 py-2.5 transition", own ? "bg-white/15 hover:bg-white/25" : "bg-mist hover:bg-teal-50")}>
      <span className={cn("grid size-9 shrink-0 place-items-center rounded-lg", own ? "bg-white/20" : "bg-white text-teal-600")}><FileText className="size-4" /></span>
      <span className="min-w-0 flex-1"><span className="block truncate text-sm font-semibold">{a.name}</span><span className={cn("block text-[11px]", own ? "text-white/70" : "text-ink-muted")}>{fileSize(a.size)}</span></span>
      <Download className="size-4 shrink-0 opacity-70" />
    </a>
  );
}

/** Message list + composer. `mine` decides which side a message sits on. Enter sends, Shift+Enter adds a line.
 *  Files: paperclip, drag & drop onto the chat, or paste an image.
 *  `draft` keeps unsent text of each conversation; give the component a `key` per conversation. */
function Conversation({ messages, mine, onSend, placeholder, emptyText, loading, draft, className, hint, onEdit, onDelete }: {
  messages: ChatMessage[]; mine: (m: ChatMessage) => boolean; onSend: (text: string, file: File | null) => Promise<void>;
  placeholder: string; emptyText: string; loading?: boolean;
  draft?: { get: () => string; set: (v: string) => void }; className?: string; hint?: string;
  onEdit?: (id: number, text: string) => Promise<void>; onDelete?: (id: number) => Promise<void>;
}) {
  const t = useTranslations("chat");
  const tc = useTranslations("common");
  const locale = useLocale();
  const [text, setTextState] = useState(() => draft?.get() || "");
  const setText = (v: string) => { setTextState(v); draft?.set(v); };
  const [editing, setEditing] = useState<{ m: ChatMessage; text: string } | null>(null); // the unsent draft stays untouched
  const [removing, setRemoving] = useState<ChatMessage | null>(null);
  const value = editing ? editing.text : text;
  const [file, setFile] = useState<File | null>(null);
  const [preview, setPreview] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [drag, setDrag] = useState(false);
  const box = useRef<HTMLDivElement>(null);
  const picker = useRef<HTMLInputElement>(null);
  const input = useRef<HTMLTextAreaElement>(null);
  useAutosize(input, value, 320);
  useEffect(() => {
    const el = box.current;
    if (el) el.scrollTop = el.scrollHeight; // scroll only the message box, never the page
  }, [messages.length]);
  // the composer grows while typing: keep the newest message visible if the reader was at the bottom
  const atBottom = useRef(true);
  useEffect(() => {
    const el = box.current;
    if (!el) return;
    const ro = new ResizeObserver(() => { if (atBottom.current) el.scrollTop = el.scrollHeight; });
    ro.observe(el);
    return () => ro.disconnect();
  }, []);
  useEffect(() => {
    if (!file || !file.type.startsWith("image/")) { setPreview(null); return; }
    const u = URL.createObjectURL(file);
    setPreview(u);
    return () => URL.revokeObjectURL(u);
  }, [file]);
  const pick = (f?: File | null) => {
    if (!f || editing) return;
    if (!ALLOWED.test(f.name)) { toast.error(t("fileType")); return; }
    if (f.size > MAX_MB * 1024 * 1024) { toast.error(t("fileSize", { mb: MAX_MB })); return; }
    setFile(f);
  };
  const saveEdit = async () => {
    if (!editing || !onEdit || busy) return;
    const v = editing.text.trim();
    if (!v && !editing.m.attachment) return;
    setBusy(true);
    try {
      if (v !== editing.m.text) await onEdit(editing.m.id, v);
      setEditing(null);
      input.current?.focus();
    } catch (e) { toast.error((e as Error).message); } finally { setBusy(false); }
  };
  const remove = async () => {
    if (!removing || !onDelete || busy) return;
    setBusy(true);
    try {
      await onDelete(removing.id);
      if (editing?.m.id === removing.id) setEditing(null);
      setRemoving(null);
    } catch (e) { toast.error((e as Error).message); } finally { setBusy(false); }
  };
  const send = async () => {
    if (editing) { await saveEdit(); return; }
    const v = text.trim();
    if ((!v && !file) || busy) return;
    setBusy(true);
    try { await onSend(v, file); setText(""); setFile(null); input.current?.focus(); } catch (e) { toast.error((e as Error).message); } finally { setBusy(false); }
  };
  let lastDay = "";
  return (
    <div className={cn("relative flex h-[calc(100dvh-15rem)] min-h-[26rem] flex-col overflow-hidden rounded-3xl border bg-white shadow-card transition", drag ? "border-teal-400 ring-4 ring-teal-500/15" : "border-line", className)}
      onDragOver={(e) => { e.preventDefault(); setDrag(true); }} onDragLeave={(e) => { if (e.currentTarget === e.target) setDrag(false); }}
      onDrop={(e) => { e.preventDefault(); setDrag(false); pick(e.dataTransfer.files?.[0]); }}>
      {drag && <div className="pointer-events-none absolute inset-0 z-10 grid place-items-center bg-teal-50/80 text-sm font-semibold text-teal-700"><span className="flex items-center gap-2"><Paperclip className="size-5" />{t("dropHere")}</span></div>}
      <div ref={box} onScroll={(e) => { const el = e.currentTarget; atBottom.current = el.scrollHeight - el.scrollTop - el.clientHeight < 40; }}
        className="scrollbar-thin flex-1 space-y-2 overflow-y-auto bg-mist/40 p-4 sm:p-6">
        {loading ? <div className="grid h-full place-items-center"><Loader2 className="size-6 animate-spin text-teal-600" /></div>
          : !messages.length ? (
            <div className="grid h-full place-items-center text-center">
              <div className="max-w-sm">
                <span className="mx-auto grid size-14 place-items-center rounded-2xl bg-teal-50 text-teal-600"><MessageCircle className="size-6" /></span>
                <p className="mt-3 text-sm text-ink-soft">{emptyText}</p>
              </div>
            </div>
          ) : messages.map((m) => {
            const day = date(m.created_at, locale);
            const showDay = day !== lastDay;
            lastDay = day;
            const own = mine(m);
            return (
              <div key={m.id}>
                {showDay && <div className="my-3 text-center text-[11px] font-semibold text-ink-muted">{day}</div>}
                {m.deleted ? (
                  <div className={cn("flex", own ? "justify-end" : "justify-start")}>
                    <span className="flex items-center gap-1.5 rounded-2xl border border-dashed border-line-strong px-3 py-2 text-xs italic text-ink-muted"><Trash2 className="size-3" />{t("deleted")} · {time(m.created_at)}</span>
                  </div>
                ) : (
                <div className={cn("group flex items-center gap-1", own ? "justify-end" : "justify-start")}>
                  {m.can_edit && onEdit && onDelete && (
                    <div className="flex shrink-0 transition focus-within:opacity-100 [@media(hover:hover)]:opacity-0 [@media(hover:hover)]:focus-within:opacity-100 [@media(hover:hover)]:group-hover:opacity-100">
                      <button type="button" aria-label={tc("edit")} title={tc("edit")} onClick={() => { setEditing({ m, text: m.text }); input.current?.focus(); }}
                        className="grid size-8 place-items-center rounded-lg text-ink-muted hover:bg-white hover:text-teal-600"><Pencil className="size-3.5" /></button>
                      <button type="button" aria-label={tc("delete")} title={tc("delete")} onClick={() => setRemoving(m)}
                        className="grid size-8 place-items-center rounded-lg text-ink-muted hover:bg-white hover:text-danger"><Trash2 className="size-3.5" /></button>
                    </div>
                  )}
                  <div className={cn("max-w-[78%] rounded-2xl px-3 py-2.5 text-sm leading-relaxed shadow-sm",
                    own ? "rounded-br-md bg-teal-500 text-white" : "rounded-bl-md bg-white text-navy-900 ring-1 ring-line")}>
                    {!own && m.author_name && <div className="mb-0.5 px-1 text-[11px] font-bold text-teal-700">{m.author_name}</div>}
                    {m.attachment && <Attachment a={m.attachment} own={own} />}
                    {m.text && <div className="whitespace-pre-line break-words px-1">{m.text}</div>}
                    <div className={cn("mt-1 flex items-center justify-end gap-1 px-1 text-[10px]", own ? "text-white/70" : "text-ink-muted")}>
                      {m.edited && <span>{t("edited")} ·</span>}{time(m.created_at)}{own && m.read_at && <CheckCheck className="size-3" aria-label={t("read")} />}
                    </div>
                  </div>
                </div>
                )}
              </div>
            );
          })}
      </div>
      {editing && (
        <div className="flex items-center gap-3 border-t border-line bg-teal-50 px-4 py-2">
          <Pencil className="size-4 shrink-0 text-teal-600" />
          <span className="min-w-0 flex-1"><span className="block text-xs font-bold text-teal-700">{t("editing")}</span><span className="block truncate text-xs text-ink-muted">{editing.m.text || editing.m.attachment?.name}</span></span>
          <button type="button" onClick={() => setEditing(null)} aria-label={tc("cancel")} title={tc("cancel")} className="grid size-8 place-items-center rounded-lg text-ink-muted hover:bg-white hover:text-danger"><X className="size-4" /></button>
        </div>
      )}
      {file && !editing && (
        <div className="flex items-center gap-3 border-t border-line bg-mist/60 px-3 py-2">
          {preview ? <img src={preview} alt="" className="size-12 rounded-lg object-cover" /> : <span className="grid size-12 place-items-center rounded-lg bg-white text-teal-600"><FileText className="size-5" /></span>}
          <span className="min-w-0 flex-1"><span className="block truncate text-sm font-semibold text-navy-900">{file.name}</span><span className="text-[11px] text-ink-muted">{fileSize(file.size)}</span></span>
          <button type="button" onClick={() => setFile(null)} aria-label={t("removeFile")} className="grid size-8 place-items-center rounded-lg text-ink-muted hover:bg-white hover:text-danger"><X className="size-4" /></button>
        </div>
      )}
      <div className="flex items-end gap-2 border-t border-line bg-white p-3">
        <button type="button" onClick={() => picker.current?.click()} disabled={!!editing} aria-label={t("attach")} title={t("attach")}
          className="disabled:opacity-40 grid size-11 shrink-0 place-items-center rounded-xl border border-line-strong text-ink-soft transition hover:border-teal-400 hover:text-teal-600"><Paperclip className="size-4" /></button>
        <input ref={picker} type="file" className="sr-only" accept=".pdf,.jpg,.jpeg,.png,.webp,.dcm,.doc,.docx,.txt,.zip" onChange={(e) => { pick(e.target.files?.[0]); e.target.value = ""; }} />
        <textarea ref={input} value={value} onChange={(e) => (editing ? setEditing({ ...editing, text: e.target.value }) : setText(e.target.value))} rows={1} maxLength={4000} placeholder={placeholder} aria-label={placeholder}
          onKeyDown={(e) => { if (e.key === "Escape" && editing) { setEditing(null); return; } if (e.key === "Enter" && !e.shiftKey && !e.nativeEvent.isComposing) { e.preventDefault(); void send(); } }}
          onPaste={(e) => { const f = Array.from(e.clipboardData.files || [])[0]; if (f) { e.preventDefault(); pick(f); } }}
          className="min-h-11 min-w-0 flex-1 resize-none rounded-xl border border-line-strong bg-white px-3.5 py-2.5 text-sm leading-relaxed text-navy-900 outline-none placeholder:text-ink-muted focus:border-teal-500 focus:ring-4 focus:ring-teal-500/15" />
        <button onClick={() => void send()} disabled={(editing ? !value.trim() && !editing.m.attachment : !text.trim() && !file) || busy} aria-label={editing ? tc("save") : t("send")}
          className="grid size-11 shrink-0 place-items-center rounded-xl bg-teal-500 text-white transition hover:bg-teal-600 disabled:opacity-40">
          {busy ? <Loader2 className="size-4 animate-spin" /> : <Send className="size-4" />}
        </button>
      </div>
      <Modal open={!!removing} onClose={() => setRemoving(null)} title={t("deleteTitle")}>
        <p className="text-sm text-ink-soft">{t("deleteText")}</p>
        <div className="mt-5 flex justify-end gap-2">
          <Button variant="outline" onClick={() => setRemoving(null)}>{tc("cancel")}</Button>
          <Button variant="danger" loading={busy} onClick={() => void remove()}>{tc("delete")}</Button>
        </div>
      </Modal>
      {hint && <p className="hidden bg-white px-4 pb-2 text-[11px] text-ink-muted sm:block">{hint}</p>}
    </div>
  );
}

/* ---------------- Patient: "Support" chat with the MedMapp team ---------------- */
type SiteContacts = { settings: { phone: string; socials: Record<string, string> } };

export function PatientChat() {
  const t = useTranslations("chat");
  const qc = useQueryClient();
  const q = useQuery({ queryKey: ["me-chat"], queryFn: () => api<ChatMessage[]>("/me/chat/"), refetchInterval: 5000 });
  const site = useQuery({ queryKey: ["site-contacts"], queryFn: () => api<SiteContacts>("/public/site/", { auth: false }), staleTime: 600_000 });
  const s = site.data?.settings;
  const tel = s?.phone?.replace(/[^\d+]/g, "");
  useEffect(() => { qc.invalidateQueries({ queryKey: ["counters"] }); }, [q.data, qc]);
  return (
    <>
      <PageTitle title={t("title")} subtitle={t("subtitle")} actions={<>
        {tel && <a href={`tel:${tel}`} className="inline-flex h-10 items-center gap-2 rounded-xl border border-line-strong bg-white px-4 text-sm font-semibold"><Phone className="size-4" />{s?.phone}</a>}
        {s?.socials?.telegram && <a href={s.socials.telegram} target="_blank" rel="noopener noreferrer" className="inline-flex h-10 items-center gap-2 rounded-xl bg-navy-900 px-4 text-sm font-semibold text-white"><Send className="size-4" />Telegram</a>}
      </>} />
      <div className="max-w-4xl">
        <Conversation messages={q.data || []} loading={q.isLoading} mine={(m) => !m.from_staff}
          placeholder={t("placeholder")} emptyText={t("emptyPatient")}
          onSend={async (text, file) => { await postMessage("/me/chat/", text, file); await q.refetch(); }} />
        <p className="mt-3 text-xs text-ink-muted">{t("hint")}</p>
      </div>
    </>
  );
}

/* ---------------- Staff: all conversations (patients + site visitors) ---------------- */
type ChatRow = { patient: number; name: string; phone: string; last_at: string; unread: number; last_text: string; last_from_staff: boolean };
type VisitorRow = { visitor: number; name: string; phone: string; last_at: string; unread: number; last_text: string; last_from_staff: boolean };
type Row = { key: string; kind: "p" | "v"; id: number; name: string; phone: string; last_at: string; unread: number; last_text: string; last_from_staff: boolean };
type Thread = { patient: { id: number; name: string; phone: string; email: string }; messages: ChatMessage[] };
type VisitorThread = { visitor: { id: number; name: string; phone: string; display_name: string; page: string }; messages: ChatMessage[] };

export function StaffChats({ initial, initialVisitor }: { initial?: number; initialVisitor?: number }) {
  const t = useTranslations("chat");
  const locale = useLocale();
  const router = useRouter();
  const pathname = usePathname();
  const qc = useQueryClient();
  const [search, setSearch] = useState("");
  const [tab, setTab] = useState<"all" | "p" | "v">("all");
  const [active, setActive] = useState<string | null>(initialVisitor ? `v${initialVisitor}` : initial ? `p${initial}` : null);
  const drafts = useRef<Record<string, string>>({}); // unsent replies, so one never ends up in another chat
  const qs = search ? `?q=${encodeURIComponent(search)}` : "";
  const patients = useQuery({ queryKey: ["chats", search], queryFn: () => api<ChatRow[]>(`/admin/chats/${qs}`), refetchInterval: 5000 });
  const visitors = useQuery({ queryKey: ["visitor-chats", search], queryFn: () => api<VisitorRow[]>(`/admin/visitor-chats/${qs}`), refetchInterval: 5000 });
  const rows: Row[] = [
    ...(patients.data || []).map((c) => ({ ...c, key: `p${c.patient}`, kind: "p" as const, id: c.patient })),
    ...(visitors.data || []).map((c) => ({ ...c, key: `v${c.visitor}`, kind: "v" as const, id: c.visitor })),
  ].filter((r) => tab === "all" || r.kind === tab)
    .sort((a, b) => (b.unread > 0 ? 1 : 0) - (a.unread > 0 ? 1 : 0) || b.last_at.localeCompare(a.last_at));
  const kind = active?.[0] as "p" | "v" | undefined;
  const id = active ? Number(active.slice(1)) : 0;
  const thread = useQuery<Thread | VisitorThread>({
    queryKey: ["chat", active], enabled: !!active, refetchInterval: 3000,
    queryFn: () => (kind === "v" ? api<VisitorThread>(`/admin/visitor-chats/${id}/`) : api<Thread>(`/admin/chats/${id}/`)),
  });
  const base = kind === "v" ? "/admin/visitor-chats" : "/admin/chats";
  const refreshLists = () => { void qc.invalidateQueries({ queryKey: [kind === "v" ? "visitor-chats" : "chats"] }); };
  const loadingLists = patients.isLoading || visitors.isLoading;
  const firstKey = rows[0]?.key;
  useEffect(() => { if (!active && !loadingLists && firstKey) setActive(firstKey); }, [firstKey, active, loadingLists]);
  useEffect(() => {
    qc.invalidateQueries({ queryKey: ["chats"] });
    qc.invalidateQueries({ queryKey: ["visitor-chats"] });
    qc.invalidateQueries({ queryKey: ["counters"] });
  }, [thread.data?.messages.length, qc]);
  const open = (r: Row) => { setActive(r.key); router.replace(`${pathname}?${r.kind === "v" ? "visitor" : "patient"}=${r.id}`, { scroll: false }); };
  const vt = kind === "v" ? (thread.data as VisitorThread | undefined) : undefined;
  const pt = kind === "p" ? (thread.data as Thread | undefined) : undefined;
  const count = (k: "p" | "v") => ((k === "p" ? patients.data : visitors.data) || []).reduce((n, r) => n + (r.unread > 0 ? 1 : 0), 0);
  const tabs: ["all" | "p" | "v", string][] = [["all", t("tabAll")], ["p", t("tabPatients")], ["v", t("tabVisitors")]];
  return (
    <>
      <PageTitle title={t("staffTitle")} subtitle={t("staffSubtitle")} />
      <div className="grid grid-cols-[minmax(0,1fr)] gap-4 lg:grid-cols-[20rem_minmax(0,1fr)]">
        <div className="card flex max-h-[calc(100dvh-13rem)] flex-col overflow-hidden">
          <div className="space-y-2 border-b border-line p-3">
            <div className="relative">
              <Search className="absolute left-3 top-1/2 size-4 -translate-y-1/2 text-ink-muted" />
              <Input className="h-9 pl-9" value={search} onChange={(e) => setSearch(e.target.value)} placeholder={t("searchPatient")} />
            </div>
            <div className="flex gap-1 rounded-xl bg-mist p-1 text-xs font-semibold">
              {tabs.map(([k, label]) => (
                <button key={k} onClick={() => setTab(k)}
                  className={cn("flex flex-1 items-center justify-center gap-1 rounded-lg py-1.5 transition", tab === k ? "bg-white text-navy-900 shadow-sm" : "text-ink-muted hover:text-navy-900")}>
                  {label}{k !== "all" && count(k) > 0 && <span className="grid min-w-4 place-items-center rounded-full bg-teal-500 px-1 text-[10px] text-white">{count(k)}</span>}
                </button>
              ))}
            </div>
          </div>
          <div className="scrollbar-thin flex-1 overflow-y-auto">
            {!rows.length ? <p className="p-6 text-center text-sm text-ink-muted">{loadingLists ? "…" : t("noChats")}</p> : rows.map((c) => (
              <button key={c.key} onClick={() => open(c)}
                className={cn("flex w-full items-start gap-3 border-b border-line px-4 py-3 text-left transition hover:bg-mist", active === c.key && "bg-teal-50")}>
                <span className={cn("grid size-10 shrink-0 place-items-center rounded-full text-xs font-bold text-white", c.kind === "v" ? "bg-teal-600" : "bg-navy-900")}>
                  {c.kind === "v" ? <Globe className="size-4" /> : initials(c.name)}
                </span>
                <span className="min-w-0 flex-1">
                  <span className="flex items-center justify-between gap-2">
                    <span className="flex min-w-0 items-center gap-1.5">
                      <span className={cn("truncate text-sm text-navy-900", c.unread ? "font-bold" : "font-semibold")}>{c.name}</span>
                      {c.kind === "v" && <span className="shrink-0 rounded bg-teal-50 px-1 text-[9px] font-bold uppercase text-teal-700">{t("visitorBadge")}</span>}
                    </span>
                    <span className="shrink-0 text-[10px] text-ink-muted">{sameDay(c.last_at) ? time(c.last_at) : date(c.last_at, locale)}</span>
                  </span>
                  <span className="mt-0.5 flex items-center justify-between gap-2">
                    <span className={cn("truncate text-xs", c.unread ? "font-semibold text-navy-900" : "text-ink-muted")}>{c.last_from_staff ? `${t("you")}: ` : ""}{c.last_text}</span>
                    {c.unread > 0 && <span className="grid min-w-5 shrink-0 place-items-center rounded-full bg-teal-500 px-1.5 text-[10px] font-bold text-white">{c.unread}</span>}
                  </span>
                </span>
              </button>
            ))}
          </div>
        </div>
        <div className="flex min-w-0 flex-col lg:h-[calc(100dvh-13rem)] lg:min-h-[28rem]">
          {!active ? <Empty title={t("pick")} /> : (
            <>
              {pt && (
                <div className="mb-3 flex flex-wrap items-center gap-3 text-sm">
                  <span className="font-display text-lg font-bold text-navy-900">{pt.patient.name}</span>
                  {pt.patient.phone && <a href={`tel:${telDigits(pt.patient.phone)}`} className="inline-flex items-center gap-1 text-teal-700 hover:underline"><Phone className="size-3.5" />{pt.patient.phone}</a>}
                  <Link href={`/admin/patients/${pt.patient.id}`} className="text-xs font-semibold text-ink-muted hover:text-navy-900">{t("openPatient")} →</Link>
                </div>
              )}
              {vt && (
                <div className="mb-3">
                  <div className="flex flex-wrap items-center gap-3 text-sm">
                    <span className="font-display text-lg font-bold text-navy-900">{vt.visitor.display_name}</span>
                    <span className="rounded bg-teal-50 px-1.5 py-0.5 text-[10px] font-bold uppercase text-teal-700">{t("visitorBadge")}</span>
                    {vt.visitor.phone
                      ? <a href={`tel:${vt.visitor.phone}`} className="inline-flex items-center gap-1 text-teal-700 hover:underline"><Phone className="size-3.5" />{vt.visitor.phone}</a>
                      : <span className="text-xs text-ink-muted">{t("noContact")}</span>}
                    {vt.visitor.page && <span className="truncate text-xs text-ink-muted">{t("visitorPage")}: {vt.visitor.page}</span>}
                  </div>
                  <p className="mt-1 text-xs text-ink-muted">{t("visitorHint")}</p>
                </div>
              )}
              <Conversation key={active} className="lg:h-auto lg:min-h-0 lg:flex-1" hint={t("enterHint")}
                draft={{ get: () => drafts.current[active] || "", set: (v) => { drafts.current[active] = v; } }}
                messages={thread.data?.messages || []} loading={thread.isLoading} mine={(m) => m.from_staff}
                placeholder={t("replyPlaceholder")} emptyText={t("emptyStaff")}
                onEdit={async (mid, text) => { await api(`${base}/messages/${mid}/`, { method: "PATCH", body: { text } }); await thread.refetch(); refreshLists(); }}
                onDelete={async (mid) => { await api(`${base}/messages/${mid}/`, { method: "DELETE" }); await thread.refetch(); refreshLists(); }}
                onSend={async (text, file) => {
                  await postMessage(`${base}/${id}/`, text, file);
                  await thread.refetch();
                }} />
            </>
          )}
        </div>
      </div>
    </>
  );
}

function sameDay(iso: string) {
  return new Date(iso).toDateString() === new Date().toDateString();
}

function telDigits(phone: string) {
  return phone.replace(/[^0-9+]/g, "");
}
