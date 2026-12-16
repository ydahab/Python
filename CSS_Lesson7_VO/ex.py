import zipfile,re,html
z=zipfile.ZipFile('CSS_Lesson7_Transitions_and_Animations.pptx')
names=z.namelist()
n=len([x for x in names if re.match(r'ppt/slides/slide\d+\.xml$',x)])
# order by presentation.xml rels
pres=z.read('ppt/presentation.xml').decode(); rels=z.read('ppt/_rels/presentation.xml.rels').decode()
rid=re.findall(r'<p:sldId [^>]*r:id="(rId\d+)"',pres); tgt=dict(re.findall(r'Id="(rId\d+)"[^>]*Target="([^"]+)"',rels)); tgt.update({a:b for b,a in re.findall(r'Target="([^"]+)"[^>]*Id="(rId\d+)"',rels)})
order=[tgt[r] for r in rid]
out=[]
for k,t in enumerate(order,1):
    f='ppt/'+t; x=z.read(f).decode('utf8')
    paras=re.findall(r'<a:p>.*?</a:p>|<a:p .*?</a:p>',x,flags=re.S)
    tx=[html.unescape(''.join(re.findall(r'<a:t>(.*?)</a:t>',p,flags=re.S))) for p in paras]; tx=[a for a in tx if a.strip()]
    nf='ppt/notesSlides/notesSlide'+re.search(r'slide(\d+)',t).group(1)+'.xml'; note=''
    if nf in names: y=z.read(nf).decode('utf8'); note=html.unescape(' '.join(re.findall(r'<a:t>(.*?)</a:t>',y)))
    out.append(f"### Slide {k} ({t})\n"+"\n".join(tx)+(f"\nNOTES: {note}" if note.strip() else ''))
open('slides.txt','w').write("\n".join(out)); print(len(order))
