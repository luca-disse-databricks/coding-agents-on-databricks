"""Build the click-through site in docs/ from src/slides.src.html.

Run from anywhere:  python3 src/build_site.py
- Slide text lives in src/slides.src.html (one <section class="slide"> per slide).
  "@@/" is short for https://learn.microsoft.com/en-us/azure/databricks/
- Caption text for each click step lives in CAPS below.
- GROUPS decides which element appears at which click step (data-g="N").
Writes docs/index.html and docs/walkthrough.html. Thumbnails and favicon are kept.
"""
import pathlib, re, shutil, sys

HERE = pathlib.Path(__file__).parent
SRC = (HERE / "slides.src.html").read_text()
AZ = "https://learn.microsoft.com/en-us/azure/databricks/"
OUT = HERE.parent / "docs"
REPO_URL = sys.argv[1] if len(sys.argv) > 1 else "https://github.com/luca-disse-databricks/coding-agents-on-databricks"

head_css = SRC[SRC.index("<style>") + 7 : SRC.index("</style>")]
sections = re.findall(r"<section class=\"slide\">(.*?)</section>", SRC, re.S)
assert len(sections) == 4, len(sections)

# (unique substring inside an opening tag, group). The attribute is added to that tag.
GROUPS = {
    0: [  # architecture
        ('class="box" style="left:190px;top:547px', 1),
        ('class="box" style="left:190px;top:365px', 2), ('<line x1="380" y1="546"', 2), ('<text x="390" y="537"', 2), ('class="dl abs" style="left:545px', 2),
        ('class="box" style="left:190px;top:215px', 3), ('<line x1="380" y1="364"', 3), ('<text x="390" y="355"', 3),
        ('class="box" style="left:190px;top:125px', 4), ('<line x1="380" y1="214"', 4), ('<text x="390" y="205"', 4), ('<path d="M188,154', 4), ('<path d="M122,440', 4), ('<g class="wb"', 4),
        ('class="box" style="left:785px;top:215px', 5), ('<g stroke="#0B7F7A" stroke-width="2" fill="#0B7F7A">', 5),
        ('class="box" style="left:1058px;top:125px', 6), ('class="box" style="left:1058px;top:345px', 6),
        ('<line x1="959" y1="300"', 6), ('<line x1="959" y1="430"', 6), ('<text x="1007" y="352"', 6), ('<text x="1007" y="367"', 6), ('<text x="1007" y="380"', 6), ('<text x="1007" y="395"', 6),
        ('<path d="M1056,199', 7), ('<path d="M1056,531', 7), ('<text x="790" y="194"', 7), ('<text x="790" y="546"', 7),
    ],
    1: [  # ways in
        ('class="box" style="left:240px;top:114px', 1),
        ('class="box" style="left:40px;top:192px', 2), ('<path d="M640,160 C640,175 182,', 2),
        ('class="box" style="left:345px;top:192px', 3), ('<path d="M640,160 C640,175 487,', 3),
        ('class="box" style="left:650px;top:192px', 4), ('<path d="M640,160 C640,175 792,', 4),
        ('class="box" style="left:955px;top:192px', 5), ('<path d="M640,160 C640,175 1097,', 5),
        ('<g stroke="#1B3139" stroke-width="1.8" marker-end="url(#ah2)">', 6), ('class="box" style="left:40px;top:500px', 6),
        ('class="box" style="left:40px;top:552px', 7),
    ],
    2: [  # models
        ('class="box" style="left:40px;top:250px', 1), ('class="abs small" style="left:40px;top:532px', 1),
        ('class="box" style="left:364px;top:118px', 2), ('<g stroke="#1B3139" stroke-width="2" fill="none" marker-end="url(#ah3)">', 2), ('<text x="304" y="262"', 2),
        ('<div style="margin-top:14px;background:#fff;color:var(--ink);border-radius:10px', 3),
        ('<div style="margin-top:10px;font-size:11px;line-height:1.38;opacity:.85">', 4),
        ('class="box" style="left:904px;top:118px', 5), ('<path d="M842,400', 5), ('<path d="M842,410', 5), ('class="box" style="left:904px;top:342px', 5),
        ('class="box" style="left:904px;top:496px', 6),
        ('class="box" style="left:40px;top:118px', 7),
    ],
    3: [  # setup + workflow
        ('class="card" style="left:40px"', 1),
        ('class="card" style="left:243px"', 2), ('<line x1="226" y1="246"', 2),
        ('class="card" style="left:446px', 3), ('<line x1="429" y1="246"', 3),
        ('class="card" style="left:649px"', 4), ('<line x1="632" y1="246"', 4),
        ('class="card" style="left:852px"', 5), ('<line x1="835" y1="246"', 5),
        ('class="card" style="left:1055px', 6), ('<text x="1046" y="250"', 6),
        ('class="abs lbl" style="left:40px;top:370px', 7), ('class="wf" style="left:40px;top:388px', 7),
        ('class="wf" style="left:262px;top:388px', 8), ('<path d="M222,410', 8), ('<path d="M968,410', 8), ('<text x="785" y="403"', 8), ('class="wf" style="left:968px;top:388px', 7),
        ('class="abs" style="left:262px;top:446px', 9), ('class="wf" style="left:262px;top:464px', 9), ('class="wf" style="left:462px;top:464px', 9), ('class="wf" style="left:740px;top:464px', 9), ('<path d="M222,500', 9),
        ('<line x1="440" y1="500"', 9), ('<line x1="718" y1="500"', 9), ('<line x1="930" y1="500"', 9),
        ('class="abs" style="left:262px;top:548px', 10), ('class="wf" style="left:262px;top:566px', 10), ('<path d="M222,612', 10), ('<line x1="930" y1="612"', 10),
    ],
}

