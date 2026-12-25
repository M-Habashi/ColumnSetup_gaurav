import sys,re
sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0,'.')
from lin import *
eqs,ps=para_eqs('current.docx')
E={e['num']:e for e in eqs}
def strip(s):
    s=re.sub(r' xmlns:\w+="[^"]*"','',s); s=re.sub(r'<w:rPr>.*?</w:rPr>','',s); s=re.sub(r'<m:ctrlPr>.*?</m:ctrlPr>','',s); s=re.sub(r'<m:rPr>.*?</m:rPr>','',s); s=re.sub(r' w:rsid\w*="[^"]*"','',s)
    return s
# eq31 tail
s=strip(E['31']['xml']); i=s.find('Im'); print('EQ31:',s[i-300:i+900],'\n')
# eq49/50 number run fonts
for n in ('49','50','47'):
    p=ps[E[n]['pi']]
    for r in p.iter(q(W,'r')):
        t=''.join(x.text or '' for x in r if ln(x) in ('t',))
        rf=r.find(q(W,'rPr'))
        if t.strip() in ('(',')',n) or r.find(q(W,'tab')) is not None:
            print(n,repr(t),re.sub(r' xmlns:\w+="[^"]*"','',etree.tostring(rf,encoding='unicode')) if rf is not None else None)
# char inventory unusual
import unicodedata
for e in eqs:
    odd=sorted(set(ch for ch in e['final'] if ord(ch)>0x2000 and ch not in '█■√∑〖〗┬┴⁡' and not 0x1D400<=ord(ch)<=0x1D7FF))
    if odd: print(e['num'],[(c,'U+%04X'%ord(c),unicodedata.name(c,'?')) for c in odd])
