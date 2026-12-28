import json,random,os,shutil,re
R='D:/桌面/正文writing skill/优化交接_20261210'
g=lambda v,i:re.sub(r'\s+',' ',re.split(r'## Abstract\s*\n',open(f'write/{v}/D{i}.md',encoding='utf-8').read())[1].split('\n## ')[0]).strip()
random.seed(1232); key={}
S=[1,3,4]; random.shuffle(S)
for j in 1,2:
    d=f'judge11/j{j}'; os.makedirs(d,exist_ok=True); shutil.copy(R+'/评审校准/评审说明_v5_摘要取舍.md',d+'/评审说明.md')
    out=''
    for n,i in enumerate(S,1):
        new=g('v11',i); old=g('v9',i); first=(n%2==1)==(j==1)
        A,B=(new,old) if first else (old,new); key[f'j{j}-{n}']={'paper':i,'new':'A' if first else 'B'}
        out+=f'## 第 {n} 对（事实材料：材料_{i}.md）\n\n**A**\n\n{A}\n\n**B**\n\n{B}\n\n'
        shutil.copy(f'write/D{i}_材料.md',f'{d}/材料_{i}.md')
    open(f'{d}/稿件.md','w',encoding='utf-8').write(out)
json.dump(key,open('key11.json','w'),indent=1); print(key)
for i in (1,3,4): print(i,len(g('v9',i).split()),len(g('v11',i).split()))
