import re,pickle
from collections import Counter,defaultdict
A=pickle.load(open('abs.pkl','rb'))
R=[l.split('|')[0] for l in open('code.tsv',encoding='utf-8')]
T=[next(v for k,v in A.items() if k.startswith(r)) for r in R]
T=[re.sub(r'(Manuscript received|Received \d).*','',t) for t in T]
vb=Counter()
for t in T:
    for v in set(re.findall(r'\b(?:is|are|was|were)(?: \w+ly| then| also| first)? (\w+(?:ed|ught|wn))\b',t)): vb[v]+=1
print('被动动词(篇数)',vb.most_common(28))
P={'开头 This paper/article/letter + 动词':r'^(In this (paper|article|letter)|This (paper|article|letter|study)|The )','This..presents':r'This (paper|article|letter) presents','This..proposes':r'This (paper|article|letter) proposes','is proposed/developed/presented (首句)':r'^[^.]{0,250}(is|are) (proposed|developed|presented|investigated)','such that':r'such that','so that':r'so that','to guarantee/ensure':r'to (guarantee|ensure)','To/In order to 句首':r'(?:^|\. )(To|In order to) \w+','to deal with/address/handle':r'to (deal with|address|handle|tackle)','compensate for':r'compensat\w+ for','without + v-ing/the':r'without \w+','by + v-ing':r' by \w+ing','Different from/Unlike/In contrast/Compared with':r'Different from|[Uu]nlike|In contrast|Compared (with|to)|compared (with|to)','instead of/rather than':r'instead of|rather than','However/Nevertheless':r'However|Nevertheless|however','not trivial/challenging':r'not trivial|challeng','First..Then/Finally':r'First|Then|Finally','Moreover/Besides/In addition/Also':r'Moreover|Besides|In addition|Also,|Additionally|Furthermore','we/our':r'\b[Ww]e\b|\b[Oo]ur\b','novel':r'\bnovel\b','Lyapunov':r'Lyapunov','effectiveness/validity/efficacy':r'effectiveness|validity|efficacy|feasibility|usefulness','outperform/better/superior':r'outperform|better|superior','数字结果':r'\d+(\.\d+)?\s?(%|ms)|\d+×|\d+x '}
for k,x in P.items(): print(k,sum(bool(re.search(x,t)) for t in T))
W=sorted(len(t.split()) for t in T); print('词数',W[0],W[15],W[30],W[45],W[-1],'>200:',sum(w>200 for w in W))
for x in (r'verif|validat|demonstrat|illustrat|show',):
    c=Counter()
    for t in T:
        last=re.split(r'(?<=[a-z\)])\. (?=[A-Z])',t)[-2:]
        for w in set(re.findall(r'\b(verif|validat|demonstrat|illustrat|show|confirm)',' '.join(last))): c[w]+=1
    print('验证动词',c)
