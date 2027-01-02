import json,re,sys
k=json.load(open(sys.argv[2])); out=sys.argv[1]; res={}
for g in ('j1','j2','j3','j4'):
  for v in '甲乙':
    t=open(f'{out}/{g}{v}/评审.md').read()
    for m in re.finditer(r'^# (D3|S0\d).*?\n(.*?)(?=^# |\Z)',t,re.S|re.M):
      for n in re.finditer(r'^## (引言|方法|实验|结论)\s*\n(.*?)(?=^## |\Z)',m[2],re.S|re.M):
        K=k[f'{g}{v}/{m[1]}/{n[1]}']
        f=lambda lab:(lambda x:'?' if not x else '平' if '相当' in x[1][:12] else K[x[1].strip('* ：')[0]])(re.search(lab+r'[*：: ]+([^\n]*)',n[2]))
        res.setdefault((n[1],m[1],K['次']),{})[v]=[f('逻辑'),f('表达'),f('结论')]+[K[h]+'硬伤' for h in 'AB' if not re.search(r'硬伤 ?'+h+r'[*：: ]+无',n[2])]
for p in ('引言','方法','实验','结论'):
  c={'新':0,'旧':0,'平':0,'第三名':0}
  for (a,b,r),d in res.items():
    if a!=p: continue
    x,y=d['甲'][2],d['乙'][2]; z=x if x==y else (x if y=='平' else y if x=='平' else '第三名'); c[z]+=1; print(a,b,r,d,'→',z)
  print(p,c)
