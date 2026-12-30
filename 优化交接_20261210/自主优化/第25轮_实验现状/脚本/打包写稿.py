import os,sys,shutil,re
B=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); repo=os.path.dirname(os.path.dirname(B)); O=sys.argv[1]; skill=sys.argv[2] if len(sys.argv)>2 else repo+'/skill-candidate/robotics-paper-writing'
A={'e1':['D3','S07'],'e2':['S03','S01'],'e3':['S07','S03'],'e4':['S01','D3']}; m={'D3':'w1','S03':'w1','S01':'w2','S07':'w2'}
for w,cs in A.items():
  d=f'{O}/{w}'; shutil.copytree(skill,d+'/skill'); os.makedirs(d+'/稿子')
  for c in cs:
    s=f'{d}/材料/{c}'; os.makedirs(s); shutil.copy(f'{B}/第25轮_实验现状/{sys.argv[3] if len(sys.argv)>3 else '材料'}/{c}_实验材料.md',s+'/实验材料.md'); shutil.copy(f'{B}/第23轮_方法现状/材料/引言/{c}_引言.md',s+'/引言.md')
    t=open(f'{B}/第24轮_方法重写/稿子/{m[c]}/{c}.md').read(); open(s+'/方法.md','w').write(t[t.index('## Method'):t.index('## 提纲')])
