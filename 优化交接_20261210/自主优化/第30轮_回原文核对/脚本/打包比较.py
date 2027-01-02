"""python 打包比较.py <新稿目录> <输出>；key 写在 <输出>_key.json，不交给评审"""
import glob,json,os,random,re,shutil,subprocess,sys
new,out=sys.argv[1:3]; B='优化交接_20261210/自主优化'; rng=random.Random(3030)
T={'引言':'Introduction','方法':'Method','实验':'Experiments','结论':'Conclusion'}
W={('D3',1):1,('S03',1):2,('S07',1):3,('S01',1):4,('D3',2):5,('S03',2):6,('S07',2):7,('S01',2):8}
old={'引言':lambda c,r:f'第22轮_引言重写/稿子/新版/第{r}次/{c}.md',
 '方法':lambda c,r:'第24轮_方法重写/稿子/%s/%s.md'%({'D3':('w1','w3'),'S07':('w2','w4'),'S01':('w3','w2'),'S03':('w4','w1')}[c][r-1],c),
 '实验':lambda c,r:'第25轮_实验现状/无清单/稿子/%s/%s.md'%({'D3':('e1','e4'),'S07':('e1','e3'),'S03':('e2','e3'),'S01':('e2','e4')}[c][r-1],c),
 '结论':lambda c,r:'第26轮_结论现状/稿子/%s/%s.md'%({'D3':('e1','e4'),'S07':('e1','e3'),'S03':('e2','e3'),'S01':('e2','e4')}[c][r-1],c)}
def cut(p,h):
    t=open(p,encoding='utf-8').read(); return re.search(r'^## '+h+r'\s*\n(.*?)(?=^## 提纲|^## 参照)',t,re.S|re.M).group(1).strip()+'\n'
G=[('j1',[('D3',1),('S01',1)]),('j2',[('S03',1),('S07',1)]),('j3',[('D3',2),('S07',2)]),('j4',[('S01',2),('S03',2)])]; key={}
for g,ps in G:
    bal=[True,False]*4; rng.shuffle(bal); side=dict(zip([(c,r,n) for c,r in ps for n in T],bal))
    for v in '甲乙':
        d=f'{out}/{g}{v}'; os.makedirs(d); shutil.copy(f'{B}/第30轮_回原文核对/评审说明_比较.md',d+'/评审说明.md')
        for c,r in ps:
            q=f'{d}/{c}'; os.makedirs(q); pdf=glob.glob(f'文献资料/调试组/{c}_*.pdf')[0]; shutil.copy(pdf,q+'/原文.pdf'); subprocess.run(['pdftotext',pdf,q+'/原文.txt'])
            w=f'{new}/w{W[c,r]}'; os.makedirs(q+'/材料')
            for f in ('第1步_引言/事实材料.md','第1步_引言/文献材料.md','第2步_方法/方法材料.md','第3步_实验/实验材料.md','第4步_结论/局限与打算.md'): shutil.copy(f'{w}/{f}',q+'/材料/')
            for n,h in T.items():
                os.makedirs(f'{q}/{n}'); t={'新':cut(f'{w}/稿子/{n}.md',h),'旧':cut(f'{B}/{old[n](c,r)}',h)}
                a='新' if side[c,r,n]^(v=='乙') else '旧'; b='旧' if a=='新' else '新'
                open(f'{q}/{n}/A.md','w').write(t[a]); open(f'{q}/{n}/B.md','w').write(t[b]); key[f'{g}{v}/{c}/{n}']={'次':r,'A':a,'B':b,'词数':{k:len(x.split()) for k,x in t.items()}}
json.dump(key,open(out+'_key.json','w'),ensure_ascii=False,indent=1)
