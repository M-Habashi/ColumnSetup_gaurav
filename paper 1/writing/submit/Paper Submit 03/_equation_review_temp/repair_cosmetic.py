from pathlib import Path
import sys,re,zipfile,shutil,copy,json,hashlib,collections,xml.parsers.expat
from lxml import etree as E
P=Path(__file__).resolve().parent; sys.path.insert(0,str(P/'opus55_work')); import lin
W,M=lin.W,lin.M; Q=lin.q; NS={'w':W,'m':M}; dc=copy.deepcopy
CURRENT=P.parent/'SCHM_Main_Manuscript_Rev2_tracked.docx'; BEFORE=P/'repair_49_50_evidence/before.docx'
OUT=P/'after_word'; OUT.mkdir(exist_ok=True); BACK=P/'backup'; BACK.mkdir(exist_ok=True)
BACKUP=BACK/'SCHM_Main_Manuscript_Rev2_tracked_pre_cosmetic.docx'; FIXED=OUT/'SCHM_Main_Manuscript_Rev2_tracked_fixed.docx'
if not BACKUP.exists(): shutil.copy2(CURRENT,BACKUP)
assert BACKUP.read_bytes()==CURRENT.read_bytes(), 'Existing backup differs'
R1=[7,19,21,23,25,26,28,43,46,64,75,76,5,24,66,68,72,74,79,82]
CHANGED=sorted(set(R1+[32,33,34,35,36,49,50,51,71,81]))
def ser(e): return re.sub(rb' xmlns(?::[^= ]+)?="[^"]*"',b'',E.tostring(e,encoding='utf-8',with_tail=False))
def rawparas(x): return list(re.finditer(rb'<w:p(?=[\s>])[^>]*(?<!/)>.*?</w:p>|<w:p(?=[\s>])[^>]*/>',x,re.S))
def xread(f): return zipfile.ZipFile(f).read('word/document.xml')
cur=xread(CURRENT); old=xread(BEFORE); ce,cp=lin.para_eqs(CURRENT); be,bp=lin.para_eqs(BEFORE)
cm=rawparas(cur); bm=rawparas(old); assert len(cm)==len(cp)==len(bm)==len(bp)==508
for n in CHANGED:
 i=ce[n-1]['pi']; assert ser(cp[i])==cm[i].group(),i
 i=be[n-1]['pi']; assert ser(bp[i])==bm[i].group(),i

def split_hash(p,n):
 runs=[r for r in p.iter(Q(M,'r')) if any('#' in (t.text or '') for t in r.findall(Q(M,'t')))]
 assert len(runs)==1
 r=runs[0]; ts=r.findall(Q(M,'t')); assert len(ts)==1
 text=ts[0].text; pre,post=text.split('#'); assert not post
 # The explicit 49/50 repair removes only the separator space before #.
 if n in (49,50): assert pre.endswith(' '); pre=pre[:-1]
 parent=r.getparent(); at=parent.index(r); parent.remove(r)
 for value in ([pre] if pre else [])+['#']:
  new=dc(r); new.find(Q(M,'t')).text=value; parent.insert(at,new); at+=1

def wrap(p):
 maths=p.findall(Q(M,'oMath')); assert len(maths)==1
 math=maths[0]; at=p.index(math); p.remove(math)
 block=E.Element(Q(M,'oMathPara')); block.append(math); p.insert(at,block)

def apply81(p):
 template=next(s for s in p.iter(Q(M,'sSubSup')) if lin.g(s,lin.Ctx('final')).startswith('x_(n)'))
 xm=[r for r in p.iter(Q(M,'r')) if r.find(Q(M,'t')) is not None and r.find(Q(M,'t')).text=='xₘ']
 assert len(xm)==1
 for r in xm:
  s=E.Element(Q(M,'sSub')); pr=dc(template.find(Q(M,'sSubSupPr'))); pr.tag=Q(M,'sSubPr'); s.append(pr)
  for tag,val in [('e','x'),('sub','m')]:
   part=E.SubElement(s,Q(M,tag)); nr=dc(r); nr.find(Q(M,'t')).text=val; part.append(nr)
  r.getparent().replace(r,s)
 rs=[r for r in p.iter(Q(M,'r')) if r.find(Q(M,'t')) is not None and 'ᵣ' in (r.find(Q(M,'t')).text or '')]
 assert len(rs)==4
 for r in rs:
  assert r.find(Q(M,'t')).text=='ᵣ'
  base=r.getparent(); sup=base.getparent(); assert sup.tag==Q(M,'sSup') and len(base)==1
  parent=sup.getparent(); previous=sup.getprevious(); t=previous.find(Q(M,'t'))
  assert previous.tag==Q(M,'r') and t.text.endswith('x')
  t.text=t.text[:-1]
  if not t.text: parent.remove(previous)
  s=dc(template); s.find(Q(M,'sub')).find(Q(M,'r')).find(Q(M,'t')).text='r'
  s.replace(s.find(Q(M,'sup')),dc(sup.find(Q(M,'sup'))))
  parent.replace(sup,s)
 return {'native_x_m':len(xm),'native_x_r_superscript':len(rs),'bare_x_r':0}

