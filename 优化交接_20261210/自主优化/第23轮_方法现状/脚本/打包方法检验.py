import os,sys,shutil,random,json
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); M=D+'/检验/材料/'; O=sys.argv[1]
次=sys.argv[2] if len(sys.argv)>2 else '1'
G=[['TELE','RRL','SWE'],['FTN','ILCW','VPI'],['MHI','FTD','SILC'],['THR','IRLA','FCS']] if 次=='2' else [['AUV','EXO','DMPV'],['CTS','UVF','COOP'],['NNT','BIM','FDV'],['ALI','HQP','TOUCH']]
BAD={'FTD','RRL','ILCW','IRLA','SILC','VPI'} if 次=='2' else {'EXO','HQP','COOP','BIM','UVF','TOUCH'}; r=random.Random(2300+int(次)); key={}
fan='\n\n---\n\n'.join(f'# 范文 {i+1}\n\n'+open(M+c+'_原文.md').read() for i,c in enumerate(['P11','K16','AER']))
for j in '甲乙':
  for n,g in enumerate(G,1):
    g=g[:]; r.shuffle(g); d=f'{O}/{j}{n}'; os.makedirs(d); shutil.copy(D+'/评审说明_方法.md',d+'/评审说明.md'); open(d+'/范文.md','w').write(fan)
    for i,c in enumerate(g,1):
      s=f'{d}/稿{i}'; os.makedirs(s); shutil.copy(D+f'/检验/改坏/{c}_改坏.md' if c in BAD else M+c+'_原文.md',s+'/稿件.md'); shutil.copy(M+c+'_背景.md',s+'/背景.md'); key[f'{j}{n}/稿{i}']=c
json.dump(key,open(O+'/key.json','w'),ensure_ascii=False,indent=0)
