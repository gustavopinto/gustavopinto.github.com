# Slide "Production sits behind layers of security": pilha isométrica de camadas (estilo diagrama de arquitetura).
# O agente desce pela pilha e para na camada 2; o humano atravessa todas e traz o resultado de volta.
# Fonte: paper-agente, seções 1 (intro), 3 (canais) e 7 (VPN, identidade, app de controle de acesso).
import pathlib
_LOGO = (pathlib.Path(__file__).parent.parent / 'logo' / 'claude.svg').read_text()

def logo(x, y, size):
    return _LOGO.replace('class="w-full" fill="hsl(14.8, 63.1%, 59.6%)"', f'x="{x}" y="{y}" width="{size}" height="{size}" fill="#D97757"')

def shade(hexc, f):
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02X%02X%02X" % (int(r * f), int(g * f), int(b * f))

INK = "#1F2A3A"
PLATES = [  # (rótulo, nota, cor, marca)
    ("Developer laptop", "where <tspan font-weight='700'>Claude Code</tspan> runs", "#FFFFFF", None),
    ("1 · VPN", "the agent rides on the laptop’s access", "#E3ECF7", "ok"),
    ("2 · Identity", "log search needs a browser login", "#C4D6EE", "no"),
    ("3 · Access app", "cluster access, but no exec, no restart", "#9DB9E0", "no"),
    ("4 · Read-only proxy", "a person runs each SQL query", "#7298CC", "no"),
    ("Production", "database · logs · pods", "#F5D328", None),
]

