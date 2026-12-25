# Cosmetic equation repair verification

Changed 30 of 508 body paragraphs. Indices are zero-based, following opus55_work/lin.py.

| Paragraph index | Equation | Repairs |
|---|---|---|
| 38 | 5 | R1: isolated # |
| 42 | 7 | R1: isolated # |
| 93 | 19 | R1: isolated # |
| 97 | 21 | R1: isolated # |
| 102 | 23 | R1: isolated # |
| 104 | 24 | R1: isolated # |
| 107 | 25 | R1: isolated # |
| 109 | 26 | R1: isolated # |
| 114 | 28 | R1: isolated # |
| 144 | 32 | R2: isolated # and m:d number wrapper |
| 146 | 33 | R2: isolated # and m:d number wrapper |
| 148 | 34 | R2: isolated # and m:d number wrapper |
| 150 | 35 | R2: isolated # and m:d number wrapper; EN DASH -> MINUS SIGN |
| 152 | 36 | R2: isolated # and m:d number wrapper |
| 175 | 43 | R1: isolated #; Wrapped display math in oMathPara |
| 181 | 46 | R1: isolated # |
| 187 | 49 | R1: isolated #; Restored BEFORE OMML SEQ/eqArr structure; removed Codex formatting revision |
| 188 | 50 | R1: isolated #; Restored BEFORE OMML SEQ/eqArr structure; removed Codex formatting revision; Wrapped display math in oMathPara; copied Eq49 pPr |
| 190 | 51 | Wrapped display math in oMathPara |
| 210 | 64 | R1: isolated # |
| 215 | 66 | R1: isolated # |
| 230 | 68 | R1: isolated # |
| 240 | 71 | Wrapped display math in oMathPara |
| 248 | 72 | R1: isolated # |
| 254 | 74 | R1: isolated # |
| 256 | 75 | R1: isolated # |
| 257 | 76 | R1: isolated # |
| 268 | 79 | R1: isolated # |
| 272 | 81 | Native italic x_m and four x_r^(k) scripts |
| 273 | 82 | R1: isolated # |

BEFORE revisions: 62; CURRENT: 64; FIXED: 62. Raw XML bytes and serialized XML match BEFORE for every revision. Codex elements in FIXED: 0.
Unchanged ZIP members: 49 of 50; only word/document.xml differs. Outside approved paragraphs, document.xml is byte-identical to CURRENT.
All 82 structural linearizations match BEFORE after only the explicitly requested glyph/script changes and removal of the separator space before # in 49/50. SEQ fields and bookmarks remain intact. REF eq_49 paragraph is byte-identical.

## Structural linearizations

### Equation 5
```text
BEFORE: █(G_(a1)(s)=(a_(1)β_(0))/(s^(2)+β_(1)s+β_(2)).#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|5>))
FIXED:  █(G_(a1)(s)=(a_(1)β_(0))/(s^(2)+β_(1)s+β_(2)).#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|5>))
```

### Equation 7
```text
BEFORE: █(G_(a2)(s)=a_(2)s#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|7>))
FIXED:  █(G_(a2)(s)=a_(2)s#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|7>))
```

### Equation 19
```text
BEFORE: █(1+G_(s)(s,α)[G_(a3)(s)G_(a2)(s)+C_(in)(s)G_(a1)(s)G_(a3)(s)+C_(out)(s)C_(in)(s)G_(a1)(s)G_(a3)(s)]=0#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|19>))
FIXED:  █(1+G_(s)(s,α)[G_(a3)(s)G_(a2)(s)+C_(in)(s)G_(a1)(s)G_(a3)(s)+C_(out)(s)C_(in)(s)G_(a1)(s)G_(a3)(s)]=0#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|19>))
```

### Equation 21
```text
BEFORE: █(1+G_(s)(s,α)Y(s)=0#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|21>))
FIXED:  █(1+G_(s)(s,α)Y(s)=0#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|21>))
```

### Equation 23
```text
BEFORE: █(CE(s,α)=ms^(2)+2ζ√(m(αk))s+αk+Y(s)=0#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|23>))
FIXED:  █(CE(s,α)=ms^(2)+2ζ√(m(αk))s+αk+Y(s)=0#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|23>))
```

### Equation 24
```text
BEFORE: █(α_(cr)=max⁡{α∈(0,1]∣∃ ω∈R: CE(jω,α)=0}.#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|24>))
FIXED:  █(α_(cr)=max⁡{α∈(0,1]∣∃ ω∈R: CE(jω,α)=0}.#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|24>))
```

