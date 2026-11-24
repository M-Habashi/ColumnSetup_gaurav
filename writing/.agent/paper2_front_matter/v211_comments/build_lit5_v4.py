import io,re,difflib
old="Among the reviewed studies, predictive analyses act before loading, online indicators warn without updating the controller and adaptive compensation targets tracking. Even the stability-directed interventions respond to quantities other than the margin of the outer controller loop or were not tested with a degrading physical specimen. Online estimation of this margin coupled to controller adaptation has therefore not been verified experimentally while a physical specimen loses stiffness. Because Gomaa et al. [12] proposed the NCF OSI and showed the gain-amplification mechanism in virtual hybrid simulations, two experimental questions remain. First, does the stiffness loss of a physical specimen amplify the gain of the outer controller loop as the virtual tests predicted? Second, can the NCF margin be estimated online from measured signals to adapt the outer controller, so that the test completes safely with good tracking?"
def track(new):
    a,b=old.split(' '),new.split(' '); out=[]
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if op=='equal': out.append(' '.join(a[i1:i2]))
        else:
            if i2>i1: out.append('<del>'+' '.join(a[i1:i2])+'</del>')
            if j2>j1: out.append('<ins>'+' '.join(b[j1:j2])+'</ins>')
    return ' '.join(out)
h=io.open('draft_lit5_v3.html',encoding='utf-8').read()
m=re.search(r'<p class="tag">Changed:.*?</p>\s*<p data-toggle[^>]*>.*?</p>',h,re.S)
blocks=''
for name,f in [('Draft A: Opus 5.5 (high)','lit5_v4_opus.txt'),('Draft B: Gemini 4 Neon (high)','lit5_v4_gemini.txt')]:
    t=io.open(f,encoding='utf-8').read().strip()
    blocks+=f'<p class="tag">{name}, paragraph 5 against v216 ({len(t.split())} words)</p>\n<p data-toggle>{track(t)}</p>\n'
h=h[:m.start()]+blocks+h[m.end():]
h=re.sub(r'(<p class="meta">).*?(</p>)',r'\g<1>Section 1.1 paragraph 5, two candidate rewrites against v216 (no pipeline). Gap first: predictive analyses rely on prior knowledge of the dynamics, online indicators end in termination, adaptive controllers target tracking. Then the NCF OSI proposed by Gomaa et al. [12] addresses it, then experimental verification. Double-click a paragraph to toggle tracked and clean views.\g<2>',h,count=1,flags=re.S)
h=re.sub(r'<title>.*?</title>','<title>Paper 2 paragraph 5: Opus vs Gemini drafts</title>',h,flags=re.S)
io.open('draft_lit5_v4.html','w',encoding='utf-8').write(h)
print('ok')
