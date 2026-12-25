import sys,re,zipfile,collections
sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0,'.')
from lin import *
_,pb=para_eqs('before.docx'); _,pc=para_eqs('current.docx')
cl=lambda e: re.sub(r' xmlns:\w+="[^"]*"','',etree.tostring(e,encoding='unicode')) if e is not None else None
for i in (187,188):
    bp=pb[i].find(q(W,'pPr')); cp=pc[i].find(q(W,'pPr'))
    print('BEFORE pPr:',cl(bp)); print('CURRENT pPr:',cl(cp)); print()
x=zipfile.ZipFile('current.docx').read('word/document.xml').decode()
ids=re.findall(r'<w:(?:ins|del|pPrChange|rPrChange|moveFrom|moveTo)\b[^>]*w:id="(\d+)"',x)
c=collections.Counter(ids); print('dup revision ids:',[k for k,v in c.items() if v>1][:20])
allids=re.findall(r'w:id="(\d+)"',x); print('205 occurrences',allids.count('205'),'206',allids.count('206'))
print('authors:',collections.Counter(re.findall(r'w:author="([^"]+)"',x)))
