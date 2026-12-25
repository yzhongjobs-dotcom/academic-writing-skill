import json,random,os,shutil,re
R='D:/桌面/正文writing skill/优化交接_20261210'
src=open('pack5.py',encoding='utf-8').read()
O={int(k):v for k,v in json.load(open('judge5/orig.json')).items()}
exec(src[src.index('fix=['):src.index('g=lambda')])
g=lambda v,i:re.sub(r'\s+',' ',open(f'write/{v}/D{i}.md',encoding='utf-8').read().split('## Abstract')[1]).strip()
random.seed(1225); key={}
S1=[(i,'old',g('old',i)) for i in(1,3,4)]; S2=[(i,'orig',O[i]) for i in(1,3,4)]
random.shuffle(S1); random.shuffle(S2)
for j in 1,2:
    d=f'judge6/j{j}'; os.makedirs(d,exist_ok=True); shutil.copy(R+'/评审校准/评审说明_v5_摘要取舍.md',d+'/评审说明.md')
    n=0
    for part,S in ('一',S1),('二',S2):
        out=''
        for i,s,t in S:
            n+=1; new=g('v6',i); first=(n%2==0)==(j==1)
            A,B=(new,t) if first else (t,new); key[f'j{j}-{n}']={'paper':i,'vs':s,'new':'A' if first else 'B'}
            out+=f'## 第 {n} 对（事实材料：材料_{i}.md）\n\n**A**\n\n{A}\n\n**B**\n\n{B}\n\n'
            shutil.copy(f'write/D{i}_材料.md',f'{d}/材料_{i}.md')
        open(f'{d}/稿件{part}.md','w',encoding='utf-8').write(out)
json.dump(key,open('key6.json','w'),indent=1); print({k:list(v.values()) for k,v in key.items()})
