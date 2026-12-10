# 评审 NB（第 6 轮）：测试稿 NB 的 NB1 与 NB2

| 片段 | 判定 | 一句理由 |
|---|---|---|
| NB1 III-C：CRBFNN 神经元输入的构造 | 达到，需少量措辞调整 | 简报四步齐全、顺序一致、没有添加内容，"目的、构造、公式、where 从句、由它构造下一个量"的写法与 M15、M09 及顶刊 RBFNN 构造段一致，公式写到了可计算的形式；只需改首句的对象写法、时延的称呼和末句的"替换"说法。 |
| NB2 III-B：AdamW 开头段之后的概述段 | 达到，需少量措辞调整 | 五步齐全、顺序与后面各式一致，两个矩的作用写在"在迭代上、同一时刻累积"这个本文特有的做法上，内容准确；只是最后两句各用一个短句交代一个辅助部件，读起来像逐条罗列，合成一句、动词与稿件统一即可。 |

依据：简报NB_TCYB.md、paper_NB.tex（两处 TEST POSITION 前后、III-B 后文各式、附录 (eq:adaptive2)、仿真参数段）、robotics-method-examples.md（用法 1 至 3、M09、M11、M13、M15）、robotics-writing-examples.md 的作者要求 1 至 18 和 B04、B13、作者写作经验.md、lessons0 至 lessons3（只用来识别作者否定过的结构）。

---

## NB1 III-C：CRBFNN 神经元输入的构造

### 逻辑核对

| 简报步骤 | 草稿位置 | 结论 |
|---|---|---|
| 1 为提高逼近能力，CRBFNN 对每个神经元每一维输入做基于纯时延的自适应相位补偿 | s1 | 在 |
| 2 第 l 个神经元输入由各维按自身时延平移得到，(eq:s) 及其符号范围 | s2、(eq:s)、where 从句 | 在，公式与简报一致 |
| 3 高斯激活函数 (eq:si(xrt))，宽度与中心；中心由 K-means 从上一次迭代的参考轨迹数据中选取 | s3、(eq:si(xrt))、where 从句、s4 | 在，两处引用位置与简报一致 |
| 4 基函数向量 S；控制输入中用估计输入代替 | s5、s6 | 在 |

顺序与简报一致，没有加入未确认的内容（遗忘因子式的理由、可计算性说明、时延更新律都没有写进来，处理正确）。

### 结构与公式

本段位置和功能与 M15 相同：紧接逼近式及其 where 从句之后，引入一个新构造。草稿按"目的从句加以方法为主语的构造句、引出公式、where 从句只交代新符号、由上一个量构造下一个量"推进，四步由六句和两个公式承担，第一步的"为什么"由构造句的动词承担，不是一步一句。符号都先出现在公式里，where 从句只给身份和取值，没有在句末追加从句补定义。顶刊 RBFNN 控制论文在这个位置的写法（给出神经元输入、高斯函数及其中心与宽度、基函数向量）也是这个详略，公式写到了能直接计算的程度，层次合适。没有发现需要改逻辑或结构的问题。

### 措辞调整

1. **s1 的对象和修饰。** "To improve the nonlinear approximation capability" 没有说是谁的逼近能力，而句末又拖了一长串 "of every neuron in the hidden layer of the RBFNN"。顶刊句子通常把被改进的对象放在目的从句里，构造句只写作用对象。建议改为 "To improve the approximation capability of the RBFNN, the proposed CRBFNN applies adaptive phase compensation based on pure time delay to each input dimension of every hidden neuron."
2. **where 从句中 $\hat\theta_{lp}$ 的称呼。** 带 hat 的 $\hat\theta_{lp}$ 在附录 (eq:adaptive2) 中由更新律调节，理想值是 $\theta^*_{lp}$，草稿称它为 "the time delay"，与末句的 "estimated input" 对不上。建议写成 "is the estimated time delay of the $p$th input dimension of the $l$th neuron"。
3. **末句的"替换"说法。** (eq:control) 里写的本来就是 $\hat{\bar\varphi}_d$，从未出现 $\bar\varphi_d$，所以 "$\bar\varphi_d$ is replaced by" 读者在式中找不到被替换的东西；作者也否定过"用 xxx 替换"这类操作式说明。顶刊在这里直接说明控制器用的是哪个输入。建议改为 "The control input (eq:control) evaluates $S$ at the estimated input $\hat{\bar\varphi}_d$."，并请作者同时确定 $\bar\varphi^l_d$、$\hat{\bar\varphi}_d$、$\bar\varphi^*_d$ 三个记号的关系（见下面"简报与稿件不一致"第 1 条）。
4. **K-means 的写法。** 稿件实验段两处都写 "the K-means algorithm"，建议 s4 改为 "by the K-means algorithm"，全文一致。

---

## NB2 III-B：AdamW 开头段之后的概述段

### 逻辑核对

| 简报步骤 | 草稿位置 | 结论 |
|---|---|---|
| 1 策略用矩估计、偏差修正、解耦权重衰减，在动态环境下迭代调整阻抗参数 | s1 | 在 |
| 2 一阶矩在第 j 次迭代中以指数衰减累积过去各次迭代同一时刻的梯度，给出平滑的更新方向 | s2 | 在，与 (eq:first_moment) 一致 |
| 3 二阶矩以同样方式累积梯度平方，给出逐时刻归一化更新的缩放因子 | s3 | 在，与 (eq:second_moment)、(eq:moment_normalized_terms) 一致 |
| 4 偏差修正校正零初始化带来的偏差 | s4 | 在 |
| 5 解耦权重衰减防止参数漂移 | s5 | 在 |

