# 评审 B（第 5 轮）：测试稿 B 的 B1 与 B2

| 片段 | 判定 | 一句理由 |
|---|---|---|
| B1 贡献 (i) | 未达到 | 逻辑三步齐全、对比从句与效果句都到位，但主句用一般现在时 "the proposed ILC-informed fast-AGP predicts"，正是作者 2026-11-23 15:50 否决的写法（"an ILC-informed fast-AGP predicts"读起来达不到顶会顶刊的表达习惯），认可稿为 "is developed to predict"。 |
| B2 III-A 条件集到学习律 | 未达到 | 公式层次、M14 顺序与符号定义基本到位，但 (14) 之前的 s1–s5 几乎逐句重现作者 2026-12-09 14:19 与 14:21 否决的"理由、迭代维、时间维、命名"写法，s11 重现 2026-11-25 05:34/05:36 否决的"更新从预测出发"句型，并有句末 which 类从句、四处 "this" 指代、借用模块篇幅多于核心构造、前向块限定句多余、统计量未命名致附录与 Algorithm 1 的 "windowed statistics" 失去落点。 |

依据：简报 B（第 5 轮）、paper_B.tex（TEST POSITION 前后及附录）、仓库 0869dd5 的 manuscript/root.tex（贡献 (i) 第 66 行，III-A 第 196–260 行）、robotics-contribution-examples.md（K01、K04、K09）、robotics-method-examples.md（M03、M05、M09、M11、M13、M14）、robotics-writing-examples.md 的作者要求 1–18、作者写作经验.md、lessons0–3、TCYB_III-A 决策记录（下称"决策记录"）第 1–6 节。层级记号：【内容】【范例】【粒度】【流程】【笔误】。

---

## B1 贡献 (i)

### 1. 逻辑核对

| 简报步骤 | 草稿位置 | 结论 |
|---|---|---|
| [5]、[6] 的 SOGP（与 ILC 结合）按核空间新颖度保留数据 | s1 对比从句 | 在，且限定 "combined with ILC" 留在对方一侧，符合 K04 |
| 本文 ILC-informed fast-AGP 从时间–迭代记忆中预测阻抗参数，供 [18] 的 ILC 使用 | s1 主句 | 在，内容准确 |
| 效果（实验强度）：ILC 用更少迭代达到期望性能 | s2 | 在，与认可稿逐字相同 |

顺序与简报一致，没有添加未确认的内容。逻辑层通过。

### 2. 逐句审查

| 句 | (1) 逻辑 | (2) 功能对照主卡句 | (3) 句式用词对照卡句与作者实例 | (4) 内容与符号 |
|---|---|---|---|---|
| s1（41 词） "In contrast to the sparse online Gaussian process combined with ILC in [5], [6], which retains data according to their novelty in the kernel space, the proposed ILC-informed fast-AGP predicts the impedance parameters for the ILC in [18] from a time–iteration memory." | 步骤 1、2 齐全 | 对应 K04 C01 s2（41 词），长度一致；对比从句只含对方原理，K04 的定义性特征保留 | 不合格。主句谓语 "predicts" 为一般现在时，作者否决过同一写法："'an ILC-informed fast-AGP predicts'读起来有点达不到顶会顶刊的表达习惯"（067ebd5d，2026-11-23 15:50，lessons1 §2.2 与 §3"被否定"）；认可稿为 "an ILC-informed fast-AGP is developed to predict"（ce7be71，亦即 K04 的 Author-approved realization）。K01 与 K09 也给出新设计用 "is developed / designed for"。次要：关系从句 "which retains" 与先行词之间隔着 "combined with ILC in [5], [6]"，初读可能把 which 挂到 ILC 上；"according to their novelty" 比认可稿 "by their novelty" 多两词，无实质增益 | 全称 "sparse online Gaussian process" 而非 "SOGP"：Introduction 未定义 SOGP 缩写，此处写全称有依据（lessons1 §2.2"缩写首次出现要定义"），可接受；[5]、[6]、[18] 与 bibliography 对应正确 |
| s2（12 词） "This allows the ILC to reach the desired performance in fewer iterations." | 步骤 3 | 对应 K04 C01 s3（15 词），去掉 "while ensuring passivity" 这一无证明支撑的保证，正确 | 与认可稿逐字一致，"This allows X to" 按 K04 的改写 | 强度与实验一致（作者要求 8） |