def build(k=99):
    """k: etapa visível. 0 = laptop; 1..5 = camadas; 6 = caminho do agente; 7 = caminho do humano."""
    vis = lambda st: '' if st <= k else ' visibility="hidden"'
    W, X0, A, B, T, Y0, STEP = 944, 250, 196, 58, 16, 78, 98
    ys = [Y0 + i * STEP for i in range(len(PLATES))]
    H = ys[-1] + B + T + 14
    o = [f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="display:block">']
    # placas, de baixo para cima (as de cima cobrem as de baixo)
    for i in reversed(range(len(PLATES))):
        lab, note, c, mark = PLATES[i]
        y = ys[i]
        line = ' stroke="#D0D7E2" stroke-width="1.5"' if c == "#FFFFFF" else ""
        o.append(f'<g{vis(i)}>')
        o.append(f'<polygon points="{X0-A},{y} {X0},{y+B} {X0},{y+B+T} {X0-A},{y+T}" fill="{shade(c, .86)}"{line}/>')
        o.append(f'<polygon points="{X0},{y+B} {X0+A},{y} {X0+A},{y+T} {X0},{y+B+T}" fill="{shade(c, .74)}"{line}/>')
        o.append(f'<polygon points="{X0},{y-B} {X0+A},{y} {X0},{y+B} {X0-A},{y}" fill="{c}"{line}/></g>')
    # rótulos à direita, com linha-guia
    LX = 500
    for i, (lab, note, c, mark) in enumerate(PLATES):
        y = ys[i]
        o.append(f'<g{vis(i)}>')
        o.append(f'<line x1="{X0+A+6}" y1="{y+T/2}" x2="{LX-12}" y2="{y+T/2}" stroke="#B8C2D0" stroke-width="1.5" stroke-dasharray="2 4"/>')
        sym = {"ok": ('✓ ', "#2E9E5B"), "no": ('✗ ', "#EE220C"), None: ("", "#555")}[mark]
        o.append(f'<text x="{LX}" y="{y+2}" font-family="Yanone Kaffeesatz" font-weight="700" font-size="30" fill="{INK}">{lab}</text>')
        o.append(f'<text x="{LX}" y="{y+26}" font-family="Helvetica Neue, Helvetica" font-size="18" fill="{sym[1]}">{sym[0]}<tspan fill="#444">{note}</tspan></text></g>')
    # caminho do agente: desce do laptop, passa a VPN e para na Identity
    cx = X0 - 62
    o.append(f'<g{vis(6)}>')
    o.append(f'<line x1="{cx}" y1="{ys[0]+4}" x2="{cx}" y2="{ys[2]-30}" stroke="#D97757" stroke-width="5" stroke-linecap="round"/>')
    o.append(f'<circle cx="{cx}" cy="{ys[2]-18}" r="15" fill="#EE220C"/><text x="{cx}" y="{ys[2]-12}" text-anchor="middle" font-family="Helvetica" font-weight="700" font-size="18" fill="#fff">✗</text></g>')
    o.append(f'<circle cx="{cx}" cy="{ys[0]-2}" r="22" fill="#fff" stroke="#E6D3CB"/>' + logo(cx - 17, ys[0] - 19, 34))
    o.append(f'<g{vis(6)}>')
    o.append(f'<text x="{cx-30}" y="{ys[1]+6}" text-anchor="end" font-family="Helvetica Neue, Helvetica" font-weight="700" font-size="15" fill="#D97757">the agent</text></g>')
    # caminho do humano: atravessa tudo e volta
    hx = X0 + 62
    o.append(f'<g{vis(7)}>')
    o.append(f'<line x1="{hx}" y1="{ys[0]+8}" x2="{hx}" y2="{ys[-1]-8}" stroke="{INK}" stroke-width="3.5" stroke-dasharray="7 6" stroke-linecap="round"/>')
    o.append(f'<polygon points="{hx-8},{ys[-1]-16} {hx+8},{ys[-1]-16} {hx},{ys[-1]-2}" fill="{INK}"/></g>')
    o.append(f'<circle cx="{hx}" cy="{ys[0]-2}" r="22" fill="#fff" stroke="#D0D7E2"/><text x="{hx}" y="{ys[0]+8}" text-anchor="middle" font-size="26">🧑‍💻</text>')
    o.append('</svg>')
    return "".join(o)

LAYERS = build()
STEPS = {f'layers-{k}': build(k) for k in range(8)}


# Slide seguinte ao howto de produção: a mesma pilha com uma camada nova, a "forensics layer" do paper
# (seção Implications for Tooling): uma cópia read-only e auditada do estado da produção (locks, log do
# banco, métricas), que sobe pelas camadas existentes e fica ao alcance do agente. O agente não entra na produção.
PLATES_F = [
    PLATES[0], PLATES[1],
    ("Forensics layer", "locks, the database’s log, live metrics", "#FFF6C7", "ok"),
    PLATES[2], PLATES[3], PLATES[4], PLATES[5],
]

def build_f(k=99):
    """k: 0 = pilha com a camada nova; 1 = dados sobem da produção; 2 = o agente chega à camada nova."""
    vis = lambda st: '' if st <= k else ' visibility="hidden"'
    W, X0, A, B, T, Y0, STEP = 944, 250, 196, 58, 16, 78, 86
    ys = [Y0 + i * STEP for i in range(len(PLATES_F))]
    H = ys[-1] + B + T + 14
    NEW = 2
    o = [f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="display:block">']
    for i in reversed(range(len(PLATES_F))):
        lab, note, c, mark = PLATES_F[i]
        y = ys[i]
        line = (' stroke="#D0D7E2" stroke-width="1.5"' if c == "#FFFFFF" else
                ' stroke="#E0B800" stroke-width="2"' if i == NEW else "")
        o.append(f'<polygon points="{X0-A},{y} {X0},{y+B} {X0},{y+B+T} {X0-A},{y+T}" fill="{shade(c, .86)}"{line}/>')
        o.append(f'<polygon points="{X0},{y+B} {X0+A},{y} {X0+A},{y+T} {X0},{y+B+T}" fill="{shade(c, .74)}"{line}/>')
        o.append(f'<polygon points="{X0},{y-B} {X0+A},{y} {X0},{y+B} {X0-A},{y}" fill="{c}"{line}/>')
    LX = 500
    for i, (lab, note, c, mark) in enumerate(PLATES_F):
        y = ys[i]
        o.append(f'<line x1="{X0+A+6}" y1="{y+T/2}" x2="{LX-12}" y2="{y+T/2}" stroke="#B8C2D0" stroke-width="1.5" stroke-dasharray="2 4"/>')
        sym = {"ok": ('✓ ', "#2E9E5B"), "no": ('✗ ', "#EE220C"), None: ("", "#555")}[mark]
        col = "#EE220C" if i == NEW else INK
        o.append(f'<text x="{LX}" y="{y+2}" font-family="Yanone Kaffeesatz" font-weight="700" font-size="30" fill="{col}">{lab}</text>')
        o.append(f'<text x="{LX}" y="{y+26}" font-family="Helvetica Neue, Helvetica" font-size="18" fill="{sym[1]}">{sym[0]}<tspan fill="#444">{note}</tspan></text>')
    # dados sobem da produção até a camada nova (read-only, pelas camadas que já existem)
    hx = X0 + 62
    o.append(f'<g{vis(1)}>')
    o.append(f'<line x1="{hx}" y1="{ys[-1]-10}" x2="{hx}" y2="{ys[NEW]+22}" stroke="#E0B800" stroke-width="5" stroke-dasharray="9 7" stroke-linecap="round"/>')
    o.append(f'<polygon points="{hx-10},{ys[NEW]+26} {hx+10},{ys[NEW]+26} {hx},{ys[NEW]+10}" fill="#E0B800"/>')
    ty = (ys[NEW] + ys[-1]) / 2 + 6
    o.append(f'<rect x="{hx+12}" y="{ty-17}" width="124" height="24" rx="6" fill="#fff" stroke="#E0B800" stroke-width="1.5"/>')
    o.append(f'<text x="{hx+74}" y="{ty}" text-anchor="middle" font-family="Helvetica Neue, Helvetica" font-weight="700" font-size="15" fill="#9A7B00">read-only copy</text></g>')
    # agente: desce do laptop, passa a VPN e chega à camada nova
    cx = X0 - 62
    o.append(f'<g{vis(2)}>')
    o.append(f'<line x1="{cx}" y1="{ys[0]+4}" x2="{cx}" y2="{ys[NEW]-14}" stroke="#D97757" stroke-width="5" stroke-linecap="round"/>')
    o.append(f'<circle cx="{cx}" cy="{ys[NEW]-2}" r="15" fill="#2E9E5B"/><text x="{cx}" y="{ys[NEW]+4}" text-anchor="middle" font-family="Helvetica" font-weight="700" font-size="18" fill="#fff">✓</text>')
    o.append(f'<text x="{cx-30}" y="{ys[1]+6}" text-anchor="end" font-family="Helvetica Neue, Helvetica" font-weight="700" font-size="15" fill="#D97757">the agent</text></g>')
    o.append(f'<circle cx="{cx}" cy="{ys[0]-2}" r="22" fill="#fff" stroke="#E6D3CB"/>' + logo(cx - 17, ys[0] - 19, 34))
    o.append('</svg>')
    return "".join(o)

STEPS.update({f'forensics-{k}': build_f(k) for k in range(3)})
