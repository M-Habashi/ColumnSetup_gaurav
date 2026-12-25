import sys,re
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0,'.')
from lin import *
from lxml import etree
eb,pb=para_eqs('before.docx'); ec,pc=para_eqs('current.docx')
print(len(pb),len(pc))
# paragraphs other than 187,188 identical?
diff=[i for i,(a,b) in enumerate(zip(pb,pc)) if etree.tostring(a)!=etree.tostring(b)]
print('differing paragraphs',diff)
# whole doc with those paragraphs blanked
import zipfile
def blank(path):
    x=zipfile.ZipFile(path).read('word/document.xml'); r=etree.fromstring(x)
    ps=list(r.iter(q(W,'p')))
    for i in (187,188):
        for ch in list(ps[i]): ps[i].remove(ch)
        ps[i].attrib.clear()
    return etree.tostring(r)
print('blanked docs equal:',blank('before.docx')==blank('current.docx'))
for i in (187,188):
    print('\n######## BEFORE pi',i); print(etree.tostring(pb[i],encoding='unicode'))
    print('\n######## CURRENT pi',i); print(etree.tostring(pc[i],encoding='unicode'))