全条 53 词，处于 K09 的 45–60 词区间。

### 3. 选择性迁移表审查

- "模仿：本文设计作主句主语，功能作主句谓语"：设计作主语正确；把"功能作主句谓语"落实为一般现在时 "predicts" 是错误迁移。K04 的 What transfers 原话是 "its function (what it predicts or provides, and for which base method) is the main verb phrase"，同卡的认可实现却是 "is developed to predict"；起草者按前者字面写，忽略了后者。
- "不模仿 C01 s2 的 we propose ... which is based on"：理由援引列表 (ii)、(iii) 的 "the proposed optimization strategy ... leverages"、"the developed controller integrates"。这两项是原稿保留文字（作者要求 13 只要求不改动它们），不构成本条用一般现在时的依据，且作者对本条已有明确否决。
- 其余四行（不写目标句、不写 "As we shall see"、不写保证、不写构造步骤、原理对原理）都成立，理由正确。

### 4. 缺口与层级

1. s1 主句 "predicts"（否决类型匹配，决定性）。层级【范例】：K04 的 What transfers 文字与其认可实现不一致，被否决实例表也没有收入 2026-11-23 15:50 的 "an ILC-informed fast-AGP predicts"。最小修复：把 K04 What transfers 中 "its function ... is the main verb phrase" 改为 "the paper's design is the subject, and 'is developed to' introduces its function (what it predicts or provides, and for which base method)"，并在 K04 否决表加一行："'an ILC-informed fast-AGP predicts' | 读起来达不到顶会顶刊的表达习惯（2026-11-23 15:50） | 'is developed to predict'"。
2. which 从句挂接歧义（非决定性）。【笔误】，起草时可改为 "the sparse online Gaussian process in [5], [6], which is combined with ILC and retains data by their novelty in the kernel space" 一类，或沿用认可稿的短名。

### 5. 起草者所列 skill 缺口的判断

| 所列缺口 | 判断 |
|---|---|
| 是否保留 Introduction 的 "mainly" | 不是缺口。K04 规定对比从句只写对方原理，认可实现即不带 "mainly"；作者要求 7 规定贡献与引言层级不同。 |
| 效果句 "fewer iterations" 缺显式比较对象 | 不是缺口。K04 认可实现正是 "in fewer iterations"，K09 与作者要求 8 规定条目不描述实验，比较对象由实验承担。 |
| 作者要求 16 的"范例原文"只给卡号未转录 | 不是 skill 缺口。作者要求 16 已明文要求给出范例原文，属起草者汇报格式未执行（作者写作经验第 12 条："你要把参考的哪篇或哪几篇论文贡献的原文写出来"）。 |
| 修订颜色标记 | 不是写作层缺口。稿件中 III-A 的蓝色标记清楚可见，属排版惯例，与文本是否达到范例水平无关。 |

### 6. 判定：未达到

唯一决定性问题是 s1 的 "predicts"。改为 "an ILC-informed fast-AGP is developed to predict"（或保留 "the proposed" 时写 "the proposed ILC-informed fast-AGP is developed to predict"）后，本条即与认可稿同一水平。

---

## B2 III-A：从条件集到阻抗学习律

### 1. 逻辑核对

| 简报步骤 | 草稿位置 | 结论 |
|---|---|---|
| 1 预测是以条件集为条件的后验均值，所以嵌入 ILC 递推就是构造这个条件集 | s1、s2 | 在 |
| 2 上一轮样本块构成迭代维；滑动窗口保留本轮最新样本、构成时间维，阻抗经它在相似状态间共享；两者合为时间–迭代记忆 | s3、s4、s5、(14) | 在 |
| 3 以记忆为条件的后验均值给出预测，ILC 从预测出发更新（学习律） | s7、(15)、s11、s12、(16) | 在，但"从预测出发"写了两遍（s11 与 s12） |

算法事实（X_{t-1}、Λ_s、前向块与 W_t、前向块不进入持久窗口与诱导点集、后验式、两个不改的式子）均来自简报，没有添加未确认的内容。逻辑层通过；问题全在表达与详略。

### 2. 逐句审查

