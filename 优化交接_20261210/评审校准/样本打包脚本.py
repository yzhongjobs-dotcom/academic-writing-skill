import json,re,random,os
base="D:/桌面/正文writing skill/优化交接_20261210/评审校准/"
work="D:/pip_env/temp/claude/s/821820486800/scratchpad/calib/pk/"
os.makedirs(work,exist_ok=True)
S={}
for f in ("A_11月","B_12月上旬","C_回复"):
    for x in json.load(open(base+"样本收集/"+f+".json",encoding='utf-8')): S[x['id']]=x
for x in json.load(open(base+"对照样本.json",encoding='utf-8')):
    S[x['id']]={'id':x['id'],'rejected':{'text':x['variant']},'approved':{'text':x['base']},'context':x['context'],'position':x['position']}
BG="论文背景：TCYB 论文，机器人在未知环境中重复执行接触任务，用迭代学习控制（ILC）逐轮学习阻抗参数。已有工作 [18]/[19] 是经典阻抗 ILC；[6]（IL-SOGP）把稀疏在线高斯过程 SOGP 引入 ILC，在相似的机器人状态之间共享学到的阻抗，用固定学习率，内环依赖机器人模型。本文有三部分：在自适应稀疏 GP [26] 基础上改造的 ILC-informed fast-AGP（预测时同时用本轮最近的样本和上一轮对应时刻附近的样本）；受 AdamW [25] 启发的自适应更新策略；内环 CRBFNN 神经网络自适应跟踪控制器。"
R4="审稿人 4 的意见 1：本文把既有模块组合起来，相对 [6] 的方法学价值没有界定清楚。"
C={
'A01':R4+"这是准备回复前先定下的中文内容提纲，说明本文相对 [6] 好在哪里，给同行专家看。",
'A02':R4+"这是准备回复前先定下的中文内容提纲，说明三项设计相对 [6] 好在哪里，给同行专家看。",
'A03':R4+"这是对该意见的英文回复正文，读者是审稿人和副主编。",
'A04':R4+"这是一份分析稿，列出本文相对 [6] 值得主张的理论优势或科研增量。",
'A08':"第 III-A 节（用高斯过程做阻抗学习）的开头几句，引出 fast-AGP。读者刚读完问题描述一节。",
'A09':"第 III-A 节（用高斯过程做阻抗学习）的开头几句，引出 fast-AGP。读者刚读完问题描述一节。",
'A12':"引言末尾贡献列表的第 (i) 条，写 fast-AGP 这一项。审稿人曾指出原来的这一条没有说清相对 [6] 的增量。",
'A13':"引言末尾贡献列表的第 (i) 条，写 fast-AGP 这一项。审稿人曾指出原来的这一条没有说清相对 [6] 的增量。",
'A15':"引言末尾贡献列表的第 (i) 条，写 fast-AGP 这一项。审稿人曾指出原来的这一条没有说清相对 [6] 的增量。",
'A19':"摘要里介绍方法的第一句（或两句），写 fast-AGP；后面两句分别写自适应更新策略和 CRBFNN 控制器。",
'A21':"结论段里说明框架局限的一句。已知 fast-AGP 单步计算复杂度为 O((T+h)L^2+L^3)，T 是滑动窗口长度，h 是上一轮样本块的规模，L 是诱导点数；实际 T 比 h 大得多。",
'A25':"引言中贡献列表之前的一句引导句。前文已经综述了已有工作及其不足，并介绍了本文框架；后面紧接三条贡献。",
'A28':"第 III-A 节中说明 fast-AGP 用哪些样本做预测的一段。前文已给出 GP 预测和 ILC 更新律，后文是诱导点的增删。",
'B01':"第 III-A 节（用高斯过程做阻抗学习）的开头段，约 50–80 词：GP 有什么用，[5]、[6] 留下什么问题，本文怎么做。引言已写过研究动机。",
'B04':"第 III-A 节开头段的中文逻辑，写英文之前先定内容：GP 方法的优势、存在的问题、本文怎么做。",
'B06':"第 III-A 节中定义 GP 预测以哪些样本为条件的一段，这里是中文逻辑。前一段已说：本文把 ILC 递推通过时间–迭代记忆嵌入 GP 预测；GP 模型刚给出。后文是 ILC 更新律。",
'B13':"中文说明：fast-AGP 这一模块相对 [6] 的改进逻辑，之后要用于引言、贡献和 Method。已知事实：[6] 中本轮较早时刻刚更新的阻抗会被较晚时刻继承并继续更新；本文的滑动窗口只含当前时刻之前的样本，会带来偏差，加入上一轮当前时刻及之后的样本可以抵消。",
'C01':R4+"这是该条回复的完整中文逻辑提纲，读者（审稿人、副主编）最终会读到按它写成的英文。",
'C04':R4+"这是该条回复逻辑提纲开头的“核心点”：先定下整条回复要让审稿人认可什么，后面各段都服从它。",
'C05':R4+"这是该条回复中文逻辑提纲里讲 fast-AGP 的一段。",
'C07':R4+"这是该条回复中文逻辑提纲里讲自适应更新策略的一段。前一段已讲完 fast-AGP。",
'C12':"第 3 轮审稿意见 2：审稿人根据表 I 认为 fast-AGP 的计算负担（每轮 8.7617，7 轮）高于 SOGP（每轮 2.4688，10 轮），质疑实时性。作者为此补了不同任务的实验并修改了表 I。这是回复的第一段。",
'A22':"引言中介绍本文方法的段落末尾几句，前面已介绍 fast-AGP 的构造。",
'A26':"第 II 节给出状态空间形式之后对输出加权矩阵 S 的说明；S 的取法使输出由位置误差和力积分组成。",
'A31':"第 III-A 节给出诱导点评分公式 (17) 以及其后的符号说明。",
'A33':"第 III-B 节（自适应更新策略）的开头。前一节末给出了以固定学习率更新的式 (15)。",
'A20':"第 III-B 节（自适应更新策略）的开头。",
'A23':"引言中贡献列表之前的一句引导句。前文已经综述了已有工作及其不足，并介绍了本文框架；后面紧接三条贡献。",
'A05':"引言中介绍 GP 与 ILC 结合的已有工作及其不足的几句，之后引出本文的 fast-AGP。"}
C['B07']=C['B08']=C['B06'];C['B14']=C['B13'];C['C08']=C['C07']
def untc(s):
    while True:
        m=re.search(r'\\textcolor\{\w+\}\{',s)
        if not m: return s
        i=m.end();d=1;j=i
        while j<len(s) and d: d+= (s[j]=='{')-(s[j]=='}'); j+=1
        s=s[:m.start()]+s[i:j-1]+s[j:]
