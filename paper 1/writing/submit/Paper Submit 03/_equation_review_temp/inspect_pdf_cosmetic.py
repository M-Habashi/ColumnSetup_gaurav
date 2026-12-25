from pathlib import Path
import pdfplumber,json,re
p=Path.cwd(); base=json.loads((p/'before_word/before_manifest.json').read_text()); loc=json.loads((p/'before_word/equation_label_locations.json').read_text())
with pdfplumber.open(p/'before_word/word_before_final_view.pdf') as b,pdfplumber.open(p/'after_word/word_after_final_view.pdf') as a:
 print('pages',len(b.pages),len(a.pages))
 for n in [1,7,32,33,34,35,36,43,49,50,51,64,68,71,75,76,81,82]:
  e=base['equations'][n-1]; pg=a.pages[e['word_page']-1]; matches=pg.search(r'\('+str(n)+r'\)',return_groups=False)
  print(n,'old',loc[str(n)],'crop',e['crop_points'],'new',[(tuple(round(m[k],2) for k in ['x0','top','x1','bottom'])) for m in matches])
