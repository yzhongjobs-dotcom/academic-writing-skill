import os,sys,shutil,random,json
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); M=D+'/检验/材料/'; O=sys.argv[1]
G=[['TOUCH','SWE','THR','ETA','FDV','NAA'],['HQP','TELE','RDP','MCR','KINE','ELM']]
BAD={'SWE','TELE','FDV','MCR','ETA','ELM'}; r=random.Random(2601); key={}
fan='\n\n---\n\n'.join(f'# 范文 {i+1}\n\n'+open(M+c+'_原文.md').read() for i,c in enumerate(['G01','P06','AER','G10']))
rub=open(D+'/评审说明_结论.md').read().split('\n---\n## 结果怎样使用')[0]
for j in '甲乙':
  for n,g in enumerate(G,1):
    g=g[:]; r.shuffle(g); d=f'{O}/{j}{n}'; os.makedirs(d); open(d+'/评审说明.md','w').write(rub); open(d+'/范文.md','w').write(fan)
    for i,c in enumerate(g,1):
      s=f'{d}/稿{i}'; os.makedirs(s); shutil.copy(D+f'/检验/改坏/{c}_改坏.md' if c in BAD else M+c+'_原文.md',s+'/稿件.md'); shutil.copy(M+c+'_背景.md',s+'/背景.md'); key[f'{j}{n}/稿{i}']=c
json.dump(key,open(D+'/检验/key_第一次.json','w'),ensure_ascii=False,indent=0)