def clean(s):
    s=untc(s); s=s.replace('**','')
    s=re.sub(r'(?m)^>\s?','',s)
    s=re.sub(r'^\s*[-–]?\s*修改稿[:：]\s*','',s)
    s=re.split(r'\n[^\n]{0,20}(?:中文翻译|准确中文翻译|中文准确翻译)[^\n]{0,10}\n|\n回复：',s)[0]
    s=re.sub(r'三、按这个标准，|修订后的|（中文内容稿，先确认内容再写英文）|建议的新顺序','',s)
    s=re.sub(r'(?m)^The update text in [^\n]*\n\[待稿件[^\n]*\n?|^\[待稿件[^\n]*\n?','',s)
    s=re.sub(r'\\cite\{ref19\}','[19]',s);s=re.sub(r'\\cite\{ILSOGP2024,CAA\}','[5], [6]',s);s=re.sub(r'\\cite\{CAA\}','[6]',s);s=re.sub(r'\\cite\{ref26\}','[26]',s);s=re.sub(r'\\cite\{ref25\}','[25]',s);s=re.sub(r'\\cite\{ref19,human_guided\}','[19], [21]',s)
    return s.strip()
B={'T1':['A01','A12','A21','B06'],'T2':['A02','A13','B07','C12'],'T3':['A04','A15','A28','B08'],'T4':['A03','K1','K2','K3'],'T5':['K4','K5','K6','K7','K8','A22','A26','A31'],
'E1':['A08','B13','C04','A19'],'E2':['A09','B14','C05','A25','C08'],'E3':['B04','C07','A33','A20'],'E4':['C01','B01','A23','A05']}
rnd=random.Random(20261212); key={}
for b,ids in B.items():
    ids=ids[:];rnd.shuffle(ids)
    first={i:rnd.random()<.5 for i in ids}
    for r in (1,2):
        o=[f"# 待评稿件 {b}\n\n{BG if not all(i.startswith('K') for i in ids) else ''}\n（以上背景只适用于提到 [6]、fast-AGP 的各对；其他对以各自背景为准。）\n"]
        for n,i in enumerate(ids,1):
            x=S[i]; ap=first[i] if r==1 else not first[i]
            A,Bt=(x['approved'],x['rejected']) if ap else (x['rejected'],x['approved'])
            key[f"{b}-{n}-r{r}"]={'id':i,'good':'A' if ap else 'B','type':'para' if i in('K2','K5','K6','K8') else 'pair'}
            o.append(f"\n---\n## 第 {n} 对\n背景：{C.get(i) or x['context']}\n\n### 稿 A\n{clean(A['text'])}\n\n### 稿 B\n{clean(Bt['text'])}\n")
        open(f"{work}{b}_r{r}.md",'w',encoding='utf-8').write('\n'.join(o))
json.dump(key,open("D:/pip_env/temp/claude/s/821820486800/scratchpad/calib/key.json",'w',encoding='utf-8'),ensure_ascii=False,indent=0)
print({b:len(v) for b,v in B.items()})