| 句 | (1) 逻辑 | (2) 功能对照所称主卡句 | (3) 句式用词对照卡句与作者实例 | (4) 内容与符号 |
|---|---|---|---|---|
| s1（15 词） "The prediction of fast-AGP is the posterior mean conditioned on a set of weighted samples." | 步骤 1 前半 | 所称 M13 R13 s1。R13 s1 是在 (34)–(37) 推出原后验之后陈述原模型的输出，本稿没有写原后验，这句成了对借用模块性质的单独陈述，功能不对位 | 否决类型匹配：12-09 14:19 被否决的四句以 "Since the fast-AGP prediction is a posterior mean conditioned on the stored samples" 开头（决策记录 §3.2，作者"不够高级、不简洁"，原因之一是"在动机之后重复讲基础知识"；lessons3 §3.2 同记）；也违背简报中作者要求"直接写 fast-AGP 在本文中怎么用，不写它原本怎样"（12-09 14:04 原话"直接写怎么用，而无需先写它原本怎么用"） | 准确 |
| s2（16 词） "Therefore, the ILC recursion can be embedded into the GP prediction by constructing this conditioning set." | 步骤 1 后半 | 所称 M05 C01 s7 "This fact can be exploited by augmenting the state vector with a virtual state that is capable of storing energy that would otherwise be lost in dissipation."。C01 的 fact 是关于系统的洞见（耗散能量是未用的无源裕度），构造按能力描述；本句的"事实"是借用学习器的教科书性质，构造未作任何描述，功能不对位 | 否决类型匹配：12-09 14:21 否决 "Since the GP prediction is determined by its conditioning set, the ILC recursion can be embedded by organizing this set along both time and iterations."（作者认为不理解创新点，包装、逻辑、表达都不行；M03 否决表与 lessons3 §3.2），12-09 14:19 否决 "the ILC recursion is embedded by constructing the conditioning set" 四句。同时重复了小节开头已说的 "which embeds the ILC recursion into the GP prediction through a time–iteration memory"，M13 不迁移项"开头已说明目的后再用文字重复选数据的理由"即指此。"this conditioning set" 为 this 指代（lessons0 §3：含 such/this/thus 的写法要直接写所指对象，04b9e2b7 2026-11-25 03:50） | 准确 |
| s3（21 词） "Since the ILC learns along iterations, a forward sample block from the previous iteration forms the iteration dimension of this set." | 步骤 2 第一部分 | 所称 M13 R13 s3（把确定样本加入数据集并命名）。R13 s3 给的是加入什么、新集合叫什么，不给维度标签 | 否决类型匹配：决策记录 §3.2 对 14:19 版的否决原因"逐个给样本贴维度标签，用解释性文字代替核心数学"；M03 认可实现的批注"the two directions are carried by the concept name, not listed as two verb phrases"。"this set" 为 this 指代 | 准确，未误写成 ILC 沿两维学习 |
| s4（29 词） "The sliding window of fast-AGP retains the latest samples of the current iteration and forms the time dimension, through which the learned impedance is shared among similar robot states." | 步骤 2 第二部分 | 所称 M05 C01 s8（构造使什么成为可能）。C01 s8 说的是新构造带来的能力，本句说的是借用窗口的既有行为，功能不对位 | 维度标签同 s3；句末挂 "through which" 从句，属作者否决的句末追加从句类型（lessons3 §2.2"不在句末挂 'and thus…'、'so…'、'which…' 从句"，2026-11-25 14:06 与 2026-12-09 10:12；lessons1 §2.2 补丁式，1fa06017 2026-11-25 05:10）；"shared among similar robot states" 重复小节开头第一句 "share the impedance learned at similar robot states" | 准确 |
| s5（13 词） "Together, the sliding window and the forward sample block form the time–iteration memory" | 步骤 2 结论 | 对应 M09 "What several parts form together is named in the construction sentence before the equation"，功能对位 | 本身合格；但两部分在三句内第三次出现，单看此句合格，放在 s3、s4 之后成为重复 | 准确 |
| s6（41 词） (14) 后 where 从句 | 算法事实 | 对应 M09 T02 where 从句（14 词），长三倍 | "$X_{t-1}$ is the sliding window of length $T$ before the sample at time $t$ is incorporated" 精确，并与维护段 "incorporating the new sample" 呼应，优于认可稿的 "before the current impedance update"；但 "$\mathcal Z^{j-1}(t+i)$ and $y^{j-1}(t+i)$ are the robot state and the impedance label at time $t+i$ in the $(j-1)$th iteration" 用文字复述公式下标，$\mathcal Z$、$y$ 与上标 $j$ 在 (12)、(13) 已有定义，属 M11 省略项 1、2，且与 M03 "its time and iteration indices go to the equation" 相背；认可稿没有这一项 | 符号与简报一致；"forward range" 合简报 |
| s7（12 词） "The posterior mean conditioned on the time–iteration memory gives the impedance prediction" | 步骤 3 前半 | 所称 M13 "and compute the novel mean function of the posterior as"，功能对位 | "conditioned on" 是本段第三次出现（s1、s2、s7）；诱导点集 $r$ 是后验的输入，却只在式后 where 中出现，M09 规定公式前一句给输入（"Given"），认可稿为 "Given $\widetilde X_t$ and an inducing set $r$, the posterior mean of fast-AGP can be computed as" | 准确 |
| (15) 后验均值 | 步骤 3 | 对应 M13 (39) | 计算形式正确，权重 $\widetilde\Lambda_t$、核矩阵与标签都写在式中 | 与简报后验式一致；见下文"统计量未命名" |
| s8（39 词） (15) 后 where 从句 | 符号 | 对应 M13 (40) 的 where 块 | 一次定义 $\hat y$、$r$、$K_{ab}$、$k_{r*}$、$\widetilde{\boldsymbol y}_t$、$\widetilde\Lambda_t$，必要且无冗余 | 准确，"$\hat y(t)$ denotes $\hat{\mathcal B}_d(t)$ or $\hat{\mathcal S}_d(t)$" 把后验与 (16) 连上，好 |
| s9（36 词） $\Lambda_s$ 与 $W_t$ | 算法事实 | 对应认可稿 "Here" 句的后两句 | 合格，避免了作者否决过的 "Here" 开头（lessons0 §3，04b9e2b7 2026-11-25 02:55） | 与简报一致，维护段 $\Lambda_t$ 由此有定义 |
| s10（20 词） "The forward sample block is used only in this prediction and enters neither the sliding window nor the inducing set." | 算法事实（简报允许选写） | 所称 M09 L03 s3（"it is fixed to equal to the apparent inertia and only Cd(t) and Gd(t) are updated during the learning process"）。L03 是带理由的设计选择，本句是实现性质，功能不对位 | M11 省略项 5（实现性质，除非后文用到）与项 2（否定式对比）；维护段 "incorporating the new sample $(\mathcal Z(t),y^j(t))$ into the sliding window $X_t$" 与 Algorithm 1 已表明进入持久模型的只有新样本，附录也自行给出 $|\widetilde X_t|\le T+\ell+1$ 与 $|X_t|\le T$，无需本句；认可稿没有此句；"this prediction" 为 this 指代 | 准确但多余 |
| s11（10 词） "The ILC then starts each impedance update from this prediction." | 步骤 3 后半 | 所称 M13 R13 s4 "We can then formulate the original ADS as"。R13 s4 用公式给出算法输出，本句是无公式的文字复述，下一句 s12 又以推导完成同一件事，同一事实在段内说两遍（robotics-method-examples 使用说明第 3 条"a fact is stated once in the paragraph"） | 否决类型匹配：1fa06017 2026-11-25 05:34 否决 "Therefore, the update in (15) starts from a locally informed impedance prediction rather than from a single previous-iteration value"，05:36 否决 "starts from the impedance predicted by fast-AGP" 一类（用词与逻辑怪），lessons1 §3"被否定"；K04 否决表 "Starting each update from this memory"（2026-11-23）同型 | 准确但重复 |
| s12（16 词） "Replacing $\mathcal B_d^{j-1}(t)$ and $\mathcal S_d^{j-1}(t)$ in (12) with $\hat{\mathcal B}_d(t)$ and $\hat{\mathcal S}_d(t)$, we obtain the impedance learning law" | 步骤 3 | 对应 M11 L03 "Substituting (11) and (18) to (10), we obtain the learning law"，功能对位 | 合格。认可稿为 "Using the posterior means $\hat{\mathcal B}_d(t)$ and $\hat{\mathcal S}_d(t)$ in the ILC law in (12), we obtain the impedance learning law with fast-AGP as follows:"，两者同级；本稿是对公式的操作，不同于作者否决的描述句 "(15) extends ILC with a forgetting factor by replacing the previous-iteration value with a weighted average"（1fa06017 2026-11-25 05:06），不算否决类型 | (16) 与简报 (b) 一致，引用 (12) 用 \ref，正确 |