CAPS = {
    0: ["How data flows on Databricks, and where coding agents plug in",
        "Data starts in your own systems: SAP, point of sale, commerce, Zendesk, ads",
        "It lands in the <b>lakehouse</b>. Unity Catalog governs every table, model and agent",
        "Pipelines turn it into <b>assets</b>: tables, dashboards, models, Genie agents, apps",
        "People use the insights, and <b>write corrections and plans back</b> down",
        "<b>Unity Ontology</b> records what every asset means. It is context only",
        "Databricks and external coding agents <b>read that context</b> through MCP",
        "And they <b>act on the platform directly</b>: API, CLI, MCP or browser"],
    1: ["Four ways in, and they work the same for Genie Code and external agents",
        "Every agent can use all four ways in",
        "<b>REST API and SDKs</b>: an endpoint for almost every resource",
        "<b>CLI and bundles</b>: the natural tool for a terminal agent; deploy code to dev",
        "<b>MCP servers</b>: managed by Databricks, built from your assets, or your own",
        "<b>Browser</b>: an agent clicks through the UI for anything not yet scripted",
        "Unity Catalog checks every data call. Local file edits are not governed",
        "Databricks ships the <b>tooling</b>: skills, plugins, skill registry, Unity Gateway CLI"],
    2: ["The agent's brain: any model, governed in one gateway",
        "Start the agent with <b>ug</b>: Claude Code, Codex, Copilot, Gemini CLI, Genie Code CLI",
        "Model calls go through <b>Unity Gateway</b>: permissions, budgets, usage, one central config",
        "<b>Smart Router</b> keeps the lead model for planning and sends routine work to cheaper models",
        "Some calls <b>bypass the gateway</b>; Unity Catalog still checks their data access",
        "Models come from <b>Databricks</b> or from <b>your own provider accounts</b>",
        "Genie Code's models are picked by Databricks; it is pay-as-you-go",
        "<b>Omnigent</b> (Beta) puts several agents under one set of policies"],
    3: ["Set it up once, then every task runs the same way",
        "<b>1 · Coding agent</b>: external agents come from the vendor; Genie Code is built in",
        "<b>2 · Connect and govern</b>: admin turns on previews and publishes the config; developers run ug configure",
        "<b>3 · Databricks plugin</b>: skills, commands and hooks that teach the agent Databricks",
        "<b>4 · Tools</b>: MCP tools and connectors, CLI and API. The plugin does not add these",
        "<b>5 · Git repo and environments</b>: bundle and Terraform; only CI/CD writes to prod",
        "<b>Unity Ontology</b> needs no setup: it builds itself from your assets",
        "Then work. Example task: add a promotion-uplift column to the retail sales pipeline",
        "First the agent <b>gets context</b>: what does uplift mean, which table is certified?",
        "<b>Path A, through code</b>: edit in Git, pull request with tests, merge deploys to prod",
        "<b>Path B, directly in dev</b>: test SQL, read the ticket, run the job, check the dashboard"],
}
TABS = ["Architecture", "Ways in", "The brain", "Setup &amp; workflow"]


