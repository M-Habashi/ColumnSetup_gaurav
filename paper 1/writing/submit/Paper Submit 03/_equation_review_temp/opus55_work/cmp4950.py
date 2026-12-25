import sys,re,copy
sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0,'.')
from lin import *
_,pb=para_eqs('before.docx'); _,pc=para_eqs('current.docx')
def strip(s):
    s=re.sub(r' xmlns:\w+="[^"]*"','',s); return s
for i in (187,188):
    b=pb[i]; c=pc[i]
    print('\n================ pi',i)
    # BEFORE structure outline
    def outline(e,d=0,out=None):
        out=out if out is not None else []
        t=ln(e)
        if t in ('rPr','ctrlPr','rFonts','szCs','i','b','bCs','iCs','noProof','sz','lang'): return out
        txt=(e.text or '').strip() if t in ('t','instrText','delText') else ''
        attrs={etree.QName(k).localname:v for k,v in e.attrib.items() if etree.QName(k).localname in ('val','fldCharType','name','pos','author','id')}
        out.append('  '*d+t+(' '+str(attrs) if attrs else '')+(' "'+txt+'"' if txt else ''))
        for k in e: outline(k,d+1,out)
        return out
    print('--- BEFORE'); print('\n'.join(outline(b)))
    print('--- CURRENT'); print('\n'.join(outline(c)))
    # extract formula nodes
    bm=b.find('.//'+q(M,'eqArr')).find(q(M,'e'))
    kids=list(bm)
    hi=[k for k,x in enumerate(kids) if ln(x)=='r' and ''.join(t.text or '' for t in x.iter(q(M,'t'))).strip().endswith('#')]
    print('hash run idx',hi, [ ''.join(t.text or '' for t in kids[h].iter(q(M,'t'))) for h in hi])
    cm=c.find('.//'+q(M,'oMath'))
    bf=[etree.tostring(x) for x in kids[:hi[0]]]
    cf=[etree.tostring(x) for x in cm if ln(x)!='ctrlPr']
    print('n before formula nodes',len(bf),'n current oMath children',len(cf))
    print('identical formula nodes (excluding # run):',bf==cf[:len(bf)], 'extra current:',[strip(x.decode())[:300] for x in cf[len(bf):]])
    print('hash run XML before:',strip(etree.tostring(kids[hi[0]],encoding='unicode')))