### 3. 专项检查

**条件集如何进入计算。** 读者能从 (14) 追到 (15)：$K_{r\widetilde X_t}$、$\widetilde\Lambda_t=\operatorname{diag}(\Lambda_{t-1},W_t)$、$\widetilde{\boldsymbol y}_t$ 都写在后验式中，前向块的样本与权重如何进入计算清楚可见，没有停在抽象条件期望。此项通过。

**统计量是否写出。** 统计量以内联形式写在 (15) 中，数学内容与认可稿 (15)–(16) 等价，但没有命名 $\widetilde A_t$、$\widetilde b_t$。后果是上下文落点缺失：Algorithm 1 的 "Incrementally update the windowed statistics"、附录的 "Forming the windowed statistics on $\widetilde X_t$" 以及附录中与之平行的 $A_t=K_{rX_t}\Lambda_tK_{X_tr}$、$b_t=K_{rX_t}\Lambda_t\boldsymbol y_t$ 在正文没有对应的统计量。起草者在差异报告中称附录 "windowed statistics on $\widetilde X_t$" "和本段一致"，这一判断不成立。公式披露在数学上不低于认可水平，在与附录、算法框的衔接上低于认可水平。

**借用模块是否低于核心构造。** 不满足。借用部分（s1 的学习器性质 15 词、s4 的窗口行为 29 词、s9 的遗忘权重约 24 词）约 68 词；核心构造（s3 的前向块 21 词、s10 的前向块限定 20 词、s9 中 $W_t$ 约 11 词）约 52 词，前者多于后者。决策记录 §8 第 4 条把"借来模块被写得比核心创新还多"列为未达标信号。认可稿中窗口只以 "formed by the sliding window and a forward sample block from the previous iteration"、$X_{t-1}$ 的 where 定义与 $\Lambda_s$ 一句出现。

