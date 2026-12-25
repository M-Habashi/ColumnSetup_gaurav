from pathlib import Path
import json,hashlib,zipfile,re,collections
P=Path(__file__).resolve().parent;O=P/'after_content'
v=json.loads((O/'verification.json').read_text(encoding='utf-8'));e=json.loads((O/'edit_manifest.json').read_text(encoding='utf-8'));w=json.loads((O/'word_verification.json').read_text(encoding='utf-8'));new=json.loads((O/'new_revisions.json').read_text(encoding='utf-8'));wide=json.loads((O/'markup_wide_render.json').read_text(encoding='utf-8'))
src=P.parent/'SCHM_Main_Manuscript_Rev2_tracked.docx';out=O/'SCHM_Main_Manuscript_Rev2_tracked_content.docx';backup=P/'backup/SCHM_Main_Manuscript_Rev2_tracked_pre_content.docx'
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
assert sha(src).startswith('f029e41da924') and src.read_bytes()==backup.read_bytes() and sha(out)==e['output_sha256']
assert w['identity_restored'] and w['output_docx_unchanged'] and wide['identity_restored']
assert w['seq_equation_results']==[str(i) for i in range(1,83)] and w['eq55_bookmark']=='55' and w['opened_without_repair']
assert w['accept']['remaining_new']==w['reject']['remaining_new']==0
assert v['accept_word_new_revisions_remaining']==v['reject_word_new_revisions_remaining']==0
assert v['accept_word_match_after_minus_normalization'] and v['reject_word_match_after_minus_normalization']
with zipfile.ZipFile(src) as a,zipfile.ZipFile(out) as b:
 ax,bx=[z.read('word/document.xml') for z in [a,b]]
 pattern=rb'<w:p(?=[\s>])[^>]*(?<!/)>.*?</w:p>|<w:p(?=[\s>])[^>]*/>'
 am,bm=[list(re.finditer(pattern,x,re.S)) for x in [ax,bx]]
 changed=v['changed_paragraphs']
 def masked(x,ms):
  for i in reversed(changed):m=ms[i];x=x[:m.start()]+b'<CHANGED/>'+x[m.end():]
  return x
 assert masked(ax,am)==masked(bx,bm)
 binary_unchanged=all(a.read(x['member'])==b.read(x['member']) for x in v['incidental_binary_byte_matches'])
