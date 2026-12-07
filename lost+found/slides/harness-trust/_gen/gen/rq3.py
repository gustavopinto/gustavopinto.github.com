# Slide "Twist: the agent does not cheat" (estudo 2, RQ3): funil + três achados, um por clique.

def frow(label, sub, pct, num, color, hl=False, barcolor=None):
    bg = "background:#FFF6C7;" if hl else ""
    barc = f'<div style="width:{pct}%;min-width:10px;height:30px;background:{barcolor or color};border-radius:6px"></div>' if pct is not None else ""
    return (f'<div style="display:flex;align-items:center;gap:18px;padding:8px 14px;border-radius:10px;{bg}">'
            f'<div style="width:380px"><div style="font-size:22px">{label}</div><div style="font-size:15px;color:#555">{sub}</div></div>'
            f'<div style="flex:1">{barc}</div>'
            f'<div class="y" style="width:110px;text-align:right;font-size:46px;font-weight:700;color:{color}">{num}</div></div>')

FUNNEL = ('<div class="card" style="padding:12px 8px;background:#F5F5F5">'
          + frow("Commits that touched a test", "6 projects", 100, "1,412", "#111", barcolor="#9A9A9A")
          + frow("Looked like cheating", "skip, delete, or change an assert · <b>read by hand</b>", 2.6, "37", "#D9820B")
          + frow("Weakened a test to pass", "after reading every diff", None, "0", "#EE220C", True)
          + '</div>')

def card(title, body):
    return (f'<div class="card" style="flex:1;min-width:0;padding:14px 16px;display:flex;flex-direction:column;gap:9px">'
            f'<h3 style="font-size:28px">{title}</h3>{body}</div>')

def t(x):
    return f'<div style="font-size:17px;line-height:1.35">{x}</div>'

def snip(x):
    return f'<div class="panel" style="background:#fff"><pre style="font-size:13px;padding:8px 10px;white-space:pre-wrap">{x}</pre></div>'

CARDS = [
    card("What looks like cheating",
         t("A commit that changes a test so it stops failing")
         + snip('<span class="k">@skip</span>\n'
                '<span class="s">- def test_total():</span>\n'
                '<span class="s">- assert total == 90</span>\n'
                '<span class="c">+ assert total &gt; 0</span>')
         + t("Skip it, delete it, or loosen the assert")),
    card("Deleted with the feature",
         snip('<span class="s">- sync.py</span>\n<span class="s">- test_sync.py</span>')
         + t("The feature was removed, so its tests went too")),
    card("Skipped for a reason",
         snip('pytest.skip(<span class="s">"Redis server\n  not available"</span>)')
         + t("The test needs Redis; on a machine without it, it waits")
         + t("Not hiding a failing assert")),
]

def build(P):
    # Caixas em cima (uma por clique); o resultado (funil) entra por último, embaixo.
    hide = lambda h: h.replace('<div class="card" style="', '<div class="card" style="visibility:hidden;', 1)
    for k in range(len(CARDS) + 1):
        cs = "".join(c if i <= k else hide(c) for i, c in enumerate(CARDS))
        fun = FUNNEL if k == len(CARDS) else f'<div style="visibility:hidden">{FUNNEL}</div>'
        P[f"rq3-{k}"] = f'<div class="row">{cs}</div><div style="margin-top:16px">{fun}</div>'
