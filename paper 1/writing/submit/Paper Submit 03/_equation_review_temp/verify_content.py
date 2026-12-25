from pathlib import Path
import sys,re,zipfile,json,collections,hashlib,copy,xml.parsers.expat
from lxml import etree as E
P=Path(__file__).resolve().parent;O=P/'after_content';sys.path.insert(0,str(P/'opus55_work'));import lin
W,M=lin.W,lin.M;Q=lin.q;AUTHOR='Mohamed Ali Habash Gomaa';sys.stdout.reconfigure(encoding='utf-8')
SRC=P.parent/'SCHM_Main_Manuscript_Rev2_tracked.docx';OUT=O/'SCHM_Main_Manuscript_Rev2_tracked_content.docx'
def load(f):return E.fromstring(zipfile.ZipFile(f).read('word/document.xml'))
def revisions(f):
 result=[]
 with zipfile.ZipFile(f) as z:
  for member in z.namelist():
   if not member.endswith('.xml'):continue
   raw=z.read(member);parser=xml.parsers.expat.ParserCreate();stack=[];spans=[]
   def start(name,attrs):
    at=parser.CurrentByteIndex;stop=raw.index(b'>',at)+1;stack.append((name,attrs,at,stop,raw[stop-2:stop]==b'/>'))
   def end(name):
    tag,attrs,at,close,selfclose=stack.pop();stop=close if selfclose else raw.index(b'>',parser.CurrentByteIndex)+1
    if 'w:author' in attrs and 'w:date' in attrs:spans.append((at,stop,tag,attrs))
   parser.StartElementHandler=start;parser.EndElementHandler=end;parser.Parse(raw,True)
   nodes=[e for e in E.fromstring(raw).iter() if e.get(Q(W,'author')) and e.get(Q(W,'date'))]
   for (at,stop,tag,attrs),node in zip(sorted(spans),nodes):
    result.append(dict(member=member,type=tag,id=attrs.get('w:id'),author=attrs['w:author'],date=attrs['w:date'],raw_xml=raw[at:stop].decode(),serialized_xml=E.tostring(node,encoding='unicode',with_tail=False)))
 return result
def resolve(root,mode,only_new=False):
 root=copy.deepcopy(root)
 # Resolve tracked structural math controls before their child runs.
 for e in list(root.iter()):
  if E.QName(e).namespace!=M:continue
  name=E.QName(e).localname;pr=e.find(Q(M,name+'Pr'))
  if pr is None:continue
  ctrl=pr.find(Q(M,'ctrlPr'))
  if ctrl is None:continue
  rs=[r for r in ctrl if r.tag in [Q(W,'ins'),Q(W,'del')] and (not only_new or int(r.get(Q(W,'id'),'0'))>=1000)]
  if rs and ((mode=='accept' and rs[0].tag==Q(W,'del')) or (mode=='reject' and rs[0].tag==Q(W,'ins'))):
   if e.getparent() is not None:e.getparent().remove(e)
 # Handle deleted paragraph marks and their content.
 for p in list(root.iter(Q(W,'p'))):
  rs=p.findall(Q(W,'pPr')+'/'+Q(W,'rPr')+'/'+Q(W,'del'))
  if mode=='accept' and any(not only_new or int(r.get(Q(W,'id'),'0'))>=1000 for r in rs):p.getparent().remove(p)
 for r in list(root.iter()):
  if r.tag not in [Q(W,'ins'),Q(W,'del')]:continue
  if only_new and int(r.get(Q(W,'id'),'0'))<1000:continue
  par=r.getparent()
  if par is None:continue
  keep=(r.tag==Q(W,'ins'))==(mode=='accept');at=par.index(r);par.remove(r)
  if keep:
   for x in list(r):
    for y in x.iter():
     if y.tag==Q(W,'delText'):y.tag=Q(W,'t')
     if y.tag==Q(W,'delInstrText'):y.tag=Q(W,'instrText')
    par.insert(at,x);at+=1
 return root
