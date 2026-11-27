#!/usr/bin/env python3
"""Record the debate and render the debate board.

The board is one interactive page: a picker of every point, grouped by the persona that
raised it, and a flow diagram of the selected point showing the claim, the orchestrator's
reply, each other persona's answer, and the outcome.

  init    --project NAME [--run RUN_ID]      start a debate (an existing one is archived)
  apply   FILE.json                          record a whole turn in one call
  point   ID --persona P --by WHO --kind K --claim TEXT [--proposal TEXT] [--parent ID]
  reply   ID --by WHO --role orchestrator|debater --stance S --text TEXT [--persona P]
  outcome ID --verdict accepted|partial|held|withdrawn --change TEXT
  render

apply takes {"points": [...], "replies": [...], "outcomes": [...]} with the same fields as
the single commands. Point ids are unique across the debate. Stances: accept, partial,
hold, dispute. Files, in --dir (default docs/workflow):
  debate.json         the data
  debate-board.html   a standalone page that reloads itself
"""
import argparse
import datetime
import json
import os
import sys

STANCES = ["accept", "partial", "hold", "dispute"]
VERDICTS = ["accepted", "partial", "held", "withdrawn"]


def now():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M")


def add_point(data, p):
    data["points"][p["id"]] = {
        "persona": p["persona"], "by": p["by"], "kind": p.get("kind", ""),
        "claim": p["claim"], "proposal": p.get("proposal", ""), "parent": p.get("parent", ""),
        "replies": [], "verdict": "open", "change": ""}


def get_point(data, pid):
    if pid not in data["points"]:
        sys.exit(f"no point {pid}; record it as a point first")
    return data["points"][pid]


def add_reply(data, r):
    if r["stance"] not in STANCES:
        sys.exit(f"{r['id']}: stance must be one of {STANCES}")
    get_point(data, r["id"])["replies"].append({
        "by": r["by"], "persona": r.get("persona", ""), "role": r["role"],
        "stance": r["stance"], "text": r["text"]})


def add_outcome(data, o):
    if o["verdict"] not in VERDICTS:
        sys.exit(f"{o['id']}: verdict must be one of {VERDICTS}")
    get_point(data, o["id"]).update(verdict=o["verdict"], change=o["change"])


