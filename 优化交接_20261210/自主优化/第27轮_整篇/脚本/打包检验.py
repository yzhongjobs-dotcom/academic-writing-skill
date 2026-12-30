import os,sys,shutil,random,json
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O=sys.argv[1]
G=[['TOUCH','S05','X2'],['UVF','FDV','SWE'],['NAA','S13','S10'],['RLI','S08','FTN']]
r=random.Random(2701); key={}; rub=open(D+'/评审说明_整篇.md').read().split('\n---\n## 结果怎样使用')[0]
for j in '甲乙':
  for n,g in enumerate(G,1):
    g=g[:]; r.shuffle(g); d=f'{O}/{j}{n}'; os.makedirs(d); open(d+'/评审说明.md','w').write(rub)
    for i,c in enumerate(g,1):
      s=f'{d}/稿{i}'; os.makedirs(s); b=D+f'/检验/改坏/{c}_改坏.md'
      shutil.copy(b if os.path.exists(b) else D+f'/检验/材料/{c}.md',s+'/全文.md'); key[f'{j}{n}/稿{i}']=c
json.dump(key,open(D+'/检验/key.json','w'),ensure_ascii=False,indent=0)
