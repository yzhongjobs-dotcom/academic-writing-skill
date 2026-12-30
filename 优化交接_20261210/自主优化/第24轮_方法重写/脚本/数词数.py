import re,sys,glob
def go(g,inl):
    t=0
    for f in glob.glob(g):
        s=re.search(r'## Method\s*\n(.*?)^## 提纲',open(f).read(),re.S|re.M).group(1)
        s=re.sub(r'\$\$.*?\$\$',' ',s,flags=re.S); s=re.sub(r'\$[^$]*\$',inl,s); t+=len(re.findall(r"[A-Za-z][A-Za-z'’\-–]*",s))
    return t
for inl in (' X ',' '):
    a=go('优化交接_20261210/自主优化/第23轮_方法现状/稿子/w*/*.md',inl); b=go('/tmp/r24/run/w*/稿子/*.md',inl); print(repr(inl),a,b,b/a)
