from pathlib import Path
import pdfplumber,json,hashlib,re,base64,html
from PIL import Image,ImageDraw
P=Path(__file__).resolve().parent; O=P/'after_word'; B=P/'before_word'
base=json.loads((B/'before_manifest.json').read_text()); loc=json.loads((B/'equation_label_locations.json').read_text())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
manifest={'view':'Native Microsoft Word final text, tracked deletions hidden; revisions remain in DOCX.','method':'Full-document Word PDF export; pdfplumber crops at 240 dpi. Original baseline crop padding and horizontal extent retained; vertical bounds reanchored to current equation characters using the numbered label.','source_sha256':sha(O/'SCHM_Main_Manuscript_Rev2_tracked_fixed.docx'),'pdf_sha256':sha(O/'word_after_final_view.pdf'),'resolution_dpi':240,'equations':[]}
with pdfplumber.open(B/'word_before_final_view.pdf') as bpdf,pdfplumber.open(O/'word_after_final_view.pdf') as apdf:
 for old in base['equations']:
  n=old['equation']; page=old['word_page']; x0,y0,x1,y1=old['crop_points']; oldbox=loc[str(n)][0]['box']; prior=bpdf.pages[page-1]
  bc=[c for c in prior.chars if x0<=c['x0'] and c['x1']<=x1 and y0<=(c['top']+c['bottom'])/2<=y1]
  top_padding=min(c['top'] for c in bc)-y0; bottom_padding=y1-max(c['bottom'] for c in bc)
  matches=[]
  for pg in [page,page-1,page+1]:
   if 1<=pg<=len(apdf.pages):
    for m in apdf.pages[pg-1].search(r'\('+str(n)+r'\)',return_groups=False):
     if m['x0']>475: matches.append((abs(pg-page)*1000+abs(m['top']-oldbox[1]),pg,m))
  assert matches,n
  _,page,label=min(matches,key=lambda t:t[0]); pg=apdf.pages[page-1]
  # Center displacement reduces differences caused by replacing literal parentheses with m:d.
  shift=(label['top']+label['bottom']-oldbox[1]-oldbox[3])/2
  cs=[c for c in pg.chars if x0<=c['x0'] and c['x1']<=x1 and y0+shift<=(c['top']+c['bottom'])/2<=y1+shift]
  crop=[x0,min(c['top'] for c in cs)-top_padding,x1,max(c['bottom'] for c in cs)+bottom_padding]
  neighbors=[c['top'] for c in pg.chars if x0<=c['x0'] and c['x1']<=x1 and c['top']>max(v['bottom'] for v in cs) and c['top']<crop[3]]
  if neighbors: crop[3]=min(neighbors)-1
  image=pg.crop(crop).to_image(resolution=240,antialias=True); dest=O/f'equation_{n:02d}_after_word.png'; image.save(dest)
  width,height=image.original.size
  manifest['equations'].append({'equation':n,'word_page':page,'crop_points':crop,'image':dest.name,'width':width,'height':height,'label_text':label['text'],'label_box':[label[k] for k in ['x0','top','x1','bottom']]})
  print(f'Cropped {n:02d} page {page}',flush=True)
assert [e['label_text'] for e in manifest['equations']]==[f'({n})' for n in range(1,83)]
(O/'after_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
# Contact sheets for inspecting all 82 native Word crops.
for start in range(1,83,8):
 panels=[]
 for n in range(start,min(start+8,83)):
  im=Image.open(O/f'equation_{n:02d}_after_word.png').convert('RGB'); im=im.resize((1200,round(im.height*1200/im.width)),Image.Resampling.LANCZOS)
  panel=Image.new('RGB',(1240,im.height+36),'white'); ImageDraw.Draw(panel).text((12,8),f'Equation {n}',fill='black'); panel.paste(im,(20,28)); panels.append(panel)
 sheet=Image.new('RGB',(1240,sum(i.height for i in panels)+8*(len(panels)-1)),(220,220,220)); y=0
 for im in panels: sheet.paste(im,(0,y)); y+=im.height+8
 sheet.save(O/f'contact_{start:02d}_{min(start+7,82):02d}.png')
# All image data is embedded; viewer is usable without its neighboring files.
data={}
for n in range(1,83):
 data[n]={k:'data:image/png;base64,'+base64.b64encode(path.read_bytes()).decode() for k,path in [('before',B/f'equation_{n:02d}_before_word.png'),('after',O/f'equation_{n:02d}_after_word.png')]}
quick=[7,19,32,33,34,35,36,43,49,50,64,75,76,81]
page='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Equation before and after comparison</title><style>
:root{color-scheme:light dark}*{box-sizing:border-box}body{margin:0;font-family:var(--font-sans,Arial,sans-serif);color:var(--foreground,#222)}.controls,.quick{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-bottom:12px}button,select{font:inherit;padding:7px 10px;border:1px solid var(--border,#bbb);border-radius:var(--radius,6px);background:var(--secondary,#eee);color:var(--foreground,#222)}button{cursor:pointer}button:disabled{opacity:.4;cursor:default}.quick button{font-size:12px;padding:5px 8px}p{font-size:13px;line-height:1.5;color:var(--muted-foreground,#666);margin:8px 0 14px}figure{margin:0 0 18px}figcaption{font-size:14px;font-weight:600;margin-bottom:8px}.image{background:white;padding:16px;border-radius:var(--radius,8px);overflow:auto}.image img{display:block;width:100%;height:auto;min-width:550px}
</style><div class="controls"><label for="eq">Equation</label><button id="prev" aria-label="Previous equation">←</button><select id="eq">OPTIONS</select><button id="next" aria-label="Next equation">→</button><span id="count"></span></div><div class="quick">QUICK</div><p>Native Microsoft Word final-view PDF crops, 240 dpi. Before is the original manuscript before all equation repairs. The journal converter has not been re-run.</p><figure><figcaption id="beforeLabel"></figcaption><div class="image"><img id="before" alt="Before repair"></div></figure><figure><figcaption id="afterLabel"></figcaption><div class="image"><img id="after" alt="After repair"></div></figure><script>
const data=DATA;const sel=document.getElementById('eq');function show(value){const n=Math.max(1,Math.min(82,Number(value)||1));sel.value=n;document.getElementById('before').src=data[n].before;document.getElementById('after').src=data[n].after;document.getElementById('beforeLabel').textContent=`Equation ${n} · Before`;document.getElementById('afterLabel').textContent=`Equation ${n} · After`;document.getElementById('count').textContent=`${n} / 82`;document.getElementById('prev').disabled=n===1;document.getElementById('next').disabled=n===82;}sel.onchange=()=>show(sel.value);document.getElementById('prev').onclick=()=>show(Number(sel.value)-1);document.getElementById('next').onclick=()=>show(Number(sel.value)+1);document.querySelectorAll('[data-go]').forEach(b=>b.onclick=()=>show(b.dataset.go));document.addEventListener('keydown',e=>{if(e.key==='ArrowLeft')show(Number(sel.value)-1);if(e.key==='ArrowRight')show(Number(sel.value)+1)});show(81);
</script></html>'''
page=page.replace('OPTIONS',''.join(f'<option value="{n}">{n:02d}</option>' for n in range(1,83))).replace('QUICK',''.join(f'<button data-go="{n}">{n}</button>' for n in quick)).replace('DATA',json.dumps(data,separators=(',',':')))
(O/'compare.html').write_text(page,encoding='utf-8')
print('Viewer and all 82 crops complete',flush=True)
