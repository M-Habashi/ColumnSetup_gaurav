import sys,re
sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0,'.')
from lin import *
eqs,ps=para_eqs('current.docx')
for e in eqs:
    p=ps[e['pi']]
    ppr=p.find(q(W,'pPr'))
    s=etree.tostring(ppr,encoding='unicode') if ppr is not None else ''
    s=re.sub(r' xmlns:\w+="[^"]*"','',s)
    s=re.sub(r'<w:rPr>.*?</w:rPr>','',s)
    jc=re.findall(r'<w:jc w:val="(\w+)"',s); st=re.findall(r'pStyle w:val="([^"]+)"',s)
    omp=p.find(q(M,'oMathPara')); ompjc=None
    if omp is not None:
        j=omp.find('.//'+q(M,'jc')); ompjc=j.get(q(M,'val')) if j is not None else None
    eqa=p.find('.//'+q(M,'eqArr'))
    nOM=len(p.findall('.//'+q(M,'oMath')))
    other=[ln(x) for x in p if ln(x) not in ('pPr','oMathPara','oMath','bookmarkStart','bookmarkEnd','proofErr')]
    print(e['num'],'jc',jc,'style',st,'oMathPara',omp is not None,'ompjc',ompjc,'nOMath',nOM,'siblings',other)
