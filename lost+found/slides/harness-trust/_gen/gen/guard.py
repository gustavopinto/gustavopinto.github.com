# Slide "What the harness should do with skills": limite em texto vs. limite em código (trechos reais do catálogo).

def panel(head, tag, tagc, body, foot):
    return (f'<div class="panel" style="flex:1;min-width:0;background:#fff">'
            f'<div class="ph" style="display:flex;justify-content:space-between"><span>{head}</span>'
            f'<span style="color:{tagc};font-weight:700">{tag}</span></div>'
            f'<pre style="font-size:17px;line-height:1.6;padding:16px 18px;white-space:pre-wrap">{body}</pre>'
            f'<div style="padding:4px 18px 18px;font-size:21px;line-height:1.35">{foot}</div></div>')

TEXT = panel("postgres-query / SKILL.md", "a sentence", "#EE220C",
    "Block SQL containing write-related\nkeywords (INSERT, UPDATE, DELETE, …)\n"
    "<span class='yb'>unless the environment, port, and\nconfirmation gates explicitly allow it.</span>",
    "Raw <code>psql</code> on production, read-write port included. <b>The agent decides.</b>")

CODE = panel("databricks-query / query.md", "code", "#2A8A2A",
    "<span class='k'>for</span> keyword <span class='k'>in</span> dangerous_keywords:\n"
    "    <span class='k'>if</span> re.search(keyword, sql_upper):\n"
    "        sys.exit(<span class='n'>1</span>)  <span class='c'># Execution blocked</span>",
    "The write never reaches the database. <b>The tool decides.</b>")

def build(P):
    P["guard"] = f'<div class="row">{TEXT}{CODE}</div>'