顺序与简报一致，也与后面各式的计算顺序一致，没有添加未确认的内容。

### 结构

本段是公式之前的概述段，卡片里没有同位置同功能的整段范文，按用法第 3 条后半，不因此扣分，只看逻辑和表达。逻辑通顺：先说策略整体做什么，再依次说明各部分。两个矩的句子以具体量为主语、动词说明它对梯度做什么、带来什么作用，本文把 AdamW 用在迭代上、按同一时刻累积这一点写进了 s2，主次正确；两个矩分两句平行写，是顶刊介绍一阶、二阶矩时的常见写法。

我考虑过是否属于作者否定过的"一步一句"结构：五步正好对应五句。判断不属于未达到的理由是，作者否定的写法是在构造段里把解释步骤各写成一句、给部件贴维度标签、用文字代替数学（M13 表中 2026-12-09 被否定的四句）；本段本身就是公式前的概述，所列部件是并列的，句子没有贴维度标签，也没有取代后面的公式。唯一明显的罗列感来自 s4、s5 两个只有一个分句的短句，合成一句就能消除，属于小改动。

### 措辞调整

1. **s4、s5 合成一句，动词改为主动并与稿件统一。** 偏差修正和权重衰减都是辅助部件，各占一个短句会让段落像清单；顶刊概述通常把次要部件放在同一句里并列交代。建议改为 "Bias correction compensates for the zero initialization of the moment estimates, and decoupled weight decay suppresses impedance-parameter drift."。这里用 suppress 而不是 prevent，一是与 (eq:adamw) where 从句的 "introduced to suppress impedance-parameter drift" 一致，二是仿真和实验都取 $\delta=0$，没有检验它能"防止"漂移，按作者要求 2 不宜写得更强；简报写的是"防止"，最终由作者定。
2. **与后文的重复（只提示）。** s4 与后文 "are initialized at zero, which introduces bias in the early iterations" 内容重复，s5 与 (eq:adamw) 的 where 从句重复。简报确认了这两步写在本段，草稿照写并在"须随之修改"中报告，处理正确；作者可决定后文是否只保留引出公式所需的半句。

---

## 草稿自报的 skill 缺口

| 编号 | 是否成立 | 说明与最小修改 |
|---|---|---|
| (a) 草稿句数多于范例句数时如何对应 | 不成立 | NB1 多出的公式和 where 从句照范例中同类句的写法写即可，草稿也正是这样做的；NB2 没有同功能整段范文，按用法第 3 条后半本来就不要求逐句对应。现有说明够用，不必改。 |
| (b) 没有"借用优化器各部件概述段"的卡片，且与 M11 省略第 1 条有冲突 | 不成立 | 缺整段范文不扣分，用法第 3 条已说明；冲突的取舍规则也已有：用法第 1 条要求确认过的每一步都写进去，与后文重复的地方按作者要求 16 列入"须随之修改的其他位置"。草稿就是这样处理的，结果正确。 |
| (c) 要求 16 要给范例原文，与版权引用限制冲突 | 不成立 | 范例原文已在卡片里，汇报时给卡片编号和位置、再引关键句即可；作者明确要求看到范例原文，不应为此放宽要求 16。 |
| (d) 单代理测试中如何做"独立审阅" | 不成立（属测试环境） | 这是测试只有一个代理造成的；草稿按要求 18 的顺序自审并说明了，做法合理，skill 不必改。 |
| (e) 未编号向量用行内式还是独立式、序数写法 | 不成立 | 共用说明已要求沿用稿件已有的写法和记号，草稿按稿件中的 "$j$th" 和行内式处理，正确。 |
| (f) references/method.md 以视觉流水线为例，对控制论文作用有限 | 成立，影响小 | manifest.yaml 中 introduction.md 的条件已写明机器人论文改用机器人引言索引，method.md 的条件没有对应说明，导致机器人 Method 任务也会加载它。最小修改：在 manifest.yaml 中 method.md 那一条的 condition 末尾，照 introduction.md 那条的写法补半句，说明以机器人为中心的 Method 使用 robotics-method-examples.md，而不读 method.md。 |

### 草稿报告的简报与稿件不一致

1. 记号问题成立：(eq:s) 用估计时延却记为不带 hat 的 $\bar\varphi^l_d$，(eq:control) 和附录用 $\hat{\bar\varphi}_d$，(eq:2) 用 $\bar\varphi^*_d$，需要作者统一。这是简报带来的，不算草稿的问题，草稿照公式写、不擅自改符号，符合作者要求 13。
2. $p$ 同时作一般维度下标和最后一维编号、输入维数没有定义：成立，属于公式记号，由作者决定。
3. "上一次迭代的参考轨迹数据"与实验段说法不同：实验段确实没写迭代，值得作者核对；但草稿说"Theorem 1 不涉及迭代"并不构成矛盾，因为每次迭代都会运行控制器、参考轨迹随阻抗更新而变，按上一次迭代的数据选中心在逻辑上说得通。
4. prevent 与 suppress、$\delta=0$：成立，已在 NB2 措辞调整第 1 条处理。
5. NB2 与后文重复：成立，见 NB2 措辞调整第 2 条。
6. Theorem 1 引用的 (eq:adaptive1)、(eq:adaptive2) 只在附录出现：成立，与本次两段无关，仅作提示。
