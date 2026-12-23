import pymupdf as f,os,re,unicodedata,concurrent.futures as cf,sys
from phr import bad
D=('D:/桌面/论文','D:/桌面/正文writing skill/文献资料')
def go(p):
    try:
        d=f.open(p); ps=[unicodedata.normalize('NFKC',d[i].get_text()) for i in range(min(len(d),12))]
    except Exception: return
    t=re.sub(r'\s+',' ',re.sub(r'-\n','',' '.join(ps[:4])))
    head=t[:900]
    who=[w for w in('Yiming Jiang','Chenguang Yang','Yanan Li') if w.lower() in head.lower()]
    m=re.search(r'Abstract\s*[—–:-]*(.*?)(Index Terms|Note to Pract|I\. INTRO|Manuscript received|Keywords)',t)
    if not m: return
    body=t[m.end():]
    c=list(re.finditer(r'(contributions?|novelt(y|ies)|highlights?|features?|advantages?)[^.]{0,120}(as follows|summarized|listed|lie|are|include|:)',body))
    ct=body[max(0,c[0].start()-150):c[0].start()+1700] if c else 'NONE '+body[2500:3500]
    hs=[]
    for x in ps:
        for l in x.split('\n'):
            l=l.strip()
            if re.match(r'^([IVX]+\.|[A-G]\.)\s+[A-Z]',l) and len(l)<90: hs.append(l)
    return who,os.path.basename(p),m[1].strip(),ct,hs
def papers():
    seen={}
    for d in D:
        for p in os.listdir(d):
            if p.endswith('.pdf') and not bad.search(p.replace(' ','_')): seen.setdefault(re.sub(r'\W|_','',p.lower())[:45],d+'/'+p)
    return list(seen.values())
if __name__=='__main__':
    with cf.ThreadPoolExecutor(4) as e: R=[x for x in e.map(go,papers()) if x]
    A=[x for x in R if x[0]]; B=[x for x in R if not x[0]]
    with open('contrib_A.txt','w',encoding='utf-8') as o:
        for i,(w,n,a,c,h) in enumerate(sorted(A,key=lambda x:x[1]),1): o.write(f'## {i} {n[:75]}\nCONTRIB: {c}\nHEADS: {" | ".join(h)[:600]}\n\n')
    with open('others.txt','w',encoding='utf-8') as o:
        for i,(w,n,a,c,h) in enumerate(sorted(B,key=lambda x:x[1]),1): o.write(f'## {i} {n[:90]}\n{a[:1900]}\n\n')
    print(len(A),len(B)); print(*[x[1][:80] for x in sorted(B,key=lambda x:x[1])],sep='\n')
