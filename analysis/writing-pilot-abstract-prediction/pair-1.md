# 首对试写记录

## 执行

- 现行基线：`0af9f4506aca2fdbe87ceb2c09186ecdb344efdc`。单点试验：`ac58642701e6a3fd75e67730343ac32f79b08078`。试验版与登记提交相比只改 `sections/abstract.md` 的一处；已从试验分支恢复基线指导，提交 `f849f1945caa71a9591fe236c3d27ee5a8408b19`。
- 两次均显式请求 `gpt-6.2-sol`、`medium` 与 `fork_turns=none`。写作指令与下列事实相同，只改变 Skill 提交。不升级模型，也未启用封存组。两稿均报告加载同四个 Skill 文件，选用 A09、A06、A07。
- 两个会话都报告继承任务中提及历史摘要的两处缺口，以及冻结阶段对线性组合、共享与局部机制、尚可修订指令的处理。两者均报告未看到目标摘要原文或另一版。基线写作者据此提示，涉及前述两项历史缺口的盲测不宜计入。已知披露与当前待测的“指令如何对应位移”并非同一条信息，但上下文并非完全空白，因此一对只作局部初筛。科学事实以共用便笺为准。
- 实际英文未润色。写作后将 [匿名稿包](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/5ba8189b9449bd6bfc632ed91ba6a31f3f502738/analysis/reading-packets/12/abstracts.md) 交负责人单独发起首读。此页含版本解码，与匿名包分开。匿名包 A 为试验版，另一份为基线。以空白计词为试验版 176、基线 185；再拆开连字符分别为 182、191。

## 独立匿名首读与负责人判定

首读记录 `6b37069f-6254-83eb-a98a-ba9a3715f197`。本节根据负责人返回的实际结果存档。评者确认两稿描述同一方法，整体均专业，未见实质质量差距。A 更清楚地写出力和位移测量，但漏了组均位置。B 更清楚地写出组均位置，但没有说清参与分组的是哪些测量。评者未将候选指令与实际位移混淆，也未要求摘要补充两者的执行映射。

负责人判定：动作如何转成预测位移是核心 Method 中的重要关系。本轮证据不足以认定摘要省略这一关系构成表达失败。因此维持撤回，也不再为这个摘要细节做单独补写试验。接下来以跨段落对照检查现有写作步骤的共性问题，优先区分文本真正遗漏的科学关系与摘要可以合理留给正文的实现层次。

## 执行者核对

两稿保留预测不确定性、同轮滚动修正、只改未提交指令，以及限于单表面代理仿真、汇总指标与比较数值的证据。两稿均只以跨轮复用说明学习理由，没有明说局部响应跨轮重复的模型前提。此处是一个可讨论的篇幅取舍，不代表试验规则改变了这一行为。

试验版把执行模型放在 “with a response model accounting for the tool’s delay” 短语里。读者知道延迟已经考虑，仍看不出候选参考按照何种作用进入力模型。基线把预测写为 “for candidate axial corrections, accounting for delayed tool motion”，但同样未区分模型的候选位移与控制器的参考修正。这对没有实现试验所需的可观察收益。执行者这一局部核对早于首读，正式判定见上。

更具体的失败解释：试验指导要求交代**上一步输出怎样进入下一步**，模型据此仍从预测输出写起。但这里的关键是从反方向走：控制器先拿候选参考，执行近似把它变成位移，再用该位移评价力预测。仅在句末交代考虑延迟，并未解释这一依赖。下一种写作实现可以用决策动作做主干，再简短说出用什么预测比较候选动作。这是首读前的执行者假设。首读后撤掉了围绕此摘要细节开展第二对生成的安排。

## 两次写作者共用的事实便笺

- Ten paired simulation passes on one fixed two-material saddle surface, varying paths, target force 5 N, same coarse geometry reference, path and measurement noise by pair. With timely updates and a simplified axial execution proxy, pooled force RMSE of 0.432 N (proposed) vs 1.265 N (mesh ILC). No hardware validation.
- A locally elastic approximation relates the force error to axial displacement from the nominal position at a location as a(x)+k(x)z. The intercept is the error at the nominal position and k is effective stiffness. Assume these coefficients at a fixed location repeat across passes. Coarse geometry is known, local departures and stiffness are unknown. Time correspondence can change when paths change.
- At a replanning instant there are committed corrections that cannot be changed. The next optimization can change uncommitted references on a rolling horizon in the same pass. It uses a quadratic criterion derived from posterior means and covariance, and a penalty on changes in correction. The prospective displacement for each candidate reference correction is estimated with a simple response approximation because the tool follows references with a delay. The planned locations are known. No assumption of knowing future measurements.
- Adjacent locations across cell boundaries can be correlated, and response can vary within a cell. Mesh ILC updates each cell separately based on its own history.
- The task is constant contact force during robotic scans along varying paths. The method is spatial iterative learning control. A joint GP models the two coefficients, a recursive update uses completed groups of samples, and anchors share evidence across blocks while conditional residuals describe local variation.
- Samples of measured force, actual axial displacement and planar location are averaged in each group. The resulting force–displacement observation constrains a single linear combination of the two coefficients at that location. Fixed-model posterior covariance is nonincreasing in a conditioning update, and a fixed optimization has a unique solution. These facts do not imply closed-loop convergence or independent performance gains for individual components.
