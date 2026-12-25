"""Export Paper 2 (latest build_manuscript2_journal.py) to a publication-ready Word .docx
using Paper 1's SCHM_Main_Manuscript_Rev2.docx as the exact visual/style template.

Features:
- Clones Paper 1's .docx package (A4 page, 1 in margins, continuous line numbering, centered
  bottom page numbers, Times New Roman 12 pt double-spaced justified body, Heading1/2/3,
  Caption1, FootnoteText/FootnoteReference, Bibliography, embedded fonts & theme).
- Native editable Microsoft Word OMML equations (all display equations + inline math) via
  latex2mathml + Microsoft Office MML2OMML.XSL, with Paper 1's centered equation + right-aligned
  #(SEQ Equation) numbering.
- Renders inline SVGs (Figures 1, 4, 5) and external SVG (Figure 8) to crisp 4x high-DPI PNGs
  via headless Chrome, and embeds all 14 figures + 4 booktabs tables.

Output: paper 2/Paper2_Manuscript.docx
"""
import copy
import html as html_lib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from lxml import etree
from PIL import Image
from latex2mathml.converter import convert as tex_to_mml

HERE = os.path.dirname(os.path.abspath(__file__))
WRITING = os.path.dirname(HERE)
PAPER1_TEMPLATE = r"C:\Users\Victus\Desktop\folder_working\a purdue\aa reasearch\aab paper1\writing\submit\Paper Submit 03\SCHM_Main_Manuscript_Rev2.docx"
MML2OMML_XSL = r"C:\Program Files\Microsoft Office\root\Office16\MML2OMML.XSL"
CHROME_EXE = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
OUT_DOCX = os.path.join(WRITING, "Paper2_Manuscript.docx")
ASSETS_DIR = os.path.join(HERE, "docx_assets")

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
WP_NS = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
PIC_NS = "http://schemas.openxmlformats.org/drawingml/2006/picture"
REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
CT_NS = "http://schemas.openxmlformats.org/package/2006/content-types"

W = f"{{{W_NS}}}"
M = f"{{{M_NS}}}"
R = f"{{{R_NS}}}"
WP = f"{{{WP_NS}}}"
A = f"{{{A_NS}}}"
PIC = f"{{{PIC_NS}}}"

TITLE = "A Stability-Driven Hybrid Simulation Framework for Hysteretic Structural Components"
AUTHORS = [
    ("Mohamed Gomaa", [1, 2]),
    ("Gaurav Chobe", [2]),
    ("Julian D. Calonge", [2]),
    ("Edwin D. Patino", [2]),
    ("Motahareh Mirfarah", [2]),
    ("Johnny W. Condori Uribe", [2]),
    ("Juan Nicolas Villamizar", [2]),
    ("Shirley Dyke", [3]),
    ("Akanshu Sharma", [4]),
]
FOOTNOTES = {
    1: ("2", "Corresponding author (gomaam@purdue.edu)."),
    2: ("3", "Doctoral Candidate, Lyles School of Civil and Construction Engineering, Purdue University, West Lafayette, IN 47907."),
    3: ("4", "Donald and Patricia Coates Professor of Innovation, School of Mechanical Engineering, and Lyles School of Civil and Construction Engineering, Purdue University, West Lafayette, IN 47907."),
    4: ("5", "Professor, Lyles School of Civil and Construction Engineering, Purdue University, West Lafayette, IN 47907."),
}
KEYWORDS = (
    "hybrid simulation; online stability indicator; normalized coprime factor; "
    "adaptive control; structural degradation"
)

XSLT = etree.XSLT(etree.parse(MML2OMML_XSL))


# ------------------------------------------------------------------ LaTeX -> OMML

def preprocess_tex(tex):
    """Normalize LaTeX constructs so latex2mathml -> MML2OMML produces clean Word OMML."""
    t = tex.strip()
    # Replace \operatorname{...} and upright math operators so Word renders roman (not italic)
    t = t.replace(r"\operatorname{arg\,min}", r"\mathrm{arg\,min}")
    t = t.replace(r"\operatorname{median}", r"\mathrm{median}")
    t = t.replace(r"\operatorname{med}", r"\mathrm{med}")
    t = t.replace(r"\operatorname{RMS}", r"\mathrm{RMS}")
    t = t.replace(r"\operatorname{Re}", r"\mathrm{Re}")
    t = re.sub(r"\\(inf|max|min|log|exp)\b", r"\\mathrm{\1}", t)
    # \underset{sub}{base} -> \mathop{base}_{sub} (cleaner in MML2OMML)
    t = re.sub(r"\\underset\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}", r"\\mathop{\2}_{\1}", t)
    # Remove spacing helpers that MML2OMML sometimes renders oddly
    t = t.replace(r"\!", "")
    t = t.replace(r"\qquad", r"\quad\;\;")
    t = t.replace(r"\big(", r"\left(").replace(r"\big)", r"\right)")
    t = t.replace(r"\big[", r"\left[").replace(r"\big]", r"\right]")
    t = t.replace(r"\big|", r"|")
    # Convert \begin{array}{l}...\end{array} to \begin{aligned}...\end{aligned}
    t = t.replace(r"\begin{array}{l}", r"\begin{aligned}").replace(r"\end{array}", r"\end{aligned}")
    return t


