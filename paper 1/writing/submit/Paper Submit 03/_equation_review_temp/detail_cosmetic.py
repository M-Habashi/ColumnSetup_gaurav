from pathlib import Path
import re,sys
sys.path.insert(0,str(Path.cwd()/'opus55_work')); import lin
from lxml import etree as E
def ser(x): return re.sub(r' xmlns(?::[^= ]+)?="[^"]*"','',E.tostring(x,encoding='unicode')) if x is not None else ''
eqs,ps=lin.para_eqs(Path.cwd()/'repair_49_50_evidence/before.docx')
for n in [32,35,37,42,43,48,49,50,51,70,71]:
 p=ps[eqs[n-1]['pi']]; print(n,ser(p.find(lin.q(lin.W,'pPr'))), 'mathpr', [ser(x) for x in p.findall('.//'+lin.q(lin.M,'oMathParaPr'))])
 if n in [32,35,37]:
  row=p.find('.//'+lin.q(lin.M,'eqArr')+'/'+lin.q(lin.M,'e')); print('tail', '\n'.join(ser(x) for x in list(row)[-10:]))
p=ps[eqs[80]['pi']]
for r in p.iter(lin.q(lin.M,'r')):
 if any(c in ''.join(r.itertext()) for c in ['ₘ','ᵣ']): print('UNICODE',ser(r.getparent()) if lin.ln(r.getparent())=='e' and lin.ln(r.getparent().getparent())=='sSup' else ser(r))
print('sSubSup template',ser(p.find('.//'+lin.q(lin.M,'sSubSup'))))
