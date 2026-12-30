import os,sys,random,json
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W=sys.argv[1]; O=sys.argv[2]  # W=打包写稿.py 的输出
r=random.Random(261); key={}; S={'1':['e1/D3','e2/S01','e3/S07','e2/S03'],'2':['e4/D3','e4/S01','e1/S07','e3/S03']}
rd=lambda p:open(p).read()
fan='\n\n---\n\n'.join(f'# 范文 {i+1}\n\n'+rd(D+f'/检验/材料/{c}_原文.md') for i,c in enumerate(['G01','P06','AER','G10']))
rub=rd(D+'/评审说明_结论.md').split('\n---\n## 结果怎样使用')[0]
for j in '甲乙':
  for n,l in S.items():
    l=l[:]; r.shuffle(l); d=f'{O}/{j}{n}'; os.makedirs(d); open(d+'/评审说明.md','w').write(rub); open(d+'/范文.md','w').write(fan)
    for i,k in enumerate(l,1):
      e,c=k.split('/'); s=f'{d}/稿{i}'; os.makedirs(s); t=rd(f'{D}/稿子/{k}.md'); a=t.index('## Conclusion')+len('## Conclusion')
      open(s+'/稿件.md','w').write(t[a:t.index('\n## 提纲')].strip()+'\n'); m=f'{W}/{e}/材料/{c}/'
      open(s+'/背景.md','w').write('\n\n'.join(f'# 【{x}】\n\n'+rd(m+y+'.md') for x,y in [('引言','引言'),('方法','方法'),('实验','实验'),('作者说到的局限和打算','局限与打算')])); key[f'{j}{n}/稿{i}']=k
json.dump(key,open(D+'/诊断_key.json','w'),ensure_ascii=False,indent=0)
