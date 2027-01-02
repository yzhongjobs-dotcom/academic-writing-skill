"""用法（仓库根目录）：python 打包写稿.py <输出> ；每个 w 一篇论文，四步材料与旧稿当时相同"""
import os,re,shutil,sys
B='优化交接_20261210/自主优化'; out=sys.argv[1]; skill='skill-candidate/robotics-paper-writing'
m={'D3':'w1','S03':'w1','S01':'w2','S07':'w2'}; x={'D3':'e1','S07':'e3','S03':'e2','S01':'e4'}
rd=lambda f:open(f,encoding='utf-8').read(); cut=lambda t,a:t[t.index(a):t.index('\n## 提纲')]
for i,c in enumerate(['D3','S03','S07','S01']*2,1):
    d=f'{out}/w{i}'; shutil.copytree(skill,d+'/skill'); os.makedirs(d+'/稿子')
    s=[f'{d}/第{k}步_{n}' for k,n in enumerate(('引言','方法','实验','结论'),1)]
    for p in s: os.makedirs(p)
    shutil.copy('优化交接_20261210/自主优化/第30轮_回原文核对/写稿提示.md',d+'/写稿提示.md')
    os.makedirs(s[0]+'/作者要求')
    for f in ('核心要求.txt','我自己的经验和做法.txt','引言写作方法.txt','current-author-adjustment.txt'): shutil.copy(f,s[0]+'/作者要求/')
    for f in ('事实材料','文献材料'): shutil.copy(f'{B}/第22轮_引言重写/材料/{c}_{f}.md',f'{s[0]}/{f}.md')
    shutil.copy(f'{B}/第23轮_方法现状/材料/{c}_方法材料.md',s[1]+'/方法材料.md')
    for p in s[1:]: shutil.copy(f'{B}/第23轮_方法现状/材料/引言/{c}_引言.md',p+'/引言.md')
    M=cut(rd(f'{B}/第24轮_方法重写/稿子/{m[c]}/{c}.md'),'## Method'); E=cut(rd(f'{B}/第25轮_实验现状/无清单/稿子/{x[c]}/{c}.md'),'## Experiments')
    for p in s[2:]: open(p+'/方法.md','w').write(M)
    t=f'{B}/第25轮_实验现状/无清单/材料/{c}_实验材料.md'; shutil.copy(t,s[2]+'/实验材料.md')
    open(s[3]+'/实验.md','w').write(E)
    q=re.search(r'^## \(f\).*?(?=^## \(|\Z)',rd(t),re.S|re.M).group(0); open(s[3]+'/局限与打算.md','w').write('# 局限与打算\n'+q.split('\n',1)[1])
