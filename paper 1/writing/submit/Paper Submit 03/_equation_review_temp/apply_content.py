from pathlib import Path
import sys,re,zipfile,shutil,copy,json,hashlib,datetime,collections,xml.parsers.expat
from lxml import etree as E
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P/'opus55_work'));import lin
sys.stdout.reconfigure(encoding='utf-8')
W,M=lin.W,lin.M;Q=lin.q;dc=copy.deepcopy
O=P/'after_content';O.mkdir(exist_ok=True)
SRC=P.parent/'SCHM_Main_Manuscript_Rev2_tracked.docx';BACK=P/'backup/SCHM_Main_Manuscript_Rev2_tracked_pre_content.docx';OUT=O/'SCHM_Main_Manuscript_Rev2_tracked_content.docx'
assert hashlib.sha256(SRC.read_bytes()).hexdigest().startswith('f029e41da924')
if not BACK.exists():shutil.copy2(SRC,BACK)
assert SRC.read_bytes()==BACK.read_bytes()
raw=zipfile.ZipFile(SRC).read('word/document.xml');root=E.fromstring(raw);es,ps=lin.para_eqs(SRC)
rawparas=lambda x:list(re.finditer(rb'<w:p(?=[\s>])[^>]*(?<!/)>.*?</w:p>|<w:p(?=[\s>])[^>]*/>',x,re.S))
ser=lambda x:re.sub(rb' xmlns(?::[^= ]+)?="[^"]*"',b'',E.tostring(x,encoding='utf-8',with_tail=False))
matches=rawparas(raw);assert len(matches)==len(ps)==508
AUTHOR='Mohamed Ali Habash Gomaa';DATE='2026-11-17T23:40:00Z';RID=1000;new=[];fix='';changes={};reasons=collections.defaultdict(list)
def rev(kind,text=''):
 global RID
 e=E.Element(Q(W,kind));e.set(Q(W,'id'),str(RID));e.set(Q(W,'author'),AUTHOR);e.set(Q(W,'date'),DATE)
 new.append(dict(id=RID,type=kind,fix=fix,text=text));RID+=1;return e
def mr(text,donor):
 r=dc(donor)
 for x in list(r):
  if x.tag not in [Q(W,'rPr'),Q(M,'rPr')]:r.remove(x)
 E.SubElement(r,Q(M,'t')).text=text
 if text.startswith(' ') or text.endswith(' '):r[-1].set('{http://www.w3.org/XML/1998/namespace}space','preserve')
 return r
def track_math(node,kind):
 # Same representation as Word-authored edits in Eqs 17-18: revisions
 # inside m:r and m:ctrlPr, with every edited structural control marked.
 for x in list(node.iter()):
  if x.tag==Q(M,'r'):
   v=rev(kind,''.join(t.text or '' for t in x.iter(Q(M,'t'))))
   for c in list(x):
    if c.tag!=Q(M,'rPr'):x.remove(c);v.append(c)
   x.append(v)
  elif E.QName(x).namespace==M and E.QName(x).localname in ['acc','d','sSub','sSup','sSubSup','f','rad','nary','eqArr','func','limLow','limUpp']:
   tag=E.QName(x).localname+'Pr';pr=x.find(Q(M,tag))
   if pr is None:pr=E.Element(Q(M,tag));x.insert(0,pr)
   ctrl=pr.find(Q(M,'ctrlPr'))
   if ctrl is None:ctrl=E.SubElement(pr,Q(M,'ctrlPr'))
   v=rev(kind,'[math control '+E.QName(x).localname+']')
   rp=ctrl.find(Q(W,'rPr'))
   if rp is None:rp=E.Element(Q(W,'rPr'))
   else:ctrl.remove(rp)
   v.append(rp);ctrl.append(v)
 return node
def replace_math(old,replacements):
 parent=old.getparent();at=parent.index(old);parent.remove(old)
 parent.insert(at,track_math(old,'del'));at+=1
 for x in replacements:parent.insert(at,track_math(x,'ins'));at+=1
def insert_math(parent,at,node):parent.insert(at,track_math(node,'ins'))
def edit_run(r,text):replace_math(r,[mr(text,r)])
def para(i,label):
 if i not in changes:changes[i]=dc(ps[i])
 reasons[i].append(label);return changes[i]
