"""把 8 份方法稿打包成 4 名评审的文件夹。用法：python 打包诊断评审.py <稿子目录 run> <输出>"""
import sys,os,re,shutil,json
run,out=sys.argv[1:3]; D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G={'甲1':['w1/D3','w2/S07','w3/S01','w4/S03'],'乙1':['w3/S01','w4/S03','w1/D3','w2/S07'],
   '甲2':['w3/D3','w4/S07','w2/S01','w1/S03'],'乙2':['w2/S01','w1/S03','w3/D3','w4/S07']}
note=open(f'{D}/评审说明_方法.md').read().split('\n---\n## 结果怎样使用')[0]
key={}
for r,l in G.items():
    F=f'{out}/{r}'; os.makedirs(F); open(F+'/评审说明.md','w').write(note); shutil.copy('/tmp/r23/ev3/甲1/范文.md',F)
    for i,x in enumerate(l,1):
        w,c=x.split('/'); P=f'{F}/稿{i}'; os.makedirs(P); key[f'{r}_稿{i}']=x
        s=open(f'{run}/{w}/稿子/{c}.md').read()
        m=re.search(r'## Method\s*\n(.*?)^## 提纲',s,re.S|re.M).group(1).strip()
        open(P+'/稿件.md','w').write(m+'\n')
        shutil.copy(f'{D}/材料/引言/{c}_引言.md',P+'/背景.md'); shutil.copy(f'{D}/材料/{c}_方法材料.md',P+'/材料.md')
json.dump(key,open(f'{D}/诊断_key.json','w'),ensure_ascii=False,indent=1)
