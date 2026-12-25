# Manuscript content edit verification

The target was not overwritten. The output is a separate review copy.

## Approved fixes

| Fix | Result | New revision elements |
|---|---|---:|
| A | Eq 31: opening Im delimiter corrected to a brace; outer parentheses retained. | 14 |
| B | Eq 66: middle condition t* ≤ t < t* + T_s; last condition t ≥ t* + T_s. Row 1, ramp and trailing comma retained. | 12 |
| C | Eq 73: both later displacement-rate terms now have subscript m; dot remains over d. | 12 |
| D | Eq 81: two missing (i) indices and six i=1 lower limits; Eq 82: all nine sample indices moved from scripts to baseline. | 46 |
| E | Prose: α → ρ, using the nearby ρ math run as the template. | 2 |
| F | First duplicate paragraph and its paragraph mark deleted. The physically realizable duplicate and α_cr ∈ (0,1) retained. | 11 |
| G | Only the second Eq 56 reference changed to REF eq_55 with cached 55. Existing eq_55 bookmark already surrounds the cached digits and was retained. | 12 |

Untracked cosmetics: dot scope corrected in the leading Eq 73 term and Eq 74; all 9 max operators across Eqs 79, 80 and 82 are upright (counts 1, 2, 6).

## Verification a–g

a. All 62 existing revision elements retain identical type, id, author, date, raw XML bytes and serialized XML. Their complete before/after evidence is in existing_revisions_preserved.json. The 109 new elements bring the total to 171.

b. All 109 new elements have unique IDs 1000–1108, author Mohamed Ali Habash Gomaa, and date 2026-11-17T23:40:00Z. The complete id/type/fix/text register follows below and is also in new_revisions.json. The sole revision author throughout the package is Mohamed Ali Habash Gomaa. Existing dc:creator is Victus; lastModifiedBy remains Mohamed Ali Habash Gomaa. All other 49 ZIP members are byte-identical.

c. Native Word 16.0: 76 grouped revisions initially; accepting or rejecting the 41 new grouped revisions leaves 35 grouped existing revisions, corresponding to all 62 original XML revision elements. Both test copies contain zero new revision elements. Every paragraph and all 82 equations match the intended accepted/rejected semantic content after the normalization detailed below.

Strict-equality qualification: Word rewrites the U+2212 minus in untouched Eq 35 to U+002D on saving both test copies. This is the only difference from the expected accepted/rejected linearizations. Rejecting the new edits also intentionally retains the two untracked accent-scope cosmetics in Eqs 73–74; compared directly to the target, the differing equation numbers are 35, 73 and 74. With the two approved accent changes and Word’s equivalent minus representation normalized, all prose and all 82 equation linearizations match. The delivered DOCX retains Eq 35 byte-identically.

d. 16 of 508 XML body paragraphs differ; 492 remain byte-identical. The complete document.xml is byte-identical outside those 16 paragraph spans. Eleven paragraphs contain A–G or the approved cosmetics. Five additional paragraphs (Eqs 38, 41, 45, 54 and 71) required splitting an existing space-plus-# run to satisfy the strict hash isolation rule. These splits preserve every character and all formatting and create no revisions. Seven such source runs were split in total, including Eqs 73 and 80, which were already in the approved scope.

e. Zero m:t nodes combine # with any other character. All 82 SEQ Equation fields retain cached consecutive numbering 1–82, confirmed both structurally and through Word. The equation-number structures and bookmarks are retained.

f. Word opened the output with OpenAndRepair=False and exported without a repair prompt. The DOCX hash remained unchanged. Native Word final PDF: 52 pages at original page width. Native all-markup PDF: 43 pages at 842-point review width, so Eq 82’s tracked deletions and insertions fit fully. This wider layout applies only to the review PDF, not the DOCX. The phone-friendly, self-contained compare.html embeds before, markup and final crops for A–G and all cosmetics. Full-page PNGs and contact sheets are also retained.

