# 评审 A（第 6 轮）：测试稿 A 的 A1、A2、A3

| 段落 | 结论 | 一句理由 |
|---|---|---|
| A1 贡献 1 | 达到，需少量措辞调整 | 对照从句只放最接近工作的事实，本文约束作主句主语，逻辑与简报一致；两句把同一个稳定性保证说了两遍，第一句的不定式应直接写全局渐近稳定，第二句改写它带来的作用。 |
| A2 第 V 节开头段 | 达到，需少量措辞调整 | 简报确认的五步按序出现，先说前节结果是什么约束、再说剩下的任务、再给 SEDS 和公式引入，与 K16 的开头写法相同；只有几处重复和一处缺少"从示教数据"的交代。 |
| A3 辅助矩阵与向量 (10) 的引入段 | 未达到 | 简报第 2 步被拆成三句，并用"该矩阵乘以 θ""该向量与该矩阵乘以 θ̂ 之差"这样的文字复述公式，属于作者否定过的"一步一句、用文字解释代替数学"的写法；需要重写公式前的这几句，不是换词能解决的。 |

---

## A1. 贡献 1

**逻辑与内容。** 简报的定位是"与 BM 和启发式方法相比，本文对混合模型参数给出显式约束，保证全局渐近稳定（而它们只局部稳定、靠数值检验）"。草稿的对照从句写 BM 与启发式方法只得到局部稳定并以数值方式检验，主句写显式约束，第二句写可证明的全局渐近稳定，没有加入简报以外的内容，也没有描述实验。对照从句写的是两类工作共同的结果，按 K04 可以写成事实，"only local stability" 属于事实性比较，可以接受。整体结构（对照从句加本文设计作主语，再一句短句写作用，共 57 词）与 K04 及作者认可的贡献 (i) 一致。

**需要的措辞调整。**

1. 第一句的不定式 "to ensure the stability of the learned dynamical system at the target" 与第二句 "to be proved globally asymptotically stable" 说的是同一个保证，而且与对照从句 "only local stability" 形成对比的"全局"要到第二句才出现。顶刊条目在主句里直接写出保证本身（Fuzzy2023："such that the boundedness of all the closed-loop signals can be proved"），第二句写保证带来的作用（C01："this allows to easily tune the mechanical impedance"）。建议第一句改为 "to ensure global asymptotic stability of the learned dynamical system at the target"，第二句改为全局渐近稳定的直接含义 "This allows the learned motion to reach the target from any initial state."。这一含义由定理 1 证明，也对应简报中"对远离示教的起点泛化更好"的证据。若作者不想加作用句，也可以删去第二句，只保留一句（P05、Fuzzy2023 的条目都是一句 20 到 40 词）。
2. 对照从句 "which achieve only local stability and evaluate it numerically" 中，"achieve" 和 "evaluate" 不是这类比较的常用词。控制类论文说稳定性保证通常用 "guarantee"，K04 卡自己的例子也写作 "guarantee only local stability"；数值检验通常用 "verify"。建议改为 "which guarantee only local stability and verify it numerically"。

修改后的全文：

1) In contrast to BM [18] and the heuristic methods in [21] and [23], which guarantee only local stability and verify it numerically, explicit constraints on the GMM parameters are derived to ensure global asymptotic stability of the learned dynamical system at the target. This allows the learned motion to reach the target from any initial state.

译文：1）BM [18] 以及 [21] 和 [23] 中的启发式方法只保证局部稳定，并以数值方式检验稳定性；与之不同，本文推导出 GMM 参数的显式约束，以保证所学动力系统在目标点全局渐近稳定。这使所学运动能够从任意初始状态到达目标点。

---

## A2. 第 V 节开头段

**逻辑与内容。** 简报的五步（充分条件 (13) 是对参数的约束；剩下的是计算 θ；SEDS 以 (13) 为约束求解优化问题；两种目标函数在 VI-A 比较；引出 (19)）全部按序出现，没有加入 (20) 的组成或 SQP 求解。第一句按 K16 说明前节结果是什么（对 $A^k$、$b^k$ 的约束），第二句说剩下的任务，这正是 M12 的开头方式，没有重新复述定理。篇幅 105 词、五句，比 M12 的两三句长，但多出的一句是作者确认要放在 (19) 之前的目标函数说明，不算问题。公式引入句与 L03、R13 的写法一致。

**需要的措辞调整。**

1. 第二句 "It then remains to compute the GMM parameters $\theta$ such that the dynamical system in (9) satisfies these constraints." 没有说 θ 要从示教数据中求得，后面第四句的对数似然和 MSE 因此没有对象（单看这一句，任何满足约束的 θ 都可以）。顶刊写到"剩下的任务"时会点明数据来源。建议改为 "It then remains to compute the GMM parameters $\theta$ from the demonstrations such that these constraints are satisfied."，同时去掉这一句中第二次出现的 "the dynamical system in (9)"。
2. 第三句 "with the conditions in (13) as constraints" 重复了第一句已经说过的"(13) 是约束"。建议改为 "by solving an optimization problem subject to (13)"。
3. 第四句 "Two objective functions are considered for this optimization, namely the log-likelihood and the mean square error (MSE), and they are compared in Section VI-A." 用 "namely" 插入并在句尾接 "and they are compared"，比常见写法绕。建议改为 "Two objective functions, the log-likelihood and the mean square error (MSE), are considered and compared in Section VI-A."