replacements={}; operations={}; script_counts={}
for n in CHANGED:
 pi=ce[n-1]['pi']; assert pi==be[n-1]['pi']; p=dc(bp[pi] if n in (49,50) else cp[pi]); ops=[]
 if n in range(32,37):
  r=next(r for r in p.iter(Q(M,'r')) if any('#' in (t.text or '') for t in r.findall(Q(M,'t'))))
  text=r.find(Q(M,'t')).text; assert text.endswith('#(')
  r.find(Q(M,'t')).text=text[:-1]
  row=r.getparent(); children=list(row); i=children.index(r); tail=children[i+1:]; assert tail[-1].find(Q(M,'t')).text==')'
  # Copy Eq37's number delimiter properties, preserve the entire original SEQ/bookmark range.
  d=E.Element(Q(M,'d')); donor=bp[be[36]['pi']].find('.//'+Q(M,'eqArr')+'/'+Q(M,'e'))[-1]
  assert donor.tag==Q(M,'d'); d.append(dc(donor.find(Q(M,'dPr')))); e=E.SubElement(d,Q(M,'e'))
  for child in tail[:-1]: row.remove(child); e.append(child)
  row.remove(tail[-1]); row.append(d); split_hash(p,n); ops+=['R2: isolated # and m:d number wrapper']
 elif n in R1 or n in (49,50): split_hash(p,n); ops+=['R1: isolated #']
 if n in (49,50): ops+=['Restored BEFORE OMML SEQ/eqArr structure; removed Codex formatting revision']
 if n==35:
  ts=[t for t in p.iter(Q(M,'t')) if '–' in (t.text or '')]; assert len(ts)==1
  ts[0].text=ts[0].text.replace('–','−'); ops+=['EN DASH -> MINUS SIGN']
 if n in (43,50,51,71):
  wrap(p)
  if n==50:
   # Eq49 is already a centered display equation. Copy its paragraph properties exactly.
   p.replace(p.find(Q(W,'pPr')),dc(bp[be[48]['pi']].find(Q(W,'pPr'))))
  # 43 and 51 already share their centered neighbors' pPr; 71 shares spacing/font and needs no jc override.
  ops+=['Wrapped display math in oMathPara'+('; copied Eq49 pPr' if n==50 else '')]
 if n==81: script_counts=apply81(p); ops+=['Native italic x_m and four x_r^(k) scripts']
 replacements[pi]=ser(p); operations[n]=ops
fixed=cur
for pi in sorted(replacements,reverse=True):
 match=cm[pi]; fixed=fixed[:match.start()]+replacements[pi]+fixed[match.end():]
E.fromstring(fixed)
with zipfile.ZipFile(CURRENT) as src,zipfile.ZipFile(FIXED,'w') as dst:
 for member in src.infolist(): dst.writestr(member,fixed if member.filename=='word/document.xml' else src.read(member.filename))
fe,fp=lin.para_eqs(FIXED); fm=rawparas(fixed)
diff=[i for i,(a,b) in enumerate(zip(cm,fm)) if a.group()!=b.group()]
assert diff==sorted(replacements)
# Exact document byte equality when only the approved paragraphs are blanked.
def masked(x,matches):
 for mt in reversed(matches): x=x[:mt.start()]+b'<APPROVED/>'+x[mt.end():]
 return x
assert masked(cur,[cm[i] for i in diff])==masked(fixed,[fm[i] for i in diff])
linear=[]
for n in range(1,83):
 a=be[n-1]['final']; b=fe[n-1]['final']; expected=a
 if n in (49,50): expected=expected.replace('e #','e#')
 if n==35: expected=expected.replace('–','−')
 if n==81: expected=expected.replace('xₘ','x_(m)').replace('xᵣ^','x_(r)^').replace('xᵣ','x_(r)')
 assert b==expected,(n,a,b)
 if n in CHANGED: linear.append({'equation':n,'before':a,'fixed':b,'allowed_only':True})
