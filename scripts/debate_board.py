#!/usr/bin/env python3
"""Record the debate and render the debate board.

Each point is drawn as a tree: the debater's claim at the root, each reply nested under the
one it answers, and the verdict with the change made as the closing leaf.

  init    --project NAME [--run RUN_ID]
  point   AREA ID --by WHO --kind KIND --claim TEXT [--proposal TEXT] [--parent ID]
  reply   AREA ID --by WHO --role orchestrator|debater --stance STANCE --text TEXT
  outcome AREA ID --verdict accepted|partial|held --change TEXT
  render

STANCE is accept, partial, hold or dispute. WHO is "<provider> · <model>".
--parent marks a point raised against the orchestrator's reply to another point.
Every command rewrites both files in --dir (default docs/workflow):
  debate.json         the data
  debate-board.html   a standalone page that reloads itself
"""
import argparse
import datetime
import html
import json
import os
import sys

VERDICTS = ["accepted", "partial", "held", "open"]


def now():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M")


def e(value):
    return html.escape(str(value if value is not None else ""))


def get_point(data, area, pid):
    try:
        return data["debate"][area][pid]
    except KeyError:
        sys.exit(f"no point {pid} in area {area}; create it with 'point' first")


# ---------- rendering ----------

def node(role, who, stance, text, extra=""):
    label = {"debater": "Debater", "orchestrator": "Orchestrator"}[role]
    return (f'<div class="node n-{role}"><div class="meta"><span class="role">{label}</span>'
            f'<span class="who">{e(who)}</span><span class="stance s-{e(stance)}">{e(stance)}</span></div>'
            f'<div class="text">{e(text)}</div>{extra}</div>')


def render_chain(replies, tail):
    """Each reply answers the one before it, so each nests inside the previous."""
    if not replies:
        return tail
    head, rest = replies[0], replies[1:]
    return (f'<ul><li>{node(head["role"], head["by"], head["stance"], head["text"])}'
            f'{render_chain(rest, tail)}</li></ul>')


def render_point(area_points, pid):
    p = area_points[pid]
    verdict = p.get("verdict", "open")
    children = "".join(f'<li>{render_point(area_points, c)}</li>'
                       for c, cp in area_points.items() if cp.get("parent") == pid)
    if verdict == "open":
        leaf = '<ul><li><div class="leaf l-open">Awaiting a reply</div></li></ul>'
    else:
        leaf = (f'<ul><li><div class="leaf l-{e(verdict)}"><span class="verdict">{e(verdict)}</span>'
                f'{e(p.get("change"))}</div></li></ul>')
    proposal = f'<div class="proposal">Proposes: {e(p["proposal"])}</div>' if p.get("proposal") else ""
    forks = f'<ul class="forks">{children}</ul>' if children else ""
    return (f'<div class="point" id="{e(pid)}"><div class="tag"><span class="pid">{e(pid)}</span>'
            f'<span class="kind">{e(p.get("kind"))}</span></div>'
            f'{node("debater", p.get("by"), "raise", p.get("claim"), proposal)}'
            f'{render_chain(p.get("replies", []), leaf)}{forks}</div>')


def tally(points):
    return {v: sum(1 for p in points if p.get("verdict", "open") == v) for v in VERDICTS}


def bar(counts):
    total = sum(counts.values()) or 1
    segs = "".join(f'<span class="seg g-{v}" style="flex:{counts[v]}" title="{counts[v]} {v}"></span>'
                   for v in VERDICTS if counts[v])
    legend = "".join(f'<span class="lg"><i class="g-{v}"></i>{counts[v]} {v}</span>' for v in VERDICTS)
    return f'<div class="bar">{segs}</div><div class="legend">{sum(counts.values())} points · {legend}</div>'


def render_debate(data):
    areas = data["debate"]
    if not areas:
        return ""
    every = [p for pts in areas.values() for p in pts.values()]
    out = [f'<section>{bar(tally(every))}']
    for name, pts in areas.items():
        roots = "".join(render_point(pts, pid) for pid, p in pts.items() if not p.get("parent"))
        c = tally(pts.values())
        summary = " · ".join(f"{c[v]} {v}" for v in VERDICTS if c[v])
        out.append(f'<details open><summary>{e(name)}<span class="muted"> {summary}</span></summary>'
                   f'<div class="tree">{roots}</div></details>')
    out.append("</section>")
    return "".join(out)


