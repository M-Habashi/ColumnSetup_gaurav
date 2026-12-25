from pathlib import Path
import sys,zipfile,hashlib,json
from lxml import etree as E
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P/'opus55_work')); import lin
sys.stdout.reconfigure(encoding='utf-8')
f=P.parent/'SCHM_Main_Manuscript_Rev2_tracked.docx'
eqs,ps=lin.para_eqs(f)
out=P/'after_content';out.mkdir(exist_ok=True)
print('SHA',hashlib.sha256(f.read_bytes()).hexdigest())
for n in [17,18,26,31,55,66,73,74,79,80,81,82]:
 e=eqs[n-1];print(n,e['pi'],e['final']);(out/f'inspect_{n}.xml').write_text(E.tostring(ps[e['pi']],pretty_print=True,encoding='unicode'),encoding='utf-8')
for i,p in enumerate(ps):
 t=''.join(p.itertext())
 if any(s in t for s in ['susceptible to degradation','By substituting Equations','residual post-yield','shape of the hysteresis']):
  print('PROSE',i,lin.g(p,lin.Ctx('final')));(out/f'prose_{i}.xml').write_text(E.tostring(p,pretty_print=True,encoding='unicode'),encoding='utf-8')
root=E.fromstring(zipfile.ZipFile(f).read('word/document.xml'))
revs=[e for e in root.iter() if e.get(lin.q(lin.W,'author'))]
print('revs',len(revs),'maxid',max(int(x.get(lin.q(lin.W,'id'),'0')) for x in root.iter()))
(out/'existing_revision_examples.xml').write_text('\n'.join(E.tostring(e,pretty_print=True,encoding='unicode') for e in revs[:12]),encoding='utf-8')