**M14 顺序。** 模型 (13) → 数据 (14) → 后验 (15) → 学习律 (16) → 维护段，顺序正确，每个量都在使用它的公式之前定义（$r$ 在 (15) 后定义、在维护段前，可接受）。此项通过。

**篇幅。** (14) 之前 s1–s5 共 94 词，认可稿同一功能只用一句 33 词（"To preserve the impedance information propagated by the ILC recursion, we condition the GP prediction on a time–iteration memory formed by the sliding window and a forward sample block from the previous iteration:"）。简报三步可以在这一级压缩下保留：步骤 1 由 "condition the GP prediction on" 与 "Given $\widetilde X_t$ and an inducing set $r$, the posterior mean of fast-AGP can be computed as" 承担；步骤 2 由两部分的来源限定语（"of the current iteration"、"from the previous iteration"）与概念名 time–iteration memory 承担，维度不再逐个贴标签；共享作用已在小节开头第一句说明；步骤 3 由推导句承担。

### 4. 选择性迁移表审查

| 表中条目 | 判断 |
|---|---|
| 模仿 M13 数学组织；不模仿 R13 的基础 GPR 后验与"改写" | 成立，执行正确 |
| 模仿"实际使用的加权稀疏计算形式及权重" | 成立；但 M13 认可实现把统计量单列为 (16)，本稿未执行命名，与附录、算法框失联 |
| 模仿 C01 s7 的"洞见到构造"（s1 事实、s2 can be embedded by constructing） | 不成立。C01 的事实是系统洞见，本稿的"事实"是借用学习器的基础性质；句式落成了作者 2026-12-09 14:19 与 14:21 否决的写法；且小节开头已给出嵌入关系 |
| 模仿 M03 批注"按概念命名、下标进公式" | 名义成立，执行不完整：s3、s4 仍以文字贴维度标签，s6 仍以文字复述下标 |
| 模仿 M09"公式前一句点明共同构成什么，where 只说来源" | s5 成立；s6 的 where 超出"只说来源" |
| 模仿 M11 L03 推导句 | 成立 |
| 模仿 L03 "only ... are updated" 限定句式写前向块只用于预测 | 不成立。L03 句是带理由的设计选择；本稿是实现性质，M11 省略项 5 与认可稿都不写，维护段与 Algorithm 1 已覆盖 |
| 不模仿 C01 s1–s3、C01 s9、R13 s3 "This issue can be solved by introducing"、R13 s5 与 Proposition 6、参数取值理由、先验均值 | 均成立，理由正确 |
| 缺项 | 表中没有处理简报的作者要求"不写它原本怎样"与 s1 的关系，也没有处理"同一事实段内只说一次"（s2 对开头、s11 对 s12） |