g. Zero forbidden whole-word matches in all package XML, relationships and metadata. A raw byte scan also finds three pre-existing incidental sequences in binary data: GPT in font2.odttf, Sol in image7.png, and sOl in image6.png. These are random compressed/obfuscated bytes, not textual authorship or metadata; the three binary parts are byte-identical to the source. A literal ban on these binary byte sequences cannot be met while retaining those source parts unchanged. Substrings in legitimate words such as solution and solid are not counted as the word Sol.

No mathematical concern was identified with the seven approved fixes. The interval α_cr ∈ (0,1) was preserved exactly as instructed.

Word session identity was set to Mohamed Ali Habash Gomaa / MAHG and restored after the completed verification and rendering sessions. No tool name was introduced in any package part.

## Files and hashes

Output DOCX: `C:\Users\Victus\Desktop\folder_working\a purdue\aa reasearch\aab paper1\writing\submit\Paper Submit 03\_equation_review_temp\after_content\SCHM_Main_Manuscript_Rev2_tracked_content.docx`
SHA256: `373859e1f21fab529143989cba185043a13426722c304de9ebc66b54ceeb0a14`

Backup: `C:\Users\Victus\Desktop\folder_working\a purdue\aa reasearch\aab paper1\writing\submit\Paper Submit 03\_equation_review_temp\backup\SCHM_Main_Manuscript_Rev2_tracked_pre_content.docx`
SHA256: `f029e41da924ca7d186eb2f77ca4343e37746d56432f891b1dc63cf1666b655b`

Unchanged target: `C:\Users\Victus\Desktop\folder_working\a purdue\aa reasearch\aab paper1\writing\submit\Paper Submit 03\SCHM_Main_Manuscript_Rev2_tracked.docx`
SHA256: `f029e41da924ca7d186eb2f77ca4343e37746d56432f891b1dc63cf1666b655b`

Compare HTML: `C:\Users\Victus\Desktop\folder_working\a purdue\aa reasearch\aab paper1\writing\submit\Paper Submit 03\_equation_review_temp\after_content\compare.html`

Scripts:
- `C:\Users\Victus\Desktop\folder_working\a purdue\aa reasearch\aab paper1\writing\submit\Paper Submit 03\_equation_review_temp\apply_content.py`
- `C:\Users\Victus\Desktop\folder_working\a purdue\aa reasearch\aab paper1\writing\submit\Paper Submit 03\_equation_review_temp\word_content_verify.py`
- `C:\Users\Victus\Desktop\folder_working\a purdue\aa reasearch\aab paper1\writing\submit\Paper Submit 03\_equation_review_temp\render_content_markup_wide.py`
- `C:\Users\Victus\Desktop\folder_working\a purdue\aa reasearch\aab paper1\writing\submit\Paper Submit 03\_equation_review_temp\verify_content.py`
- `C:\Users\Victus\Desktop\folder_working\a purdue\aa reasearch\aab paper1\writing\submit\Paper Submit 03\_equation_review_temp\crop_content_compare.py`
- `C:\Users\Victus\Desktop\folder_working\a purdue\aa reasearch\aab paper1\writing\submit\Paper Submit 03\_equation_review_temp\write_content_report.py`
- `C:\Users\Victus\Desktop\folder_working\a purdue\aa reasearch\aab paper1\writing\submit\Paper Submit 03\_equation_review_temp\inspect_content.py`

## New revision register

Math edits use Word-authored revision placement from Eqs 17–18: w:ins/w:del inside m:r and m:ctrlPr. Structural controls are listed separately. IDs are XML element IDs; Word combines adjacent elements into grouped revisions.