def eq(n,label):return para(es[n-1]['pi'],label)
def text(x):return lin.g(x,lin.Ctx('final'))
def upright(p):
 count=0
 # Existing max is split as 'ma' followed by sSub(x,i/k).
 for s in p.iter(Q(M,'sSub')):
  prev=s.getprevious();base=s.find(Q(M,'e'))
  if prev is None or prev.tag!=Q(M,'r') or text(prev)!='ma' or text(base)!='x':continue
  for r in [prev]+list(base.iter(Q(M,'r'))):
   pr=r.find(Q(M,'rPr'))
   if pr is None:pr=E.Element(Q(M,'rPr'));r.insert(0,pr)
   sty=pr.find(Q(M,'sty'))
   if sty is None:sty=E.SubElement(pr,Q(M,'sty'))
   sty.set(Q(M,'val'),'p')
  count+=1
 return count
def dotfix(p):
 found=[a for a in p.iter(Q(M,'acc')) if text(a)=='{acċ}(d_(m))'];assert len(found)==1
 a=found[0];s=a.find(Q(M,'e'))[0];s=dc(s);a2=dc(a);ae=a2.find(Q(M,'e'));ae.clear()
 for r in list(s.find(Q(M,'e'))):ae.append(dc(r))
 se=s.find(Q(M,'e'));se.clear();se.append(a2);a.getparent().replace(a,s)
 return s
# Cosmetics first, no revision markup.
leading=dotfix(eq(73,'cosmetic: dot over d'));dotfix(eq(74,'cosmetic: dot over d'))
maxcounts={n:upright(eq(n,'cosmetic: upright max')) for n in [79,80,82]};assert maxcounts=={79:1,80:2,82:6}
# A: replace only the Im argument delimiter, retaining outer parentheses.
fix='A';p=eq(31,'A');d=next(x for x in p.iter(Q(M,'d')) if text(x).startswith('(Y(') and text(x).endswith('}'))
d2=dc(d);pr=d2.find(Q(M,'dPr'));beg=E.Element(Q(M,'begChr'));beg.set(Q(M,'val'),'{');pr.insert(0,beg);replace_math(d,[d2])
# B: leave the ramp and row 1 intact.
fix='B';p=eq(66,'B');rows=p.findall('.//'+Q(M,'eqArr'))[1].findall(Q(M,'e'));mid,last=rows[1:]
r=next(r for r in mid.iter(Q(M,'r')) if text(r)=='<t<');edit_run(r,'≤t<')
ts=mid.find(Q(M,'sSub'));star=dc(mid.find(Q(M,'sSup')));insert_math(mid,mid.index(ts),star);insert_math(mid,mid.index(ts),mr('+',r))
r=next(r for r in last.iter(Q(M,'r')) if text(r)=='1,  t>');edit_run(r,'1,  t≥');ts=last.find(Q(M,'sSub'));insert_math(last,last.index(ts),dc(rows[0].find(Q(M,'sSup'))));insert_math(last,last.index(ts),mr('+',r))
# C: two missing measured displacement subscripts.
fix='C';p=changes[es[72]['pi']];reasons[es[72]['pi']].append('C')
accs=[a for a in p.iter(Q(M,'acc')) if text(a)=='{acċ}(d)'];assert len(accs)==3
for a in accs[1:]:replace_math(a,[dc(leading)])
# D81: sample indices and six explicit lower limits.
fix='D81';p=eq(81,'D81');donor=next(d for d in p.iter(Q(M,'d')) if text(d)=='(i)')
xs=[s for s in p.iter(Q(M,'sSubSup')) if text(s).startswith('x_(n)')];assert len(xs)==2
for s in xs:insert_math(s.getparent(),s.getparent().index(s)+1,dc(donor))
for n in p.iter(Q(M,'nary')):
 sub=n.find(Q(M,'sub'));assert text(sub)=='i';insert_math(sub,len(sub),mr('=1',sub[0]))
# D82: move each sample index from its script to the baseline.
fix='D82';p=changes[es[81]['pi']];reasons[es[81]['pi']].append('D82');count=0
for s in list(p.iter()):
 if s.tag not in [Q(M,'sSub'),Q(M,'sSubSup')]:continue
 script=s.find(Q(M,'sub' if s.tag==Q(M,'sSub') else 'sup'))
 ds=[d for d in script.findall(Q(M,'d')) if text(d)=='(i)']
 if not ds:continue
 assert len(ds)==1
 d=ds[0];moved=dc(d);replace_math(d,[]);insert_math(s.getparent(),s.getparent().index(s)+1,moved);count+=1
