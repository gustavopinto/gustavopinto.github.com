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


# Slide seguinte ao howto de produção: a mesma pilha, e ao lado dela (fora do fluxo de acesso) a "forensics
# layer" do paper (seção Implications for Tooling): uma cópia read-only e auditada do estado da produção
# (locks, log do banco, métricas). Os dados saem da produção até ela; o agente lê dela, sem atravessar as camadas.
def build_f(k=99):
    """k: 0 = pilha e o agente barrado; 1 = camada nova e os dados saindo da produção; 2 = o agente lê a camada nova."""
    vis = lambda st: '' if st <= k else ' visibility="hidden"'
    W, X0, A, B, T, Y0, STEP = 944, 420, 150, 45, 14, 64, 88
    ys = [Y0 + i * STEP for i in range(len(PLATES))]
    H = ys[-1] + B + T + 16
    o = [f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="display:block">']
    def plate(x0, y, a, b, t, c, line=""):
        return (f'<polygon points="{x0-a},{y} {x0},{y+b} {x0},{y+b+t} {x0-a},{y+t}" fill="{shade(c, .86)}"{line}/>'
                f'<polygon points="{x0},{y+b} {x0+a},{y} {x0+a},{y+t} {x0},{y+b+t}" fill="{shade(c, .74)}"{line}/>'
                f'<polygon points="{x0},{y-b} {x0+a},{y} {x0},{y+b} {x0-a},{y}" fill="{c}"{line}/>')
    for i in reversed(range(len(PLATES))):
        lab, note, c, mark = PLATES[i]
        o.append(plate(X0, ys[i], A, B, T, c, ' stroke="#D0D7E2" stroke-width="1.5"' if c == "#FFFFFF" else ""))
    LX = 610
    for i, (lab, note, c, mark) in enumerate(PLATES):
        y = ys[i]
        o.append(f'<line x1="{X0+A+6}" y1="{y+T/2}" x2="{LX-10}" y2="{y+T/2}" stroke="#B8C2D0" stroke-width="1.5" stroke-dasharray="2 4"/>')
        sym = {"ok": ('✓ ', "#2E9E5B"), "no": ('✗ ', "#EE220C"), None: ("", "#555")}[mark]
        o.append(f'<text x="{LX}" y="{y+2}" font-family="Yanone Kaffeesatz" font-weight="700" font-size="28" fill="{INK}">{lab}</text>')
        o.append(f'<text x="{LX}" y="{y+24}" font-family="Helvetica Neue, Helvetica" font-size="16" fill="{sym[1]}">{sym[0]}<tspan fill="#444">{note}</tspan></text>')
    # o agente, barrado na Identity (como no slide das camadas)
    cx = X0 - 40
    o.append(f'<line x1="{cx}" y1="{ys[0]+4}" x2="{cx}" y2="{ys[2]-26}" stroke="#D97757" stroke-width="5" stroke-linecap="round"/>')
    o.append(f'<circle cx="{cx}" cy="{ys[2]-14}" r="14" fill="#EE220C"/><text x="{cx}" y="{ys[2]-8}" text-anchor="middle" font-family="Helvetica" font-weight="700" font-size="17" fill="#fff">✗</text>')
    # a camada nova, fora da pilha
    FX, FA, FB, FT, FY = 118, 100, 30, 12, ys[1] + 24
    o.append(f'<g{vis(1)}>')
    o.append(plate(FX, FY, FA, FB, FT, "#FFF6C7", ' stroke="#E0B800" stroke-width="2"'))
    o.append(f'<text x="{FX}" y="{FY+FB+FT+34}" text-anchor="middle" font-family="Yanone Kaffeesatz" font-weight="700" font-size="30" fill="#EE220C">Forensics layer</text>')
    o.append(f'<text x="{FX}" y="{FY+FB+FT+58}" text-anchor="middle" font-family="Helvetica Neue, Helvetica" font-size="16" fill="#444">locks, the database’s log,</text>')
    o.append(f'<text x="{FX}" y="{FY+FB+FT+78}" text-anchor="middle" font-family="Helvetica Neue, Helvetica" font-size="16" fill="#444">live metrics</text>')
    # dados: um pipeline aprovado (com o acesso que o humano tinha) sobe da produção pelas camadas
    # e entrega uma cópia read-only à camada nova, fora da pilha
    px = X0 - 96
    top = FY + FB / 2 + 4
    D = "#B08F00"
    o.append(f'<path d="M{px},{ys[-1]-6} V{top} H{FX+FA+14}" fill="none" stroke="{D}" stroke-width="5" stroke-dasharray="10 7" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append(f'<polygon points="{FX+FA+16},{top-10} {FX+FA+16},{top+10} {FX+FA},{top}" fill="{D}"/>')
    for i in (2, 3, 4):   # as portas que o pipeline atravessa com permissão
        o.append(f'<circle cx="{px}" cy="{ys[i]}" r="11" fill="#2E9E5B"/><text x="{px}" y="{ys[i]+5}" text-anchor="middle" font-family="Helvetica" font-weight="700" font-size="13" fill="#fff">✓</text>')
    ly = ys[4] + 4
    o.append(f'<rect x="{FX-96}" y="{ly-30}" width="200" height="70" rx="8" fill="#fff" stroke="{D}" stroke-width="1.5"/>')
    o.append(f'<text x="{FX+4}" y="{ly-8}" text-anchor="middle" font-family="Helvetica Neue, Helvetica" font-weight="700" font-size="16" fill="{D}">approved pipeline</text>')
    o.append(f'<text x="{FX+4}" y="{ly+12}" text-anchor="middle" font-family="Helvetica Neue, Helvetica" font-size="14" fill="#555">crosses the gates,</text>')
    o.append(f'<text x="{FX+4}" y="{ly+30}" text-anchor="middle" font-family="Helvetica Neue, Helvetica" font-size="14" fill="#555">copies data read-only</text>')
    o.append(f'<path d="M{FX+106},{ly+5} H{px-14}" stroke="{D}" stroke-width="1.5" stroke-dasharray="2 4"/></g>')
    # o agente lê a camada nova, sem atravessar as portas
    o.append(f'<g{vis(2)}>')
    o.append(f'<path d="M{cx-22},{ys[0]+4} Q{FX+20},{ys[0]+20} {FX+10},{FY-22}" fill="none" stroke="#D97757" stroke-width="5" stroke-linecap="round"/>')
    o.append(f'<circle cx="{FX+8}" cy="{FY-8}" r="14" fill="#2E9E5B"/><text x="{FX+8}" y="{FY-2}" text-anchor="middle" font-family="Helvetica" font-weight="700" font-size="17" fill="#fff">✓</text>')
    o.append(f'<text x="{FX-40}" y="{ys[0]+34}" text-anchor="middle" font-family="Helvetica Neue, Helvetica" font-weight="700" font-size="15" fill="#D97757">the agent reads it</text></g>')
    o.append(f'<circle cx="{cx}" cy="{ys[0]-2}" r="22" fill="#fff" stroke="#E6D3CB"/>' + logo(cx - 17, ys[0] - 19, 34))
    o.append('</svg>')
    return "".join(o)

STEPS.update({f'forensics-{k}': build_f(k) for k in range(3)})