def tex_to_omml(tex):
    """Convert LaTeX math string to an <m:oMath> lxml element."""
    cleaned = preprocess_tex(tex)
    mml_str = tex_to_mml(cleaned)
    # Fix latex2mathml quirk where arg min splits awkwardly
    mml_str = mml_str.replace(
        '<mo /><mrow><mi>a</mi><mi>r</mi><mi>g</mi><mspace width="0.167em" /><mi>m</mi><mi>i</mi><mi>n</mi></mrow>',
        "<mo>arg&#x2009;min</mo>",
    )
    # Convert ASCII caret '^' accent in <mover> to combining circumflex so Word renders tight <m:acc> hats
    mml_str = mml_str.replace("<mo>^</mo>", "<mo>&#x0302;</mo>")
    mml_str = mml_str.replace('<mo stretchy="false">^</mo>', '<mo stretchy="false">&#x0302;</mo>')
    mml_doc = etree.fromstring(mml_str.encode("utf-8"))
    omml_doc = XSLT(mml_doc)
    root = copy.deepcopy(omml_doc.getroot())
    # Convert any remaining <m:limUpp> whose limit is '^' or combining circumflex into tight <m:acc>
    for lu in list(root.findall(f".//{M}limUpp")):
        lim = lu.find(f"{M}lim")
        base = lu.find(f"{M}e")
        if lim is not None and base is not None and "".join(lim.itertext()).strip() in ("^", "\u0302", "\u02c6"):
            acc = etree.Element(f"{M}acc")
            acc_pr = etree.SubElement(acc, f"{M}accPr")
            etree.SubElement(acc_pr, f"{M}chr").set(f"{M}val", "\u0302")
            acc.append(base)
            lu.getparent().replace(lu, acc)
    # Ensure Cambria Math font on all math runs so Word renders cleanly at 12 pt
    for mr in root.findall(f".//{M}r"):
        wrpr = mr.find(f"{W}rPr")
        if wrpr is None:
            wrpr = etree.Element(f"{W}rPr")
            # Insert after m:rPr if present, else at index 0
            mrpr = mr.find(f"{M}rPr")
            mr.insert(1 if mrpr is not None else 0, wrpr)
        if wrpr.find(f"{W}rFonts") is None:
            rf = etree.SubElement(wrpr, f"{W}rFonts")
            rf.set(f"{W}ascii", "Cambria Math")
            rf.set(f"{W}hAnsi", "Cambria Math")
        if wrpr.find(f"{W}sz") is None:
            sz = etree.SubElement(wrpr, f"{W}sz")
            sz.set(f"{W}val", "24")
            szc = etree.SubElement(wrpr, f"{W}szCs")
            szc.set(f"{W}val", "24")
    return root


# ------------------------------------------------------------------ SVG -> high-DPI PNG

