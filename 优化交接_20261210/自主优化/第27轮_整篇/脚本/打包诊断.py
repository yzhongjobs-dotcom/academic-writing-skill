import os,sys,shutil,random,json
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O=sys.argv[1]
S={'1':['统稿前/D3','统稿后/S01','统稿前/S03','统稿后/S07'],'2':['统稿后/D3','统稿前/S01','统稿后/S03','统稿前/S07']}
r=random.Random(2702); key={}; rub=open(D+'/评审说明_整篇.md').read().split('\n---\n## 结果怎样使用')[0]
for j in '甲乙':
  for n,l in S.items():
    l=l[:]; r.shuffle(l); d=f'{O}/{j}{n}'; os.makedirs(d); open(d+'/评审说明.md','w').write(rub)
    for i,k in enumerate(l,1):
      s=f'{d}/稿{i}'; os.makedirs(s); shutil.copy(f'{D}/稿子/{k}.md',s+'/全文.md'); shutil.copy(f'{D}/材料/{k[-3:].strip("/")}_材料.md',s+'/材料.md'); key[f'{j}{n}/稿{i}']=k
json.dump(key,open(D+'/诊断_key.json','w'),ensure_ascii=False,indent=0)
