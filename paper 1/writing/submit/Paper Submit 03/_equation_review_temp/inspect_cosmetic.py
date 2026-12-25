from pathlib import Path
import zipfile,re,sys
from lxml import etree as E
sys.stdout.reconfigure(encoding='utf-8')
p=Path.cwd(); sys.path.insert(0,str(p/'opus55_work')); import lin
for name,path in [('before',p/'repair_49_50_evidence/before.docx'),('current',p.parent/'SCHM_Main_Manuscript_Rev2_tracked.docx')]:
 eqs,ps=lin.para_eqs(path)
 print(name,'paras',len(ps),'eqs',len(eqs))
 for n in [31,32,35,37,42,43,48,49,50,51,70,71,81]:
  e=eqs[n-1]; pa=ps[e['pi']]
  print(n,e['pi'],'ppr',E.tostring(pa.find(lin.q(lin.W,'pPr')),encoding='unicode')[:1100], '\nlinear',e['final'])
  if n in [32,35,49,50,81]:
   (p/f'inspect_{name}_{n}.xml').write_bytes(E.tostring(pa,pretty_print=True))
print('modules')
import pdfplumber,PIL,win32com.client
print(pdfplumber.__version__)