def render_svg_to_png(svg_markup, out_png, width_px, height_px, scale=4, default_text_px=None):
    """Render an SVG string to a crisp white-background PNG using headless Chrome."""
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    extra_css = f"svg text {{ font-size: {default_text_px}px; }}" if default_text_px else ""
    with tempfile.TemporaryDirectory() as td:
        html_path = os.path.join(td, "fig.html")
        raw_png = os.path.join(td, "raw.png")
        doc = f"""<!doctype html>
<html><head><meta charset="utf-8"><style>
  html, body {{ margin: 0; padding: 0; background: #fff; overflow: hidden; }}
  svg {{ display: block; width: {width_px}px; height: {height_px}px;
         font-family: "Times New Roman", Times, Georgia, serif; }}
  {extra_css}
  svg .it {{ font-style: italic; }}
  svg .sm {{ font-size: 10px; }}
</style></head><body>{svg_markup}</body></html>"""
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(doc)
        cmd = [
            CHROME_EXE,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            f"--force-device-scale-factor={scale}",
            f"--window-size={width_px},{height_px + 20}",
            f"--screenshot={raw_png}",
            "file:///" + html_path.replace("\\", "/"),
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        img = Image.open(raw_png).convert("RGB")
        # Crop to exact SVG bounds (remove any bottom chrome padding)
        img = img.crop((0, 0, width_px * scale, height_px * scale))
        # Light trim of excess white border while keeping 12px margin
        bg = Image.new("RGB", img.size, (255, 255, 255))
        diff = Image.eval(img, lambda x: x)
        bbox = img.convert("L").point(lambda p: 0 if p > 250 else 255).getbbox()
        if bbox:
            pad = 16
            x0 = max(0, bbox[0] - pad)
            y0 = max(0, bbox[1] - pad)
            x1 = min(img.width, bbox[2] + pad)
            y1 = min(img.height, bbox[3] + pad)
            img = img.crop((x0, y0, x1, y1))
        img.save(out_png, dpi=(300, 300))


# ------------------------------------------------------------------ Parse build_manuscript2_journal.py

def load_paper2_ast():
    """Execute build_manuscript2_journal.py in a sandboxed namespace to capture structured blocks
    with exact raw LaTeX equations, resolved citations, and resolved equation numbers."""
    src_path = os.path.join(HERE, "build_manuscript2_journal.py")
    src = open(src_path, encoding="utf-8").read()
    # Stop right after REFS dict (before build/write logic)
    marker = 'body = "\\n".join(parts)'
    cut = src.index(marker)
    # Capture calls to H1, H2, P, E, RAW directly
    items = []
    eq_map = {}

    def _eq(key, tex, word=""):
        n = len(eq_map) + 1
        eq_map[key] = n
        items.append(("EQ", key, n, tex))
        return ""

    def _inline(t):
        return t

    def _trow(cells, tag="td"):
        return json.dumps({"tag": tag, "cells": list(cells)}) + "\n"

    ns = {
        "__file__": src_path,
        "re": re,
        "json": __import__("json"),
        "html": html_lib,
        "os": os,
        "sys": sys,
        "datetime": __import__("datetime"),
        "quote_plus": __import__("urllib.parse", fromlist=["quote_plus"]).quote_plus,
        "convert": lambda x, **kw: x,
    }
    # Execute top helper definitions then override P/H1/H2/E/RAW
    # Simpler: split right at `# ---------------------------------------------------------------- content`
    content_marker = "# ---------------------------------------------------------------- content"
    content_src = src[src.index(content_marker):cut]

    ns.update({
        "parts": [],
        "EQ": eq_map,
        "WORD": {},
        "inline": _inline,
        "trow": _trow,
        "P": lambda t: items.append(("P", t)),
        "H1": lambda num, t, id_: items.append(("H1", num, t, id_)),
        "H2": lambda num, t, id_: items.append(("H2", num, t, id_)),
        "E": _eq,
        "RAW": lambda t: items.append(("RAW", t)),
    })
    exec(content_src, ns)
    refs_dict = ns["REFS"]

    # Trim Appendix A (not part of the main submission manuscript)
    main_items = []
    for it in items:
        if it[0] == "H1" and it[3] == "appA":
            break
        main_items.append(it)

    # First pass: resolve citations in order of appearance and resolve {eq:...}, {n:...}
    cited = []

    def resolve_text(t):
        t = re.sub(r"\{eq:([A-Za-z0-9_]+)\}", lambda m: f"Equation ({eq_map[m.group(1)]})", t)
        t = re.sub(r"\{n:(\w+)\}", lambda m: str(eq_map[m.group(1)]), t)

        def _cite(m):
            keys = m.group(2).split(",")
            for k in keys:
                if k not in cited:
                    cited.append(k)
            nums = "[" + ", ".join(str(cited.index(k) + 1) for k in keys) + "]"
            return (" and ".join(refs_dict[k][0] for k in keys) + " " + nums) if m.group(1) == "t" else nums

        t = re.sub(r"\{cite([tp]):([a-z0-9_,]+)\}", _cite, t)
        return t

    resolved = []
    for it in main_items:
        kind = it[0]
        if kind == "P":
            resolved.append(("P", resolve_text(it[1])))
        elif kind == "H1":
            resolved.append(("H1", it[1], resolve_text(it[2]), it[3]))
        elif kind == "H2":
            resolved.append(("H2", it[1], resolve_text(it[2]), it[3]))
        elif kind == "EQ":
            resolved.append(it)
        elif kind == "RAW":
            resolved.append(("RAW", resolve_text(it[1])))

    ref_list = [(i + 1, k, refs_dict[k][2]) for i, k in enumerate(cited)]
    return resolved, eq_map, ref_list


# ------------------------------------------------------------------ Word XML builders

def make_rPr(font="Times New Roman", sz_pt=12, bold=False, italic=False, superscript=False, subscript=False, color=None):
    rpr = etree.Element(f"{W}rPr")
    rf = etree.SubElement(rpr, f"{W}rFonts")
    rf.set(f"{W}ascii", font)
    rf.set(f"{W}hAnsi", font)
    rf.set(f"{W}cs", font)
    if bold:
        etree.SubElement(rpr, f"{W}b")
        etree.SubElement(rpr, f"{W}bCs")
    if italic:
        etree.SubElement(rpr, f"{W}i")
        etree.SubElement(rpr, f"{W}iCs")
    if color:
        c = etree.SubElement(rpr, f"{W}color")
        c.set(f"{W}val", color)
    sz = etree.SubElement(rpr, f"{W}sz")
    sz.set(f"{W}val", str(int(sz_pt * 2)))
    szc = etree.SubElement(rpr, f"{W}szCs")
    szc.set(f"{W}val", str(int(sz_pt * 2)))
    if superscript:
        va = etree.SubElement(rpr, f"{W}vertAlign")
        va.set(f"{W}val", "superscript")
    elif subscript:
        va = etree.SubElement(rpr, f"{W}vertAlign")
        va.set(f"{W}val", "subscript")
    return rpr


def add_run(p, text, **fmt):
    if not text:
        return
    r = etree.SubElement(p, f"{W}r")
    r.append(make_rPr(**fmt))
    t = etree.SubElement(r, f"{W}t")
    if text[0].isspace() or text[-1].isspace() or "  " in text:
        t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    t.text = text


def append_rich_text(p, text, sz_pt=12, bold=False, italic=False):
    """Append mixed plain text, inline $LaTeX$, <b>, <i>, <sub>, <sup> to paragraph p."""
    # Tokenize by $...$ math first, then inline HTML tags
    tokens = re.split(r"(\$.+?\$)", text)
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith("$") and tok.endswith("$"):
            omml = tex_to_omml(tok[1:-1])
            # Match font size if table/caption smaller than 12pt
            if sz_pt != 12:
                for sz_el in omml.findall(f".//{W}sz") + omml.findall(f".//{W}szCs"):
                    sz_el.set(f"{W}val", str(int(sz_pt * 2)))
            p.append(omml)
        else:
            _append_html_inline(p, tok, sz_pt=sz_pt, bold=bold, italic=italic)


def _append_html_inline(p, s, sz_pt=12, bold=False, italic=False, sub=False, sup=False):
    # Parse simple inline tags <b>, <i>, <sub>, <sup>, <br>
    tag_re = re.compile(r"<(/?)(b|i|sub|sup)\b[^>]*>|<br\s*/?>", re.I)
    pos = 0
    b, it, sb, sp = bold, italic, sub, sup
    for m in tag_re.finditer(s):
        if m.start() > pos:
            chunk = html_lib.unescape(s[pos:m.start()])
            add_run(p, chunk, sz_pt=sz_pt, bold=b, italic=it, subscript=sb, superscript=sp)
        if m.group(0).lower().startswith("<br"):
            r = etree.SubElement(p, f"{W}r")
            etree.SubElement(r, f"{W}br")
        else:
            closing = m.group(1) == "/"
            tag = m.group(2).lower()
            if tag == "b":
                b = bold if closing else True
            elif tag == "i":
                it = italic if closing else True
            elif tag == "sub":
                sb = sub if closing else True
            elif tag == "sup":
                sp = sup if closing else True
        pos = m.end()
    if pos < len(s):
        chunk = html_lib.unescape(s[pos:])
        add_run(p, chunk, sz_pt=sz_pt, bold=b, italic=it, subscript=sb, superscript=sp)


def make_body_p(text, line=480, first_line=360, after=120, before=0, jc="both", sz_pt=12):
    p = etree.Element(f"{W}p")
    ppr = etree.SubElement(p, f"{W}pPr")
    sp = etree.SubElement(ppr, f"{W}spacing")
    if before:
        sp.set(f"{W}before", str(before))
    sp.set(f"{W}after", str(after))
    sp.set(f"{W}line", str(line))
    sp.set(f"{W}lineRule", "auto")
    if first_line:
        ind = etree.SubElement(ppr, f"{W}ind")
        ind.set(f"{W}firstLine", str(first_line))
    j = etree.SubElement(ppr, f"{W}jc")
    j.set(f"{W}val", jc)
    append_rich_text(p, text, sz_pt=sz_pt)
    return p


def make_heading(level, text):
    p = etree.Element(f"{W}p")
    ppr = etree.SubElement(p, f"{W}pPr")
    ps = etree.SubElement(ppr, f"{W}pStyle")
    ps.set(f"{W}val", f"Heading{level}")
    etree.SubElement(ppr, f"{W}keepNext")
    etree.SubElement(ppr, f"{W}keepLines")
    sp = etree.SubElement(ppr, f"{W}spacing")
    sp.set(f"{W}before", "360" if level == 1 else ("240" if level == 2 else "180"))
    sp.set(f"{W}after", "120" if level == 1 else "80")
    sp.set(f"{W}line", "240")
    sp.set(f"{W}lineRule", "auto")
    sz_pt = 14 if level == 1 else 12
    color = "434343" if level == 3 else None
    # Allow inline math in headings (e.g. 3.1.1 Direct identification branch, $b_{id}$)
    tokens = re.split(r"(\$.+?\$)", text)
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith("$") and tok.endswith("$"):
            omml = tex_to_omml(tok[1:-1])
            p.append(omml)
        else:
            add_run(p, tok, sz_pt=sz_pt, bold=True, color=color)
    return p


def make_equation_p(eq_num, tex):
    """Display equation in Paper 1's exact style: centered OMML with right-aligned #(SEQ Equation)."""
    p = etree.Element(f"{W}p")
    ppr = etree.SubElement(p, f"{W}pPr")
    sp = etree.SubElement(ppr, f"{W}spacing")
    sp.set(f"{W}before", "180")
    sp.set(f"{W}after", "180")
    sp.set(f"{W}line", "240")
    sp.set(f"{W}lineRule", "auto")
    j = etree.SubElement(ppr, f"{W}jc")
    j.set(f"{W}val", "both")

    omath_para = etree.SubElement(p, f"{M}oMathPara")
    ompp = etree.SubElement(omath_para, f"{M}oMathParaPr")
    mjc = etree.SubElement(ompp, f"{M}jc")
    mjc.set(f"{M}val", "center")

    omath = etree.SubElement(omath_para, f"{M}oMath")
    eq_arr = etree.SubElement(omath, f"{M}eqArr")
    eq_arr_pr = etree.SubElement(eq_arr, f"{M}eqArrPr")
    md = etree.SubElement(eq_arr_pr, f"{M}maxDist")
    md.set(f"{M}val", "1")
    e_el = etree.SubElement(eq_arr, f"{M}e")

    inner = tex_to_omml(tex)
    for child in list(inner):
        e_el.append(child)

    # Word's native right-aligned equation number: `#` followed by `(SEQ Equation)` inside m:d
    mr_hash = etree.SubElement(e_el, f"{M}r")
    mrpr_h = etree.SubElement(mr_hash, f"{M}rPr")
    sty_h = etree.SubElement(mrpr_h, f"{M}sty")
    sty_h.set(f"{M}val", "p")
    mr_hash.append(make_rPr(font="Cambria Math", sz_pt=12))
    mt_h = etree.SubElement(mr_hash, f"{M}t")
    mt_h.text = "#"

    md_el = etree.SubElement(e_el, f"{M}d")
    md_e = etree.SubElement(md_el, f"{M}e")
    # SEQ Equation field inside parentheses (must use <m:r> inside <m:d><m:e>, matching Paper 1)
    r_beg = etree.SubElement(md_e, f"{M}r")
    r_beg.append(make_rPr(font="Cambria Math", sz_pt=12))
    etree.SubElement(r_beg, f"{W}fldChar").set(f"{W}fldCharType", "begin")

    mr_instr = etree.SubElement(md_e, f"{M}r")
    mrpr_i = etree.SubElement(mr_instr, f"{M}rPr")
    etree.SubElement(mrpr_i, f"{M}sty").set(f"{M}val", "p")
    mr_instr.append(make_rPr(font="Cambria Math", sz_pt=12))
    it = etree.SubElement(mr_instr, f"{M}t")
    it.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    it.text = r" SEQ Equation \* ARABIC \* MERGEFORMAT "

    r_sep = etree.SubElement(md_e, f"{M}r")
    r_sep.append(make_rPr(font="Cambria Math", sz_pt=12))
    etree.SubElement(r_sep, f"{W}fldChar").set(f"{W}fldCharType", "separate")

    mr_num = etree.SubElement(md_e, f"{M}r")
    mrpr_n = etree.SubElement(mr_num, f"{M}rPr")
    etree.SubElement(mrpr_n, f"{M}sty").set(f"{M}val", "p")
    mr_num.append(make_rPr(font="Cambria Math", sz_pt=12))
    nt = etree.SubElement(mr_num, f"{M}t")
    nt.text = str(eq_num)

    r_end = etree.SubElement(md_e, f"{M}r")
    r_end.append(make_rPr(font="Cambria Math", sz_pt=12))
    etree.SubElement(r_end, f"{W}fldChar").set(f"{W}fldCharType", "end")
    return p


def make_caption_p(html_caption, keep_next=False):
    p = etree.Element(f"{W}p")
    ppr = etree.SubElement(p, f"{W}pPr")
    ps = etree.SubElement(ppr, f"{W}pStyle")
    ps.set(f"{W}val", "Caption1")
    if keep_next:
        etree.SubElement(ppr, f"{W}keepNext")
    sp = etree.SubElement(ppr, f"{W}spacing")
    sp.set(f"{W}before", "120")
    sp.set(f"{W}after", "160" if not keep_next else "80")
    sp.set(f"{W}line", "240")
    sp.set(f"{W}lineRule", "auto")
    j = etree.SubElement(ppr, f"{W}jc")
    j.set(f"{W}val", "center")
    append_rich_text(p, html_caption, sz_pt=11)
    return p


def make_image_p(rid, cx_emu, cy_emu, docpr_id, name):
    p = etree.Element(f"{W}p")
    ppr = etree.SubElement(p, f"{W}pPr")
    etree.SubElement(ppr, f"{W}keepNext")
    sp = etree.SubElement(ppr, f"{W}spacing")
    sp.set(f"{W}before", "180")
    sp.set(f"{W}after", "60")
    sp.set(f"{W}line", "240")
    sp.set(f"{W}lineRule", "auto")
    j = etree.SubElement(ppr, f"{W}jc")
    j.set(f"{W}val", "center")

    r = etree.SubElement(p, f"{W}r")
    drawing = etree.SubElement(r, f"{W}drawing")
    inline = etree.SubElement(drawing, f"{WP}inline", distT="0", distB="0", distL="0", distR="0")
    etree.SubElement(inline, f"{WP}extent", cx=str(cx_emu), cy=str(cy_emu))
    etree.SubElement(inline, f"{WP}effectExtent", l="0", t="0", r="0", b="0")
    etree.SubElement(inline, f"{WP}docPr", id=str(docpr_id), name=name)
    cnv = etree.SubElement(inline, f"{WP}cNvGraphicFramePr")
    etree.SubElement(cnv, f"{A}graphicFrameLocks", noChangeAspect="1")
    graphic = etree.SubElement(inline, f"{A}graphic")
    gd = etree.SubElement(graphic, f"{A}graphicData", uri="http://schemas.openxmlformats.org/drawingml/2006/picture")
    pic = etree.SubElement(gd, f"{PIC}pic")
    nv = etree.SubElement(pic, f"{PIC}nvPicPr")
    etree.SubElement(nv, f"{PIC}cNvPr", id=str(docpr_id), name=name)
    etree.SubElement(nv, f"{PIC}cNvPicPr")
    bf = etree.SubElement(pic, f"{PIC}blipFill")
    blip = etree.SubElement(bf, f"{A}blip")
    blip.set(f"{R}embed", rid)
    stretch = etree.SubElement(bf, f"{A}stretch")
    etree.SubElement(stretch, f"{A}fillRect")
    sppr = etree.SubElement(pic, f"{PIC}spPr")
    xfrm = etree.SubElement(sppr, f"{A}xfrm")
    etree.SubElement(xfrm, f"{A}off", x="0", y="0")
    etree.SubElement(xfrm, f"{A}ext", cx=str(cx_emu), cy=str(cy_emu))
    prst = etree.SubElement(sppr, f"{A}prstGeom", prst="rect")
    etree.SubElement(prst, f"{A}avLst")
    return p


def make_booktabs_table(headers, rows, col_widths_dxa):
    """Build a Paper 1 booktabs table (1.5pt top, 0.75pt under header, 1.5pt bottom, no vertical lines)."""
    tbl = etree.Element(f"{W}tbl")
    tblPr = etree.SubElement(tbl, f"{W}tblPr")
    tw = etree.SubElement(tblPr, f"{W}tblW")
    tw.set(f"{W}w", str(sum(col_widths_dxa)))
    tw.set(f"{W}type", "dxa")
    jc = etree.SubElement(tblPr, f"{W}jc")
    jc.set(f"{W}val", "center")
    tlook = etree.SubElement(tblPr, f"{W}tblLook")
    tlook.set(f"{W}val", "04A0")

    grid = etree.SubElement(tbl, f"{W}tblGrid")
    for w in col_widths_dxa:
        gc = etree.SubElement(grid, f"{W}gridCol")
        gc.set(f"{W}w", str(w))

    all_rows = [(True, headers)] + [(False, r) for r in rows]
    for ridx, (is_hdr, cells) in enumerate(all_rows):
        is_last = ridx == len(all_rows) - 1
        tr = etree.SubElement(tbl, f"{W}tr")
        trPr = etree.SubElement(tr, f"{W}trPr")
        etree.SubElement(trPr, f"{W}cantSplit")
        if is_hdr:
            etree.SubElement(trPr, f"{W}tblHeader")
        for cidx, cell_text in enumerate(cells):
            tc = etree.SubElement(tr, f"{W}tc")
            tcPr = etree.SubElement(tc, f"{W}tcPr")
            tcw = etree.SubElement(tcPr, f"{W}tcW")
            tcw.set(f"{W}w", str(col_widths_dxa[cidx]))
            tcw.set(f"{W}type", "dxa")

            if is_hdr or is_last:
                bdr = etree.SubElement(tcPr, f"{W}tcBorders")
                if is_hdr:
                    top = etree.SubElement(bdr, f"{W}top")
                    top.set(f"{W}val", "single")
                    top.set(f"{W}sz", "12")
                    top.set(f"{W}space", "0")
                    top.set(f"{W}color", "000000")
                    bot = etree.SubElement(bdr, f"{W}bottom")
                    bot.set(f"{W}val", "single")
                    bot.set(f"{W}sz", "6")
                    bot.set(f"{W}space", "0")
                    bot.set(f"{W}color", "000000")
                if is_last:
                    bot = etree.SubElement(bdr, f"{W}bottom")
                    bot.set(f"{W}val", "single")
                    bot.set(f"{W}sz", "12")
                    bot.set(f"{W}space", "0")
                    bot.set(f"{W}color", "000000")

            mar = etree.SubElement(tcPr, f"{W}tcMar")
            for side, val in (("top", "35"), ("bottom", "35"), ("left", "80"), ("right", "80")):
                m = etree.SubElement(mar, f"{W}{side}")
                m.set(f"{W}w", val)
                m.set(f"{W}type", "dxa")
            va = etree.SubElement(tcPr, f"{W}vAlign")
            va.set(f"{W}val", "center")

            p = etree.SubElement(tc, f"{W}p")
            ppr = etree.SubElement(p, f"{W}pPr")
            sp = etree.SubElement(ppr, f"{W}spacing")
            sp.set(f"{W}before", "0")
            sp.set(f"{W}after", "0")
            sp.set(f"{W}line", "240")
            sp.set(f"{W}lineRule", "auto")
            # Left-align wide text descriptions, center narrow symbols/numbers
            align = "left" if (cidx == len(cells) - 1 and col_widths_dxa[cidx] >= 3500) or (len(cells) == 4 and cidx == 1 and col_widths_dxa[cidx] >= 3000) else "center"
            if len(cells) == 4 and cidx == 3 and col_widths_dxa[cidx] >= 2500:
                align = "left"
            pj = etree.SubElement(ppr, f"{W}jc")
            pj.set(f"{W}val", align)
            append_rich_text(p, cell_text, sz_pt=10.5, bold=is_hdr)
    return tbl


def make_footnotes_xml(orig_footnotes_bytes):
    """Keep Word's separator/continuationSeparator/continuationNotice footnotes (-1, 0, 1) and replace author footnotes (2..5)."""
    root = etree.fromstring(orig_footnotes_bytes)
    for fn in list(root):
        if fn.get(f"{W}id") not in ("-1", "0", "1"):
            root.remove(fn)

    for num, (fid, text) in FOOTNOTES.items():
        fn = etree.SubElement(root, f"{W}footnote")
        fn.set(f"{W}id", fid)
        p = etree.SubElement(fn, f"{W}p")
        ppr = etree.SubElement(p, f"{W}pPr")
        ps = etree.SubElement(ppr, f"{W}pStyle")
        ps.set(f"{W}val", "FootnoteText")
        r_ref = etree.SubElement(p, f"{W}r")
        rpr = etree.SubElement(r_ref, f"{W}rPr")
        rs = etree.SubElement(rpr, f"{W}rStyle")
        rs.set(f"{W}val", "FootnoteReference")
        etree.SubElement(r_ref, f"{W}footnoteRef")
        add_run(p, " " + text, sz_pt=10)
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone="yes")


