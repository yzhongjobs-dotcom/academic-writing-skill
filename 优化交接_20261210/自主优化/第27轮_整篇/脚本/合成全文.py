import os,re,shutil,sys
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); B=os.path.dirname(D); repo=os.path.dirname(os.path.dirname(B)); O=sys.argv[1]
rd=lambda p:open(p).read()
def cut(t,a,z): t=t[t.index(a)+len(a):]; return t[:t.index(z)].strip() if z in t else t.strip()
SRC={ # 摘要, 方法, 实验, 结论
'D3':('第14轮_第五次修改/v13稿/第1次','w1','e1','e1'),'S01':('第14轮_第五次修改/封存验收/稿子','w2','e4','e4'),
'S03':('第14轮_第五次修改/封存验收/稿子','w1','e2','e3'),'S07':('第14轮_第五次修改/封存验收/稿子','w2','e3','e3')}
for c,(ab,m,e,k) in SRC.items():
  t=['# Abstract\n\n'+cut(rd(f'{B}/{ab}/{c}.md'),'## Abstract','\n## '),
     '# Introduction\n\n'+cut(rd(f'{B}/第23轮_方法现状/材料/引言/{c}_引言.md'),'## Introduction','\n## 提纲'),
     '# Method\n\n'+cut(rd(f'{B}/第24轮_方法重写/稿子/{m}/{c}.md'),'## Method','\n## 提纲'),
     '# Experiments\n\n'+cut(rd(f'{B}/第25轮_实验现状/无清单/稿子/{e}/{c}.md'),'## Experiments','\n## 提纲'),
     '# Conclusion\n\n'+cut(rd(f'{B}/第26轮_结论现状/稿子/{k}/{c}.md'),'## Conclusion','\n## 提纲')]
  os.makedirs(D+'/稿子/统稿前',exist_ok=True); open(D+f'/稿子/统稿前/{c}.md','w').write('\n\n'.join(t)+'\n')
  mt=rd(f'{B}/第23轮_方法现状/材料/{c}_方法材料.md'); mt=re.sub(r'^## \(g\).*?(?=^## \(|\Z)','',mt,flags=re.S|re.M)
  os.makedirs(D+'/材料',exist_ok=True); open(D+f'/材料/{c}_材料.md','w').write('# 方法材料\n\n'+mt+'\n\n# 实验材料\n\n'+rd(f'{B}/第25轮_实验现状/无清单/材料/{c}_实验材料.md'))
  w=f'{O}/{c}'; os.makedirs(w); shutil.copytree(repo+'/skill-candidate/robotics-paper-writing',w+'/skill'); shutil.copy(D+f'/稿子/统稿前/{c}.md',w+'/全文.md'); shutil.copy(D+f'/材料/{c}_材料.md',w+'/材料.md'); shutil.copy(f'{B}/第22轮_引言重写/材料/{c}_文献材料.md',w+'/文献材料.md')
