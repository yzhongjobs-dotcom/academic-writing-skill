# VICGMR An Optimal Variable Impedance Control With Consideration of the Stability（RA-L 2022，8 页）

## 1 主线
- 问题：由示教学变阻抗律，人的阻抗真值难测；学出的二阶系统又可能不稳定。
- 核心设计：令高斯混合回归的偏置项 b_k=0，使回归式与阻抗模型同形，从而只用力数据学阻抗；再加最小的补充输入 u 使系统稳定。
- 保证：定理 1，系统 (6) 在 s=0 全局渐近稳定；命题 1 给出优化问题可行的充要条件。
- 证据：一维康复辅助三种情形；三维轨迹复现，与需要真值的神经网络法比较。

## 2 承诺追踪
|贡献（p.1738）|方法|证据|结论（p.1743）|
|---|---|---|---|
|1 不需阻抗真值；约束问题化为易解的无约束问题|III-A 式 (12)–(16)，注 2|图 1 学到的刚度、阻尼；图 6 比需要真值的方法更接近示教|"without using the ground-truth information"|
|2 稳定方法由一阶推广到二阶，并给可行性判据|命题 1|由命题保证；图 3 间接显示|"criterion… to ensure the feasibility"|
|3 二次型函数的构造与解析输入|命题 2、定理 1 式 (27)|图 2–5：平时 u 近零，异常时介入；图 3(b)|"derived an analytical solution"|

三条贡献按"学—可行—可算"递进，方法、结论同序，每条都落到有编号的结果。引言说 "various experiments"，实为两个实验。

## 3 同一结果与条件
**稳定。**摘要说 "To ensure the stability, a minimal complementary input is designed"；定理 1 限定对象为系统 (6)，条件是 α∈(0,1]、P 与 Q 按命题 2 取。实验第一类情形明确写 "there is no patient force. This type directly relates with the system (6)"（p.1741），把定理与实验对准。第二、三类有患者施力，已超出定理对象，正文只说 "the system is still stable without serious corrections"，是观察；但没有提醒读者定理在此不适用，结论也没有。

**最优。**题名 "Optimal" 其实含两层：示教学习的最优，和 u 在给定 V 下最小。II 节说清 u 会损害前一种最优性，所以要小；实验写 "**nearly** inherits the optimal property"（p.1742），用词准确。摘要的 "original optimal variable law" 没有说明对什么最优。结论补上边界："both the function formulation and function parameters are **not optimal** for the demonstration data set"（p.1743）。

**约束化无约束。**贡献写 "is transformed as an unconstrained problem"，方法写 "**approximately** equivalent"，并指出差别来自 δI（p.1739）。方法比贡献更诚实，贡献应带上"近似"。

**优于神经网络法。**"the trajectory shape of the proposed approach is more close to demonstration shapes" 没有误差数值；又由对方 u 较大推出 "more stable"（p.1743），只是间接迹象。解释用 "might be caused by"、"may benefit from"，强度合适。摘要、结论都没有写入比较结果，也算没有夸大。

## 4 名称
- complementary input u 从摘要、方法节题、定理到图和结论名称不变；实验另设 f_c=−mu 表示对应的力，已说明。
- 学习部分叫 demonstration learning、constrained GMM/GMR approach，结论为 GMM/GMR-based demonstration learning，可识别。全文没有总方法名，图例用 prop / NN。
- 式 (4) 的人力写作 f，与接触力 f 同符号，到实验才改为 f_h。
- D 既是机器人阻尼，又在式 (21) 作任意矩阵；K 既是高斯个数又是矩阵；A、A_k、A(s) 三物相近。
- GMR 两次误写为 GRM。

## 5 分工与详略
- 引言按时变律→状态相关律→回归法三层收窄，每层留下一个缺口；最后剩两个（稳定只到一阶、真值难得），恰为贡献 1、2。
- II 节结尾列出两项待解任务，III-A、III-B 逐一回应，问题到方法的承接是本组最好的。
- 注 2 说明同一约束在 [21] 用于稳定、在本文用于与阻抗模型同形：公式相同，作用不同，一句话划清新旧。
- 实验解释常回到设计理由：远离示教处向量场不稳，u 修正那里而不动原本稳定的区域，正是"最小"设计的可见证据（图 3）。
- 远离示教时复现变差，正文如实展示并以补充示教解决；结论的局限只谈 V 的选取，没有带上这个实验已显示的边界。
- 注 1、3、4 三次讨论期望轨迹非定点的情形，可合并；该情形没有实验。

## 6 值得学与欠缺
值得学：问题节末列任务、方法节逐条解决；先测定理所对应的理想情形，再逐步加扰；用向量场图让"只在需要处修正"一眼可见；保留失败情形。
欠缺：比较全靠看图，无误差值和重复次数；定理对象之外的情形未作提示；符号重用。
已发表也常见：题名的 optimal 未说明准则；贡献省去方法里的"近似"；已显示的泛化局限没有进结论。
