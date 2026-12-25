"""Isolate every equation-number '#' in its own OMML run whose style differs from the run before it,
so Word cannot merge them back on save. Untracked, touches nothing else."""
import sys, zipfile, copy, shutil
sys.stdout.reconfigure(encoding="utf-8")
from lxml import etree
M = '{http://schemas.openxmlformats.org/officeDocument/2006/math}'
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
src, dst = sys.argv[1], sys.argv[2]
z = zipfile.ZipFile(src)
x = etree.fromstring(z.read('word/document.xml'))

def run_of(t):
    r = t.getparent()
    while r.tag != M + 'r': r = r.getparent()
    return r

def sty(r):
    s = r.find(M + 'rPr/' + M + 'sty')
    return s.get(M + 'val') if s is not None else 'i'   # OMML default is italic

def set_sty(r, v):
    rp = r.find(M + 'rPr')
    if rp is None:
        rp = etree.Element(M + 'rPr'); r.insert(0, rp)
    s = rp.find(M + 'sty')
    if s is None: s = etree.SubElement(rp, M + 'sty')
    s.set(M + 'val', v)

split = restyled = 0
for t in [t for t in x.iter(M + 't') if t.text and '#' in t.text]:
    r = run_of(t)
    if t.text != '#':                       # 'x#' -> 'x' + '#'
        pre, post = t.text.split('#')
        assert post == '', t.text
        new = copy.deepcopy(r); r.addnext(new)
        t.text = pre
        if pre != pre.strip(): t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
        nt = [e for e in new.iter(M + 't')][0]; nt.text = '#'
        nt.attrib.pop('{http://www.w3.org/XML/1998/namespace}space', None)
        r = new; split += 1
    # bold-italic '#' (invisible marker) differs from any neighbouring text run, so Word keeps it separate,
    # also after Accept All removes a tracked run in between
    if sty(r) != 'bi': set_sty(r, 'bi'); restyled += 1
    prevs = [p for p in r.itersiblings(preceding=True) if p.tag == M + 'r'][:2]
    if any(sty(p) == 'bi' for p in prevs): print('WARNING bi neighbour', repr(t.text))

shutil.copy(src, dst)
with zipfile.ZipFile(src) as zi, zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as zo:
    for it in zi.infolist():
        data = zi.read(it.filename)
        if it.filename == 'word/document.xml':
            data = etree.tostring(x, xml_declaration=True, encoding='UTF-8', standalone=True)
        zo.writestr(it, data)
print('split', split, 'restyled', restyled)