### Equation 25
```text
BEFORE: █(CE(jω_(cr),α)=-mω_(cr)^(2)+j(2ζω_(cr)√(mαk))+αk+Y(jω_(cr))=0.#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|25>))
FIXED:  █(CE(jω_(cr),α)=-mω_(cr)^(2)+j(2ζω_(cr)√(mαk))+αk+Y(jω_(cr))=0.#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|25>))
```

### Equation 26
```text
BEFORE: █(-mω_(cr)^(2)+αk+Re{Y(jω_(cr))}=0.#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|26>))
FIXED:  █(-mω_(cr)^(2)+αk+Re{Y(jω_(cr))}=0.#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|26>))
```

### Equation 28
```text
BEFORE: █(2ζω_(cr) √(mαk)+Im{Y(jω_(cr))}=0.#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|28>))
FIXED:  █(2ζω_(cr) √(mαk)+Im{Y(jω_(cr))}=0.#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|28>))
```

### Equation 32
```text
BEFORE: █(b_(g)(C_(out),T)=‖[█(C_(out)@I)](I+TC_(out))^(-1)[■(I&T){1x2}]‖_(∞)^(-1)#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|32>))
FIXED:  █(b_(g)(C_(out),T)=‖[█(C_(out)@I)](I+TC_(out))^(-1)[■(I&T){1x2}]‖_(∞)^(-1)#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|32>))
```

### Equation 33
```text
BEFORE: █(𝐇=(1)/((1+T C_(out)))[■(C_(out)& T C_(out)@1&T){2x2}]#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|33>))
FIXED:  █(𝐇=(1)/((1+T C_(out)))[■(C_(out)& T C_(out)@1&T){2x2}]#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|33>))
```

### Equation 34
```text
BEFORE: █(𝐇 𝐇^(*)=(1)/(|1+T C_(out)|^(2))[■(C_(out)& T C_(out)@ 1 & T){2x2}][■(C_(out)^(*)& 1 @ (T C_(out))^(*)& T^(*)){2x2}]=(1+|T|^(2))/(|1+T C_(out)|^(2))[■(|C_(out)|^(2)& C_(out)@ C_(out)^(*)& 1){2x2}]#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|34>))
FIXED:  █(𝐇 𝐇^(*)=(1)/(|1+T C_(out)|^(2))[■(C_(out)& T C_(out)@ 1 & T){2x2}][■(C_(out)^(*)& 1 @ (T C_(out))^(*)& T^(*)){2x2}]=(1+|T|^(2))/(|1+T C_(out)|^(2))[■(|C_(out)|^(2)& C_(out)@ C_(out)^(*)& 1){2x2}]#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|34>))
```

### Equation 35
```text
BEFORE: █((|C_(out)|^(2)- λ)(1 – λ)- |C_(out)|^(2)= 0#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|35>))
FIXED:  █((|C_(out)|^(2)- λ)(1 − λ)- |C_(out)|^(2)= 0#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|35>))
```

### Equation 36
```text
BEFORE: █(σ_(max)^(2)(𝐇)=((1+|T|^(2))(1+|C_(out)|^(2)))/(|1+TC_(out)|^(2))#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|36>))
FIXED:  █(σ_(max)^(2)(𝐇)=((1+|T|^(2))(1+|C_(out)|^(2)))/(|1+TC_(out)|^(2))#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|36>))
```

### Equation 43
```text
BEFORE: █(V(x)= xᵀ 𝐏x,  𝐏 = 𝐏ᵀ ≻ 0#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|43>))
FIXED:  █(V(x)= xᵀ 𝐏x,  𝐏 = 𝐏ᵀ ≻ 0#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|43>))
```

### Equation 46
```text
BEFORE: █(𝐀ᵀ 𝐏 + 𝐏𝐀 ≺ 0 #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|46>))
FIXED:  █(𝐀ᵀ 𝐏 + 𝐏𝐀 ≺ 0 #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|46>))
```

### Equation 49
```text
BEFORE: █({acċ}(x)_(C) = 𝐀_(𝐂) x_(C)+ 𝐁_(𝐂) e #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|49>))
FIXED:  █({acċ}(x)_(C) = 𝐀_(𝐂) x_(C)+ 𝐁_(𝐂) e#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|49>))
```

### Equation 50
```text
BEFORE: █(y_(C) = 𝐂_(𝐂) x_(C)+ 𝐃_(𝐂) e #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|50>))
FIXED:  █(y_(C) = 𝐂_(𝐂) x_(C)+ 𝐃_(𝐂) e#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|50>))
```

### Equation 51
```text
BEFORE: █(  e = - 𝐂_(𝐓) x_(T) #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|51>))
FIXED:  █(  e = - 𝐂_(𝐓) x_(T) #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|51>))
```

