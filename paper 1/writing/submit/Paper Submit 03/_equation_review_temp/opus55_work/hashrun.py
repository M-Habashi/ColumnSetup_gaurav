import sys,re,zipfile
sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0,'.')
from lin import *
eqs,ps=para_eqs(sys.argv[1])
for e in eqs:
    p=ps[e['pi']]
    hr=None
    for r in p.iter(q(M,'r')):
        t=''.join(x.text or '' for x in r.iter(q(M,'t')))
        if '#' in t: hr=(t,r)
    if hr is None: print(e['num'],'NO # run'); continue
    t,r=hr
    # previous sibling element summary
    prev=r.getprevious()
    pv=None
    if prev is not None:
        pv=ln(prev)+':'+''.join(x.text or '' for x in prev.iter(q(M,'t')))[-12:]
    nxt=r.getnext(); nx=ln(nxt) if nxt is not None else None
    # number delimiter
    d=nxt
    beg=end=None
    if d is not None and ln(d)=='d':
        pr=d.find(q(M,'dPr'))
        b=pr.find(q(M,'begChr')) if pr is not None else None; en=pr.find(q(M,'endChr')) if pr is not None else None
        beg=b.get(q(M,'val')) if b is not None else '('; end=en.get(q(M,'val')) if en is not None else ')'
    print('%s\thashrun=%r\tprev=%r\tnext=%s %s%s'%(e['num'],t,pv,nx,beg,end))
x=zipfile.ZipFile(sys.argv[1]).read('word/document.xml').decode('utf8')
print('REF to eq_ bookmarks:',sorted(set(re.findall(r'REF (eq_\d+)',x)))[:100])
print('count REF eq_49',len(re.findall(r'REF eq_49\b',x)),'eq_50',len(re.findall(r'REF eq_50\b',x)))