| ID | Type | Fix | Text or structural control |
|---:|---|---|---|
| 1000 | del | A | [math control d] |
| 1001 | del | A | Y |
| 1002 | del | A | [math control d] |
| 1003 | del | A | j |
| 1004 | del | A | [math control sSub] |
| 1005 | del | A | ω |
| 1006 | del | A | cr |
| 1007 | ins | A | [math control d] |
| 1008 | ins | A | Y |
| 1009 | ins | A | [math control d] |
| 1010 | ins | A | j |
| 1011 | ins | A | [math control sSub] |
| 1012 | ins | A | ω |
| 1013 | ins | A | cr |
| 1014 | del | B | <t< |
| 1015 | ins | B | ≤t< |
| 1016 | ins | B | [math control sSup] |
| 1017 | ins | B | t |
| 1018 | ins | B | * |
| 1019 | ins | B | + |
| 1020 | del | B | 1,  t> |
| 1021 | ins | B | 1,  t≥ |
| 1022 | ins | B | [math control sSup] |
| 1023 | ins | B | t |
| 1024 | ins | B | * |
| 1025 | ins | B | + |
| 1026 | del | C | [math control acc] |
| 1027 | del | C | d |
| 1028 | ins | C | [math control sSub] |
| 1029 | ins | C | [math control acc] |
| 1030 | ins | C | d |
| 1031 | ins | C | m |
| 1032 | del | C | [math control acc] |
| 1033 | del | C | d |
| 1034 | ins | C | [math control sSub] |
| 1035 | ins | C | [math control acc] |
| 1036 | ins | C | d |
| 1037 | ins | C | m |
| 1038 | ins | D81 | [math control d] |
| 1039 | ins | D81 | i |
| 1040 | ins | D81 | [math control d] |
| 1041 | ins | D81 | i |
| 1042 | ins | D81 | =1 |
| 1043 | ins | D81 | =1 |
| 1044 | ins | D81 | =1 |
| 1045 | ins | D81 | =1 |
| 1046 | ins | D81 | =1 |
| 1047 | ins | D81 | =1 |
| 1048 | del | D82 | [math control d] |
| 1049 | del | D82 | i |
| 1050 | ins | D82 | [math control d] |
| 1051 | ins | D82 | i |
| 1052 | del | D82 | [math control d] |
| 1053 | del | D82 | i |
| 1054 | ins | D82 | [math control d] |
| 1055 | ins | D82 | i |
| 1056 | del | D82 | [math control d] |
| 1057 | del | D82 | i |
| 1058 | ins | D82 | [math control d] |
| 1059 | ins | D82 | i |
| 1060 | del | D82 | [math control d] |
| 1061 | del | D82 | i |
| 1062 | ins | D82 | [math control d] |
| 1063 | ins | D82 | i |
| 1064 | del | D82 | [math control d] |
| 1065 | del | D82 | i |
| 1066 | ins | D82 | [math control d] |
| 1067 | ins | D82 | i |
| 1068 | del | D82 | [math control d] |
| 1069 | del | D82 | i |
| 1070 | ins | D82 | [math control d] |
| 1071 | ins | D82 | i |
| 1072 | del | D82 | [math control d] |
| 1073 | del | D82 | i |
| 1074 | ins | D82 | [math control d] |
| 1075 | ins | D82 | i |
| 1076 | del | D82 | [math control d] |
| 1077 | del | D82 | i |
| 1078 | ins | D82 | [math control d] |
| 1079 | ins | D82 | i |
| 1080 | del | D82 | [math control d] |
| 1081 | del | D82 | i |
| 1082 | ins | D82 | [math control d] |
| 1083 | ins | D82 | i |
| 1084 | del | E | α |
| 1085 | ins | E | ρ |
| 1086 | del | F | [paragraph mark] |
| 1087 | del | F | Note that a system is susceptible to degradation-induced instability only if  |
| 1088 | del | F | [math control sSub] |
| 1089 | del | F | α |
| 1090 | del | F | cr |
| 1091 | del | F | ∈ |
| 1092 | del | F | [math control d] |
| 1093 | del | F | 0,1 |
| 1094 | del | F | . If all solutions for  |
| 1095 | del | F | α |
| 1096 | del | F |  fall below zero, the system can tolerate any physical level of specimen degradation without losing stability. |
| 1097 | del | G |  |
| 1098 | del | G |  REF eq_56 \h \* MERGEFORMAT \* MERGEFORMAT  |
| 1099 | del | G |  |
| 1100 | del | G |  |
| 1101 | del | G | 56 |
| 1102 | del | G |  |
| 1103 | ins | G |  |
| 1104 | ins | G |  REF eq_55 \h \* MERGEFORMAT \* MERGEFORMAT  |
| 1105 | ins | G |  |
| 1106 | ins | G |  |
| 1107 | ins | G | 55 |
| 1108 | ins | G |  |