### Equation 64
```text
BEFORE: █(𝐀_(𝐜𝐥𝟏)^(𝐓)𝐏 + 𝐏 𝐀_(𝐜𝐥𝟏)≺ 0,  𝐀_(𝐜𝐥𝟐)^(𝐓)𝐏 + 𝐏 𝐀_(𝐜𝐥𝟐)≺ 0#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|64>))
FIXED:  █(𝐀_(𝐜𝐥𝟏)^(𝐓)𝐏 + 𝐏 𝐀_(𝐜𝐥𝟏)≺ 0,  𝐀_(𝐜𝐥𝟐)^(𝐓)𝐏 + 𝐏 𝐀_(𝐜𝐥𝟐)≺ 0#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|64>))
```

### Equation 66
```text
BEFORE: █(γ(t) = {█(0,  t<t^(*),@(t-t^(*))/(T_(s)),  t^(*)<t<T_(s)@1,  t>T_(s)),#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|66>))
FIXED:  █(γ(t) = {█(0,  t<t^(*),@(t-t^(*))/(T_(s)),  t^(*)<t<T_(s)@1,  t>T_(s)),#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|66>))
```

### Equation 68
```text
BEFORE: █(Y(s)=(4.23×10^(6)s^(4)+1.798×10^(9)s^(3)+4.229×10^(11)s^(2)+5.046×10^(13)s+1.536×10^(15))/(s^(4)+428.3s^(3)+1.014×10^(5)s^(2)+3.299×10^(5)s).#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|68>))
FIXED:  █(Y(s)=(4.23×10^(6)s^(4)+1.798×10^(9)s^(3)+4.229×10^(11)s^(2)+5.046×10^(13)s+1.536×10^(15))/(s^(4)+428.3s^(3)+1.014×10^(5)s^(2)+3.299×10^(5)s).#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|68>))
```

### Equation 71
```text
BEFORE: █(P=[■(0.0069&0.0056&0.0075&0.0041&0.0033&-0.0091@0.0056&0.0067&0.0093&0.0075&0.0061&-0.0241@0.0075&0.0093&0.0139&0.0114&0.0107&-0.0418@0.0041&0.0075&0.0114&0.0118&0.0111&-0.0505@0.0033&0.0061&0.0107&0.0111&0.0150&-0.0627@-0.0091&-0.0241&-0.0418&-0.0505&-0.0627&0.9457){6x6}] #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|71>))
FIXED:  █(P=[■(0.0069&0.0056&0.0075&0.0041&0.0033&-0.0091@0.0056&0.0067&0.0093&0.0075&0.0061&-0.0241@0.0075&0.0093&0.0139&0.0114&0.0107&-0.0418@0.0041&0.0075&0.0114&0.0118&0.0111&-0.0505@0.0033&0.0061&0.0107&0.0111&0.0150&-0.0627@-0.0091&-0.0241&-0.0418&-0.0505&-0.0627&0.9457){6x6}] #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|71>))
```

### Equation 72
```text
BEFORE: █(F_(BW)​=k_(0)​[ρd_(m)+(1-ρ)z],#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|72>))
FIXED:  █(F_(BW)​=k_(0)​[ρd_(m)+(1-ρ)z],#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|72>))
```

### Equation 74
```text
BEFORE: █({acċ}(E)=z{acċ}(d_(m)), #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|74>))
FIXED:  █({acċ}(E)=z{acċ}(d_(m)), #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|74>))
```

### Equation 75
```text
BEFORE: █(ν(E)=1+δ_(ν)E, #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|75>))
FIXED:  █(ν(E)=1+δ_(ν)E, #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|75>))
```

### Equation 76
```text
BEFORE: █(η(E)=1+δ_(η)E. #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|76>))
FIXED:  █(η(E)=1+δ_(η)E. #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|76>))
```

### Equation 79
```text
BEFORE: █(J_(1)=arg⁡max_(k)(∑_(i)^()〖y_(n)^(1)(i) x_(m)(i-k)〗).#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|79>) )
FIXED:  █(J_(1)=arg⁡max_(k)(∑_(i)^()〖y_(n)^(1)(i) x_(m)(i-k)〗).#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|79>) )
```

