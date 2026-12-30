"""新旧两稿配对盲选。用法：python 打包比较.py <新稿 run> <输出>"""
import sys,os,re,json,shutil
new,out=sys.argv[1:3]; O='优化交接_20261210/自主优化/第23轮_方法现状'
S1=['w1/D3','w2/S07','w3/S01','w4/S03']; S2=['w3/D3','w4/S07','w2/S01','w1/S03']
G={'j1甲':(S1,'新旧新旧'),'j1乙':([S1[i] for i in (2,3,0,1)],'旧新旧新'),'j2甲':(S2,'旧新旧新'),'j2乙':([S2[i] for i in (2,3,0,1)],'新旧新旧')}
def m(p): return re.search(r'## Method\s*\n(.*?)^## 提纲',open(p).read(),re.S|re.M).group(1).strip()+'\n'
key={}
for g,(l,first) in G.items():
    for i,(x,a) in enumerate(zip(l,first),1):
        w,c=x.split('/'); P=f'{out}/{g}/第{i}对'; os.makedirs(P)
        t={'新':m(f'{new}/{w}/稿子/{c}.md'),'旧':m(f'{O}/稿子/{w}/{c}.md')}; b='旧' if a=='新' else '新'
        open(P+'/A.md','w').write(t[a]); open(P+'/B.md','w').write(t[b]); shutil.copy(f'{O}/材料/引言/{c}_引言.md',P+'/引言.md')
        key[f'{g}_第{i}对']={'稿':x,'A':a,'B':b}
    shutil.copy('/tmp/r24/中性说明.md',f'{out}/{g}/')
json.dump(key,open(out+'_key.json','w'),ensure_ascii=False,indent=1)