CSS = """
:root{--bg:#f6f5f2;--card:#fff;--ink:#1c1b19;--muted:#6d6a64;--line:#d6d2ca;
--deb:#2f5f9e;--orc:#b4541a;--ok:#2f7d4f;--warn:#a86a00;--bad:#b3261e;--idle:#9a968e}
@media (prefers-color-scheme:dark){:root{--bg:#161513;--card:#1f1e1b;--ink:#ece9e3;--muted:#9c9890;
--line:#3a3833;--deb:#86aee6;--orc:#e08a4f;--ok:#6fc08d;--warn:#e0aa45;--bad:#f0837a;--idle:#6f6c66}}
*{box-sizing:border-box}body{background:var(--bg);color:var(--ink);font:14px/1.45 system-ui,sans-serif;
padding:20px 24px 48px;max-width:1100px;margin:auto}
h1{font-size:20px;margin:0;display:inline}section{margin-top:18px}.muted{color:var(--muted);font-weight:400}.sp{flex:1}
.bar{display:flex;height:10px;gap:2px}.seg{border-radius:2px}
.g-accepted{background:var(--ok)}.g-partial{background:var(--warn)}.g-held{background:var(--bad)}.g-open{background:var(--idle)}
.legend{display:flex;gap:14px;flex-wrap:wrap;color:var(--muted);font-size:12px;margin:6px 0 4px}
.lg i{display:inline-block;width:9px;height:9px;border-radius:2px;margin-right:5px}
details{margin-top:14px}summary{cursor:pointer;font-weight:600;font-size:15px;padding:4px 0;text-transform:capitalize}
.tree{padding-top:4px}.point{margin:10px 0 18px}
.tag{display:flex;gap:8px;align-items:center;margin-bottom:4px;font-size:12px}
.pid{font-weight:700;margin-right:8px}.kind{color:var(--muted);text-transform:uppercase;letter-spacing:.06em;font-size:11px}
.node,.leaf{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--idle);
padding:8px 12px;border-radius:4px;max-width:760px}
.n-debater{border-left-color:var(--deb)}.n-orchestrator{border-left-color:var(--orc)}
.meta{display:flex;gap:8px;align-items:center;font-size:12px;margin-bottom:2px}
.role{font-weight:700}.n-debater .role{color:var(--deb)}.n-orchestrator .role{color:var(--orc)}
.who{color:var(--muted)}.proposal{color:var(--muted);margin-top:4px}
.stance{font-size:11px;border:1px solid var(--line);border-radius:3px;padding:0 6px;color:var(--muted);white-space:nowrap}
.s-accept,.s-proven{color:var(--ok);border-color:var(--ok)}.s-partial,.s-replaced{color:var(--warn);border-color:var(--warn)}
.s-hold,.s-dispute,.s-open{color:var(--bad);border-color:var(--bad)}
.tree ul{list-style:none;margin:0;padding:0 0 0 28px}
.tree li{position:relative;padding-top:10px}
.tree li::before{content:"";position:absolute;left:-16px;top:0;height:28px;width:16px;
border-left:2px solid var(--line);border-bottom:2px solid var(--line);border-bottom-left-radius:8px}
.forks>li::after{content:"";position:absolute;left:-16px;top:0;bottom:0;border-left:2px solid var(--line)}
.forks>li:last-child::after{display:none}
.leaf{font-weight:500}.verdict{text-transform:uppercase;letter-spacing:.06em;font-size:11px;font-weight:700;margin-right:10px}
.l-accepted{border-left-color:var(--ok)}.l-accepted .verdict{color:var(--ok)}
.l-partial{border-left-color:var(--warn)}.l-partial .verdict{color:var(--warn)}
.l-held{border-left-color:var(--bad)}.l-held .verdict{color:var(--bad)}
.l-open{border-style:dashed;color:var(--muted);font-weight:400}
"""


def render(data):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="refresh" content="15">
<title>Debate board · {e(data["project"])}</title><style>{CSS}</style></head><body>
<h1>Debate board</h1> <span class="muted">{e(data["project"])} · run {e(data.get("run") or "none")} · updated {e(data.get("updated"))}</span>
{render_debate(data) or '<p class="muted">No points raised yet.</p>'}
</body></html>'''


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dir", default="docs/workflow")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("init")
    p.add_argument("--project", required=True)
    p.add_argument("--run", default="")

    p = sub.add_parser("point")
    p.add_argument("area")
    p.add_argument("id")
    p.add_argument("--by", required=True)
    p.add_argument("--kind", required=True)
    p.add_argument("--claim", required=True)
    p.add_argument("--proposal", default="")
    p.add_argument("--parent", default="")

    p = sub.add_parser("reply")
    p.add_argument("area")
    p.add_argument("id")
    p.add_argument("--by", required=True)
    p.add_argument("--role", required=True, choices=["orchestrator", "debater"])
    p.add_argument("--stance", required=True, choices=["accept", "partial", "hold", "dispute"])
    p.add_argument("--text", required=True)

    p = sub.add_parser("outcome")
    p.add_argument("area")
    p.add_argument("id")
    p.add_argument("--verdict", required=True, choices=["accepted", "partial", "held"])
    p.add_argument("--change", required=True)

    sub.add_parser("render")
    a = ap.parse_args()

    os.makedirs(a.dir, exist_ok=True)
    path = os.path.join(a.dir, "debate.json")
    if a.cmd == "init":
        if os.path.exists(path):
            sys.exit(f"{path} exists; not overwriting")
        data = {"project": a.project, "run": a.run, "debate": {}}
    else:
        with open(path) as f:
            data = json.load(f)

    if a.cmd == "point":
        data["debate"].setdefault(a.area, {})[a.id] = {
            "by": a.by, "kind": a.kind, "claim": a.claim, "proposal": a.proposal,
            "parent": a.parent, "replies": [], "verdict": "open"}
    elif a.cmd == "reply":
        get_point(data, a.area, a.id)["replies"].append(
            {"by": a.by, "role": a.role, "stance": a.stance, "text": a.text})
    elif a.cmd == "outcome":
        get_point(data, a.area, a.id).update(verdict=a.verdict, change=a.change)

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
