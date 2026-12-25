from pathlib import Path
import json,time,hashlib
import win32com.client
P=Path(__file__).resolve().parent; out=P/'after_word'; f=out/'SCHM_Main_Manuscript_Rev2_tracked_fixed.docx'; pdf=out/'word_after_final_view.pdf'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest(); initial=sha(f)
word=win32com.client.DispatchEx('Word.Application'); word.Visible=False; word.DisplayAlerts=-1
log={'open_and_repair':False,'read_only_requested':True,'final_view':True,'export_item':'wdExportDocumentContent','save_performed':False}
doc=None
try:
 print('Opening fixed DOCX read-only, OpenAndRepair=False',flush=True)
 doc=word.Documents.Open(FileName=str(f),ConfirmConversions=False,ReadOnly=True,AddToRecentFiles=False,Visible=False,OpenAndRepair=False,NoEncodingDialog=True)
 log.update(read_only=bool(doc.ReadOnly),word_version=word.Version,revision_count=doc.Revisions.Count)
 doc.ActiveWindow.View.RevisionsView=0
 doc.ActiveWindow.View.ShowRevisionsAndComments=False
 doc.PrintRevisions=False
 word.Options.UpdateFieldsAtPrint=False
 word.Options.UpdateLinksAtPrint=False
 doc.Repaginate()
 log['pages']=doc.ComputeStatistics(2)
 seq=[]; refs=[]
 for field in doc.Fields:
  code=field.Code.Text
  if 'SEQ Equation' in code: seq.append(field.Result.Text.strip())
  if 'REF eq_49' in code: refs.append({'code':code,'result':field.Result.Text})
 log.update(seq_equation_results=seq,ref_eq49=refs,eq49_bookmark=doc.Bookmarks('eq_49').Range.Text,eq50_bookmark=doc.Bookmarks('eq_50').Range.Text)
 print(f"Opened: {log['pages']} pages, {doc.Revisions.Count} revisions, {len(seq)} SEQ Equation fields",flush=True)
 print('Exporting full document PDF in final view',flush=True)
 doc.ExportAsFixedFormat(OutputFileName=str(pdf),ExportFormat=17,OpenAfterExport=False,OptimizeFor=0,Range=0,Item=0,IncludeDocProps=True,KeepIRM=True,CreateBookmarks=0,DocStructureTags=True,BitmapMissingFonts=True,UseISO19005_1=False)
 log['opened_without_repair_prompt']=True
 log['pdf_sha256']=sha(pdf)
finally:
 if doc is not None: doc.Close(SaveChanges=0)
 word.Quit(SaveChanges=0)
log['docx_unchanged_by_word']=sha(f)==initial
assert log['docx_unchanged_by_word']
assert log['seq_equation_results']==[str(i) for i in range(1,83)]
assert log['eq49_bookmark']=='49' and log['eq50_bookmark']=='50'
(out/'word_render_log.json').write_text(json.dumps(log,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(log,ensure_ascii=False,indent=2),flush=True)