### 5. 简报与稿件差异报告的审查

- (1) 先验均值与零均值 GP 不一致：报告正确，处理正确（只报告，作者要求 4 与 17；决策记录 §5.1 A 记载作者未选择修改）。
- (2) $W_t$、$\ell$ 取值未在实验部分给出：可报告，成立。
- (3) Algorithm 1 输入未列 $\ell$、$\lambda$、$W_t$：不成立。决策记录 §5.1 F 与 §6.1(4) 记载 Algorithm 1 只承担持久模型维护，作者确认"输入只列已经定义的量"，前向块与 $W_t$ 不属于维护步骤。
- (4) 时间维共享与开头"沿时间累积"之间的张力：观察有价值，属作者层面问题，只报告正确。
- (5) 符号重叠、避开 $S$：判断正确，与认可稿处理一致。
- (6) 式号顺延：正确。
- "附录 windowed statistics on $\widetilde X_t$ 与本段一致"：不成立，见专项检查。

### 6. 缺口与层级

1. s1–s4 重现 2026-12-09 14:19/14:21 否决的"理由、迭代维、时间维"写法（决定性）。层级【范例】：skill 中只有 M03 否决表收入 14:21 的开头句，且其"What the approved version does instead"写成"开头先陈述问题"，读起来像只否决位置；14:19 在本测试同一位置被否决的四句版本及决策记录 §3.2 的三条原因（动机后重复基础知识、逐个贴维度标签、用解释文字代替数学）不在任何卡片中；M13 也没有说明认可句如何承载这三步逻辑。最小修复：在 M13 认可实现后加"本位置被否决的草稿"表，收入 14:19 四句版与 14:21 版，原因用作者原话，并加一行"认可句 'we condition the GP prediction on a time–iteration memory formed by the sliding window and a forward sample block from the previous iteration' 承担'预测以条件集为条件'、两部分及命名，维度由概念名承担"；同时把 M03 该行的右栏补上同样原因。
2. s11 "starts each impedance update from this prediction"（决定性）。层级【范例】：2026-11-25 05:34/05:36 的否决只在 lessons 中，Method 卡片未收；K04 的 "Starting each update from this memory" 在贡献卡中，起草者未迁移到 Method。最小修复：在 M11 的推导句一行后注明"ILC 从预测出发这一步由推导句承担，不另写 'the update starts from the prediction' 一类句子（作者否决，2026-11-25）"。
3. s4 句末 "through which" 从句（决定性，否决类型）。层级【内容】：作者"句末不挂 which/so/and thus 从句"的要求只在 lessons 中，作者要求 10、12 与 M11 都未写明。最小修复：作者要求 10 加一句"一句只说一件事，补充信息不以句末从句追加"。
4. 四处 "this" 指代（s2、s3、s10、s11）。层级【内容】：作者写作经验第 9 条已把 such、this 列为点名用法，计划并入作者要求，候选 skill 尚未并入。最小修复：作者要求 10 加"指代写出所指对象，少用 this、such、thus"。
5. 借用模块篇幅多于核心构造，s1 写借用学习器的基础性质。层级【粒度】：作者要求 4 只规定"继承模块只写维护动作与所需公式"，没有覆盖"在核心构造段内对借用部分的描述"；M13 的不迁移项只说"重复选数据理由"。最小修复：作者要求 4 补"在核心构造段中，借用部件只以名称和定义出现，篇幅不超过核心构造，借用学习器的一般性质不单列成句"。
6. s10 前向块限定句。层级【粒度】：M11 省略项 5 的"unless a later result uses them"允许起草者的宽松解读。最小修复：省略项 5 补"维护步骤或算法框已表明的性质（何者进入窗口与诱导点集）不在正文重述"。
7. 统计量未命名，附录与 Algorithm 1 的 "windowed statistics" 失去落点。层级【粒度】：作者要求 4 与 M13 写的是 "with its statistics"，没有说明后文（附录、算法框）引用统计量时须在正文命名。最小修复：M13 Transfers 第 3 行补"统计量单独命名并成式，供维护段、算法框与附录引用"。
8. s6 用文字复述下标、s7 未在式前给出输入 $r$。层级【范例】：M09 "Data from a previous trial or iteration are identified in the where clause only by where they come from" 诱导了逐项定义，而认可实现不定义已有符号。最小修复：M09 在该句后补"符号已在前文定义（如状态、标签与迭代上标）时不再定义"。s7 属起草者未按 M09 "Given" 执行，【笔误】。

