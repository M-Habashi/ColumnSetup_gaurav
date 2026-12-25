from pathlib import Path
import requests, json, concurrent.futures, datetime
from pypdf import PdfReader
import fitz

ROOT = Path(__file__).resolve().parent
DATE = datetime.datetime.now(datetime.timezone.utc).isoformat()
PAPERS = {
    'P02': ('10.3389/fbuil.2023.1270996', 'https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2023.1270996/pdf'),
    'P03': ('10.3389/fbuil.2020.568742', 'https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2020.568742/pdf'),
    'P04': ('10.1061/JENMDT.EMENG-8390', 'https://arxiv.org/pdf/2404.01575'),
}
def get(pid, label, url):
    folder=ROOT/pid
    folder.mkdir(exist_ok=True)
    log={'label':label,'url':url,'acquired_at_utc':DATE}
    try:
        r=requests.get(url,timeout=55)
        log.update(http_status=r.status_code,final_url=r.url,content_type=r.headers.get('Content-Type'),bytes=len(r.content),pdf_signature=r.content.startswith(b'%PDF-'))
        if r.ok and log['pdf_signature']:
            path=folder/('original.pdf' if label=='official_pdf' else label+'.pdf')
            path.write_bytes(r.content)
            reader=PdfReader(path)
            with fitz.open(path) as document:
                pages=[p.get_text(sort=False) for p in document]
            text='\n\n'.join('===== PDF PAGE '+str(i+1)+' =====\n'+t for i,t in enumerate(pages))
            (folder/('fulltext.txt' if label=='official_pdf' else label+'_text.txt')).write_text(text,encoding='utf-8')
            log.update(local_file=path.name,page_count=len(pages),page_char_counts=[len(t) for t in pages],extracted_chars=len(text),pdf_metadata=dict(reader.metadata or {}))
        elif r.ok and label=='crossref':
            (folder/'crossref.json').write_text(json.dumps(r.json(),ensure_ascii=False,indent=2),encoding='utf-8')
        elif r.ok and label in ('arxiv_record','publisher_record'):
            (folder/(label+'.html')).write_text(r.text,encoding='utf-8')
    except Exception as e:
        log['error']=str(e)
    return pid,log
jobs=[]
for pid,(doi,url) in PAPERS.items():
    jobs.extend([(pid,'official_pdf',url),(pid,'crossref','https://api.crossref.org/works/'+doi)])
jobs.extend([
 ('P04','published_pdf','https://ascelibrary.org/doi/pdf/10.1061/JENMDT.EMENG-8390'),
 ('P04','publisher_record','https://ascelibrary.org/doi/10.1061/JENMDT.EMENG-8390'),
 ('P04','arxiv_record','https://arxiv.org/abs/2404.01575'),
])
logs={pid:[] for pid in PAPERS}
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
    for pid,log in ex.map(lambda j:get(*j), jobs):
        logs[pid].append(log)
        print(pid,json.dumps(log,ensure_ascii=True),flush=True)
for pid,entries in logs.items():
    (ROOT/pid/'acquisition_attempts.json').write_text(json.dumps(entries,indent=2,ensure_ascii=False),encoding='utf-8')

