from pathlib import Path
import json, hashlib, fitz, datetime

ROOT=Path(__file__).resolve().parent
DATE='2026-11-03'
def write_json(path,value):
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
search=json.loads((ROOT/'scite_search_group_a.json').read_text(encoding='utf-8'))
hits=json.loads(search['content'][0]['text'])['hits']
coverage={
 'P02': [
  ('Opening/title/authors/abstract',1,1,None),
  ('1 Introduction',2,3,'1 Introduction'),
  ('2 Reference model',3,4,'2 Reference model'),
  ('3 Benchmark problem definition',4,16,'3 Benchmark problem'),
  ('4 Virtual maRTHS (vmaRTHS) implementation',16,20,'4 Virtual maRTHS (vmaRTHS)'),
  ('5 Example implementation: maRTHS',20,24,'5 Example implementation: maRTHS'),
  ('6 Closing remarks (conclusion)',25,26,'6 Closing remarks'),
  ('References',27,28,'References')],
 'P03': [
  ('Opening/title/authors/abstract',1,1,None),
  ('INTRODUCTION',1,2,'INTRODUCTION'),
  ('FRAMEWORK DESCRIPTION',2,7,'FRAMEWORK DESCRIPTION'),
  ('NUMERICAL VALIDATION',7,12,'NUMERICAL VALIDATION'),
  ('CONCLUSIONS',12,12,'CONCLUSIONS'),
  ('REFERENCES',12,13,'REFERENCES')],
 'P04': [
  ('Opening/title/authors/abstract',1,1,'ABSTRACT:'),
  ('1. INTRODUCTION',1,1,'1. INTRODUCTION'),
  ('2. FRAMEWORK OVERVIEW',1,2,'2. FRAMEWORK OVERVIEW'),
  ('3. APPLICATION',2,4,'3. APPLICATION'),
  ('4. CONCLUSIONS',4,4,'4. CONCLUSIONS'),
  ('REFERENCES',5,5,'REFERENCES')],
}
reports=[]
for pid in ['P02','P03','P04']:
    folder=ROOT/pid
    crossref=json.loads((folder/'crossref.json').read_text(encoding='utf-8'))['message']
    doi=crossref['DOI']
    authors=[' '.join([a.get('given',''),a.get('family','')]).strip() for a in crossref['author']]
    title=crossref['title'][0]
    attempts=json.loads((folder/'acquisition_attempts.json').read_text(encoding='utf-8'))
    download=next(x for x in attempts if x['label']=='official_pdf')
    pdf=folder/'original.pdf'
    with fitz.open(pdf) as doc:
        pages=[page.get_text(sort=False) for page in doc]
    text=(folder/'fulltext.txt').read_text(encoding='utf-8')
    checks=[]
    for label,first,last,needle in coverage[pid]:
        found=needle is None or needle.casefold() in '\n'.join(pages[first-1:last]).casefold()
        checks.append({'section':label,'pdf_pages':[first,last],'verified':found})
    assert all(c['verified'] for c in checks),(pid,checks)
    assert pdf.read_bytes().startswith(b'%PDF-')
    assert all(len(p.strip())>0 for p in pages)
    assert len(text)>15000
    validation={
      'pdf_signature':'%PDF-','page_count':len(pages),
      'sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),
      'text_extraction':'PyMuPDF get_text(sort=False), every PDF page, with explicit PDF page separators',
      'extracted_chars':len(text),'page_text_chars':[len(p) for p in pages],
      'all_pdf_pages_extracted':True,'section_coverage':checks,
      'visual_check':'First PDF page rendered and inspected for title, author order, publication/version identity.',
      'limitations':'Plain text retains embedded text and figure/table captions. PDF remains authoritative for figures, tables, mathematical layout, and glyph rendering.'
    }
    write_json(folder/'validation.json',validation)
    scite=next(h for h in hits if h['doi'].lower()==doi.lower())
    write_json(folder/'scite_search.json',scite)
    if pid=='P04':
        write_json(folder/'scite_arxiv_search.json',next(h for h in hits if h['doi'].lower()=='10.48550/arxiv.2404.01575'))
    raw=json.loads((folder/'scite_fulltext_response.json').read_text(encoding='utf-8'))
    if isinstance(raw,list):
        scite_text=''.join(page['text'] for page in raw)
        assert all(p['source']=='fulltext' and not p['contentDenied'] for p in raw)
        assert len(scite_text)==raw[0]['totalChars'] and not raw[-1]['hasMore']
        (folder/'scite_fulltext.txt').write_text(scite_text,encoding='utf-8')
        scite_status='complete_fulltext'
        scite_details={'source':'fulltext','contentDenied':False,'paging_length_max':8000,'pages':len(raw),'total_chars':len(scite_text),'hasMore_final':False}
    else:
        status=json.loads(raw['content'][0]['text'])
        scite_status='unavailable_no_readable_text'
        scite_details={'source':status.get('source'),'contentDenied':status['contentDenied'],'total_chars':status['totalChars'],'message':status.get('message')}
    version='publisher version of record'
    year=crossref['published']['date-parts'][0][0]
    notes=[
      'Author names and order checked against PDF title page and complete Crossref record. Scite search lists only the first three authors.',
      'Scite search returned no editorialNotices field for this DOI. No notice was reported by this check, which is not a guarantee that none exists.',
      'Original PDF downloaded directly from official public source without credentials or access-restriction bypass.',
      validation['limitations']
    ]
    published=None
    version_doi=doi
    if pid=='P04':
        published={'title':title,'authors':authors[:],'year':2025,'doi':doi,'journal':'Journal of Engineering Mechanics','volume':'151','issue':'8','article_number':'04025037','source_url':'https://ascelibrary.org/doi/abs/10.1061/JENMDT.EMENG-8390','local_original':None,'full_text_status':'not_acquired_http_403'}
        title='Real-Time Hybrid Simulation for Infrastructure Degradation Assessment: Conceptual Framework and Illustrative Application'
        version='arXiv preprint 2404.01575v1, submitted 2024-04-02'
        year=2024
        version_doi='10.48550/arXiv.2404.01575'
        notes.extend([
          'ONE paper record includes the 2025 published work and its 2024 preprint. Stored title and year refer to the acquired preprint. Primary doi identifies the published work. version_doi identifies the acquired preprint.',
          'Acquired-version complete author names/order verified in arXiv record and title page. The PDF prints Ingrid Madera Sierra and Shirley Dyke without middle initials. The arXiv record expands them to Ingrid E. Madera Sierra and Shirley J. Dyke.',
          'Official ASCE published PDF and landing page returned HTTP 403. Scite published read_fulltext returned zero characters with contentDenied=true. Official arXiv PDF was therefore used as the lawful fallback.',
          'Scite arXiv metadata marked the paper OA, but read_fulltext returned zero characters with contentDenied=true and no source field. No abstract or snippets were saved as fulltext.txt.',
          'arXiv submission history contains v1 only, dated Tue, 2 Apr 2024 02:10:28 UTC. Its 5-page PDF is the complete preprint, not the later journal version.',
          'Publisher record independently verified through public search result and Crossref. Published title and expanded author names differ slightly from the preprint.',
          'Although the preprint introduction cites a habitat application, this assigned paper itself concerns structural degradation and rubber seismic isolators.'
        ])
    else:
        notes.append('Scite full text paged to exhaustion in chunks <=8000 characters. PDF extraction also includes opening metadata, abstract, references, and captions.')
    metadata={
      'id':pid,'title':title,'authors':authors,'year':year,'doi':doi,
      'dyke_coauthor':True,'version':version,'version_doi':version_doi,
      'source_url':download['final_url'],'source_record_url':('https://arxiv.org/abs/2404.01575v1' if pid=='P04' else 'https://doi.org/'+doi),
      'full_text_status':'complete_pdf_and_extracted_text','scite_fulltext_status':scite_status,
      'local_original':'original.pdf','local_text':'fulltext.txt','editorial_notices':scite.get('editorialNotices',[]),
      'editorial_notices_check':'Scite search_literature: editorialNotices field absent, none reported',
      'acquisition_date':DATE,'acquired_at_utc':download['acquired_at_utc'],
      'page_count':len(pages),'sha256':validation['sha256'],'section_coverage':checks,
      'scite_details':scite_details,'published_version':published,'notes':notes
    }
    write_json(folder/'metadata.json',metadata)
    source=[
      '# '+pid+' acquisition source','',
      '- Acquisition date: '+DATE+' ('+download['acquired_at_utc']+').',
      '- Exact acquired title: '+title,
      '- Complete authors in verified order: '+', '.join(authors)+'.',
      '- Acquired year/version: '+str(year)+' / '+version+'.',
      '- Published-work DOI: https://doi.org/'+doi,
      '- Acquired-version DOI: https://doi.org/'+version_doi,
      '- Official download URL: '+download['url'],
      '- Resolved download URL: '+download['final_url'],
      '- Source record: '+metadata['source_record_url'],
      '- Local complete original: [original.pdf](original.pdf).',
      '- Local complete extraction: [fulltext.txt](fulltext.txt).',
      '- PDF validation: %PDF- signature, '+str(len(pages))+' pages, all pages extracted, '+str(len(text))+' text characters.',
      '- SHA-256: '+validation['sha256'],
      '- Scite status: '+scite_status+'. Details: '+json.dumps(scite_details)+'.',
      '- Editorial notices: Scite search_literature did not return an editorialNotices field. No notice reported, not an independent guarantee.',
      '- Metadata evidence: [Crossref record](crossref.json), [Scite record](scite_search.json), PDF title page'+(', [arXiv record](arxiv_record.html)' if pid=='P04' else '')+'.',
      '- Access attempts and HTTP results: [acquisition_attempts.json](acquisition_attempts.json).',
      '- Extraction and section validation: [validation.json](validation.json).','',
      '## Verified coverage','',
      '| Material | PDF pages | Verified |','| --- | --- | --- |'
    ]
    for c in checks:
        a,b=c['pdf_pages']; source.append('| '+c['section']+' | '+str(a)+('–'+str(b) if a!=b else '')+' | Yes |')
    source.extend(['','## Version and access notes','']+['- '+n for n in notes])
    if published:
        source.extend(['','## Published-version bibliographic record','',
          published['title']+'. '+', '.join(published['authors'])+'. (2025). Journal of Engineering Mechanics, 151(8), 04025037. https://doi.org/'+doi+'.',
          'Published PDF not acquired. The saved preprint must not be described as the published full text.',
          'Public publisher metadata: https://ascelibrary.org/doi/abs/10.1061/JENMDT.EMENG-8390'])
    else:
        source.extend(['','## Rights','',
          'Official Frontiers open-access article. CC BY 4.0 license is stated in the original PDF and Crossref metadata.'])
    source.extend(['','## Reference','',', '.join(authors)+'. ('+str(year)+'). '+title+'. '+('arXiv:2404.01575v1.' if pid=='P04' else 'Frontiers in Built Environment, '+str(crossref['volume'])+'.')+' https://doi.org/'+version_doi,''])
    (folder/'source.md').write_text('\n'.join(source),encoding='utf-8')
    reports.append(metadata)
