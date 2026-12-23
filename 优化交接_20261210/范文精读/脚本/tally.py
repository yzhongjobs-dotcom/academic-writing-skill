import re,pickle,os,concurrent.futures as cf
from collections import Counter
from contrib import go,papers
if not os.path.exists('abs.pkl'):
    with cf.ThreadPoolExecutor(4) as e: pickle.dump({x[1]:x[2] for x in e.map(go,papers()) if x},open('abs.pkl','wb'))
A=pickle.load(open('abs.pkl','rb')); n=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
rows=[l.rstrip('\n').split('|') for l in open('code.tsv',encoding='utf-8')]
bad=0; W=[]
for i,r in enumerate(rows):
    k=[x for x in A if x.startswith(r[0])]
    if not k: print('NOKEY',r[0]); continue
    t=n(A[k[0]]); W.append(len(A[k[0]].split()))
    for q in(r[4],r[7]):
        if q and n(q) not in t: print('QUOTE?',r[0],q); bad+=1
print('bad',bad,'rows',len(rows))
for name,S in(('三位作者',rows[:37]),('其他作者',rows[37:]),('合计',rows)):
    print('\n##',name,len(S))
    print('开头',Counter(r[1] for r in S),'层次',Counter(r[3] for r in S),'优势',Counter(r[5] for r in S),'位置',Counter(r[6] for r in S))
    M=[r for r in S if r[1]=='M']; P=[r for r in S if r[1]=='P']
    print('方法开头: 限制/区别句数',Counter(sum(c in'LX' for c in r[2].split()) for r in M))
    print('问题开头: M前句数',Counter((r[2].split().index('M') if 'M' in r[2].split() else r[2].split().index('D')) for r in P))
    print('理论句数',Counter(r[2].split().count('G') for r in S),'证据句数',Counter(sum(c in'ER' for c in r[2].split()) for r in S))
    print('设计相关句数DTKP',sorted(sum(c in'DTKPX' for c in r[2].split()) for r in S)[len(S)//2],'总句数中位',sorted(len(r[2].split()) for r in S)[len(S)//2])
    print('有K/P层且写优势',Counter((r[3],'有' if r[5] not in'ND' else '无') for r in S))
print([ (k,v[:1500]) for k,v in A.items() if k.startswith('bare')])