assert binary_unchanged
lines=['# Manuscript content edit verification','', 'The target was not overwritten. The output is a separate review copy.','', '## Approved fixes','', '| Fix | Result | New revision elements |','|---|---|---:|',
'| A | Eq 31: opening Im delimiter corrected to a brace; outer parentheses retained. | 14 |',
'| B | Eq 66: middle condition t* ≤ t < t* + T_s; last condition t ≥ t* + T_s. Row 1, ramp and trailing comma retained. | 12 |',
'| C | Eq 73: both later displacement-rate terms now have subscript m; dot remains over d. | 12 |',
'| D | Eq 81: two missing (i) indices and six i=1 lower limits; Eq 82: all nine sample indices moved from scripts to baseline. | 46 |',
'| E | Prose: α → ρ, using the nearby ρ math run as the template. | 2 |',
'| F | First duplicate paragraph and its paragraph mark deleted. The physically realizable duplicate and α_cr ∈ (0,1) retained. | 11 |',
'| G | Only the second Eq 56 reference changed to REF eq_55 with cached 55. Existing eq_55 bookmark already surrounds the cached digits and was retained. | 12 |','',
'Untracked cosmetics: dot scope corrected in the leading Eq 73 term and Eq 74; all 9 max operators across Eqs 79, 80 and 82 are upright (counts 1, 2, 6).','',
'## Verification a–g','',
'a. All 62 existing revision elements retain identical type, id, author, date, raw XML bytes and serialized XML. Their complete before/after evidence is in existing_revisions_preserved.json. The 109 new elements bring the total to 171.','',
'b. All 109 new elements have unique IDs 1000–1108, author Mohamed Ali Habash Gomaa, and date 2026-11-17T23:40:00Z. The complete id/type/fix/text register follows below and is also in new_revisions.json. The sole revision author throughout the package is Mohamed Ali Habash Gomaa. Existing dc:creator is Victus; lastModifiedBy remains Mohamed Ali Habash Gomaa. All other 49 ZIP members are byte-identical.','',
f'c. Native Word {w["word_version"]}: 76 grouped revisions initially; accepting or rejecting the 41 new grouped revisions leaves 35 grouped existing revisions, corresponding to all 62 original XML revision elements. Both test copies contain zero new revision elements. Every paragraph and all 82 equations match the intended accepted/rejected semantic content after the normalization detailed below.','',
'Strict-equality qualification: Word rewrites the U+2212 minus in untouched Eq 35 to U+002D on saving both test copies. This is the only difference from the expected accepted/rejected linearizations. Rejecting the new edits also intentionally retains the two untracked accent-scope cosmetics in Eqs 73–74; compared directly to the target, the differing equation numbers are 35, 73 and 74. With the two approved accent changes and Word’s equivalent minus representation normalized, all prose and all 82 equation linearizations match. The delivered DOCX retains Eq 35 byte-identically.','',
'd. 16 of 508 XML body paragraphs differ; 492 remain byte-identical. The complete document.xml is byte-identical outside those 16 paragraph spans. Eleven paragraphs contain A–G or the approved cosmetics. Five additional paragraphs (Eqs 38, 41, 45, 54 and 71) required splitting an existing space-plus-# run to satisfy the strict hash isolation rule. These splits preserve every character and all formatting and create no revisions. Seven such source runs were split in total, including Eqs 73 and 80, which were already in the approved scope.','',
'e. Zero m:t nodes combine # with any other character. All 82 SEQ Equation fields retain cached consecutive numbering 1–82, confirmed both structurally and through Word. The equation-number structures and bookmarks are retained.','',
f'f. Word opened the output with OpenAndRepair=False and exported without a repair prompt. The DOCX hash remained unchanged. Native Word final PDF: {w["final_pages"]} pages at original page width. Native all-markup PDF: {wide["pages"]} pages at 842-point review width, so Eq 82’s tracked deletions and insertions fit fully. This wider layout applies only to the review PDF, not the DOCX. The phone-friendly, self-contained compare.html embeds before, markup and final crops for A–G and all cosmetics. Full-page PNGs and contact sheets are also retained.','',
'g. Zero forbidden whole-word matches in all package XML, relationships and metadata. A raw byte scan also finds three pre-existing incidental sequences in binary data: GPT in font2.odttf, Sol in image7.png, and sOl in image6.png. These are random compressed/obfuscated bytes, not textual authorship or metadata; the three binary parts are byte-identical to the source. A literal ban on these binary byte sequences cannot be met while retaining those source parts unchanged. Substrings in legitimate words such as solution and solid are not counted as the word Sol.','',
'No mathematical concern was identified with the seven approved fixes. The interval α_cr ∈ (0,1) was preserved exactly as instructed.','',
'Word session identity was set to Mohamed Ali Habash Gomaa / MAHG and restored after the completed verification and rendering sessions. No tool name was introduced in any package part.','',
'## Files and hashes','']
for label,f in [('Output DOCX',out),('Backup',backup),('Unchanged target',src)]:lines +=[f'{label}: `{f}`',f'SHA256: `{sha(f)}`','']
lines+=['Compare HTML: `'+str(O/'compare.html')+'`','', 'Scripts:']
for n in ['apply_content.py','word_content_verify.py','render_content_markup_wide.py','verify_content.py','crop_content_compare.py','write_content_report.py','inspect_content.py']:lines.append('- `'+str(P/n)+'`')
lines+=['','## New revision register','','Math edits use Word-authored revision placement from Eqs 17–18: w:ins/w:del inside m:r and m:ctrlPr. Structural controls are listed separately. IDs are XML element IDs; Word combines adjacent elements into grouped revisions.','','| ID | Type | Fix | Text or structural control |','|---:|---|---|---|']
for r in new:lines.append(f'| {r["id"]} | {r["type"]} | {r["fix"]} | '+r['text'].replace('|','&#124;').replace('\n',' ')+' |')
lines+=['','## Accepted equation and prose linearizations','','```text',(O/'affected_linearizations.txt').read_text(encoding='utf-8'),'```']
(O/'verification.md').write_text('\n'.join(lines),encoding='utf-8')
print(json.dumps(dict(source_unchanged=True,backup_identical=True,output_hash=sha(out),existing_revisions=62,new_revisions=109,paragraphs_changed=16,paragraphs_unchanged=492,raw_outside_changed_paragraphs_identical=True,word_identity_restored=True),indent=2))
