import os,sys,shutil,json
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); M=D+'/检验/材料/'; O=sys.argv[1]
G={'甲1':['EXO','FTN','BIM','TOUCH'],'甲2':['HQP','COOP','SWE','UVF'],'乙1':['MHI','TOUCH','COOP','EXO'],'乙2':['UVF','BIM','FCS','HQP']}
F={'FTN','SWE','MHI','FCS'}; key={}
fan='\n\n---\n\n'.join(f'# 范文 {i+1}\n\n'+open(M+c+'_原文.md').read() for i,c in enumerate(['P11','K16','AER']))
R=open(D+'/评审说明_方法.md').read().split('\n---\n## 结果怎样使用')[0]
for g,l in G.items():
  d=f'{O}/{g}'; os.makedirs(d); open(d+'/评审说明.md','w').write(R); open(d+'/范文.md','w').write(fan)
  for i,c in enumerate(l,1):
    s=f'{d}/稿{i}'; os.makedirs(s); shutil.copy(M+c+'_原文.md' if c in F else D+f'/检验/改坏/{c}_改坏.md',s+'/稿件.md'); shutil.copy(M+c+'_背景.md',s+'/背景.md'); key[f'{g}/稿{i}']=c
json.dump(key,open(D+'/检验/复判_key.json','w'),ensure_ascii=False,indent=0)
