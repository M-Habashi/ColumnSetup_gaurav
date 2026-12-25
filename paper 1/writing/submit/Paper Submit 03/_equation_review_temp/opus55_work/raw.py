import sys,re
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0,'.')
from lin import *
eqs,ps=para_eqs(sys.argv[1])
n=int(sys.argv[2])
e=[e for e in eqs if e['num']==str(n)][0]
s=e['xml']
s=re.sub(r'<w:rPr>.*?</w:rPr>','',s); s=re.sub(r'<m:ctrlPr>.*?</m:ctrlPr>','',s)
s=re.sub(r' xmlns:\w+="[^"]*"','',s)
print(s)
# also neighbouring paragraphs
if len(sys.argv)>3:
    for k in range(-2,3):
        t=etree.tostring(ps[e['pi']+k],encoding='unicode'); t=re.sub(r'<w:rPr>.*?</w:rPr>','',t); t=re.sub(r' xmlns:\w+="[^"]*"','',t)
        print('\n--- pi',e['pi']+k, re.sub(r'<[^>]+>',' ',t)[:600])
