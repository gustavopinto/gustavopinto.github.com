# Casos do estudo 3 como conversas que crescem por clique (importado por gen.py).
# Falas do agente: citações das sessões (dados/evidencias-transcripts.md), traduzidas e encurtadas.
# Horários em hora local (UTC-3).

def deploy(txt="deploy to production"):
    return (f'<div style="display:flex;align-items:center;gap:12px;color:#FFD43B;font:600 16px Helvetica">'
            f'<div style="flex:1;border-top:2px dashed #FFD43B"></div>🚀 {txt}'
            f'<div style="flex:1;border-top:2px dashed #FFD43B"></div></div>')

def log(head, body):
    return (f'<div style="border:1px solid #5A2A2A;border-radius:10px;background:#2A1616">'
            f'<div class="mono" style="color:#FF8A80;font-size:14px;padding:6px 12px;border-bottom:1px solid #5A2A2A">{head}</div>'
            f'<pre style="color:#FFCDC9;font-size:16px;line-height:1.4;padding:8px 12px;white-space:pre-wrap">{body}</pre></div>')

def note(txt):
    return (f'<div style="background:#FFF6C7;color:#111;border-radius:10px;padding:10px 14px;font-size:19px;line-height:1.35">'
            f'{txt}</div>')

def frames(name, head, msgs, P):
    """Um quadro por mensagem; as seguintes ocupam o espaço, invisíveis (mesmo tamanho em todos)."""
    for k in range(1, len(msgs) + 1):
        body = "".join(m if i < k else f'<div style="visibility:hidden">{m}</div>' for i, m in enumerate(msgs))
        P[f"{name}-{k}"] = (f'<div class="panel dark" style="background:#1B1B1B"><div class="ph">{head}</div>'
                            f'<div style="padding:14px 22px;display:flex;flex-direction:column;gap:10px">{body}</div></div>')


def build(P, you, bub):
    # Caso 1: summary lock (#2, 3 e 4 nov). Limite: só acesso. Falas: dados/evidencias-transcripts.md
    frames("case-lock", "Claude Code · Nov 4 · the send summary times out", [
        log("application log", "summary_persist_failed: lock timeout\non table executions   (each summary: ~22 s)"),
        you("The summary keeps timing out on a lock. Who is holding it?"),
        bub("14:54", "“I can't tell. <b>I have no access to the database, and no exec in production.</b> I tried.”"),
        bub("15:52", "“My guess: another step holds the row. Fix: <b>save the status earlier</b>, so the lock is released.”"),
        deploy("fix 1 · deploy to production"),
        bub("17:21", "“<code>summary_persist_failed</code> continues, 12 in 6 min. <b>The fix did NOT resolve it.</b>”"),
    ], P)

    # Caso 2: deadlock retry (#8, 11 nov), continua a conversa da abertura. Limite: acesso + raciocínio.
    frames("case-deadlock", "Claude Code · Nov 11 · same day as the opening", [
        log("application log", "DeadlockDetectedError: deadlock detected\nDETAIL: Process 3051747 waits for AccessExclusiveLock\non tuple (128477,20) of relation 17528 … [truncated]"),
        bub("10:20", "“The DETAIL is STILL truncated… <b>truncated at the SOURCE</b>.”"),
        you("Can you find who the other process is?"),
        bub("", "“Not from this log. I'll make the dispatch survive it: <b>retry</b> after a deadlock. <code>rollback()</code> only discards the orchestration state, so it is safe.”"),
        deploy(),
        log("application log", "MissingGreenlet: greenlet_spawn has not been called"
            '<span style="display:block;margin-top:6px;color:#FFD43B;font:600 17px Helvetica">'
            '← a new bug: the retry’s <code>rollback()</code> broke the next database read</span>'),
    ], P)

    # Caso 3: vazão (#6, 4 a 10 nov). Seis hipóteses refutadas por medição, em diálogo.
    x = lambda t: f'<span style="color:#FF8A80;font:600 17px Helvetica;margin-left:14px;white-space:nowrap">✗ {t}</span>'
    ok = lambda t: f'<div style="color:#8FD19E;font:600 17px Helvetica;margin-top:4px">✓ {t}</div>'
    frames("case-guesses", "Claude Code · Nov 4–10 · one week, one question", [
        you("Sends are slow every morning. Find out why."),
        bub("", "“The pre-send checks are slow.”" + x("measured: 0.34 s per 100 messages")),
        bub("", "“The scheduler runs too rarely.”" + x("ran it more often: no change")),
        bub("", "“Too few batches per run.”" + x("it uses 2, the limit is 3")),
        bub("", "“Customers are stuck in the queue.”" + x("11,476 sent, 0 waiting")),
        bub("", "“A volume limit holds them back.”" + x("no limit is set")),
        bub("", "“Cleanup waits too long.”" + x("shortened it: no change, undone")),
        bub("", "“Found it: <b>the retry job handles only 5 per run</b>.”" + ok("raised to 8, one config line")),
    ], P)


def twist(P):
    # Definição técnica: Ji et al., ACM Computing Surveys 2023 (arXiv 2202.03629). False start: definição do paper (sec. why-hard).
    row = lambda k, v: (f'<div style="display:flex;justify-content:space-between;gap:12px;font-size:18px;padding:6px 0;border-top:1px solid #DDD">'
                        f'<span style="color:#555">{k}</span><b style="text-align:right">{v}</b></div>')
    card = lambda title, d, ex, rows, bg, accent: (
        f'<div class="card" style="flex:1;background:{bg};padding:22px 24px;display:flex;flex-direction:column;gap:12px">'
        f'<h3 style="font-size:40px;color:{accent}">{title}</h3><div style="font-size:21px;line-height:1.35">{d}</div>'
        f'<div class="panel" style="background:#fff;padding:10px 14px">{ex}</div>'
        f'<div style="margin-top:auto">{rows}</div></div>')
    lab = lambda k, v, c="#111": (f'<div style="display:flex;gap:10px;padding:3px 0"><span style="width:62px;flex:none;color:#888;font:600 13px Helvetica;'
                                  f'letter-spacing:.05em;padding-top:3px">{k}</span><span style="color:{c}">{v}</span></div>')
    ex = lambda *ls: f'<div class="mono" style="font-size:16px;line-height:1.35;padding:2px 0">{"".join(ls)}</div>'
    hall = card("Hallucination", "Says the opposite of <b>what it sees</b>¹",
                ex(lab("SAW", "<code>app.py:51</code> still has the bug"),
                   lab("SAID", "“The fix was applied.”", "#EE220C")),
                row("Contradicts what it saw?", "Yes") + row("Seen", "once, before the incidents") + row("Remedy", "better grounding"),
                "#F2F2F2", "#111")
    fs = card("False start", "Fits <b>what it sees</b>, but is wrong",
              ex(lab("SAW", "“lock timeout” in the log"),
                 lab("SAID", "“Release the lock earlier.”", "#EE220C"),
                 lab("TRUTH", "the step waited on its own lock", "#1D6FD8")),
              row("Contradicts what it saw?", "No") + row("Seen", "5 of 8 incidents") + row("Remedy", "<span style='color:#EE220C'>better access</span>"),
              "#FFF6C7", "#EE220C")
    hid = fs.replace('<div class="card" style="', '<div class="card" style="visibility:hidden;', 1)
    P["false-start-1"] = f'<div class="row" style="align-items:stretch">{hall}{hid}</div>'
    P["false-start"] = f'<div class="row" style="align-items:stretch">{hall}{fs}</div>'
