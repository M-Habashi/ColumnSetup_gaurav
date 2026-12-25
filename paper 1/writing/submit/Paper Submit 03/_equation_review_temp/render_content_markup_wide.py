from pathlib import Path
import win32com.client,json,hashlib
P=Path(__file__).resolve().parent;O=P/'after_content';F=O/'SCHM_Main_Manuscript_Rev2_tracked_content.docx';AUTHOR='Mohamed Ali Habash Gomaa'
initial=hashlib.sha256(F.read_bytes()).hexdigest();w=win32com.client.DispatchEx('Word.Application');w.Visible=False;w.DisplayAlerts=0;name,initials=w.UserName,w.UserInitials;d=None
try:
 w.UserName=AUTHOR;w.UserInitials='MAHG';w.Options.UpdateFieldsAtPrint=False;w.Options.UpdateLinksAtPrint=False
 d=w.Documents.Open(FileName=str(F),ReadOnly=True,AddToRecentFiles=False,Visible=False,OpenAndRepair=False,ConfirmConversions=False,NoEncodingDialog=True)
 d.TrackRevisions=False;d.PageSetup.PageWidth=842
 d.ActiveWindow.View.RevisionsView=0;d.ActiveWindow.View.RevisionsMode=1;d.ActiveWindow.View.RevisionsFilter.Markup=2;d.ActiveWindow.View.ShowRevisionsAndComments=True;d.ShowRevisions=True;d.PrintRevisions=True
 d.Repaginate();pages=d.ComputeStatistics(2)
 print('Exporting wide all-markup PDF',pages,flush=True)
 d.ExportAsFixedFormat(OutputFileName=str(O/'word_content_markup.pdf'),ExportFormat=17,OpenAfterExport=False,OptimizeFor=0,Range=0,Item=7,IncludeDocProps=True,CreateBookmarks=0,DocStructureTags=True,BitmapMissingFonts=True)
finally:
 if d is not None:d.Close(SaveChanges=0)
 w.UserName=name;w.UserInitials=initials;restored=w.UserName==name and w.UserInitials==initials;w.Quit(SaveChanges=0)
assert hashlib.sha256(F.read_bytes()).hexdigest()==initial
(O/'markup_wide_render.json').write_text(json.dumps(dict(page_width_points=842,pages=pages,reason='Review PDF uses a wider page so tracked math deletions and insertions fit in full. DOCX page setup is unchanged.',docx_unchanged=True,identity_restored=restored),indent=2),encoding='utf-8')