### Equation 81
```text
BEFORE: █(J_(4)=√((∑_(i)^(N)〖[xₘ(i)-xᵣ^((1))(i)]^(2)〗)/(∑_(i)^(N)〖[xᵣ^((1))(i)]^(2)〗)), J_(5)=√((∑_(i)^(N)〖[x_(n)^((2))-x_(r)^((2))(i)]^(2)〗)/(∑_(i)^(N)〖[xᵣ^((2))(i)]^(2)〗)),J_(6)=√((∑_(i)^(N)〖[x_(n)^((3))-x_(r)^((3))(i)]^(2)〗)/(∑_(i)^(N)〖[xᵣ^((3))(i)]^(2)〗))#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|81>))
FIXED:  █(J_(4)=√((∑_(i)^(N)〖[x_(m)(i)-x_(r)^((1))(i)]^(2)〗)/(∑_(i)^(N)〖[x_(r)^((1))(i)]^(2)〗)), J_(5)=√((∑_(i)^(N)〖[x_(n)^((2))-x_(r)^((2))(i)]^(2)〗)/(∑_(i)^(N)〖[x_(r)^((2))(i)]^(2)〗)),J_(6)=√((∑_(i)^(N)〖[x_(n)^((3))-x_(r)^((3))(i)]^(2)〗)/(∑_(i)^(N)〖[x_(r)^((3))(i)]^(2)〗))#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|81>))
```

### Equation 82
```text
BEFORE: █(J_(7)=(max_(i)|x_(m(i))-x_(r)^((1)(i))|)/(max_(i)|x_(r)^((1)(i))|), J_(8)=(max_(i)|x_(n)^((2)(i))-x_(r)^((2)(i))|)/(max_(i)|x_(r)^((2)(i))|), J_(9)=(max_(i)|x_(n)^((3)(i))-x_(r)^((3)(i))|)/(max_(i)|x_(r)^((3)(i))|). #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|82>))
FIXED:  █(J_(7)=(max_(i)|x_(m(i))-x_(r)^((1)(i))|)/(max_(i)|x_(r)^((1)(i))|), J_(8)=(max_(i)|x_(n)^((2)(i))-x_(r)^((2)(i))|)/(max_(i)|x_(r)^((2)(i))|), J_(9)=(max_(i)|x_(n)^((3)(i))-x_(r)^((3)(i))|)/(max_(i)|x_(r)^((3)(i))|). #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|82>))
```

## Microsoft Word and render verification (e)

The fixed DOCX opened read-only in Word 16.0 with OpenAndRepair=False, without a repair prompt. It was exported as a full-document, 52-page PDF in final view using wdExportDocumentContent; no Word Save was performed. The DOCX SHA256 is unchanged after opening/exporting. All 82 SEQ Equation fields return the consecutive cached numbers 1 through 82; eq_49 and eq_50 bookmarks return 49 and 50, and REF eq_49 returns 49.

All 82 equation crops were rendered at 240 dpi and visually inspected using 11 contact sheets, with a separate full-size inspection of Eq81. All equation numbers are visible and consecutive (1) through (82), including both parentheses in 32-36 and 49-50. Eq81 shows native italic x_m and four x_r^(k) occurrences; none of the four x_r occurrences was bare. Formulas, punctuation, scripts, matrices and limit locations are preserved except for the expressly requested typography changes. Existing unrelated notation/crowding remains unchanged.

Word exposes 35 grouped review revisions through its COM Revisions collection; the authoritative XML has all 62 original revision elements, which are byte-identical to BEFORE. This is Word's grouping and is not a loss of revision XML.

The before-image creation script was not present in before_word. Its saved manifest and PDF were reused to recover each crop's horizontal extent and character padding. After crops use the same pdfplumber / full Word PDF / 240-dpi approach, with vertical reanchoring where layout moved. Eq58 moved from page 28 to page 27 after Eq50 adopted Eq49's paragraph properties; all other equation page assignments remain the same. A footer fragment entering Eq58's bottom padding was excluded from that crop. Eq81's native scripts increase its crop height from 195 to 215 pixels. These are render/crop consequences, not extra XML edits.

compare.html is self-contained, embeds all 164 before/after PNGs, places before above after, and provides an 82-equation selector, previous/next controls, keyboard arrows and quick buttons for 7, 19, 32-36, 43, 49, 50, 64, 75, 76 and 81. after_manifest.json records all 82 crops.

## Journal verification limit (f)

The journal converter itself could not be re-run. The journal-side fix remains unverified. Word rendering and the in-document control-case mechanism support the repair but do not prove journal-converter behavior.

## Scope and requested spacing

No non-equation paragraph was modified. Eqs17 and 18 remain raw-byte-identical to CURRENT. The only removed visible separator characters are the single space before # in each of 49/50, exactly as requested by `e # -> e + #` and ` e # -> e + #`; all formula letters and punctuation remain. Eq35 has only the requested en-dash-to-minus glyph change. Eq81 preserves all sample indices and sum limits as authored. No new revision element was added.

Viewer preview: 728 px wide, 481 px content height, no JavaScript console messages. Final inventory: 82 PNG crops, 82 manifest entries and 164 embedded before/after images.