def make_authors_p():
    p = etree.Element(f"{W}p")
    ppr = etree.SubElement(p, f"{W}pPr")
    sp = etree.SubElement(ppr, f"{W}spacing")
    sp.set(f"{W}before", "60")
    sp.set(f"{W}after", "200")
    sp.set(f"{W}line", "276")
    sp.set(f"{W}lineRule", "auto")
    etree.SubElement(ppr, f"{W}jc").set(f"{W}val", "center")

    emitted_fn = set()
    for idx, (name, fns) in enumerate(AUTHORS):
        if idx > 0:
            add_run(p, ", ", sz_pt=12)
        add_run(p, name, sz_pt=12)
        for fi, fn_num in enumerate(fns):
            if fi > 0:
                add_run(p, ",", sz_pt=12, superscript=True)
            if fn_num not in emitted_fn:
                emitted_fn.add(fn_num)
                r = etree.SubElement(p, f"{W}r")
                rpr = etree.SubElement(r, f"{W}rPr")
                etree.SubElement(rpr, f"{W}rStyle").set(f"{W}val", "FootnoteReference")
                fnref = etree.SubElement(r, f"{W}footnoteReference")
                fnref.set(f"{W}id", FOOTNOTES[fn_num][0])
            else:
                add_run(p, str(fn_num), sz_pt=12, superscript=True)
    return p