lines=['# Group A acquisition report','','Acquired on 2026-11-03. Reserved IDs P02, P03, P04 only. All three are structural RTHS research papers with Shirley J. Dyke as coauthor. P04 is counted once across its two versions. No manuscript, existing guide, or main/ files changed.','',
 '| ID | Acquired version | Pages | Full text | Scite |',
 '| --- | --- | --- | --- | --- |']
for m in reports:
    lines.append('| ['+m['id']+']('+m['id']+'/source.md) | '+m['version']+' | '+str(m['page_count'])+' | Original PDF + every-page fulltext.txt | '+m['scite_fulltext_status']+' |')
lines.extend(['','Each paper folder contains original.pdf, fulltext.txt, source.md, metadata.json, validation.json, acquisition_attempts.json, Crossref and Scite evidence, and a rendered first page. P02/P03 also retain the complete paged Scite body in scite_fulltext.txt and all raw paging responses. The extracted text includes opening material, introduction, methods/body/results, conclusion or closing remarks, and references. Figures and mathematical layout remain authoritative in the original PDFs.','',
 '## Access limitation and fallback','',
 'P04 published-work DOI https://doi.org/10.1061/JENMDT.EMENG-8390 returned no readable Scite text. The official ASCE PDF and landing page returned HTTP 403. The official arXiv PDF https://arxiv.org/pdf/2404.01575 was acquired successfully instead. Its source record confirms v1, submitted 2024-04-02, 5 pages and 4 figures. Scite also returned zero readable characters for the arXiv DOI despite its OA search flag. No login or access restriction was bypassed.','',
 'The acquired P04 title/year are the 2024 preprint, “Real-Time Hybrid Simulation for Infrastructure Degradation Assessment: Conceptual Framework and Illustrative Application.” Its separate published_version metadata preserves the 2025 title, “Real-Time Hybrid Simulation for Degradation Assessment: Conceptual Framework and Illustrative Example.” The later journal PDF remains unavailable in this acquisition.','',
 '## Editorial checks','',
 'Scite search_literature checked all three published DOIs and the P04 arXiv DOI. No editorialNotices fields were returned. This is recorded as no notice reported, not affirmative proof that no notice exists. Raw Scite evidence is retained.','',
 '## References',''])
for m in reports:
    lines.append(', '.join(m['authors'])+'. ('+str(m['year'])+'). '+m['title']+'. '+('arXiv:2404.01575v1.' if m['id']=='P04' else 'Frontiers in Built Environment.')+' https://doi.org/'+m['version_doi'])
    lines.append('')
(ROOT/'group_a.md').write_text('\n'.join(lines),encoding='utf-8')
print(json.dumps([{'id':m['id'],'pages':m['page_count'],'year':m['year'],'version':m['version'],'status':m['full_text_status']} for m in reports],indent=2))

