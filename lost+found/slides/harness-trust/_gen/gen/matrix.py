# Quadrante do estudo 1 (slide "One in three skills is mislabeled"), montado de baixo para cima.

def cell(title, pct, bg, fg):
    return (f'<div style="background:{bg};color:{fg};border-radius:8px;display:flex;flex-direction:column;'
            f'align-items:center;justify-content:center;font-family:Helvetica Neue,Helvetica,Arial;font-weight:700">'
            f'<div style="font-size:33px">{title}</div><div style="font-size:58px;margin-top:6px">{pct}</div></div>')

def ylab(t):
    return f'<div style="display:flex;align-items:center;justify-content:flex-end;text-align:right;font-size:27px;line-height:1.25;padding-right:14px"><div>{t}</div></div>'

def grid(show_top):
    h = "" if show_top else "visibility:hidden;"
    def maybe(x):
        return x if show_top else x.replace('<div style="', '<div style="visibility:hidden;', 1)
    return ('<div style="display:grid;grid-template-columns:205px 1fr 1fr;grid-template-rows:330px 330px 70px;gap:9px;width:936px">'
            + maybe(ylab("Says<br><b style=\"color:#8A3FC2\">“I only advise”</b>"))
            + maybe(cell("Aligned", "52%", "#E6E6E6", "#222"))
            + maybe(cell("Under-declared", "13%", "#EE220C", "#fff"))
            + ylab("Says<br><b style=\"color:#1D6FD8\">“I act”</b>")
            + cell("Over-declared", "21%", "#8C8C8C", "#fff")
            + cell("Aligned", "13%", "#E6E6E6", "#222")
            + '<div></div>'
            + '<div style="display:flex;align-items:center;justify-content:center;font-size:24px;color:#333">No shell, asks to confirm</div>'
            + '<div style="display:flex;align-items:center;justify-content:center;font-size:24px;color:#333">Shell, runs straight through</div>'
            + '</div>')

def build(P):
    P["matrix-1"] = grid(False)
    P["matrix-2"] = grid(True)
