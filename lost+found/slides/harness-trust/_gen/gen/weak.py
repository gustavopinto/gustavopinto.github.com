# Slide "Tests that pass on broken code": dois tipos de teste fraco + resultado geral de mutação (P4).

def kind(title, code, stat, lit=""):
    return (f'<div class="card" style="flex:1;min-width:0;padding:14px 16px;display:flex;flex-direction:column;gap:10px">'
            f'<h3 style="font-size:29px">{title}</h3>'
            f'<div class="panel" style="background:#fff"><pre style="font-size:13px;padding:10px 10px;line-height:1.45;white-space:pre-wrap">{code}</pre></div>'
            f'<div style="font-size:18px;line-height:1.3">{stat}</div>'
            + (f'<div style="margin-top:auto;font-size:13px;color:#5E5E5E;border-top:1px solid #DDD;padding-top:6px">{lit}</div>' if lit else '')
            + '</div>')

EXISTS = kind("Only checks it exists",
    'out = run_simulation(...)\n<span class="k">assert</span> out.offer <span class="k">is not None</span>\n<span class="c"># any value passes</span>',
    "Up to <b class='red'>30%</b> of tests",
    "Literature¹: ~12% of asserts in human tests")
EXC = kind("No exceptional testing",
    '<span class="k">def</span> <span class="f">test_pay</span>():\n  <span class="k">assert</span> pay(<span class="n">100</span>) == <span class="s">"ok"</span>\n'
    '<span style="display:block;margin-top:6px;padding:4px 6px;border:1.5px dashed #EE220C;border-radius:6px;background:#FFF1EE">'
    '<span class="c"># missing:</span>\n'
    '<span class="k">def</span> <span class="f">test_pay_negative</span>():\n  <span class="k">with</span> raises(ValueError):\n    pay(<span class="n">-1</span>)</span>',
    "Only <b class='red'>2–19%</b> of tests expect an exception",
    "Literature³: ≤10% of tests in most projects")
FAKE = kind("Mocks its own logic",
    '<span class="yb" style="white-space:nowrap">discount = <span class="f">Mock</span>(return_value=<span class="n">90</span>)</span>\n'
    'total = checkout(<span class="n">100</span>, discount)\n'
    '<span class="k">assert</span> total == <span class="n">90</span>\n'
    '<span class="c"># the real discount never runs</span>',
    "Up to <b class='red'>74%</b> of mocks fake the project’s own logic",
    "Literature²: ~38% of mocks (Java)")

def bar(kind_, ex, pct, hl=False):
    color = "#EE220C" if hl else "#9A9A9A"
    return (f'<div style="display:flex;align-items:center;gap:14px;padding:5px 0">'
            f'<div style="width:120px;font-size:19px;{"font-weight:700" if hl else ""}">{kind_}</div>'
            f'<div class="mono" style="width:190px;font-size:15px;color:#555">{ex}</div>'
            f'<div style="flex:1;background:#EEE;border-radius:5px;height:26px"><div style="width:{pct}%;height:26px;background:{color};border-radius:5px"></div></div>'
            f'<div class="y" style="width:62px;text-align:right;font-size:30px;font-weight:700;color:{color}">{pct}%</div></div>')

MUT = ('<div class="card" style="padding:16px 22px;background:#F6F6F6">'
       '<div style="display:flex;align-items:baseline;gap:14px;margin-bottom:6px"><h3 style="font-size:32px">Mutants the tests did not kill</h3>'
       '<div class="edges" style="font-size:21px;color:#111;background:#FFF6C7;border-radius:8px;padding:4px 12px">Tests miss the <b class="red">edges</b>: every <code>&gt;</code> needs a test at the limit</div></div>'
       + bar("Boundary", "&gt;  →  &gt;=", 74, True)
       + bar("Boolean", "True  →  False", 41)
       + bar("Comparison", "==  →  !=", 38)
       + bar("Return", "return x  →  None", 30)
       + bar("Arithmetic", "+  →  -", 10)
       + '<div style="font-size:19px;margin-top:8px;border-top:1px solid #DDD;padding-top:10px">In total <b class="red">39%</b> survived. The project’s own rule allows at most 30%</div>'
       + '</div>')

def build(P):
    top = f'<div class="row">{EXISTS}{FAKE}{EXC}</div>'
    P["weak-1"] = top + f'<div style="margin-top:16px;visibility:hidden">{MUT}</div>'
    mut2 = MUT.replace('class="edges" style="', 'class="edges" style="visibility:hidden;')
    P["weak-2"] = top + f'<div style="margin-top:16px">{mut2}</div>'
    P["weak-3"] = top + f'<div style="margin-top:16px">{MUT}</div>'