assert count==9
# E: same math run type and properties as the nearby rho.
fix='E';p=para(249,'E');alpha=next(r for r in p.iter(Q(M,'r')) if text(r)=='α');rho=next(r for r in p.iter(Q(M,'r')) if text(r)=='ρ');replace_math(alpha,[dc(rho)])
# F: all content and paragraph mark, preserving existing paragraphs in markup.
fix='F';p=para(112,'F');rp=p.find(Q(W,'pPr')+'/'+Q(W,'rPr'));rp.append(rev('del','[paragraph mark]'))
for child in list(p):
 if child.tag==Q(W,'pPr'):continue
 if child.tag==Q(W,'r'):
  v=rev('del',text(child));p.replace(child,v)
  for t in child.iter(Q(W,'t')):t.tag=Q(W,'delText')
  v.append(child)
 elif child.tag==Q(M,'oMath'):track_math(child,'del')
 else:raise ValueError(child.tag)
# G: replace complete REF field with tracked old/new fields.
fix='G';p=para(203,'G');instrs=list(p.iter(Q(W,'instrText')));ins=instrs[-1];assert 'REF eq_56' in ins.text
children=list(p);ir=ins.getparent();a=children.index(ir)-1;b=next(j for j in range(children.index(ir)+1,len(children)) if children[j].find(Q(W,'fldChar')) is not None and children[j].find(Q(W,'fldChar')).get(Q(W,'fldCharType'))=='end')
old=children[a:b+1];copies=[dc(x) for x in old]
next(x for c in copies for x in c.iter(Q(W,'instrText'))).text=ins.text.replace('eq_56','eq_55')
next(x for c in copies for x in c.iter(Q(M,'t'))).text='55'
for c in old:p.remove(c)
at=a
for kind,group in [('del',old),('ins',copies)]:
 for c in group:
  if c.tag==Q(W,'r'):
   v=rev(kind,''.join(c.itertext()));
   if kind=='del':
    for t in c.iter(Q(W,'instrText')):t.tag=Q(W,'delInstrText')
    for t in c.iter(Q(W,'t')):t.tag=Q(W,'delText')
   v.append(c);p.insert(at,v)
  else:p.insert(at,track_math(c,kind))
  at+=1
if not root.xpath('//*[@w:name="eq_55"]',namespaces={'w':W}):
 p=eq(55,'G: untracked eq_55 bookmark');t=next(t for t in p.iter(Q(M,'t')) if t.text=='55');r=t.getparent();par=r.getparent();at=par.index(r)
 bm=E.Element(Q(W,'bookmarkStart'));bm.set(Q(W,'id'),'999');bm.set(Q(W,'name'),'eq_55');end=E.Element(Q(W,'bookmarkEnd'));end.set(Q(W,'id'),'999');par.insert(at,bm);par.insert(at+2,end)
# Strict hash isolation includes whitespace. Preserve all characters.
hash_splits=[]
for i,original in enumerate(ps):
 if not any('#' in (t.text or '') and t.text!='#' for t in original.iter(Q(M,'t'))):continue
 p=para(i,'hash isolation (source space + #)');hash_splits.append(i)
 for t in list(p.iter(Q(M,'t'))):
  if '#' not in (t.text or '') or t.text=='#':continue
  r=t.getparent();assert r.tag==Q(M,'r');par=r.getparent();at=par.index(r);value=t.text;par.remove(r)
  for val in re.split('(#)',value):
   if val:par.insert(at,mr(val,r));at+=1
fixed=raw
for i,p in sorted(changes.items(),reverse=True):
 mt=matches[i];assert ser(ps[i])==mt.group();fixed=fixed[:mt.start()]+ser(p)+fixed[mt.end():]
E.fromstring(fixed)
with zipfile.ZipFile(SRC) as src,zipfile.ZipFile(OUT,'w') as dst:
 for info in src.infolist():dst.writestr(info,fixed if info.filename=='word/document.xml' else src.read(info.filename))
(O/'new_revisions.json').write_text(json.dumps(new,ensure_ascii=False,indent=2),encoding='utf-8')
(O/'edit_manifest.json').write_text(json.dumps(dict(author=AUTHOR,date=DATE,new_revision_elements=len(new),by_fix=dict(collections.Counter(x['fix'] for x in new)),changed_paragraphs=[dict(index=i,reasons=reasons[i]) for i in sorted(changes)],hash_splits=hash_splits,upright_max_counts=maxcounts,output_sha256=hashlib.sha256(OUT.read_bytes()).hexdigest()),ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(dict(new_revisions=len(new),by_fix=dict(collections.Counter(x['fix'] for x in new)),changed_paragraphs=len(changes),hash_splits=hash_splits),indent=2))