def signatures(root):
 return [lin.g(p,lin.Ctx('final')) for p in root.find(Q(W,'body')).iter(Q(W,'p'))]
def eqs(root):return [lin.g(p,lin.Ctx('final')) for p in root.find(Q(W,'body')).iter(Q(W,'p')) if 'SEQ Equation' in E.tostring(p,encoding='unicode')]
def normalize_cosmetic(s):return s.replace('{acċ}(d_(m))','{acċ}(d)_(m)')
def normalize_word(s):return s.replace('−','-')
a,b=load(SRC),load(OUT);ra,rb=revisions(SRC),revisions(OUT);old=[r for r in rb if int(r['id'])<1000];new=[r for r in rb if int(r['id'])>=1000]
assert len(ra)==len(old)==62 and ra==old
assert len(new)==109 and all(r['author']==AUTHOR and r['date']=='2026-11-17T23:40:00Z' for r in new)
assert len({r['id'] for r in rb})==len(rb)
report=dict(existing_revisions=62,new_revisions=len(new),total_revision_elements=len(rb),existing_raw_and_serialized_identical=True,revision_authors=dict(collections.Counter(r['author'] for r in rb)))
with zipfile.ZipFile(SRC) as za,zipfile.ZipFile(OUT) as zb:
 report['zip_members']=len(za.namelist());report['changed_members']=[n for n in za.namelist() if za.read(n)!=zb.read(n)]
 hits=[];binary_hits=[];authors=set()
 for n in zb.namelist():
  data=zb.read(n)
  # Human words, case-insensitive. Substrings such as 'solution'/'solid' are not words 'Sol'.
  hs=re.findall(rb'(?i)(?<![A-Za-z])(?:Codex|Claude|Anthropic|OpenAI|GPT|Sol|agent)(?![A-Za-z])',data)
  if hs:
   (hits if n.endswith(('.xml','.rels','.txt')) else binary_hits).append(dict(member=n,hits=[h.decode() for h in hs]))
  if n.endswith('.xml'):
   r=E.fromstring(data);authors.update(x.get(Q(W,'author')) for x in r.iter() if x.get(Q(W,'author')))
 report.update(forbidden_word_hits=hits,incidental_binary_byte_matches=binary_hits,package_revision_authors=sorted(authors))
 assert not hits
 core=E.fromstring(zb.read('docProps/core.xml'));report['creator']=core.find('{http://purl.org/dc/elements/1.1/}creator').text;report['lastModifiedBy']=core.find('{http://schemas.openxmlformats.org/package/2006/metadata/core-properties}lastModifiedBy').text
 assert report['lastModifiedBy']==AUTHOR