def tag(html, groups):
    for needle, g in groups:
        i = html.find(needle)
        assert i >= 0, ("needle not found", needle)
        assert html.find(needle, i + 1) < 0, ("needle not unique", needle)
        start = html.rfind("<", 0, i + 1) if not needle.startswith("<") else i
        m = re.match(r"<([a-zA-Z]+)", html[start:])
        ins = start + len(m.group(0))
        html = html[:ins] + f' data-g="{g}"' + html[ins:]
    return html


scenes = []
for i, sec in enumerate(sections):
    sec = re.sub(r'\s*<div class="abs tag">.*?</div>', "", sec, count=1)  # header bar replaces the slide tag line
    sec = tag(sec, GROUPS[i]).replace("@@/", AZ)
    sec = re.sub(r'<a class="dl', '<a target="_blank" rel="noopener" class="dl', sec)
    steps = max(g for _, g in GROUPS[i])
    assert len(CAPS[i]) == steps + 1, (i, len(CAPS[i]), steps)
    scenes.append(f'<section class="slide scene" data-steps="{steps}">{sec}</section>')

caps_js = "[" + ",".join("[" + ",".join(repr(c) for c in CAPS[i]) + "]" for i in range(4)) + "]"
pills = "".join(f'<div class="pill" data-p="{i}"><b>{i+1}</b>{t}</div>' for i, t in enumerate(TABS))

