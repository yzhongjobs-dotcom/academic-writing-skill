import os,sys,shutil,random,json
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); B=os.path.dirname(D); repo=os.path.dirname(os.path.dirname(B)); P=B+'/第27轮_整篇'; mode,O=sys.argv[1:3]
C=['D3','S01','S03','S07']
if mode=='写':
  for c in C:
    w=f'{O}/{c}'; os.makedirs(w); shutil.copytree(repo+'/skill-candidate/robotics-paper-writing',w+'/skill')
    shutil.copy(f'{P}/稿子/统稿前/{c}.md',w+'/全文.md'); shutil.copy(f'{P}/材料/{c}_材料.md',w+'/材料.md'); shutil.copy(f'{B}/第22轮_引言重写/材料/{c}_文献材料.md',w+'/文献材料.md')
  shutil.copy(P+'/统稿提示.md',O)
else:
  r=random.Random(28); key={}; rub=open(P+'/评审说明_整篇.md').read().split('\n---\n## 结果怎样使用')[0]
  for j in '甲乙':
    l=C[:]; r.shuffle(l); d=f'{O}/{j}'; os.makedirs(d); open(d+'/评审说明.md','w').write(rub)
    for i,c in enumerate(l,1):
      s=f'{d}/稿{i}'; os.makedirs(s); shutil.copy(f'{D}/稿子/{c}.md',s+'/全文.md'); shutil.copy(f'{P}/材料/{c}_材料.md',s+'/材料.md'); key[f'{j}/稿{i}']=c
  shutil.copy(P+'/诊断评审任务.md',O+'/任务.md'); json.dump(key,open(D+'/key.json','w'),ensure_ascii=False,indent=0)
