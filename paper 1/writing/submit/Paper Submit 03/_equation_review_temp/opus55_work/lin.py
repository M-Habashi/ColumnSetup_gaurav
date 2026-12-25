import zipfile,re,sys,json
from lxml import etree
sys.stdout.reconfigure(encoding='utf-8')
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
M='http://schemas.openxmlformats.org/officeDocument/2006/math'
def q(ns,t): return '{%s}%s'%(ns,t)
def ln(e): return etree.QName(e).localname if isinstance(e.tag,str) else ''
def nsn(e): return etree.QName(e).namespace if isinstance(e.tag,str) else ''
BOLD={}
for i,c in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ'): BOLD[c]=chr(0x1D400+i)
for i,c in enumerate('abcdefghijklmnopqrstuvwxyz'): BOLD[c]=chr(0x1D41A+i)
for i,c in enumerate('0123456789'): BOLD[c]=chr(0x1D7CE+i)
GREEK='ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡϴΣΤΥΦΧΨΩ∇αβγδεζηθικλμνξοπρςστυφχψω∂ϵϑϰϕϱϖ'
for i,c in enumerate(GREEK): BOLD.setdefault(c,chr(0x1D6A8+i))
class Ctx:
    def __init__(s,mode): s.mode=mode; s.instr=False; s.notes=[]
def child(e,tag): return e.find(q(M,tag))
def prop(e,prtag,tag):
    pr=child(e,prtag)
    if pr is None: return None
    p=pr.find(q(M,tag))
    return None if p is None else p.get(q(M,'val'))
def run(r,c,dele=False,ins=False,pm=None):
    for k in r:
        if ln(k) in ('ins','del'):
            return run(k,c,dele or ln(k)=='del',ins or ln(k)=='ins',r.find(q(M,'rPr')))
    rpr=r.find(q(W,'rPr'))
    if rpr is not None:
        if rpr.find(q(W,'del')) is not None: dele=True
        if rpr.find(q(W,'ins')) is not None: ins=True
    fc=r.find(q(W,'fldChar'))
    if fc is not None:
        t=fc.get(q(W,'fldCharType'))
        if t=='begin': c.instr=True; return '<FLD:'
        if t=='separate': c.instr=False; return '|'
        if t=='end': return '>'
    txt=''.join((x.text or '') for x in r if ln(x) in ('t','delText','instrText'))
    if any(ln(x)=='tab' for x in r): txt+='<TAB>'
    if c.instr: return txt.strip()
    mrp=r.find(q(M,'rPr'))
    if mrp is None: mrp=pm
    sty=None
    if mrp is not None:
        s=mrp.find(q(M,'sty'))
        if s is not None: sty=s.get(q(M,'val'))
        if mrp.find(q(M,'nor')) is not None: txt='"'+txt+'"'
    if sty in ('b','bi'): txt=''.join(BOLD.get(ch,ch) for ch in txt)
    if dele: return '' if c.mode=='final' else '[-'+txt+'-]'
    if ins and c.mode!='final': return '{+'+txt+'+}'
    return txt
