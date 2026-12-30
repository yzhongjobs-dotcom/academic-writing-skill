import os,sys,random,json,shutil
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); B=os.path.dirname(D); O=sys.argv[1]; X=sys.argv[2] if len(sys.argv)>2 else D+'/稿子'; seed=int(sys.argv[3]) if len(sys.argv)>3 else 25
M={'D3':'w1','S03':'w1','S01':'w2','S07':'w2'}; r=random.Random(seed); key={}
S={'1':['e1/D3','e2/S01','e3/S07','e2/S03'],'2':['e4/D3','e4/S01','e1/S07','e3/S03']}
fan='\n\n---\n\n'.join(f'# 范文 {i+1}\n\n'+open(D+f'/检验/材料/{c}_原文.md').read() for i,c in enumerate(['P11','AER','G04']))
rub=open(D+'/评审说明_实验.md').read().split('\n---\n## 结果怎样使用')[0]
for j in '甲乙':
  for n,l in S.items():
    l=l[:]; r.shuffle(l); d=f'{O}/{j}{n}'; os.makedirs(d); open(d+'/评审说明.md','w').write(rub); open(d+'/范文.md','w').write(fan)
    for i,k in enumerate(l,1):
      c=k[3:]; s=f'{d}/稿{i}'; os.makedirs(s); t=open(f'{X}/{k}.md').read(); a=t.index('## Experiments'); open(s+'/稿件.md','w').write(t[a+len('## Experiments'):t.index('\n## 提纲')].strip()+'\n')
      m=open(f'{B}/第24轮_方法重写/稿子/{M[c]}/{c}.md').read(); open(s+'/背景.md','w').write('# 引言\n\n'+open(f'{B}/第23轮_方法现状/材料/引言/{c}_引言.md').read()+'\n\n# 方法\n\n'+m[m.index('## Method'):m.index('## 提纲')])
      shutil.copy(f'{D}/材料/{c}_实验材料.md',s+'/材料.md'); key[f'{j}{n}/稿{i}']=k
json.dump(key,open(O+'/key.json','w'),ensure_ascii=False,indent=0)