PAGE = r"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Debate board</title>
<style>
:root{--bg:#f6f5f2;--card:#fff;--ink:#1c1b19;--muted:#6d6a64;--line:#d6d2ca;--sel:#ece8df;
--orc:#b4541a;--ok:#2f7d4f;--warn:#a86a00;--bad:#b3261e;--idle:#9a968e;--wd:#6b5b95;
--p0:#2f5f9e;--p1:#0f766e;--p2:#9d3f8c;--p3:#5b6b1f}
@media (prefers-color-scheme:dark){:root{--bg:#161513;--card:#1f1e1b;--ink:#ece9e3;--muted:#9c9890;
--line:#3a3833;--sel:#2b2924;--orc:#e08a4f;--ok:#6fc08d;--warn:#e0aa45;--bad:#f0837a;--idle:#77736c;
--wd:#b3a2e0;--p0:#86aee6;--p1:#5fc9bd;--p2:#e08fd0;--p3:#b7c96a}}
*{box-sizing:border-box}html,body{height:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:14px/1.45 system-ui,sans-serif;display:flex;flex-direction:column}
header{padding:14px 20px 10px;border-bottom:1px solid var(--line)}
h1{font-size:18px;margin:0;display:inline}.muted{color:var(--muted)}
.bar{display:flex;height:8px;gap:2px;margin-top:10px}.seg{border-radius:2px}
.legend{display:flex;gap:14px;flex-wrap:wrap;color:var(--muted);font-size:12px;margin-top:6px}
.legend i,.dot{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:5px;flex:none}
.v-accepted{background:var(--ok)}.v-partial{background:var(--warn)}.v-held{background:var(--bad)}
.v-withdrawn{background:var(--wd)}.v-open{background:var(--idle)}
main{flex:1;display:flex;min-height:0}
nav{width:310px;flex:none;overflow:auto;border-right:1px solid var(--line);padding:8px 0 24px}
nav h2{font-size:11px;letter-spacing:.08em;text-transform:uppercase;margin:14px 16px 4px;display:flex;gap:8px;align-items:center}
nav h2 span{font-weight:400;color:var(--muted);text-transform:none;letter-spacing:0}
nav button{display:flex;gap:8px;align-items:baseline;width:100%;text-align:left;border:0;background:none;color:inherit;
font:inherit;padding:6px 16px;cursor:pointer;border-left:3px solid transparent}
nav button:hover{background:var(--sel)}nav button.on{background:var(--sel);border-left-color:var(--ink)}
nav button b{flex:none;width:30px}nav button .t{overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
nav button.child{padding-left:30px}nav button .dot{position:relative;top:1px}
#view{flex:1;overflow:auto;padding:18px 24px 60px;min-width:0}
.head{display:flex;gap:10px;align-items:baseline;flex-wrap:wrap;margin-bottom:4px}
.head h2{font-size:17px;margin:0}.kind{font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.pill{font-size:11px;font-weight:700;letter-spacing:.05em;text-transform:uppercase;border-radius:3px;padding:1px 7px;color:#fff}
.pill.v-open{color:var(--bg)}.flag{font-size:12px;color:var(--bad);font-weight:600}
.links{margin:2px 0 14px;font-size:13px}.links a{color:inherit;cursor:pointer;text-decoration:underline}
.flow{position:relative;display:grid;gap:26px 18px;align-items:start;min-width:560px}
.flow svg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;overflow:visible}
.lane{font-size:11px;letter-spacing:.06em;text-transform:uppercase;font-weight:700;padding-bottom:6px;border-bottom:2px solid;align-self:end}
.lane small{display:block;font-weight:400;text-transform:none;letter-spacing:0;color:var(--muted)}
.node{position:relative;z-index:1;background:var(--card);border:1px solid var(--line);border-top:3px solid var(--idle);
border-radius:5px;padding:8px 10px}
.node .st{font-size:10px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;margin-bottom:3px}
.s-accept .st{color:var(--ok)}.s-partial .st{color:var(--warn)}.s-hold .st,.s-dispute .st{color:var(--bad)}
.s-raise .st{color:var(--muted)}.node .prop{color:var(--muted);margin-top:5px}
.out{grid-column:1/-1;justify-self:center;max-width:640px;text-align:center;border-top-width:1px;border-width:2px}
.out.v-accepted,.out.v-partial,.out.v-held,.out.v-withdrawn,.out.v-open{background:var(--card)}
.out.o-accepted{border-color:var(--ok)}.out.o-partial{border-color:var(--warn)}.out.o-held{border-color:var(--bad)}
.out.o-withdrawn{border-color:var(--wd)}.out.o-open{border-style:dashed;color:var(--muted)}
.empty{color:var(--muted);padding:40px 0}
@media (max-width:820px){main{flex-direction:column}nav{width:auto;max-height:34vh;border-right:0;border-bottom:1px solid var(--line)}}
</style></head><body>
<header><h1>Debate board</h1> <span class="muted" id="meta"></span>
<div class="bar" id="bar"></div><div class="legend" id="legend"></div></header>
<main><nav id="nav"></nav><section id="view"></section></main>
<script>
const DATA = __DATA__;
const VERDICTS = ["accepted","partial","held","withdrawn","open"];
const P = DATA.points, ids = Object.keys(P);
const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const personas = [...new Set(ids.map(i => P[i].persona))];
const pcolor = p => `var(--p${Math.max(0, personas.indexOf(p)) % 4})`;
const lastStances = p => { const m = {}; p.replies.filter(r => r.role === "debater").forEach(r => m[r.by + "|" + r.persona] = r.stance); return Object.values(m); };
const againstPanel = p => p.verdict === "held" && lastStances(p).length >= 2 && lastStances(p).every(s => s === "dispute");

document.getElementById("meta").textContent = `${DATA.project} · run ${DATA.run || "none"} · updated ${DATA.updated || ""}`;
const tally = Object.fromEntries(VERDICTS.map(v => [v, ids.filter(i => P[i].verdict === v).length]));
document.getElementById("bar").innerHTML = VERDICTS.filter(v => tally[v]).map(v => `<span class="seg v-${v}" style="flex:${tally[v]}" title="${tally[v]} ${v}"></span>`).join("");
document.getElementById("legend").innerHTML = `<span>${ids.length} points</span>` + VERDICTS.map(v => `<span><i class="v-${v}"></i>${tally[v]} ${v}</span>`).join("");

function navHtml() {
  return personas.map(per => {
    const mine = ids.filter(i => P[i].persona === per);
    const got = mine.filter(i => ["accepted","partial"].includes(P[i].verdict)).length;
    const rows = mine.map(i => `<button data-id="${esc(i)}" class="${P[i].parent ? "child" : ""}">
      <span class="dot v-${P[i].verdict}" title="${P[i].verdict}"></span><b>${esc(i)}</b><span class="t">${esc(P[i].claim)}</span></button>`).join("");
    return `<h2 style="color:${pcolor(per)}">${esc(per)} <span>${mine.length} raised · ${got} taken up</span></h2>${rows}`;
  }).join("");
}

function rowsFor(p) {
  // The claim, then each orchestrator reply on its own row, then the debaters who answered it side by side.
  const rows = [[{lane: "raiser", stance: "raise", text: p.claim, prop: p.proposal}]];
  let group = null;
  for (const r of p.replies) {
    if (r.role === "orchestrator") { rows.push([{lane: "orc", ...r}]); group = null; continue; }
    const lane = (r.by === p.by && (!r.persona || r.persona === p.persona)) ? "raiser" : r.by + "|" + r.persona;
    if (!group || group.some(n => n.lane === lane)) { group = []; rows.push(group); }
    group.push({lane, ...r});
  }
  return rows;
}

function show(id) {
  if (!P[id]) id = ids[0];
  const view = document.getElementById("view");
  if (!id) { view.innerHTML = '<p class="empty">No points raised yet.</p>'; return; }
  const p = P[id], rows = rowsFor(p);
  const others = []; rows.flat().forEach(n => { if (!["raiser","orc"].includes(n.lane) && !others.includes(n.lane)) others.push(n.lane); });
  const lanes = ["raiser", "orc", ...others];
  const laneName = l => l === "raiser" ? [p.persona, p.by] : l === "orc" ? ["Orchestrator", ""] : [l.split("|")[1] || "Debater", l.split("|")[0]];
  const laneColor = l => l === "orc" ? "var(--orc)" : pcolor(laneName(l)[0]);
  const kids = ids.filter(i => P[i].parent === id);
  let h = `<div class="head"><h2>${esc(id)}</h2><span class="kind">${esc(p.kind)}</span>
    <span class="pill v-${p.verdict}">${p.verdict}</span>${againstPanel(p) ? '<span class="flag">held against the panel</span>' : ""}</div><div class="links">`;
  if (p.parent) h += `Raised against <a data-go="${esc(p.parent)}">${esc(p.parent)}</a>. `;
  if (kids.length) h += "Follow-up points: " + kids.map(k => `<a data-go="${esc(k)}">${esc(k)}</a>`).join(", ") + ".";
  h += `</div><div class="flow" style="grid-template-columns:repeat(${lanes.length},minmax(170px,1fr))"><svg></svg>`;
  h += lanes.map((l, c) => `<div class="lane" style="grid-column:${c + 1};grid-row:1;color:${laneColor(l)};border-color:${laneColor(l)}">${esc(laneName(l)[0])}<small>${esc(laneName(l)[1])}</small></div>`).join("");
  rows.forEach((row, r) => row.forEach((n, k) => {
    h += `<div class="node s-${n.stance}" data-row="${r}" style="grid-column:${lanes.indexOf(n.lane) + 1};grid-row:${r + 2};border-top-color:${laneColor(n.lane)}">
      <div class="st">${n.stance === "raise" ? "raises" : esc(n.stance)}</div>${esc(n.text)}${n.prop ? `<div class="prop">Proposes: ${esc(n.prop)}</div>` : ""}</div>`;
  }));
  h += `<div class="node out o-${p.verdict}" data-row="${rows.length}" style="grid-row:${rows.length + 2}">
    <div class="st">${p.verdict === "open" ? "awaiting a reply" : "outcome: " + p.verdict}</div>${esc(p.change)}</div></div>`;
  view.innerHTML = h;
  document.querySelectorAll("nav button").forEach(b => b.classList.toggle("on", b.dataset.id === id));
  if (location.hash.slice(1) !== id) history.replaceState(null, "", "#" + id);
  draw(rows.length);
}

function draw(last) {
  const flow = document.querySelector(".flow"); if (!flow) return;
  const svg = flow.querySelector("svg"), box = flow.getBoundingClientRect();
  const stroke = getComputedStyle(document.documentElement).getPropertyValue("--idle");
  let d = "";
  for (let r = 0; r < last; r++) {
    const from = flow.querySelectorAll(`.node[data-row="${r}"]`), to = flow.querySelectorAll(`.node[data-row="${r + 1}"]`);
    from.forEach(a => to.forEach(b => {
      const A = a.getBoundingClientRect(), B = b.getBoundingClientRect();
      const x1 = A.left + A.width / 2 - box.left, y1 = A.bottom - box.top, x2 = B.left + B.width / 2 - box.left, y2 = B.top - box.top, m = (y1 + y2) / 2;
      d += `<path d="M${x1},${y1} C${x1},${m} ${x2},${m} ${x2},${y2 - 5}" fill="none" stroke="${stroke}" stroke-width="1.5"/>
            <path d="M${x2 - 4},${y2 - 6} L${x2},${y2} L${x2 + 4},${y2 - 6}" fill="none" stroke="${stroke}" stroke-width="1.5"/>`;
    }));
  }
  svg.innerHTML = d;
}

const nav = document.getElementById("nav");
nav.innerHTML = navHtml();
nav.addEventListener("click", e => { const b = e.target.closest("button"); if (b) show(b.dataset.id); });
document.getElementById("view").addEventListener("click", e => { if (e.target.dataset.go) show(e.target.dataset.go); });
addEventListener("resize", () => { const n = document.querySelectorAll(".node").length; if (n) draw(document.querySelector(".out").dataset.row | 0); });
addEventListener("hashchange", () => show(location.hash.slice(1)));
show(location.hash.slice(1));

// Reload to pick up new turns, keeping the selected point and both scroll positions.
const KEY = "debate-board-scroll";
try { const s = JSON.parse(sessionStorage.getItem(KEY) || "{}"); nav.scrollTop = s.n || 0; document.getElementById("view").scrollTop = s.v || 0; } catch (e) {}
setInterval(() => {
  try { sessionStorage.setItem(KEY, JSON.stringify({n: nav.scrollTop, v: document.getElementById("view").scrollTop})); } catch (e) {}
  location.reload();
}, 20000);
</script></body></html>
"""


def render(data):
    payload = json.dumps(data).replace("</", "<\\/")
    return PAGE.replace("__DATA__", payload)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dir", default="docs/workflow")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("init")
    p.add_argument("--project", required=True)
    p.add_argument("--run", default="")

    p = sub.add_parser("apply")
    p.add_argument("file")

    p = sub.add_parser("point")
    p.add_argument("id")
    p.add_argument("--persona", required=True)
    p.add_argument("--by", required=True)
    p.add_argument("--kind", required=True)
    p.add_argument("--claim", required=True)
    p.add_argument("--proposal", default="")
    p.add_argument("--parent", default="")

    p = sub.add_parser("reply")
    p.add_argument("id")
    p.add_argument("--by", required=True)
    p.add_argument("--persona", default="")
    p.add_argument("--role", required=True, choices=["orchestrator", "debater"])
    p.add_argument("--stance", required=True, choices=STANCES)
    p.add_argument("--text", required=True)

    p = sub.add_parser("outcome")
    p.add_argument("id")
    p.add_argument("--verdict", required=True, choices=VERDICTS)
    p.add_argument("--change", required=True)

    sub.add_parser("render")
    a = ap.parse_args()

    os.makedirs(a.dir, exist_ok=True)
    path = os.path.join(a.dir, "debate.json")
    if a.cmd == "init":
        if os.path.exists(path):
            stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
            os.replace(path, os.path.join(a.dir, f"debate-{stamp}.json"))
        data = {"project": a.project, "run": a.run, "points": {}}
    else:
        with open(path) as f:
            data = json.load(f)

    if a.cmd == "apply":
        with open(a.file) as f:
            turn = json.load(f)
        for item in turn.get("points", []):
            add_point(data, item)
        for item in turn.get("replies", []):
            add_reply(data, item)
        for item in turn.get("outcomes", []):
            add_outcome(data, item)
    elif a.cmd == "point":
        add_point(data, vars(a))
    elif a.cmd == "reply":
        add_reply(data, vars(a))
    elif a.cmd == "outcome":
        add_outcome(data, vars(a))

    if a.cmd != "render":
        data["updated"] = now()
        tmp = path + ".tmp"
        with open(tmp, "w") as f:
            json.dump(data, f, indent=2)
        os.replace(tmp, path)
    with open(os.path.join(a.dir, "debate-board.html"), "w") as f:
        f.write(render(data))


if __name__ == "__main__":
    main()
