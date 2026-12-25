"""Render <round>/progress.html from <round>/comments.json.
Usage: python submittal_progress.py "paper 2/submittals/01_Dyke_R1_2026-11-24" [current_n]
status: open | done | skip (skip = discussed, no change)."""
import json, sys, html, os

rnd = sys.argv[1]
cur = int(sys.argv[2]) if len(sys.argv) > 2 else None
items = json.load(open(os.path.join(rnd, "comments.json"), encoding="utf-8"))
done = sum(i["status"] in ("done", "skip") for i in items)
pct = round(100 * done / len(items))
if cur is None:
    cur = next((i["n"] for i in items if i["status"] == "open"), None)

rows = ""
for i in items:
    cls = "cur" if i["n"] == cur else i["status"]
    mark = {"done": "&#10003;", "skip": "&ndash;"}.get(i["status"], "")
    act = f'<div class="act">{html.escape(i["action"])}</div>' if i["action"] else ""
    rows += (f'<li class="{cls}"><span class="n">{i["n"]}</span><span class="mk">{mark}</span>'
             f'<div><div class="sec">{html.escape(i["sec"])} &middot; <i>&ldquo;{html.escape(i["anchor"][:90])}&rdquo;</i></div>'
             f'<div class="c">{html.escape(i["comment"])}</div>{act}</div></li>')

page = f"""<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dyke Comments Progress</title><style>
:root{{--mut:var(--muted-foreground,#777);--line:var(--border,#8884);--ok:#39BF5E;--cur:#AC6420;--bar:#8883}}
body{{font:15px/1.45 var(--font-sans,system-ui,sans-serif);margin:0;max-width:820px}}
h1{{font-size:18px;margin:0 0 4px}} .sub{{color:var(--mut);margin-bottom:14px}}
.bar{{height:14px;background:var(--bar);border-radius:7px;overflow:hidden}} .fill{{height:100%;width:{pct}%;background:var(--ok)}}
.cnt{{font-weight:600;margin:8px 0 18px}} ul{{list-style:none;padding:0;margin:0}}
li{{display:flex;gap:10px;padding:10px 8px;border-bottom:1px solid var(--line)}}
.n{{min-width:24px;font-weight:600;color:var(--mut)}} .mk{{min-width:14px;color:var(--ok);font-weight:700}}
.sec{{font-size:13px;color:var(--mut)}} .act{{font-size:13px;color:var(--ok);margin-top:3px}}
li.done .c,li.skip .c{{color:var(--mut)}} li.cur{{border-left:4px solid var(--cur);background:color-mix(in srgb,var(--cur) 10%,transparent)}}
</style></head><body><h1>Prof. Dyke comments, round 1</h1>
<div class="sub">Margin comments only (tracked word edits are accepted in bulk). Highlighted row is the one we are on now.</div>
<div class="bar"><div class="fill"></div></div><div class="cnt">{done} of {len(items)} resolved ({pct}%){f" &middot; now on #{cur}" if cur else ""}</div>
<ul>{rows}</ul></body></html>"""
open(os.path.join(rnd, "progress.html"), "w", encoding="utf-8").write(page)
print(f"{done}/{len(items)} -> {os.path.join(rnd, 'progress.html')}")
