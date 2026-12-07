# Ilustrações do método do estudo 2 (importado por gen.py)

def src(icon, title, sub, body, flex=1):
    return (f'<div class="card" style="flex:{flex};min-width:0;padding:18px 18px;display:flex;flex-direction:column;gap:12px">'
            f'<div style="display:flex;gap:12px;align-items:center">' + (f'<div style="font-size:38px">{icon}</div>' if icon else '') +
            f'<div><h3 style="font-size:32px">{title}</h3><div class="cap" style="font-size:15px">{sub}</div></div></div>{body}</div>')

def txt(t):
    return f'<div style="font-size:18px;line-height:1.35">{t}</div>'

def code(head, body):
    return (f'<div class="panel" style="background:#fff"><div class="ph">{head}</div>'
            f'<pre style="font-size:14px;padding:10px 12px;white-space:pre-wrap">{body}</pre></div>')

CODE = (code("unit/test_limits.py",
             '<span class="k">def</span> <span class="f">test_f</span>():\n'
             '    <span class="k">assert</span> f(<span class="n">9</span>) == <span class="n">1</span>')
        + txt("Mostly <b>unit tests</b>, some integration: <code>pytest</code>, <code>go test</code>, <code>JUnit</code>")
        + txt("We parsed <b>every test</b> with each language's own parser"))

HIST = (code("git log", 'Add retry to dispatch\n\n<span class="yb">Co-Authored-By: Claude</span>')
        + txt("The line the agent <b>signs</b>: up to 465 commits in one repo")
        + txt("<b>1,412</b> commits touched a test: filtered by keyword, then <b>read by hand</b>"))

PIPE = (code(".gitlab-ci.yml", 'mutation:\n  script: pytest --gremlins\n  <span class="yb">allow_failure: true</span>')
        + txt("Which mutation tool, which threshold, how long the job takes")
        + txt("6 of 8 set it up; only <b>3</b> block the merge"))

def chip(t):
    return f'<span style="display:inline-block;background:#fff;border:1px solid #DDD;border-radius:16px;padding:4px 11px;margin:0 6px 7px 0;font-size:16px">{t}</span>'

BUILT = ('<div style="display:flex;gap:8px"><div style="flex:1;background:#fff;border-radius:10px;padding:8px 10px;text-align:center"><div class="y" style="font-size:34px;font-weight:700;line-height:1">20,532</div><div style="font-size:14px;color:#555">tests read</div></div><div style="flex:1;background:#fff;border-radius:10px;padding:8px 10px;text-align:center"><div class="y" style="font-size:34px;font-weight:700;line-height:1">8,971</div><div style="font-size:14px;color:#555">mutants run</div></div><div style="flex:1;background:#fff;border-radius:10px;padding:8px 10px;text-align:center"><div class="y" style="font-size:34px;font-weight:700;line-height:1">23</div><div style="font-size:14px;color:#555">order-dependence reruns</div></div></div>'
         + txt("One analyzer per language, <b>Python</b>, <b>Go</b> and <b>Kotlin</b>, run on every test:")
         + '<ul style="font-size:18px;line-height:1.45;margin:0 0 0 22px">' + "".join(f'<li>{c}</li>' for c in [
             "assert strength", "mock-only checks", "boundary values", "exceptional testing", "flaky-prone", "and more (20 metrics in total)"]) + '</ul>')

def sources(show_built=True):
    built = src("🛠️", "What we built", "metrics the projects did not have", BUILT, 1.6)
    if not show_built:
        built = built.replace('<div class="card" style="', '<div class="card" style="visibility:hidden;', 1)
    return ('<div class="row">'
            + src("📁", "The code", "8 repositories, 3 languages", CODE)
            + src("🕓", "The history", "every commit, every author", HIST)
            + built + '</div>')
SOURCES = sources()
SOURCES_1 = sources(False)

def mgroup(title, sub, items):
    li = "".join(f'<div style="font-size:19px;line-height:1.3;padding:8px 0;border-top:1px solid #E2E2E2">'
                 f'<b>{a}</b><div style="color:#444">{b}</div></div>' for a, b in items)
    return (f'<div class="card" style="flex:1;padding:18px 22px"><h3 style="font-size:32px">{title}</h3>'
            f'<div class="cap" style="font-size:15px;margin:2px 0 10px">{sub}</div>{li}</div>')

MUT = (code("the code", '<span class="k">if</span> amount <b>&gt;</b> limit:\n    <span class="k">return</span> <span class="s">"blocked"</span>')
       + code("a mutant", '<span class="k">if</span> amount <b class="red">&gt;=</b> limit:\n    <span class="k">return</span> <span class="s">"blocked"</span>')
       + txt("A good test <b class='red'>fails</b> on the mutant: the mutant is <b>killed</b>"))

def odrow(p, n, hl=False):
    c = "#EE220C" if hl else "#555"
    return (f'<div style="display:flex;justify-content:space-between;font-size:18px;padding:4px 0;border-top:1px solid #E2E2E2">'
            f'<span>{p}</span><b style="color:{c}">{n}</b></div>')

OD = (txt("We reran 7 suites in <b>shuffled order</b>, 3+ times each, 23 runs in total")
      + '<div style="background:#fff;border-radius:10px;padding:6px 12px">'
      + '<div style="display:flex;justify-content:space-between;font-size:14px;color:#777;padding:2px 0 4px"><span>project</span><span>order-dependent tests</span></div>'
      + odrow("P2", 4, True) + odrow("P5", 2, True) + odrow("P3, P4, P6, P7, P8", 0) + '</div>'
      + txt("6 tests passed in one order and <b class='red'>failed</b> in another"))

def metrics(n=2):
    hide = lambda h, i: h if i < n else h.replace('<div class="card" style="', '<div class="card" style="visibility:hidden;', 1)
    return ('<div class="row">'
           + mgroup("We ran the tests", "coverage, and what it misses", [
               ("Line coverage", "which lines run"),
               ("Branch coverage", "which <i>if</i>/<i>else</i> paths run"),
               ("Mutation score", "share of mutants <b class='red'>killed</b>"),
               ("Order-dependent tests", "pass in one order, fail in another"),
           ])
           + hide(src("", "Mutation testing", "a mutant is one small planted bug", MUT), 0)
           + hide(src("", "Order-dependent tests", "what shuffling found", OD), 1)
           + '</div>')
METRICS = metrics()
METRICS_0 = metrics(0)
METRICS_1 = metrics(1)