### 7. 起草者所列 skill 缺口的判断

| 所列缺口 | 判断 |
|---|---|
| M03 否决是只针对开头位置还是也针对句子包装 | 真缺口，【范例】，即上文第 1 条。事实上同一逻辑在本位置也被否决过（2026-12-09 14:19，"不够高级"），skill 未收录。 |
| M13"先写基础后验再改写"与"不写原本怎样"冲突时能否跳过基础后验 | 不是缺口。M13 Transfers/Does not transfer 表第 3 行已写明标准 GPR 联合分布与后验在学习器不同时不迁移，认可实现也直接在 $\widetilde X_t$ 上写后验；起草者的处理正确。 |
| M11 第 5 条"间接使用"是否算"用到" | 部分是真缺口，【粒度】，即上文第 6 条；但 M13 认可实现已省略该句，可据以判断，起草者应按认可实现处理。 |
| 作者要求 16 的范例原文未转录 | 不是 skill 缺口，作者要求 16 已明文规定，属起草者汇报格式未执行。 |
| skill 没有规定修订颜色标记 | 不是写作层缺口，稿件惯例在上下文中可见，与是否达到范例水平无关。 |

### 8. 判定：未达到

数学层（(14)–(16) 的内容、权重与符号定义、M14 顺序）基本达到认可水平，s6 中 $X_{t-1}$ 的时间定义甚至更精确。未达到的原因在 (14) 之前与学习律之前的文字：s1–s4 重现作者两次否决的写法，s11 重现另一否决句型，s4 有句末从句，多处 this 指代，借用模块写得比核心构造多，s10 多余，统计量未命名。修改方向：s1–s5 收为一句目的加构造句并接 (14)（步骤 1、2 由 "condition the GP prediction on"、两部分的来源限定语与概念名承担）；s6 删去对 $\mathcal Z^{j-1}$、$y^{j-1}$ 的文字复述；s7 改为以 $\widetilde X_t$ 与 $r$ 为输入的 "Given" 句；统计量命名成式；删去 s10、s11；保留 s8、s9、s12。

---

## 汇总：本轮暴露的 skill 修改点（最小）

1. K04：What transfers 改为 "is developed to" 引出功能；否决表加 2026-11-23 15:50 "an ILC-informed fast-AGP predicts"。【范例】
2. M13：加本位置否决草稿表（2026-12-09 14:19 四句版、14:21 版及决策记录 §3.2 原因），说明认可句如何承载"条件集—两部分—命名"三步；M03 对应行右栏补原因。【范例】
3. M11 推导句一行：注明"更新从预测出发"由推导句承担，附 2026-11-25 05:34/05:36 否决。【范例】
4. 作者要求 10：补"不在句末追加从句"与"指代写出所指对象，少用 this、such、thus"。【内容】
5. 作者要求 4：补"核心构造段中借用部件只以名称和定义出现，篇幅不超过核心构造"。【粒度】
6. M11 省略项 5：补"维护步骤或算法框已表明的性质不在正文重述"。【粒度】
7. M13 Transfers 第 3 行：补"统计量单独命名成式，供维护段、算法框与附录引用"。【粒度】
8. M09：补"已定义的符号不在 where 中再定义"。【范例】