# Capture original byte slices as well as serialized XML for every revision type.
REV_NAMES={'ins','del','moveFrom','moveTo','moveFromRangeStart','moveFromRangeEnd','moveToRangeStart','moveToRangeEnd','cellIns','cellDel','cellMerge','numberingChange','customXmlInsRangeStart','customXmlInsRangeEnd','customXmlDelRangeStart','customXmlDelRangeEnd','customXmlMoveFromRangeStart','customXmlMoveFromRangeEnd','customXmlMoveToRangeStart','customXmlMoveToRangeEnd'}
def revisions(path):
 result=[]; author_codex=[]
 with zipfile.ZipFile(path) as z:
  for member in z.namelist():
   if not member.endswith('.xml'): continue
   raw=z.read(member); parser=xml.parsers.expat.ParserCreate(); stack=[]; spans=[]
   def start(name,attrs):
    at=parser.CurrentByteIndex; close=raw.index(b'>',at)+1
    stack.append((name,attrs,at,close,raw[close-2:close]==b'/>'))
   def end(name):
    tag,attrs,at,close,selfclose=stack.pop(); stop=close if selfclose else raw.index(b'>',parser.CurrentByteIndex)+1
    local=tag.split(':')[-1]
    if attrs.get('w:author')=='Codex': author_codex.append((member,tag,attrs))
    if tag.startswith('w:') and (local in REV_NAMES or local.endswith('Change')): spans.append((tag,attrs,at,stop))
   parser.StartElementHandler=start; parser.EndElementHandler=end; parser.Parse(raw,True)
   root=E.fromstring(raw); nodes=[x for x in root.iter() if E.QName(x).namespace==W and (E.QName(x).localname in REV_NAMES or E.QName(x).localname.endswith('Change'))]
   spans.sort(key=lambda x:x[2]); assert len(spans)==len(nodes)
   for (tag,attrs,at,stop),node in zip(spans,nodes):
    result.append({'member':member,'type':tag,'id':attrs.get('w:id'),'author':attrs.get('w:author'),'date':attrs.get('w:date'),'raw_xml':raw[at:stop].decode(),'serialized_xml':E.tostring(node,encoding='unicode',with_tail=False)})
 return result,author_codex
br,bc=revisions(BEFORE); cr,cc=revisions(CURRENT); fr,fc=revisions(FIXED)
assert not bc and not fc
key=lambda r:json.dumps(r,sort_keys=True)
assert collections.Counter(map(key,br))==collections.Counter(map(key,fr))
with zipfile.ZipFile(CURRENT) as a,zipfile.ZipFile(FIXED) as b:
 assert a.namelist()==b.namelist(); same=[m for m in a.namelist() if a.read(m)==b.read(m)]; different=[m for m in a.namelist() if a.read(m)!=b.read(m)]
assert different==['word/document.xml']
# Bookmark identities, contents and REF instruction/result are unchanged from BEFORE.
for n in range(1,83):
 assert be[n-1]['bm']==fe[n-1]['bm']
 assert be[n-1]['num']==fe[n-1]['num']==str(n)
for n in (49,50):
 for tag in ('bookmarkStart','bookmarkEnd'):
  assert [ser(x) for x in bp[be[n-1]['pi']].iter(Q(W,tag))]==[ser(x) for x in fp[fe[n-1]['pi']].iter(Q(W,tag))]
ref_before=[ser(p) for p in bp if 'REF eq_49' in ser(p).decode()]; ref_fixed=[ser(p) for p in fp if 'REF eq_49' in ser(p).decode()]; assert ref_before==ref_fixed and len(ref_fixed)==1
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
report={'changed_paragraphs_zero_based':[{'paragraph':i,'equation':next(e['num'] for e in fe if e['pi']==i)} for i in diff], 'paragraph_count':508,'changed_count':len(diff),'unchanged_count':508-len(diff),'operations':operations,'revision_before_count':len(br),'revision_current_count':len(cr),'revision_fixed_count':len(fr),'revision_author_counts':dict(collections.Counter(r['author'] for r in fr)),'revision_raw_and_serialized_identical':True,'codex_current_count':len(cc),'codex_fixed_count':len(fc),'other_zip_members_identical':len(same),'zip_member_count':len(same)+len(different),'different_zip_members':different,'linearizations_checked':82,'changed_equations_linearizations':linear,'eq81_counts':script_counts,'all_seq_cached_digits':list(range(1,83)),'ref_eq49_unchanged':True,'current_sha256':sha(CURRENT),'backup_sha256':sha(BACKUP),'fixed_sha256':sha(FIXED)}
(OUT/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
for name,data in [('revisions_before.json',br),('revisions_fixed.json',fr)]: (OUT/name).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
lines=['# Cosmetic equation repair verification','',f'Changed {len(diff)} of 508 body paragraphs. Indices are zero-based, following opus55_work/lin.py.','', '| Paragraph index | Equation | Repairs |','|---|---|---|']
for i in diff:
 n=next(int(e['num']) for e in fe if e['pi']==i); lines.append(f'| {i} | {n} | '+ '; '.join(operations[n])+' |')
lines+=['',f'BEFORE revisions: {len(br)}; CURRENT: {len(cr)}; FIXED: {len(fr)}. Raw XML bytes and serialized XML match BEFORE for every revision. Codex elements in FIXED: 0.',f'Unchanged ZIP members: {len(same)} of {len(same)+1}; only word/document.xml differs. Outside approved paragraphs, document.xml is byte-identical to CURRENT.','All 82 structural linearizations match BEFORE after only the explicitly requested glyph/script changes and removal of the separator space before # in 49/50. SEQ fields and bookmarks remain intact. REF eq_49 paragraph is byte-identical.','', '## Structural linearizations']
for e in linear: lines+=['',f"### Equation {e['equation']}",'```text','BEFORE: '+e['before'],'FIXED:  '+e['fixed'],'```']
(OUT/'verification.md').write_text('\n'.join(lines),encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k not in ['changed_equations_linearizations','operations','all_seq_cached_digits']},ensure_ascii=False,indent=2))