修改后的全文：

The sufficient conditions for global asymptotic stability in (13) are constraints on the parameters $A^k$ and $b^k$ of the dynamical system in (9). It then remains to compute the GMM parameters $\theta$ from the demonstrations such that these constraints are satisfied. The proposed learning algorithm, the Stable Estimator of Dynamical Systems (SEDS), computes $\theta$ by solving an optimization problem subject to (13). Two objective functions, the log-likelihood and the mean square error (MSE), are considered and compared in Section VI-A. With the log-likelihood as the objective function, the optimization problem is formulated as follows:

译文：(13) 中关于全局渐近稳定的充分条件，是对式 (9) 中动力系统参数 $A^k$ 和 $b^k$ 的约束。接下来剩下的工作，是从示教数据中计算 GMM 参数 $\theta$，使这些约束得到满足。所提出的学习算法，即动力系统稳定估计器（SEDS），通过求解以 (13) 为约束的优化问题来计算 $\theta$。本文考虑两种目标函数，即对数似然和均方误差（MSE），并在第 VI-A 节中比较二者。以对数似然作为目标函数时，优化问题表述如下：

---

## A3. 辅助矩阵与向量 (10) 的引入段

**做得对的地方。** 第一、二句先写目的和所需的信息，再按 M08（"Because ... are unknown, ... is not available"）写缺口及原因，与 M15 开头位置的功能一致。引入句用目的从句加"按作用命名的辅助矩阵和向量"再接冒号，(10) 的公式与简报一致，where 从句给出 h 的含义和 ϑ 的性质与理由；理由只有一个短语，按 M09 放在 where 从句里是对的。

**问题（导致未达到）。** 简报第 2 步只有一层意思：(8) 的滤波回归量带遗忘因子积分得到只含可测信号的量，其中向量等于 Dθ，所以它与 Dθ̂ 之差是 Dθ̃，携带估计误差的信息。草稿把这一步拆成第三、四、五句三句，每句承担一个小步骤，并且为了不在 (10) 之前出现符号，用 "the vector equals the matrix multiplied by $\theta$"、"the difference between the vector and the matrix multiplied by $\hat\theta$ is therefore the matrix multiplied by $\tilde\theta$" 这样的文字复述公式。顶刊不会用文字写"矩阵乘以 θ"，读者还要自己把"该矩阵""该向量""该差值"对应到后面的 D、T、P。这正是作者否定过的写法（M13 被否定稿：一步一句，"explanation replaces the mathematics"），也是 M11 列出的范例不写的内容（"Restating an equation in words"）。简报第 2 步本身就是用 Dθ、Dθ̂、Dθ̃ 写的，作者并不要求在 (10) 之前回避符号。

**改法。** 第 2 步用一句写出构造及其关系（符号和一个短等式），再用一个原因从句加引入句接 (10)，原因从句的写法参照 M09 的 "Because arbitrary selection of Md(t) may cause instability [42], it is fixed ..."。正文由 111 词减到约 85 词，三个对象各自只出现一次说明，公式前不再有文字复述的公式。建议全文：

To make the parameter estimate $\hat\theta$ converge in finite time, the update law needs information about the estimation error $\tilde\theta=\theta-\hat\theta$. However, $\tilde\theta$ cannot be obtained directly because $\theta$ is unknown. By (8), integrating $R_f^{\top}R_f$ and $R_f^{\top}\dot x_f$ with a forgetting factor yields a matrix $D$ and a vector $T$ that contain only measurable signals and satisfy $T=D\theta$. Because $T-D\hat\theta=D\tilde\theta$ carries the information about $\tilde\theta$, the update law is built on the following auxiliary matrix $D\in\mathbb{R}^{h\times h}$ and auxiliary vectors $T,P\in\mathbb{R}^{h}$:

$$
\begin{aligned}
\dot D &= -\vartheta D + R_f^{\top}R_f, & D(0)&=0,\\
\dot T &= -\vartheta T + R_f^{\top}\frac{x-x_f}{l_1}, & T(0)&=0,\\
P &= T - D\hat\theta, &&
\end{aligned}
\qquad (10)
$$

where $h$ is the number of kinematic parameters, i.e., $\theta\in\mathbb{R}^{h}$, and $\vartheta$ is a positive constant that serves as the forgetting factor of the filtering matrix to balance robustness and convergence speed.

