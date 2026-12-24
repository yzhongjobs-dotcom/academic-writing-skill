import json,random,os,shutil,re
R='/d/桌面/正文writing skill/优化交接_20261210'.replace('/d/','D:/')
O={int(k):v for k,v in json.load(open('judge5/orig.json')).items()}
fix=[('bounded-ness','boundedness'),('conver-gence','convergence'),('intelli-gent','intelligent'),('out-side','outside'),('human-in-the-loopadaptivemanagementintheinnerloop.Consid-ering','human-in-the-loop adaptive management in the inner loop. Considering'),('exist-ing','existing'),('pro-posed','proposed'),('unstruc-tured','unstructured'),('com-pensate','compensate'),('com-pliance','compliance'),('tra-jectory','trajectory')]
for k in O:
    for a,b in fix: O[k]=O[k].replace(a,b)
g=lambda v,i:re.sub(r'\s+',' ',open(f'write/{v}/D{i}.md',encoding='utf-8').read().split('## Abstract')[1]).strip()
P=[(i,'orig',O[i]) for i in(1,2,3,4)]+[(i,'old',g('old',i)) for i in(1,4)]
random.seed(1224); random.shuffle(P); key={}
for j in 1,2:
    d=f'judge5/j{j}'; os.makedirs(d,exist_ok=True); shutil.copy(R+'/评审校准/评审说明_v5_摘要取舍.md',d+'/评审说明.md')
    out=''
    for n,(i,src,t) in enumerate(P,1):
        new=g('v5',i); first=(n%2==0)==(j==1)
        A,B=(new,t) if first else (t,new); key[f'j{j}-{n}']={'paper':i,'vs':src,'new':'A' if first else 'B'}
        out+=f'## 第 {n} 对（事实材料：材料_{i}.md）\n\n**A**\n\n{A}\n\n**B**\n\n{B}\n\n'
        shutil.copy(f'write/D{i}_材料.md',f'{d}/材料_{i}.md')
    open(d+'/稿件.md','w',encoding='utf-8').write(out)
json.dump(key,open('key5.json','w'),indent=1)