walk = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<title>Coding agents on Databricks: walkthrough</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
{head_css}
  html,body{{margin:0;height:100%;overflow:hidden;background:#fff}}
  #fit{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}}
  #stage{{position:relative;width:1280px;height:828px;background:var(--oat);transform-origin:center center;overflow:hidden;box-shadow:0 0 0 1px var(--line)}}
  .hdr{{position:absolute;left:0;right:0;top:0;height:56px;display:flex;align-items:center;justify-content:space-between;padding:0 40px;background:#fff;border-bottom:1px solid var(--line);z-index:20}}
  .brand{{display:flex;align-items:center;gap:10px;font-size:17px;font-weight:700}}
  .brand a{{color:var(--mute);font-size:12.5px;font-weight:600;text-decoration:none;margin-left:6px}}
  .pills{{display:flex;gap:8px}}
  .pill{{display:flex;align-items:center;gap:8px;padding:6px 13px 6px 7px;border-radius:999px;border:1px solid var(--line);font-size:13px;font-weight:500;color:var(--mute);background:#fff;cursor:pointer;user-select:none;transition:all .3s}}
  .pill b{{width:22px;height:22px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;background:var(--oat2);color:var(--mute);font-size:12px;transition:all .3s}}
  .pill:hover{{color:var(--navy);border-color:var(--navy)}}
  .pill.cur{{border-color:var(--navy);color:var(--navy);box-shadow:0 2px 8px rgba(27,49,57,.10)}}
  .pill.cur b{{background:var(--lava);color:#fff}}
  .pill.done b{{background:var(--navy);color:#fff}}
  .prog{{position:absolute;left:0;top:56px;height:3px;background:var(--lava);z-index:21;transition:width .4s}}
  .scene{{position:absolute;left:0;top:56px;opacity:0;pointer-events:none;transition:opacity .5s}}
  .scene.show{{opacity:1;pointer-events:auto}}
  .scene .tag{{display:none}}
  [data-g]{{opacity:0 !important;transition:opacity .55s ease, transform .55s ease;transform:translateY(8px)}}
  svg [data-g]{{transform:none}}
  [data-g].on{{opacity:1 !important;transform:none}}
  .capbar{{position:absolute;left:0;right:0;bottom:0;height:52px;background:var(--navy);color:#fff;display:flex;align-items:center;gap:16px;padding:0 40px;z-index:20}}
  .capbar .txt{{flex:1;font-size:15.5px;transition:opacity .25s}}
  .capbar .txt b{{color:#FFB4A6}}
  .capbar .nav{{display:flex;gap:6px;align-items:center;font-size:12px;opacity:.8}}
  .capbar button{{font:inherit;font-size:13px;font-weight:600;color:#fff;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.3);border-radius:7px;padding:5px 11px;cursor:pointer}}
  .capbar button:hover{{background:rgba(255,255,255,.22)}}
  .capbar .ct{{min-width:46px;text-align:center}}
</style>
</head>
<body>
<div id="fit"><div id="stage">
  <div class="hdr"><div class="brand">Coding agents on Databricks<a href="index.html">← overview</a></div><div class="pills">{pills}</div></div>
  <div class="prog" id="prog"></div>
  {''.join(scenes)}
  <div class="capbar"><div class="txt" id="cap"></div><div class="nav"><button id="bk" aria-label="Back">←</button><span class="ct" id="ct"></span><button id="fw" aria-label="Next">→</button><span>click or arrow keys</span></div></div>
</div></div>
<script>
const CAPS = {caps_js};
const scenes = [...document.querySelectorAll('.scene')];
const cap = document.getElementById('cap');
let cur = 0, step = 0;
const total = scenes.reduce((a, s) => a + (+s.dataset.steps + 1), 0);
function render(animateCap) {{
  scenes.forEach((s, i) => s.classList.toggle('show', i === cur));
  scenes[cur].querySelectorAll('[data-g]').forEach(e => e.classList.toggle('on', +e.dataset.g <= step));
  document.querySelectorAll('.pill').forEach(p => {{ const n = +p.dataset.p; p.classList.toggle('cur', n === cur); p.classList.toggle('done', n < cur); }});
  const html = CAPS[cur][step];
  if (animateCap) {{ cap.style.opacity = 0; setTimeout(() => {{ cap.innerHTML = html; cap.style.opacity = 1; }}, 180); }} else cap.innerHTML = html;
  let done = 0; for (let i = 0; i < cur; i++) done += +scenes[i].dataset.steps + 1;
  document.getElementById('prog').style.width = ((done + step + 1) / total * 100) + '%';
  document.getElementById('ct').textContent = (step + 1) + ' / ' + (+scenes[cur].dataset.steps + 1);
  history.replaceState(null, '', '?scene=' + (cur + 1) + '&step=' + (step + 1));
}}
function next() {{
  if (step < +scenes[cur].dataset.steps) step++;
  else if (cur < scenes.length - 1) {{ cur++; step = 0; }}
  render(true);
}}
function prev() {{
  if (step > 0) step--;
  else if (cur > 0) {{ cur--; step = +scenes[cur].dataset.steps; }}
  render(true);
}}
function jump(i, full) {{ cur = i; step = full ? +scenes[i].dataset.steps : 0; render(true); }}
addEventListener('keydown', e => {{
  if (['ArrowRight', 'Space', 'PageDown', 'Enter', 'ArrowDown'].includes(e.code)) {{ e.preventDefault(); next(); }}
  if (['ArrowLeft', 'PageUp', 'Backspace', 'ArrowUp'].includes(e.code)) {{ e.preventDefault(); prev(); }}
  if (/^Digit[1-4]$/.test(e.code)) jump(+e.code.slice(5) - 1, true);
  if (e.code === 'Home') jump(0, false);
}});
document.getElementById('stage').addEventListener('click', e => {{ if (!e.target.closest('a,.pill,button,.hdr')) next(); }});
document.getElementById('fw').addEventListener('click', e => {{ e.stopPropagation(); next(); }});
document.getElementById('bk').addEventListener('click', e => {{ e.stopPropagation(); prev(); }});
document.querySelectorAll('.pill').forEach(p => p.addEventListener('click', e => {{ e.stopPropagation(); jump(+p.dataset.p, true); }}));
function fit() {{ const s = Math.min(innerWidth / 1280, innerHeight / 828); document.getElementById('stage').style.transform = 'scale(' + s + ')'; }}
addEventListener('resize', fit); fit();
const q = new URLSearchParams(location.search);
cur = Math.min(Math.max((+q.get('scene') || 1) - 1, 0), scenes.length - 1);
step = q.has('all') ? +scenes[cur].dataset.steps : Math.min(Math.max((+q.get('step') || 1) - 1, 0), +scenes[cur].dataset.steps);
render(false);
</script>
</body>
</html>
"""

index = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<title>Coding agents on Databricks</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet">
<style>
  :root {{ --lava:#FF3621; --navy:#1B3139; --muted:#5A6B72; --line:#E2E6EA; --wash:#F5F7F9; }}
  * {{ box-sizing:border-box; }}
  html,body {{ height:100%; }}
  body {{ margin:0; min-height:100vh; display:flex; align-items:center; font-family:"DM Sans",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,sans-serif; color:var(--navy); background:#fff; }}
  main {{ width:100%; max-width:1080px; margin:0 auto; padding:48px 28px; }}
  h1 {{ font-size:34px; letter-spacing:-.015em; margin:0 0 8px; }}
  p.sub {{ color:var(--muted); font-size:17px; margin:0 0 36px; line-height:1.45; }}
  .cards {{ display:grid; grid-template-columns:1fr 1fr; gap:24px; align-items:stretch; }}
  a.card {{ display:flex; flex-direction:column; text-decoration:none; color:inherit; border:1px solid var(--line); border-top:4px solid var(--lava); border-radius:14px; padding:18px 22px 22px; box-shadow:0 2px 10px rgba(27,49,57,.06); transition:box-shadow .2s, transform .2s; }}
  a.card img {{ width:100%; aspect-ratio:16/9; object-fit:cover; object-position:top; border:1px solid var(--line); border-radius:10px; margin-bottom:16px; background:var(--wash); }}
  a.card:hover {{ box-shadow:0 8px 24px rgba(27,49,57,.12); transform:translateY(-2px); }}
  a.card.alt {{ border-top-color:var(--navy); }}
  .label {{ align-self:flex-start; display:inline-block; margin-bottom:14px; padding:4px 12px; border-radius:999px; font-size:12.5px; font-weight:700; background:#FFE3DE; color:var(--lava); }}
  a.card.alt .label {{ background:#E5EEF1; color:var(--navy); }}
  .k {{ font-size:12px; font-weight:700; letter-spacing:.08em; text-transform:uppercase; color:var(--lava); }}
  a.card.alt .k {{ color:var(--navy); }}
  .t {{ font-size:21px; font-weight:700; margin:6px 0 8px; }}
  .d {{ color:var(--muted); font-size:14.5px; line-height:1.45; }}
  .go {{ margin-top:auto; padding-top:16px; font-weight:700; font-size:14px; }}
  footer {{ margin-top:40px; color:var(--muted); font-size:13.5px; line-height:1.5; }}
  footer a {{ color:var(--navy); }}
  @media (max-width:720px) {{ .cards {{ grid-template-columns:1fr; }} }}
</style>
</head>
<body>
<main>
  <h1>Coding agents on Databricks</h1>
  <p class="sub">An interactive guide: how any coding agent reads and steers the Databricks platform, and how to set it up. Click, or use the arrow keys, to step through each part.</p>
  <div class="cards">
    <a class="card" href="walkthrough.html?scene=1">
      <img src="thumb-architecture.png" alt="Preview: one governed platform that any coding agent can read and steer">
      <span class="label">Parts 1–3</span>
      <div class="k">Architecture</div>
      <div class="t">Any agent can read and steer the platform</div>
      <div class="d">Data flows from your systems to the people who use it. Agents read context from Unity Ontology, act through API, CLI, MCP or browser, and run on any model behind Unity Gateway.</div>
      <div class="go">Start the walkthrough &#8594;</div>
    </a>
    <a class="card alt" href="walkthrough.html?scene=4">
      <img src="thumb-setup.png" alt="Preview: setup steps and the task workflow">
      <span class="label">Part 4</span>
      <div class="k">Setup &amp; workflow</div>
      <div class="t">Set it up once, then every task runs the same way</div>
      <div class="d">Five setup steps with who does each one, then one task end to end: get context, change code through Git and CI/CD, or test directly in dev.</div>
      <div class="go">Open the setup &#8594;</div>
    </a>
  </div>
  <footer>Every claim links to the public Azure Databricks documentation. Source: <a href="{REPO_URL}">{REPO_URL.replace('https://', '')}</a></footer>
</main>
</body>
</html>
"""

favicon = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#1B3139"/><path d="M6 12l10-5 10 5-10 5z" fill="#FF3621"/><path d="M6 16.5l10 5 10-5" fill="none" stroke="#FF3621" stroke-width="2.4"/><path d="M6 21l10 5 10-5" fill="none" stroke="#FFB4A6" stroke-width="2.4"/></svg>"""

OUT.mkdir(parents=True, exist_ok=True)
(OUT / "walkthrough.html").write_text(walk)
(OUT / "index.html").write_text(index)
if not (OUT / "favicon.svg").exists():
    (OUT / "favicon.svg").write_text(favicon)
(OUT / ".nojekyll").write_text("")
print("built", OUT)