译文：为使参数估计 $\hat\theta$ 在有限时间内收敛，更新律需要估计误差 $\tilde\theta=\theta-\hat\theta$ 的信息。然而，由于 $\theta$ 未知，$\tilde\theta$ 无法直接得到。由 (8)，对 $R_f^{\top}R_f$ 和 $R_f^{\top}\dot x_f$ 做带遗忘因子的积分，可以得到只含可测信号的矩阵 $D$ 和向量 $T$，且满足 $T=D\theta$。由于 $T-D\hat\theta=D\tilde\theta$ 携带了 $\tilde\theta$ 的信息，更新律建立在如下辅助矩阵 $D\in\mathbb{R}^{h\times h}$ 和辅助向量 $T,P\in\mathbb{R}^{h}$ 之上：

$$
\begin{aligned}
\dot D &= -\vartheta D + R_f^{\top}R_f, & D(0)&=0,\\
\dot T &= -\vartheta T + R_f^{\top}\frac{x-x_f}{l_1}, & T(0)&=0,\\
P &= T - D\hat\theta, &&
\end{aligned}
\qquad (10)
$$

其中 $h$ 为运动学参数的个数，即 $\theta\in\mathbb{R}^{h}$；$\vartheta$ 为正常数，作为滤波矩阵的遗忘因子，用于平衡鲁棒性与收敛速度。

联动：后续段落推导 $T=D\theta$ 与 $P=D\tilde\theta$ 时只写推导式，不再用文字重复本段第三、四句。草稿提出的"滤波矩阵"指代不明的问题仍请作者确认。

---

## 起草者报告的 skill 冲突与缺口

| 起草者报告 | 是否成立 | 判断与最小改法 |
|---|---|---|
| A1：理论性贡献（约束、定理）用什么作概念名，skill 没说 | 不成立 | 要求 6 针对的是核心构造；对一组约束，顶刊就用描述它是什么的名词短语（"explicit constraints on the GMM parameters"），起草者的处理是对的。不需要改。 |
| A1：K04 只给 "is developed to / is proposed to"，不知可否用 "are derived to" | 不成立 | K09 的动词是举例，不是限定；定理推出的结果用 "derived" 准确。不需要改。 |
| A1：只确认一项保证时，职责句和作用句怎样分工，skill 没说 | 成立 | 本条两句重复同一保证，就是由此而来。最小改法：在 K04 的 What transfers 末尾加一句，说明当贡献本身就是一项被证明的保证时，保证写进主句（如 Fuzzy2023 的 "such that ... can be proved"），第二句写这项保证使什么成为可能；没有这样的作用时，条目保留一句即可。 |
| A1：K04 卡中只有被否定稿表，没有作者认可的完整实现 | 不成立 | K04 卡中有 "Author-approved realization (TCYB revision, contribution (i))"，两句全文都在，就在被否定稿表之前。起草者读漏了，skill 不需要改。 |
| A2：要求 11（开头 50–80 词，"已有方法类别—目的—本文设计"）没有指明"从前节结果继续的一节按 M12"的例外 | 成立，但影响小 | 例外只写在 M03 末尾，起草者这次选对了，但别的起草者只看要求 11 可能会套错。最小改法：要求 11 末尾加一句 "A section that continues from the result of the previous section opens from that result instead (M12)."，与 M03 的说法一致。 |
| A2：M12 让新问题的目标放到公式之后，与作者把"两种目标函数及比较"放在 (19) 前冲突 | 不成立 | 范例卡使用说明第 1 条已规定作者确认的每一步按序出现，卡片的分工让位于作者逻辑；篇幅随之变长是正常的。不需要改。 |
| A2：R13 例句以 "In this section" 开头，与"省去 Here 类导引"冲突 | 不成立 | 卡片引的是原文，What transfers 并没有要求照搬这一开头。不需要改。 |
| A2：K16 第二句 "it" 与复数主语不一致，卡片未标出 | 不成立 | 卡片按规定逐字引用原文，这一处不影响可迁移的写法。不需要改。 |
| A2：引言已提出的方法在 Method 中是否再写全称，skill 没说 | 不成立 | 属于缩写的一般约定，由术语表处理，交作者决定即可。不需要改。 |
| A3：M09、M15 要求"符号先在公式中出现，关系在公式后推出"，而作者逻辑把构造依据放在公式前，skill 没给范例句 | 成立 | 本段未达到正是由此而来：起草者为守住"符号先出现在公式里"，只好用文字复述公式。同时 skill 已有"每一步靠内容承载，不是各占一句"的说明，起草者没有用上，这一半属于执行问题。最小改法：在 M09 的 "a relation that uses the symbol comes after the equation, as in M15" 之后加一句，说明当作者确认的理由必须在公式之前给出时，公式前的句子直接点出符号并用一个短等式写出关系（如 "a matrix D and a vector T that satisfy T = Dθ"），不用文字复述公式。 |
| A3：M15 把遗忘因子理由放 Remark，M09 允许放 where 从句，作者已指定位置时怎么办 | 不成立 | M15 的界线写得清楚：理由超过一个从句才放 Remark；本段理由只有一个短语，放 where 从句正合规则。不需要改。 |
| A3：以动名词短语 "Integrating ..." 作主语是否允许 | 不成立 | 这是 Method 中的常见写法，与 "Using ... in (12), we obtain" 同类。不需要改。 |
