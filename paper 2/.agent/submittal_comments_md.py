"""Write <round>/comments.md from the reviewer docx in <round>/received and <round>/comments.json.
Text is shown with tracked changes accepted; the commented span is wrapped in <mark>.
Usage: python submittal_comments_md.py "paper 2/submittals/01_Dyke_R1_2026-11-24" """
import json, sys, os, glob, zipfile, html
from xml.etree import ElementTree as ET

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
M = '{http://schemas.openxmlformats.org/officeDocument/2006/math}'
rnd = sys.argv[1]
items = json.load(open(os.path.join(rnd, 'comments.json'), encoding='utf-8'))
docx = glob.glob(os.path.join(rnd, 'received', '*.docx'))[0]
body = ET.fromstring(zipfile.ZipFile(docx).read('word/document.xml')).find(W + 'body')

# paragraphs as runs of (text, set of open comment ids); headings tracked by level
paras, opened, heads = [], set(), {}
for p in body.iter(W + 'p'):
    runs = []
    for el in p.iter():
        if el.tag == W + 'commentRangeStart': opened.add(int(el.get(W + 'id')))
        elif el.tag == W + 'commentRangeEnd': opened.discard(int(el.get(W + 'id')))
        elif el.tag in (W + 't', M + 't') and el.text: runs.append((el.text, frozenset(opened)))
        elif el.tag == W + 'commentReference': runs.append(('', frozenset({int(el.get(W + 'id'))})))
    text = ''.join(t for t, _ in runs).strip()
    st = p.find(f'{W}pPr/{W}pStyle')
    st = st.get(W + 'val') if st is not None else ''
    if text and st.lower().startswith('heading'):
        lvl = int(''.join(c for c in st if c.isdigit()) or 1)
        heads = {k: v for k, v in heads.items() if k < lvl}; heads[lvl] = text
        continue
    if text: paras.append(dict(runs=runs, text=text, heads=dict(heads)))

def render(par, ids):
    out, on = '', False
    for t, s in par['runs']:
        hit = bool(s & ids)
        if hit != on: out += '<mark>' if hit else '</mark>'; on = hit
        out += t
    return (out + ('</mark>' if on else '')).strip()

md = [f'# {os.path.basename(rnd)}: margin comments\n',
      'Text shown with tracked changes accepted. <mark>Highlighted</mark> = commented span.\n']
for it in items:
    ids = set(it['ids'])
    idx = sorted({i for i, p in enumerate(paras) if any(s & ids for _, s in p['runs'])})
    h = paras[idx[0]]['heads'] if idx else {}
    sec = ' > '.join(h[k] for k in sorted(h)) or it['sec']
    md.append(f"\n---\n\n## #{it['n']} ({it['status']}) · {sec}\n")
    md.append(f"**Comment:** {it['comment']}\n")
    if it['action']: md.append(f"**Action:** {it['action']}\n")
    blocks = sorted(set(idx) | {i - 1 for i in idx if i > 0} | {i + 1 for i in idx if i + 1 < len(paras)})
    it['blocks'] = []
    for b in blocks:
        tag = 'Commented paragraph' if b in idx else ('Paragraph before' if b < idx[0] else ('Paragraph after' if b > idx[-1] else 'Between'))
        txt = render(paras[b], ids) if b in idx else paras[b]['text']
        md.append(f"**{tag}:**\n\n> {txt}\n")
        it['blocks'].append((b in idx, html.escape(txt).replace('&lt;mark&gt;', '<mark>').replace('&lt;/mark&gt;', '</mark>')))
    it['path'] = sec
open(os.path.join(rnd, 'comments.md'), 'w', encoding='utf-8').write('\n'.join(md))
print(f"{len(items)} items -> {os.path.join(rnd, 'comments.md')}")

# optional: current.html card for item n (python ... <round> n)
if len(sys.argv) > 2:
    it = next(i for i in items if i['n'] == int(sys.argv[2]))
    done = sum(i['status'] in ('done', 'skip') for i in items); pct = round(100 * done / len(items))
    paras_html = ''.join(f'<p class="{"hit" if hit else "ctx"}">{t}</p>' for hit, t in it['blocks'] if hit)
    page = f"""<!doctype html><html><head><meta charset="utf-8"><title>Comment {it['n']}</title><style>
body{{margin:0;font:15px/1.6 var(--font-sans,system-ui,sans-serif)}}
.top{{display:flex;justify-content:space-between;font-size:15px;font-weight:600;color:var(--muted-foreground,#888);margin-bottom:6px}}
.bar{{height:16px;border-radius:8px;background:#8883;overflow:hidden;margin-bottom:18px}} .fill{{height:100%;width:{pct}%;background:#39BF5E}}
.path{{font-size:13px;color:var(--muted-foreground,#888)}} h2{{margin:2px 0 12px;font-size:20px}}
.cm{{border-left:4px solid #AC6420;padding:10px 14px;border-radius:var(--radius,6px);background:color-mix(in srgb,#AC6420 12%,transparent);margin-bottom:18px}}
.cm b{{color:#AC6420}} p{{margin:0 0 14px}} .ctx{{color:var(--muted-foreground,#888);opacity:.55;font-size:14px}}
.hit{{color:var(--foreground,#111)}} mark{{background:#ffe14d;color:#111;padding:1px 2px;border-radius:3px}}
</style></head><body>
<div class="top"><span>Prof. Dyke, round 1</span><span>{done} of {len(items)} resolved ({pct}%) &middot; now on #{it['n']}</span></div>
<div class="bar"><div class="fill"></div></div>
<div class="path">{html.escape(it['path'])}</div><h2>Comment #{it['n']}</h2>
<div class="cm"><b>Prof. Dyke:</b> {html.escape(it['comment'])}</div>{paras_html}</body></html>"""
    open(os.path.join(rnd, 'current.html'), 'w', encoding='utf-8').write(page)
    print('->', os.path.join(rnd, 'current.html'))
