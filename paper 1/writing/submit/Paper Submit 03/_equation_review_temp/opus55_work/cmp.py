import zipfile,hashlib,sys
a=zipfile.ZipFile('before.docx');b=zipfile.ZipFile('current.docx')
na=set(a.namelist());nb=set(b.namelist())
print('only before',na-nb,'only current',nb-na)
for n in sorted(na&nb):
    if a.read(n)!=b.read(n): print('DIFF',n,len(a.read(n)),len(b.read(n)))
print('members',len(na))