def make_ref_p(num, ref_html):
    p = etree.Element(f"{W}p")
    ppr = etree.SubElement(p, f"{W}pPr")
    etree.SubElement(ppr, f"{W}pStyle").set(f"{W}val", "Bibliography")
    sp = etree.SubElement(ppr, f"{W}spacing")
    sp.set(f"{W}before", "0")
    sp.set(f"{W}after", "80")
    sp.set(f"{W}line", "240")
    sp.set(f"{W}lineRule", "auto")
    ind = etree.SubElement(ppr, f"{W}ind")
    ind.set(f"{W}left", "540")
    ind.set(f"{W}hanging", "540")
    tabs = etree.SubElement(ppr, f"{W}tabs")
    tab = etree.SubElement(tabs, f"{W}tab")
    tab.set(f"{W}val", "left")
    tab.set(f"{W}pos", "540")
    etree.SubElement(ppr, f"{W}jc").set(f"{W}val", "both")

    add_run(p, f"[{num}]", sz_pt=11)
    r_tab = etree.SubElement(p, f"{W}r")
    etree.SubElement(r_tab, f"{W}tab")
    append_rich_text(p, ref_html, sz_pt=11)
    return p


# ------------------------------------------------------------------ Main export

def main():
    os.makedirs(ASSETS_DIR, exist_ok=True)
    items, eq_map, ref_list = load_paper2_ast()
    print(f"Loaded {len(items)} items, {len(eq_map)} equations, {len(ref_list)} references.")

    # Open Paper 1 template zip to grab base document, rels, footnotes, and portrait sectPr
    with zipfile.ZipFile(PAPER1_TEMPLATE, "r") as zin:
        doc_root = etree.fromstring(zin.read("word/document.xml"))
        rels_root = etree.fromstring(zin.read("word/_rels/document.xml.rels"))
        ct_root = etree.fromstring(zin.read("[Content_Types].xml"))
        orig_footnotes = zin.read("word/footnotes.xml")

        # Use Paper 1's portrait sectPr (A4, 1 in margins, continuous line numbers, centered footer)
        orig_body = doc_root.find(f"{W}body")
        sect_prs = orig_body.findall(f".//{W}sectPr")
        # sectPr #0 has footerReference rId12 + pgNumType start=1 + lnNumType continuous + A4 portrait
        base_sectPr = copy.deepcopy(sect_prs[0])
        # OOXML w:start is 0-based (0 displays as line 1)
        ln_el = base_sectPr.find(f"{W}lnNumType")
        if ln_el is not None:
            ln_el.set(f"{W}start", "0")
        # Clear body
        for ch in list(orig_body):
            orig_body.remove(ch)

        # Strip old image relationships from document.xml.rels (keep styles, footnotes, footer1, header1, theme, etc.)
        kept_rels = []
        used_rids = set()
        for rel in list(rels_root):
            rtype = rel.get("Type", "")
            target = rel.get("Target", "")
            if rtype.endswith("/image") or rtype.endswith("/hyperlink"):
                rels_root.remove(rel)
            else:
                kept_rels.append(rel)
                used_rids.add(rel.get("Id"))

        # Ensure png and jpg/jpeg defaults exist in [Content_Types].xml
        existing_exts = {el.get("Extension", "").lower() for el in ct_root.findall(f"{{{CT_NS}}}Default")}
        for ext, ctype in [("png", "image/png"), ("jpg", "image/jpeg"), ("jpeg", "image/jpeg")]:
            if ext not in existing_exts:
                d = etree.SubElement(ct_root, f"{{{CT_NS}}}Default")
                d.set("Extension", ext)
                d.set("ContentType", ctype)

        # Image registration helper
        media_files = {}  # archive path -> bytes
        img_counter = 0
        rid_counter = 200

        def register_image(img_path, width_in):
            nonlocal img_counter, rid_counter
            img_counter += 1
            rid_counter += 1
            ext = os.path.splitext(img_path)[1].lower().lstrip(".")
            if ext == "jpeg":
                ext = "jpg"
            arc_name = f"word/media/p2_fig_{img_counter:02d}.{ext}"
            rid = f"rId{rid_counter}"
            with open(img_path, "rb") as f:
                media_files[arc_name] = f.read()
            rel = etree.SubElement(rels_root, f"{{{REL_NS}}}Relationship")
            rel.set("Id", rid)
            rel.set("Type", "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image")
            rel.set("Target", f"media/p2_fig_{img_counter:02d}.{ext}")
            im = Image.open(img_path)
            w_px, h_px = im.size
            cx = int(width_in * 914400)
            cy = int(cx * (h_px / w_px))
            return rid, cx, cy, img_counter

        # ---- Build front matter ----
        p_title = etree.Element(f"{W}p")
        ppr = etree.SubElement(p_title, f"{W}pPr")
        etree.SubElement(ppr, f"{W}pStyle").set(f"{W}val", "Title")
        etree.SubElement(ppr, f"{W}jc").set(f"{W}val", "center")
        sp = etree.SubElement(ppr, f"{W}spacing")
        sp.set(f"{W}before", "0")
        sp.set(f"{W}after", "180")
        sp.set(f"{W}line", "240")
        sp.set(f"{W}lineRule", "auto")
        add_run(p_title, TITLE, sz_pt=16, bold=True)
        orig_body.append(p_title)
        orig_body.append(make_authors_p())

        # ---- Build body from Paper 2 AST ----
        in_abstract = False
        figure_widths = {
            "fig_loop": 5.4,
            "fig_setup": 3.8,
            "fig_ol": 5.0,
            "fig1": 5.8,
            "fig2": 6.0,
            "fig_cal_fixed": 6.2,
            "fig_cal_adapt": 6.2,
            "fig_hs_sub": 6.2,
            "fig_hs_unstable": 5.8,
            "fig_hs_completed": 5.8,
            "fig_hs_completed_zoom": 5.8,
            "fig_hs_hyst": 3.8,
            "fig_boucwen_fit": 3.8,
            "fig_hs_reference": 6.1,
        }
        table_col_widths = {
            "tab1": [1200, 1400, 6200],
            "tab_cases": [900, 2100, 3100, 2300],
            "tab_bw_parameters": [1400, 1600, 1400, 4200],
            "tab_comparison_metrics": [1300, 4700, 1400, 1200],
        }

        for idx, it in enumerate(items):
            kind = it[0]
            if kind == "RAW" and '<h1 id="abstract">' in it[1]:
                orig_body.append(make_heading(1, "Abstract"))
                in_abstract = True
            elif kind == "H1":
                if in_abstract:
                    # Insert Keywords right after Abstract (Paper 1 style)
                    p_kw = etree.Element(f"{W}p")
                    ppr = etree.SubElement(p_kw, f"{W}pPr")
                    sp = etree.SubElement(ppr, f"{W}spacing")
                    sp.set(f"{W}before", "120")
                    sp.set(f"{W}after", "240")
                    sp.set(f"{W}line", "240")
                    sp.set(f"{W}lineRule", "auto")
                    etree.SubElement(ppr, f"{W}ind").set(f"{W}firstLine", "360")
                    etree.SubElement(ppr, f"{W}jc").set(f"{W}val", "both")
                    add_run(p_kw, "Keywords: ", sz_pt=12, bold=True)
                    add_run(p_kw, KEYWORDS, sz_pt=12)
                    orig_body.append(p_kw)
                    in_abstract = False
                _, num, text, _id = it
                orig_body.append(make_heading(1, f"{num}. {text}" if num else text))
            elif kind == "H2":
                _, num, text, _id = it
                lvl = 3 if num.count(".") >= 2 else 2
                orig_body.append(make_heading(lvl, f"{num} {text}" if num else text))
            elif kind == "P":
                if in_abstract:
                    orig_body.append(make_body_p(it[1], line=240, first_line=360, after=120))
                else:
                    orig_body.append(make_body_p(it[1], line=480, first_line=360, after=120))
            elif kind == "EQ":
                _, key, num, tex = it
                orig_body.append(make_equation_p(num, tex))
            elif kind == "RAW":
                raw = it[1]
                # Lead paragraph in Section 3
                if raw.startswith('<p class="lead">'):
                    inner = re.sub(r'^<p class="lead">|</p>$', "", raw)
                    orig_body.append(make_body_p(inner, line=480, first_line=360, after=120))
                # Numbered list in Section 1.2
                elif raw.startswith("<ol>"):
                    lis = re.findall(r"<li>(.*?)</li>", raw, re.S)
                    for li_idx, li_txt in enumerate(lis, 1):
                        p = etree.Element(f"{W}p")
                        ppr = etree.SubElement(p, f"{W}pPr")
                        sp = etree.SubElement(ppr, f"{W}spacing")
                        sp.set(f"{W}after", "120")
                        sp.set(f"{W}line", "480")
                        sp.set(f"{W}lineRule", "auto")
                        ind = etree.SubElement(ppr, f"{W}ind")
                        ind.set(f"{W}left", "540")
                        ind.set(f"{W}hanging", "360")
                        etree.SubElement(ppr, f"{W}jc").set(f"{W}val", "both")
                        add_run(p, f"{li_idx}. ", sz_pt=12, bold=True)
                        append_rich_text(p, li_txt, sz_pt=12)
                        orig_body.append(p)
                # Table figure
                elif raw.startswith('<figure class="table"'):
                    tid = re.search(r'id="([^"]+)"', raw).group(1)
                    cap = re.search(r"<figcaption>(.*?)</figcaption>", raw, re.S).group(1)
                    orig_body.append(make_caption_p(cap, keep_next=True))
                    # Extract JSON rows emitted by our sandboxed trow()
                    row_objs = [__import__("json").loads(line) for line in re.findall(r'\{[^\n]+\}', raw)]
                    headers = row_objs[0]["cells"]
                    data_rows = [r["cells"] for r in row_objs[1:]]
                    widths = table_col_widths.get(tid, [int(8800 / len(headers))] * len(headers))
                    orig_body.append(make_booktabs_table(headers, data_rows, widths))
                    # Small spacing paragraph after table
                    sp_p = etree.Element(f"{W}p")
                    sp_ppr = etree.SubElement(sp_p, f"{W}pPr")
                    sp_sp = etree.SubElement(sp_ppr, f"{W}spacing")
                    sp_sp.set(f"{W}before", "0")
                    sp_sp.set(f"{W}after", "120")
                    sp_sp.set(f"{W}line", "240")
                    orig_body.append(sp_p)
                # SVG or Image figure
                elif raw.startswith("<figure"):
                    fid = re.search(r'id="([^"]+)"', raw).group(1)
                    cap = re.search(r"<figcaption>(.*?)</figcaption>", raw, re.S).group(1)
                    w_in = figure_widths.get(fid, 5.8)
                    if "<svg" in raw:
                        svg_m = re.search(r"<svg.*?</svg>", raw, re.S)
                        svg_str = svg_m.group(0)
                        vb = re.search(r'viewBox="0 0 (\d+(?:\.\d+)?) (\d+(?:\.\d+)?)"', svg_str)
                        vw, vh = int(float(vb.group(1))), int(float(vb.group(2)))
                        out_png = os.path.join(ASSETS_DIR, f"{fid}.png")
                        render_svg_to_png(svg_str, out_png, vw, vh, scale=4, default_text_px=11 if fid == "fig1" else None)
                        img_path = out_png
                    else:
                        src_rel = re.search(r'src="([^"]+)"', raw).group(1)
                        full_src = os.path.join(WRITING, src_rel.replace("/", os.sep))
                        if full_src.lower().endswith(".svg"):
                            svg_str = open(full_src, encoding="utf-8").read()
                            vb = re.search(r'viewBox="0 0 (\d+(?:\.\d+)?) (\d+(?:\.\d+)?)"', svg_str)
                            vw, vh = int(float(vb.group(1))), int(float(vb.group(2)))
                            out_png = os.path.join(ASSETS_DIR, f"{fid}.png")
                            render_svg_to_png(svg_str, out_png, vw, vh, scale=3)
                            img_path = out_png
                        else:
                            img_path = full_src
                    rid, cx, cy, docpr_id = register_image(img_path, w_in)
                    orig_body.append(make_image_p(rid, cx, cy, docpr_id, f"Figure_{fid}"))
                    orig_body.append(make_caption_p(cap, keep_next=False))

        # ---- Back matter (matching Paper 1's headings) ----
        orig_body.append(make_heading(1, "Data Availability Statement"))
        orig_body.append(
            make_body_p(
                "The experimental and numerical data that support the findings of this study are available from the corresponding author upon reasonable request.",
                line=480,
                first_line=360,
                after=120,
            )
        )
        orig_body.append(make_heading(1, "Conflicts of Interest"))
        orig_body.append(
            make_body_p("The authors declare no conflicts of interest.", line=480, first_line=360, after=120)
        )
        orig_body.append(make_heading(1, "Funding"))
        orig_body.append(
            make_body_p(
                "This work was supported by the U.S. National Science Foundation (NSF), Cyber-Physical Systems (CPS) program (Award No. CNS-2229136).",
                line=480,
                first_line=360,
                after=120,
            )
        )

        # ---- References ----
        orig_body.append(make_heading(1, "References"))
        for num, _key, ref_html in ref_list:
            orig_body.append(make_ref_p(num, ref_html))

        # Append portrait sectPr at end of body
        orig_body.append(base_sectPr)

        # Write new .docx package
        new_doc_bytes = etree.tostring(doc_root, xml_declaration=True, encoding="UTF-8", standalone="yes")
        new_rels_bytes = etree.tostring(rels_root, xml_declaration=True, encoding="UTF-8", standalone="yes")
        new_ct_bytes = etree.tostring(ct_root, xml_declaration=True, encoding="UTF-8", standalone="yes")
        new_fn_bytes = make_footnotes_xml(orig_footnotes)

        with zipfile.ZipFile(OUT_DOCX, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                name = item.filename
                if name.startswith("word/media/"):
                    continue  # drop Paper 1 images
                if name == "word/document.xml":
                    zout.writestr(name, new_doc_bytes)
                elif name == "word/_rels/document.xml.rels":
                    zout.writestr(name, new_rels_bytes)
                elif name == "[Content_Types].xml":
                    zout.writestr(name, new_ct_bytes)
                elif name == "word/footnotes.xml":
                    zout.writestr(name, new_fn_bytes)
                else:
                    zout.writestr(name, zin.read(name))
            for arc_name, data in media_files.items():
                zout.writestr(arc_name, data)

    print(f"Wrote {OUT_DOCX} ({os.path.getsize(OUT_DOCX):,} bytes) with {img_counter} embedded figures.")


if __name__ == "__main__":
    main()