def g(e,c,dele=False,ins=False):
    t=ln(e); ns=nsn(e)
    if ns==W:
        if t=='del': return ''.join(g(x,c,True,ins) for x in e)
        if t=='ins': return ''.join(g(x,c,dele,True) for x in e)
        if t=='r': return run(e,c,dele,ins)
        if t in ('rPr','pPr','bookmarkStart','bookmarkEnd','proofErr','commentRangeStart','commentRangeEnd'): return ''
        return ''.join(g(x,c,dele,ins) for x in e)
    if ns!=M: return ''
    G=lambda x: '' if x is None else ''.join(g(y,c,dele,ins) for y in x)
    if t in ('oMathPara','oMath','e','num','den','sub','sup','deg','fName','lim'):
        return ''.join(g(y,c,dele,ins) for y in e)
    if t=='r': return run(e,c,dele,ins)
    if t.endswith('Pr'): return ''
    if t=='f':
        ft=prop(e,'fPr','type')
        return '('+G(child(e,'num'))+')/('+G(child(e,'den'))+')'+({'lin':'{lin}','skw':'{skw}','noBar':'{nobar}'}.get(ft,''))
    if t=='sSub': return G(child(e,'e'))+'_('+G(child(e,'sub'))+')'
    if t=='sSup': return G(child(e,'e'))+'^('+G(child(e,'sup'))+')'
    if t=='sSubSup': return G(child(e,'e'))+'_('+G(child(e,'sub'))+')^('+G(child(e,'sup'))+')'
    if t=='sPre': return '{pre}_('+G(child(e,'sub'))+')^('+G(child(e,'sup'))+')'+G(child(e,'e'))
    if t=='d':
        b,en,sp='(',')','|'
        pr=child(e,'dPr')
        if pr is not None:
            for k in ('begChr','endChr','sepChr'):
                p=pr.find(q(M,k))
                if p is not None:
                    v=p.get(q(M,'val')) or ''
                    if k=='begChr': b=v
                    elif k=='endChr': en=v
                    else: sp=v
        return b+sp.join(G(x) for x in e.findall(q(M,'e')))+en
    if t=='acc': return '{acc'+(prop(e,'accPr','chr') or '̂')+'}('+G(child(e,'e'))+')'
    if t=='bar': return '{bar'+(prop(e,'barPr','pos') or 'bot')+'}('+G(child(e,'e'))+')'
    if t=='nary':
        ch=prop(e,'naryPr','chr') or '∫'
        return ch+'_('+G(child(e,'sub'))+')^('+G(child(e,'sup'))+')〖'+G(child(e,'e'))+'〗'
    if t=='func': return G(child(e,'fName'))+'⁡'+G(child(e,'e'))
    if t=='limLow': return G(child(e,'e'))+'┬('+G(child(e,'lim'))+')'
    if t=='limUpp': return G(child(e,'e'))+'┴('+G(child(e,'lim'))+')'
    if t=='m':
        rows=e.findall(q(M,'mr'))
        return '■('+'@'.join('&'.join(G(x) for x in r.findall(q(M,'e'))) for r in rows)+')'+'{%dx%d}'%(len(rows),max(len(r.findall(q(M,'e'))) for r in rows))
    if t=='eqArr': return '█('+'@'.join(G(x) for x in e.findall(q(M,'e')))+')'
    if t=='rad':
        d=G(child(e,'deg')); return '√('+(d+'&' if d else '')+G(child(e,'e'))+')'
    if t=='groupChr': return '{grp'+(prop(e,'groupChrPr','chr') or '⏟')+'}('+G(child(e,'e'))+')'
    if t in ('box','borderBox','phant'): return G(child(e,'e'))
    c.notes.append('UNHANDLED '+t)
    return ''.join(g(y,c,dele,ins) for y in e)
def para_eqs(path):
    x=zipfile.ZipFile(path).read('word/document.xml')
    root=etree.fromstring(x)
    body=root.find(q(W,'body'))
    paras=list(body.iter(q(W,'p')))
    out=[]
    for pi,p in enumerate(paras):
        s=etree.tostring(p,encoding='unicode')
        if 'SEQ Equation' not in s: continue
        res={'pi':pi}
        for mode in ('final','markup'):
            c=Ctx(mode); res[mode]=''.join(g(y,c) for y in p); res['notes']=c.notes
        res['bm']=re.findall(r'w:name="(eq[^"]*)"',s)
        res['has_eqArr']='eqArr' in s
        res['trk']=sorted(set(re.findall(r'<w:(ins|del|pPrChange|rPrChange)\b',s)))
        res['xml']=s
        m=re.search(r'\|([^>|]*)>',res['final']); res['num']=m.group(1) if m else None
        out.append(res)
    return out,paras
if __name__=='__main__':
    eqs,_=para_eqs(sys.argv[1])
    json.dump([{k:v for k,v in e.items() if k!='xml'} for e in eqs],open(sys.argv[2],'w',encoding='utf8'),ensure_ascii=False,indent=1)
    for e in eqs:
        print('=== #%s pi=%d bm=%s eqArr=%s trk=%s %s'%(e['num'],e['pi'],e['bm'],e['has_eqArr'],e['trk'],e['notes']))
        print('F:',e['final'])
        if e['markup']!=e['final']: print('M:',e['markup'])