report['mixed_hash_text_nodes']=len([t for t in b.iter(Q(M,'t')) if '#' in (t.text or '') and t.text!='#']);assert report['mixed_hash_text_nodes']==0
base=resolve(a,'accept');accepted=resolve(b,'accept');rejected=resolve(resolve(b,'reject',True),'accept')
be,ae,ree=eqs(base),eqs(accepted),eqs(rejected);assert len(be)==len(ae)==len(ree)==82
report['rejected_equation_raw_differences']=[i+1 for i,(x,y) in enumerate(zip(be,ree)) if x!=y];assert report['rejected_equation_raw_differences']==[73,74]
assert list(map(normalize_cosmetic,be))==list(map(normalize_cosmetic,ree))
bs,rs=signatures(base),signatures(rejected);assert len(bs)==len(rs) and list(map(normalize_cosmetic,bs))==list(map(normalize_cosmetic,rs))
report['reject_xml_content_match_after_cosmetics']=True
expected=be.copy();expected[30]=expected[30].replace('Im(Y','Im{Y');expected[65]=expected[65].replace('t^(*)<t<T_(s)','t^(*)≤t<t^(*)+T_(s)').replace('t>T_(s)','t≥t^(*)+T_(s)');expected[72]=normalize_cosmetic(expected[72]).replace('{acċ}(d)|','{acċ}(d)_(m)|');expected[73]=normalize_cosmetic(expected[73]);expected[80]=expected[80].replace('∑_(i)','∑_(i=1)').replace('x_(n)^((2))-','x_(n)^((2))(i)-').replace('x_(n)^((3))-','x_(n)^((3))(i)-');expected[81]=expected[81].replace('x_(m(i))','x_(m)(i)')
for k in [1,2,3]:expected[81]=expected[81].replace(f'^(({k})(i))',f'^(({k}))(i)')
assert ae==expected,[(i+1,x,y) for i,(x,y) in enumerate(zip(ae,expected)) if x!=y]
report['accept_xml_equations_exact']=82
for action in ['accept','reject']:
 f=O/f'{action}_new_only.docx'
 if not f.exists():continue
 r=resolve(load(f),'accept');actual=signatures(r);expect=signatures(accepted if action=='accept' else rejected)
 # Word can merge empty paragraphs/runs after a deleted paragraph mark.
 clean=lambda ss:[s for s in ss if s]
 equal=clean(actual)==clean(expect)
 report[action+'_word_content_exact']=equal
 if not equal:
  (O/f'{action}_actual.txt').write_text('\n'.join(actual),encoding='utf-8');(O/f'{action}_expected.txt').write_text('\n'.join(expect),encoding='utf-8')
 report[action+'_word_equations_exact']=eqs(r)==(ae if action=='accept' else ree)
 report[action+'_word_equation_differences']=[i+1 for i,(x,y) in enumerate(zip(eqs(r),ae if action=='accept' else ree)) if x!=y]
 report[action+'_word_match_after_minus_normalization']=list(map(normalize_word,clean(actual)))==list(map(normalize_word,clean(expect)))
 report[action+'_word_new_revisions_remaining']=sum(int(x['id'])>=1000 for x in revisions(f))
 report[action+'_word_remaining_revision_elements']=len(revisions(f))
report['equation_numbers']=[re.search(r'\|([^>|]*)>',x).group(1) for x in ae];assert report['equation_numbers']==[str(i) for i in range(1,83)]
pa=list(a.find(Q(W,'body')).iter(Q(W,'p')));pb=list(b.find(Q(W,'body')).iter(Q(W,'p')))
report['changed_paragraphs']=[i for i,(x,y) in enumerate(zip(pa,pb)) if E.tostring(x)!=E.tostring(y)];report['paragraph_count']=len(pa)
assert len(report['changed_paragraphs'])==16
report['affected_linearizations']={str(n):dict(before=be[n-1],after=ae[n-1]) for n in [31,66,73,74,79,80,81,82]}
acs=signatures(accepted)
report['affected_prose']={}
for i in [112,117,203,249]:
 before=lin.g(resolve(pa[i],'accept'),lin.Ctx('final'));after='' if i==112 else next(s for s in acs if s.startswith(before[:35]))
 report['affected_prose'][str(i)]=dict(before=before,after=after)
 if i==112:assert before not in acs
 elif i==117:assert before==after
 elif i==203:assert after==before.rsplit('REF eq_56',1)[0]+'REF eq_55'+before.rsplit('REF eq_56',1)[1].replace('|56>','|55>',1)
 else:assert after==before.replace('α determines','ρ determines',1)
(O/'affected_linearizations.txt').write_text('\n\n'.join(f'Equation {n}\nBEFORE: {v["before"]}\nAFTER: {v["after"]}' for n,v in report['affected_linearizations'].items())+'\n\n'+ '\n\n'.join(f'Paragraph {n}\nBEFORE: {v["before"]}\nAFTER: {v["after"]}' for n,v in report['affected_prose'].items()),encoding='utf-8')
(O/'existing_revisions_preserved.json').write_text(json.dumps(ra,ensure_ascii=False,indent=2),encoding='utf-8')
(O/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k not in ['affected_linearizations','equation_numbers','affected_prose']},ensure_ascii=False,indent=2))