## Accepted equation and prose linearizations

```text
Equation 31
BEFORE: █(4ζ^(2)mω_(cr)^(2)(mω_(cr)^(2)-Re{Y(jω_(cr))})=(Im(Y(jω_(cr))})^(2)#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|31>))
AFTER: █(4ζ^(2)mω_(cr)^(2)(mω_(cr)^(2)-Re{Y(jω_(cr))})=(Im{Y(jω_(cr))})^(2)#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|31>))

Equation 66
BEFORE: █(γ(t) = {█(0,  t<t^(*),@(t-t^(*))/(T_(s)),  t^(*)<t<T_(s)@1,  t>T_(s)),#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|66>))
AFTER: █(γ(t) = {█(0,  t<t^(*),@(t-t^(*))/(T_(s)),  t^(*)≤t<t^(*)+T_(s)@1,  t≥t^(*)+T_(s)),#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|66>))

Equation 73
BEFORE: █({acċ}(z)=({acċ}(d_(m))-ν(E)β_(b)|{acċ}(d)|z|z|^(n-1)-ν(E)γ_(b){acċ}(d)|z|^(n))/(η(E)) #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|73>))
AFTER: █({acċ}(z)=({acċ}(d)_(m)-ν(E)β_(b)|{acċ}(d)_(m)|z|z|^(n-1)-ν(E)γ_(b){acċ}(d)_(m)|z|^(n))/(η(E)) #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|73>))

Equation 74
BEFORE: █({acċ}(E)=z{acċ}(d_(m)), #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|74>))
AFTER: █({acċ}(E)=z{acċ}(d)_(m), #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|74>))

Equation 79
BEFORE: █(J_(1)=arg⁡max_(k)(∑_(i)^()〖y_(n)^(1)(i) x_(m)(i-k)〗).#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|79>) )
AFTER: █(J_(1)=arg⁡max_(k)(∑_(i)^()〖y_(n)^(1)(i) x_(m)(i-k)〗).#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|79>) )

Equation 80
BEFORE: █(J_(2)=√((∑_(i=1)^(N)〖[x_(m)(i)-y_(n)^(1)(i)]^(2)〗)/(∑_(i=1)^(N)〖[y_(n)^(1)(i)]^(2)〗)), J_(3)=(max_(i)|x_(m)(i)-y_(n)^(1)(i)|)/(max_(i)|y_(n)^(1)(i)|) #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|80>))
AFTER: █(J_(2)=√((∑_(i=1)^(N)〖[x_(m)(i)-y_(n)^(1)(i)]^(2)〗)/(∑_(i=1)^(N)〖[y_(n)^(1)(i)]^(2)〗)), J_(3)=(max_(i)|x_(m)(i)-y_(n)^(1)(i)|)/(max_(i)|y_(n)^(1)(i)|) #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|80>))

Equation 81
BEFORE: █(J_(4)=√((∑_(i)^(N)〖[x_(m)(i)-x_(r)^((1))(i)]^(2)〗)/(∑_(i)^(N)〖[x_(r)^((1))(i)]^(2)〗)), J_(5)=√((∑_(i)^(N)〖[x_(n)^((2))-x_(r)^((2))(i)]^(2)〗)/(∑_(i)^(N)〖[x_(r)^((2))(i)]^(2)〗)),J_(6)=√((∑_(i)^(N)〖[x_(n)^((3))-x_(r)^((3))(i)]^(2)〗)/(∑_(i)^(N)〖[x_(r)^((3))(i)]^(2)〗))#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|81>))
AFTER: █(J_(4)=√((∑_(i=1)^(N)〖[x_(m)(i)-x_(r)^((1))(i)]^(2)〗)/(∑_(i=1)^(N)〖[x_(r)^((1))(i)]^(2)〗)), J_(5)=√((∑_(i=1)^(N)〖[x_(n)^((2))(i)-x_(r)^((2))(i)]^(2)〗)/(∑_(i=1)^(N)〖[x_(r)^((2))(i)]^(2)〗)),J_(6)=√((∑_(i=1)^(N)〖[x_(n)^((3))(i)-x_(r)^((3))(i)]^(2)〗)/(∑_(i=1)^(N)〖[x_(r)^((3))(i)]^(2)〗))#(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|81>))

Equation 82
BEFORE: █(J_(7)=(max_(i)|x_(m(i))-x_(r)^((1)(i))|)/(max_(i)|x_(r)^((1)(i))|), J_(8)=(max_(i)|x_(n)^((2)(i))-x_(r)^((2)(i))|)/(max_(i)|x_(r)^((2)(i))|), J_(9)=(max_(i)|x_(n)^((3)(i))-x_(r)^((3)(i))|)/(max_(i)|x_(r)^((3)(i))|). #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|82>))
AFTER: █(J_(7)=(max_(i)|x_(m)(i)-x_(r)^((1))(i)|)/(max_(i)|x_(r)^((1))(i)|), J_(8)=(max_(i)|x_(n)^((2))(i)-x_(r)^((2))(i)|)/(max_(i)|x_(r)^((2))(i)|), J_(9)=(max_(i)|x_(n)^((3))(i)-x_(r)^((3))(i)|)/(max_(i)|x_(r)^((3))(i)|). #(<FLD:SEQ Equation \* ARABIC \* MERGEFORMAT|82>))

Paragraph 112
BEFORE: Note that a system is susceptible to degradation-induced instability only if α_(cr)∈(0,1). If all solutions for α fall below zero, the system can tolerate any physical level of specimen degradation without losing stability.
AFTER: 

Paragraph 117
BEFORE: Note that a system is susceptible to degradation-induced instability only if α_(cr)∈(0,1). If all solutions for α fall below zero, the system can tolerate any physically realizable level of specimen degradation without losing stability. By equating the two expressions for α<FLD:HYPERLINK "https://www.codecogs.com/eqnedit.php?latex=%5Calpha" \l "0" \h>
AFTER: Note that a system is susceptible to degradation-induced instability only if α_(cr)∈(0,1). If all solutions for α fall below zero, the system can tolerate any physically realizable level of specimen degradation without losing stability. By equating the two expressions for α<FLD:HYPERLINK "https://www.codecogs.com/eqnedit.php?latex=%5Calpha" \l "0" \h>

Paragraph 203
BEFORE: By substituting Equations (<FLD:REF eq_56 \h \* MERGEFORMAT \* MERGEFORMAT|56>-<FLD:REF eq_59 \h \* MERGEFORMAT \* MERGEFORMAT|59>) into Equation (<FLD:REF eq_56 \h \* MERGEFORMAT \* MERGEFORMAT|56>), the following is obtained:
AFTER: By substituting Equations (<FLD:REF eq_56 \h \* MERGEFORMAT \* MERGEFORMAT|56>-<FLD:REF eq_59 \h \* MERGEFORMAT \* MERGEFORMAT|59>) into Equation (<FLD:REF eq_55 \h \* MERGEFORMAT \* MERGEFORMAT|55>), the following is obtained:

Paragraph 249
BEFORE: where k_(0) is the initial stiffness and α determines the residual post-yield stiffness contribution, and the parameter z  governs the history-dependent portion of the restoring force. In this study, the initial stiffness is inherited directly from the established vRTHS benchmark specimen (k_(0)=1.19 kN/mm), while ρ is set to 0.001 to be consistent with the nominal plastic plateau recommended by EN 1993-1-5, Annex C.6 <FLD:ADDIN ZOTERO_ITEM CSL_CITATION {"citationID":"4Wm1IR3D","properties":{"unsorted":false,"formattedCitation":"[52]","plainCitation":"[52]","noteIndex":0},"citationItems":[{"id":214,"uris":["http://zotero.org/users/17784911/items/PH8T4MGL"],"itemData":{"id":214,"type":"article-journal","container-title":"General rules and rules for buildings","title":"1-1, Eurocode 3: Design of steel structures","author":[{"family":"En","given":"CEN"}],"issued":{"date-parts":[["1993"]]}}}],"schema":"https://github.com/citation-style-language/schema/raw/master/csl-citation.json"}|[52]> and implemented by IDEA StatiCa in nonlinear connection design <FLD:ADDIN ZOTERO_ITEM CSL_CITATION {"citationID":"HclOW6zS","properties":{"unsorted":false,"formattedCitation":"[53]","plainCitation":"[53]","noteIndex":0},"citationItems":[{"id":215,"uris":["http://zotero.org/users/17784911/items/MK9QWQ5H"],"itemData":{"id":215,"type":"webpage","publisher":"IDEA StatiCa","title":"CBFEM – How It Works, Code Compliance, Validation and Verification","URL":"https://www.ideastatica.com/support-center/support-center-knowledge-base/cbfem-how-it-works-code-compliance-validation-and-verification","author":[{"literal":"IDEA StatiCa"}],"accessed":{"date-parts":[["2026",8,18]]}}}],"schema":"https://github.com/citation-style-language/schema/raw/master/csl-citation.json"}|[53]>.
AFTER: where k_(0) is the initial stiffness and ρ determines the residual post-yield stiffness contribution, and the parameter z  governs the history-dependent portion of the restoring force. In this study, the initial stiffness is inherited directly from the established vRTHS benchmark specimen (k_(0)=1.19 kN/mm), while ρ is set to 0.001 to be consistent with the nominal plastic plateau recommended by EN 1993-1-5, Annex C.6 <FLD:ADDIN ZOTERO_ITEM CSL_CITATION {"citationID":"4Wm1IR3D","properties":{"unsorted":false,"formattedCitation":"[52]","plainCitation":"[52]","noteIndex":0},"citationItems":[{"id":214,"uris":["http://zotero.org/users/17784911/items/PH8T4MGL"],"itemData":{"id":214,"type":"article-journal","container-title":"General rules and rules for buildings","title":"1-1, Eurocode 3: Design of steel structures","author":[{"family":"En","given":"CEN"}],"issued":{"date-parts":[["1993"]]}}}],"schema":"https://github.com/citation-style-language/schema/raw/master/csl-citation.json"}|[52]> and implemented by IDEA StatiCa in nonlinear connection design <FLD:ADDIN ZOTERO_ITEM CSL_CITATION {"citationID":"HclOW6zS","properties":{"unsorted":false,"formattedCitation":"[53]","plainCitation":"[53]","noteIndex":0},"citationItems":[{"id":215,"uris":["http://zotero.org/users/17784911/items/MK9QWQ5H"],"itemData":{"id":215,"type":"webpage","publisher":"IDEA StatiCa","title":"CBFEM – How It Works, Code Compliance, Validation and Verification","URL":"https://www.ideastatica.com/support-center/support-center-knowledge-base/cbfem-how-it-works-code-compliance-validation-and-verification","author":[{"literal":"IDEA StatiCa"}],"accessed":{"date-parts":[["2026",8,18]]}}}],"schema":"https://github.com/citation-style-language/schema/raw/master/csl-citation.json"}|[53]>.
```