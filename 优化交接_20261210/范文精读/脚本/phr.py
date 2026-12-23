import pymupdf as f,os,re,unicodedata,concurrent.futures as cf
bad=re.compile(r'Hierarchical_Learning|Reference_Optimization|Gaussian_Process_Adaptive|Data-Driven_Indirect|Gravity_Compensation|Robust_Passivity|Equilibrium_Torque|Adaptive_Compliance_Control_for_a_Wear|Double-Layered|Repetitive_Impedance|Trajectory_Adaptation_Based|Optimized_Impedance_Adaptation|Unified_Motion|Proof_hi|SMCA-25|CYB-E',re.I)
P={'to simultaneously estimate':r'to simultaneously \w+','simultaneously/simultaneous estim':r'simultaneous(ly)? (estimat|identif|learn)','submerged in':r'submerged','in which the':r', in which the','use only / only use':r'(use|uses|using|utilize[sd]?) only|only (use|utiliz)','provides additional':r'provides? additional','In the proposed method,':r'In the proposed (method|scheme|approach|controller)','integrated into':r'integrated (into|with)','incorporated into':r'incorporated (into|with)','coupled with':r'coupled with','so neither':r'\bso neither|neither \w+ is required',
'is/are not required':r'(is|are) not required|without requiring|without the need|no need','therefore developed':r'(is|are) therefore (developed|proposed|designed)','To/In order to..., is developed/proposed':r'(To|In order to) [^.]{10,90}, (an?|the) [^.]{3,90} (is|are) (developed|proposed|designed|employed|introduced)','Since ..., ':r'Since [^.]{10,120}, ','also given in terms of':r'given in terms of','sufficient condition(s) ... derived/given/est':r'sufficient conditions? [^.]{0,80}(derived|given|established|provided|presented)','is/are updated by':r'(is|are) updated by','show/demonstrate that the proposed':r'(show|demonstrate|illustrate|verify)s? that the proposed','lower/smaller ... than':r'(lower|smaller) [^.]{0,40} than','carried out/conducted to':r'(carried out|conducted|performed)[^.]{0,60} to (verify|validate|demonstrate|illustrate|evaluate|show)','an online method':r'online (method|approach|scheme)','such that':r'such that','thereby':r'thereby'}
def go(p):
    try:
        d=f.open(p); n=len(d); t=' '.join(d[i].get_text() for i in range(min(n,10)))
    except Exception: return None
    t=re.sub(r'\s+',' ',re.sub(r'-\n','',unicodedata.normalize('NFKC',t)))
    if 'IEEE' not in t[:6000]: return None
    m=re.search(r'Abstract\s*[—–:-]*(.*?)(Index Terms|Note to Pract|I\. INTRO)',t); a=m[1] if m and len(m[1])<3000 else ''
    r={}
    for k,x in P.items():
        ma=re.search('.{0,60}'+x+'.{0,60}',a); mb=re.search('.{0,60}'+x+'.{0,60}',t)
        r[k]=(ma and ma[0],mb and mb[0])
    return os.path.basename(p)[:38],bool(a),r
if __name__=='__main__':
    ps=[os.path.join(d,p) for d in('D:/桌面/论文','D:/桌面/正文writing skill/文献资料') for p in os.listdir(d) if p.endswith('.pdf') and not bad.search(p.replace(' ','_'))]
    seen={};
    for p in ps: seen.setdefault(re.sub(r'\W|_','',os.path.basename(p).lower()),p)
    with cf.ProcessPoolExecutor(4) as e: R=[x for x in e.map(go,seen.values()) if x]
    print(len(R),'papers',sum(x[1] for x in R),'abstracts')
    for k in P:
        A=[(n,r[k][0]) for n,_,r in R if r[k][0]]; B=[(n,r[k][1]) for n,_,r in R if r[k][1]]
        print(f'\n[{k}] abs {len(A)} / text {len(B)}')
        for n,s in (A+[b for b in B if b[0] not in dict(A)])[:3]: print('   ',n,'|',s)
