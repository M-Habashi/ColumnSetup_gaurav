from pathlib import Path
import json,shutil,hashlib,time
import win32com.client
P=Path(__file__).resolve().parent;O=P/'after_content';F=O/'SCHM_Main_Manuscript_Rev2_tracked_content.docx';AUTHOR='Mohamed Ali Habash Gomaa'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();initial=sha(F)
word=win32com.client.DispatchEx('Word.Application');word.Visible=False;word.DisplayAlerts=0
oldname,oldinitials=word.UserName,word.UserInitials
(O/'word_identity_session.json').write_text(json.dumps(dict(previous_name=oldname,previous_initials=oldinitials)),encoding='utf-8')
word.UserName=AUTHOR;word.UserInitials='MAHG'
log={'user_name_set':word.UserName,'initials_set':word.UserInitials,'open_and_repair':False,'word_version':word.Version};doc=None
def open_doc(f,readonly=False):
 return word.Documents.Open(FileName=str(f),ConfirmConversions=False,ReadOnly=readonly,AddToRecentFiles=False,Visible=False,OpenAndRepair=False,NoEncodingDialog=True)
def newdate(r):
 d=r.Date;return d.year==2026 and d.month==11 and d.day==17
try:
 word.Options.UpdateFieldsAtPrint=False;word.Options.UpdateLinksAtPrint=False
 print('Opening output without repair',flush=True);doc=open_doc(F,True)
 log['word_revision_count']=doc.Revisions.Count
 print('Opened. Word revision count',log['word_revision_count'],flush=True)
 log['new_word_revisions']=[]
 # XML records every element; Word groups adjacent elements into revisions.
 log['seq_equation_results']=[f.Result.Text.strip() for f in doc.Fields if 'SEQ Equation' in f.Code.Text]
 log['eq55_bookmark']=doc.Bookmarks('eq_55').Range.Text
 print('Word revisions',doc.Revisions.Count,'new',len(log['new_word_revisions']),flush=True)
 doc.ActiveWindow.View.RevisionsView=0
 doc.ActiveWindow.View.ShowRevisionsAndComments=True
 doc.ActiveWindow.View.RevisionsMode=1
 doc.ActiveWindow.View.RevisionsFilter.Markup=2
 doc.ShowRevisions=True;doc.PrintRevisions=True
 doc.Repaginate();log['markup_pages']=doc.ComputeStatistics(2)
 print('Exporting all markup PDF',flush=True)
 doc.ExportAsFixedFormat(OutputFileName=str(O/'word_content_markup.pdf'),ExportFormat=17,OpenAfterExport=False,OptimizeFor=0,Range=0,Item=7,IncludeDocProps=True,CreateBookmarks=0,DocStructureTags=True,BitmapMissingFonts=True)
 doc.ActiveWindow.View.ShowRevisionsAndComments=False;doc.PrintRevisions=False
 doc.Repaginate();log['final_pages']=doc.ComputeStatistics(2)
 print('Exporting final PDF',flush=True)
 doc.ExportAsFixedFormat(OutputFileName=str(O/'word_content_final.pdf'),ExportFormat=17,OpenAfterExport=False,OptimizeFor=0,Range=0,Item=0,IncludeDocProps=True,CreateBookmarks=0,DocStructureTags=True,BitmapMissingFonts=True)
 doc.Close(SaveChanges=0);doc=None
 for action in ['reject','accept']:
  dest=O/f'{action}_new_only.docx';shutil.copy2(F,dest);doc=open_doc(dest);doc.Activate();doc.ActiveWindow.Visible=True;word.Visible=True
  doc.TrackRevisions=False;before=doc.Revisions.Count;handled=[]
  for i in range(doc.Revisions.Count,0,-1):
   if i>doc.Revisions.Count:continue
   r=doc.Revisions(i)
   if not newdate(r):continue
   handled.append(dict(type=r.Type,author=r.Author))
   if action=='reject':r.Reject()
   else:r.Accept()
  remaining_new=sum(newdate(r) for r in doc.Revisions)
  log[action]=dict(before=before,actions=len(handled),remaining=doc.Revisions.Count,remaining_new=remaining_new,handled=handled)
  print(action,log[action]['actions'],'remaining',doc.Revisions.Count,'remaining new',remaining_new,flush=True)
  doc.Save();doc.Close(SaveChanges=0);doc=None
  (O/'word_verification.json').write_text(json.dumps(log,ensure_ascii=False,indent=2),encoding='utf-8')
 log['opened_without_repair']=True
finally:
 if doc is not None:doc.Close(SaveChanges=0)
 word.UserName=oldname;word.UserInitials=oldinitials
 log['identity_restored']=word.UserName==oldname and word.UserInitials==oldinitials
 word.Quit(SaveChanges=0)
log['output_docx_unchanged']=sha(F)==initial
(O/'word_verification.json').write_text(json.dumps(log,ensure_ascii=False,indent=2),encoding='utf-8')
print('Complete',flush=True)
