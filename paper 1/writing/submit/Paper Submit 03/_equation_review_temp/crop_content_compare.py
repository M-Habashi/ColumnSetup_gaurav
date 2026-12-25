from pathlib import Path
import json,re,base64,html
import pdfplumber
from PIL import Image,ImageDraw
P=Path(__file__).resolve().parent;O=P/'after_content';positions=json.loads((P/'open_items/raw_pos.json').read_text())
items=[('A','eq31','Eq 31 delimiter',31),('B','eq66','Eq 66 cases',66),('C','eq73_74','Eq 73 measured displacement rates',73),('D','eq81_82','Eqs 81–82 sample indices and sums',81),('E','line783','Residual stiffness parameter',None),('F','dup411_418','Duplicate paragraph deletion',None),('G','line656','Equation reference',None),('cosmetic_dot','eq73_74','Dot position in Eqs 73–74',73),('cosmetic_max','eq79_80','Upright max in Eqs 79–80',79),('cosmetic_max82','eq81_82','Upright max in Eq 82',81)]
def label(pdf,n):
 hits=[]
 for i,p in enumerate(pdf.pages):
  for m in p.search(r'\('+str(n)+r'\)',return_groups=False):
   if m['x0']>460:hits.append((i,m))
 assert hits,('equation label missing',n)
 return hits[-1]
def phrase(pdf,query,lo,hi):
 hits=[]
 for i in range(max(0,lo-1),min(hi,len(pdf.pages))):
  for m in pdf.pages[i].search(query,return_groups=False):hits.append((i,m))
 assert hits,query
 return hits[0]
manifest={};sources={}
with pdfplumber.open(P/'after_word/word_after_final_view.pdf') as old:
 for mode in ['markup','final']:
  f=O/f'word_content_{mode}.pdf'
  with pdfplumber.open(f) as pdf:
   for key,slug,title,n in items:
    prior=positions[slug];x0,y0,x1,y1=prior['box'];h=y1-y0
    if n:
     pi,m=label(pdf,n)
     lastn={73:74,79:80,81:82}.get(n,n);endpi,endlabel=label(pdf,lastn)
     padding={31:(40,40),66:(90,85),73:(55,40),79:(55,50),81:(75,50)}[n]
     y0=m['top']-padding[0];y1=endlabel['bottom']+padding[1]+(endpi-pi)*pdf.pages[pi].height
    elif key=='E':
     pi,m=phrase(pdf,r'initial stiffness and',1,len(pdf.pages));y0=m['top']-8;y1=y0+h+25
    elif key=='F':
     pi,m=phrase(pdf,r'Note that a system',1,len(pdf.pages));y0=m['top']-30;y1=y0+h
    elif key=='G':
     pi,m=phrase(pdf,r'By substituting Equations',1,len(pdf.pages));y0=m['top']-12;y1=y0+h
    page=pdf.pages[pi]
    if mode=='markup' and page.width>700:x1=page.width-30
    box=[x0,max(0,y0),min(x1,page.width),min(y1,page.height)]
    # Preserve the full strip even if a crop crosses a page boundary.
    im=page.crop(box).to_image(resolution=170,antialias=True).original
    if y1>page.height and pi+1<len(pdf.pages):
     tail=pdf.pages[pi+1].crop([x0,0,x1,min(y1-page.height,pdf.pages[pi+1].height)]).to_image(resolution=170,antialias=True).original
     both=Image.new('RGB',(im.width,im.height+tail.height+12),'#dddddd');both.paste(im,(0,0));both.paste(tail,(0,im.height+12));im=both
    dest=O/f'{key}_{mode}.png';im.save(dest)
    manifest[f'{key}_{mode}']=dict(page=pi+1,box=box,image=dest.name)
    print(key,mode,pi+1,box,flush=True)
   # Native Word PDF pages for full-page visual QA.
   pagesdir=O/f'pages_{mode}';pagesdir.mkdir(exist_ok=True)
   for stale in pagesdir.glob('page-*.png'):
    if int(stale.stem.split('-')[-1])>len(pdf.pages):stale.unlink()
   thumbs=[]
   for i,page in enumerate(pdf.pages):
    im=page.to_image(resolution=110,antialias=True).original;im.save(pagesdir/f'page-{i+1}.png')
    im.thumbnail((190,270));tile=Image.new('RGB',(210,295),'white');tile.paste(im,((210-im.width)//2,20));ImageDraw.Draw(tile).text((6,4),str(i+1),fill='black');thumbs.append(tile)
   for start in range(0,len(thumbs),12):
    ts=thumbs[start:start+12];sheet=Image.new('RGB',(840,295*((len(ts)+3)//4)),'#cccccc')
    for j,t in enumerate(ts):sheet.paste(t,((j%4)*210,(j//4)*295))
    sheet.save(O/f'pages_{mode}_{start+1:02d}.png')
def imageuri(p):return 'data:image/png;base64,'+base64.b64encode(p.read_bytes()).decode()
cards=[]
for key,slug,title,n in items:
 cols=[]
 for caption,path in [('Before · marked review screenshot',P/'open_items'/f'{slug}.png'),('After · all markup',O/f'{key}_markup.png'),('After · final',O/f'{key}_final.png')]:
  cols.append(f'<figure><figcaption>{caption}</figcaption><a href="{imageuri(path)}" target="_blank"><img src="{imageuri(path)}" alt="{html.escape(title+" "+caption)}"></a></figure>')
 cards.append(f'<section id="{key}"><h2>{html.escape(key+" · "+title)}</h2><div class="grid">'+''.join(cols)+'</div></section>')
page='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Manuscript content comparison</title><style>
*{box-sizing:border-box}body{margin:0;color:var(--foreground,#222);font:16px/1.5 var(--font-sans,system-ui,sans-serif)}main{max-width:1500px;margin:auto}p,nav{margin:12px 0}nav{display:flex;flex-wrap:wrap;gap:12px}a{color:var(--primary,#976020)}section{padding:16px 0;border-top:1px solid var(--border,#ccc)}h1{font-size:23px}h2{font-size:19px}.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}figure{margin:0;min-width:0}figcaption{font-size:14px;margin:6px 0}img{display:block;width:100%;height:auto;background:white;border:1px solid #ddd}figure a{display:block;overflow:auto}@media(max-width:850px){.grid{grid-template-columns:1fr}main{max-width:750px}figure a{max-width:100%}img{min-width:600px}section{padding-bottom:28px}}.note{color:var(--muted-foreground,#666);font-size:14px}
</style><main><h1>Approved manuscript content fixes</h1><p>Original review screenshots, native Word all-markup export, and native Word final export. All images are embedded; this file works offline. On a phone, swipe an image sideways for detail.</p><p class="note">The source DOCX is unchanged. New edits are tracked under Mohamed Ali Habash Gomaa. Dot placement and upright max are untracked. Existing revisions remain visible in the all-markup view. The markup review PDF uses wider pages so both deleted and inserted mathematics fit; the DOCX and final PDF retain their original page width.</p><nav>NAV</nav>CARDS</main></html>'''
page=page.replace('NAV',''.join(f'<a href="#{key}">{html.escape(key)}</a>' for key,*_ in items)).replace('CARDS',''.join(cards))
(O/'compare.html').write_text(page,encoding='utf-8');(O/'crop_manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
