import zipfile,re,sys
sys.stdout.reconfigure(encoding='utf-8')
x=zipfile.ZipFile(sys.argv[1]).read('word/document.xml').decode('utf8')
print(len(re.findall(r'SEQ Equation',x)), 'SEQ instr')
print(len(re.findall(r'<w:fldSimple[^>]*SEQ',x)),'fldSimple')
bm=re.findall(r'<w:bookmarkStart [^>]*w:name="(eq[^"]*)"',x); print(len(bm),bm[:5],bm[-5:])
print(len(re.findall(r'<m:oMathPara',x)),'oMathPara',len(re.findall(r'<m:oMath>',x)),'oMath')
print(len(re.findall(r'<m:eqArr',x)),'eqArr')
i=x.find('w:name="eq_01"'); print(x[i-200:i+3000])
