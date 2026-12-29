import re,subprocess,glob,os
for f in sorted(glob.glob('*.pdf')+glob.glob('学习组/*.pdf')):
    t=subprocess.run(['pdftotext','-l','4',f,'-'],capture_output=True,text=True).stdout
    m=re.search(r'I\.?\s*I\s*NTRODUCTION|I\s*NTRODUCTION|1\.?\s+Introduction|^Introduction',t,re.M)
    s=m.end() if m else 0
    e=re.search(r'\n\s*(II\.\s|2\.?\s+[A-Z][a-z]+)',t[s:])
    b=t[s:s+e.start()] if e else t[s:s+12000]
    b=re.sub(r'-\n','',b); 
    name=re.sub(r'\W+','_',os.path.basename(f)[:-4])[:60]
    open(f'/tmp/r21/intro/{name}.txt','w').write(b)
    print(len(b.split()),'OK' if m else 'NOINTRO','end' if e else 'NOEND',name)
