# 评审 A（第 5 轮）：A1、A2（SEDS，T-RO）与 A3（P02，TIE）

| 稿件 | 结论 | 一句话理由 |
|---|---|---|
| A1 贡献 1 | 未达到 | K04 的必查特征没有保住：对照从句装的是结果和评判（"provide only local stability"），不是两类工作共有的原理（学习后用数值确定稳定性）。 |
| A2 第 V 节开头段 | 未达到 | 逻辑六步齐全、顺序正确，句子也基本到范例水平，但 S3 句首 "To this end"、S4 "this problem" 属作者否定过的 this 类衔接，三张主范例句都没有这种写法。 |
| A3 引入 (10) 的段落 | 未达到 | S4 用句末从句 "where D is the matrix among them" 给尚未定义的 D 打补丁（作者否定的补丁类型），S6 又用 "For this purpose" 代替 P05 的明确目的从句；另外缝合了五张卡片，没有模仿一个完整段落。 |

评审依据：简报 A_SEDS、简报 A3_P02；robotics-contribution-examples.md（K01–K09）、robotics-method-examples.md（M01–M14）、robotics-writing-examples.md 作者要求 1–18；作者写作经验.md；lessons0–3。为核对"this 类衔接"是否已写进技能，另查了 scientific-expression.md 第 23–34 行。层级标注：【内容】内容要求，【范例】范例选择，【粒度】模仿粒度，【流程】流程或路由，【笔误】与技能无关的起草失误。

---

## A1　贡献 1

### 1. 逻辑步骤核对

简报确认的定位只有一句："与 BM 和启发式方法相比，本文对混合模型参数给出显式约束，保证全局渐近稳定（而它们只局部稳定、靠数值检验）。"

| 简报步骤 | 稿中位置 | 判断 |
|---|---|---|
| 最接近工作 BM [18] 与启发式 [21]、[23]：只局部稳定、靠数值检验 | S1 对照从句 | 有，但写法有问题（见第 2 节） |
| 本文对混合模型参数给出显式约束 | S1 主句 | 有 |
| 这些约束保证全局渐近稳定 | S2 | 有 |

三步都在，顺序与简报一致，也没有加入简报未确认的内容。不写 SEDS 名称和第 V 节优化是对的。

### 2. 逐句审查

**S1** "In contrast to BM [18] and the heuristic approach in [21] and [23], which provide only local stability and rely on numerical stability checks, we derive explicit constraints on the parameters of the Gaussian mixture model."

- 功能：对应 C01 s2（对照最接近工作，并给出本文设计），对应正确。
- 句式与用词：K04 规定对照从句只装最接近工作的原理（"The contrast clause holds only the closest work's principle"），卡片"How to use"第 3 条还把这一点列为必查的定义特征；两类工作并存时写它们共有的原理。稿中从句前半 "provide only local stability" 是结果，"only" 带评判，后半 "rely on numerical stability checks" 才是手段。对照 C01 "which are based on redistribution of kinetic energy along the desired direction of motion" 和作者认可实现 "which retains data by their novelty in the kernel space"，层次低了一级：读者是从"只局部 / 全局"的结果对比看出差别，而不是从原理对原理看出差别。两类工作其实有共同原理：稳定性都在学习之后用数值确定（BM 数值确定稳定区域，启发式数值检验后再重训），没有对参数施加显式约束。这和本文的"显式约束"正好构成原理对原理。作者要求 2（"without overstating its failure"）、K02（"described by what it assumes, not by a judgment"）也指向同一点。
- 主句：C01 原句是 "we propose"，所以用 "we derive" 不算错；但 K04 的"What transfers"写的是 "The paper's design is the subject of the main clause"，作者认可实现以及 lessons1（067e 11-23 15:50，作者否定 "an ILC-informed fast-AGP predicts"，改为 "is developed to predict"）都用设计作主语的被动句。属轻微偏离。
- 引文格式："[21] and [23]" 应写作 "[21], [23]"（认可实现写 "[5], [6]"）。【笔误】
- 内容：与简报一致。BM 的稳定性本身由充分条件给出，数值确定的是稳定区域，因此 "numerical stability checks" 对 BM 稍有不准；简报定位句把两者合称"靠数值检验"，可以接受，但改成"数值地确定局部稳定"能同时准确覆盖两者。

**S2** "These constraints guarantee that the learned dynamical system is globally asymptotically stable at the target."

- 功能：对应 C01 s3，作用单独成一个短句，正确。
- 句式与用词：15 词，与 C01 s3 等长；"guarantee" 符合 K09 的规定（证明之后用 guaranteed）。"These constraints" 直接说出所指对象，不属于作者否定的 such/this 类型。
- 内容：有定理 1 支撑，准确。S1 改成原理对照之后，S2 就成为唯一承载结果差别的句子，更符合 K04 "The reader sees the difference without any judgment"。

### 3. 选择性迁移表核查

| 稿中决定 | 判断 |
|---|---|
| 模仿：对照从句写两类工作的共有特征"只提供局部稳定、依赖数值检验" | 错。K04 要求写共有原理；"只局部稳定"是共有结果，"only" 是评判。应写共有手段"学习后数值确定（局部）稳定性" |
| 模仿：we 作施事、设计作宾语 | 可接受（C01 原句如此），但卡片的迁移说明和认可实现都以设计作主语，理由里应说明为何不跟认可实现 |
| 模仿：作用单独成短句 | 对 |
| 模仿：按证据用 guarantee | 对 |
| 模仿：两句 45–60 词 | 对 |
| 不模仿：s1 目标句 | 对 |
| 不模仿：C01 的第二个 which 从句 | 对，K04 已明说 |
| 不模仿："As we shall see"、"easily" | 对 |
| 不模仿：实验描述 | 对（要求 8） |
| 不模仿：SEDS 名称与第 V 节优化 | 对，简报没有确认 |

### 4. 差距与层级

| 差距 | 层级 |
|---|---|
| 对照从句装结果加评判词，没有装共有原理，丢掉了 K04 的定义特征 | 【粒度】卡片已写明，起草者识别到了却没有执行（见第 6 节第 2 项） |
| 主句以 we 作主语，偏离 K04 的迁移说明和认可实现（轻微） | 【粒度】 |
| "[21] and [23]" | 【笔误】 |

### 5. 达到范例层次的一种写法（供对照，不代替作者确认）

"In contrast to BM [18] and the heuristic approach in [21], [23], which establish local stability numerically, explicit constraints on the parameters of the Gaussian mixture model are derived for the learned model. These constraints guarantee that the learned dynamical system is globally asymptotically stable at the target."

（BM [18] 以及 [21]、[23] 中的启发式方法用数值方式确定局部稳定性；与之不同，本文为所学模型推导出关于高斯混合模型参数的显式约束。这些约束保证所学动力系统在目标点处全局渐近稳定。）

---

## A2　第 V 节开头段

### 1. 逻辑步骤核对

| 简报步骤 | 稿中位置 | 判断 |
|---|---|---|
| 第 IV 节给出充分条件 (13) | S1 | 有 |
| 剩下的是计算 θ 使模型满足条件 | S2 | 有 |
| 提出 SEDS，以 (13) 为约束求解优化问题计算 θ | S3 | 有 |
| 目标函数两个候选：对数似然与 MSE | S4 | 有 |
| 两者在第 VI-A 节比较 | S5 | 有 |
| 似然形式为 (19)，本段止于引出 (19) 的句子 | S6 | 有 |

六步都在，顺序正确，没有添加未确认的步骤。S1 的 "under which the model (9) is globally asymptotically stable at the target" 是定理 1 的内容，简报已确认，不算添加。

### 2. 逐句审查

**S1** "The previous section provides sufficient conditions (13) under which the model (9) is globally asymptotically stable at the target $\xi^*$."
- 功能：对应 K16 s1（按类别复述前节结果），正确。
- 句式：K16 s1 以结果本身作主语（"The stability conditions presented in the previous section are"），稿中以 "The previous section" 作主语，类别名 "sufficient conditions" 放在宾语位置。层次相当，可以接受。20 词，与 K16 s1 的 17 词相当。
- 内容：准确。

**S2** "It remains to compute the parameters $\theta$ such that the model (9) satisfies these conditions."
- 功能：K16 s2 讲"这类结果允许做什么"，本句讲"还剩什么任务"，两者功能相近但不相同。简报确认的就是"剩余任务"，按内容优先，这样写是对的。
- 句式："It remains to" 是数学写作的朴素常用说法，15 词，达到范例层次。"these conditions" 说出了所指对象，可以接受。
- 内容：准确。

**S3** "To this end, we propose a learning algorithm, called the Stable Estimator of Dynamical Systems (SEDS), which computes $\theta$ by solving an optimization problem with (13) as its constraints."
- 功能：对应 R13 s2（以 we 作施事提出本节方法，并点名前节产物作为输入），正确。
- 句式与用词：句首 "To this end" 不在任何一张主范例句里（R13 s2 以 "Then, we introduce an approach to" 开头），属于作者否定过的类型：作者原话"要关注表达，句型句式朴素，而且少用such、this"（04b9e2b7 11-25 03:50，见 lessons0 第 2 节"表达用词"；作者写作经验第 9 条），同时否定的实例有 "To preserve this information"（lessons0 第 3 节"被否定的措辞"："含 such/this/thus，要直接写所指对象"）；lessons1 第 2.2 节（1fa0 11-25 07:19 作者复述流程）也写了"少用 such、this、thus"。"To this end" 是目的短语加回指 this，和 "To preserve this information" 同类。去掉它不损失任何逻辑，因为 S2 刚说完剩余任务。其余部分（which 从句写方法做什么）与认可实现 "which embeds the ILC recursion into the GP prediction through a time–iteration memory" 同构，没有问题。
- 内容：准确。

**S4** "Either the log-likelihood or the mean square error (MSE) can be used as the objective function of this problem."
- 功能：对应 L03 s1（引入代价函数），正确。
- 句式："of this problem" 又是一次 this 回指，同一段里已经是第二次；改成 "of the optimization problem" 或直接删掉都更直接。
- 内容：准确。

**S5** "The two objective functions are compared in Section VI-A."
- 功能：对应 L03 s2（把说明推到后文），正确；9 词，朴素。内容准确。

**S6** "With the log-likelihood as the objective function, the optimization problem of SEDS is formulated as follows:"
- 功能：对应 L03 的公式引出句，以问题作主语，冒号接公式，正确。
- 句式："objective function" 在 S4–S6 连续出现三次，可以接受（同一对象重复命名），但 S6 可以省成 "With the log-likelihood as the objective, the optimization problem of SEDS is formulated as follows:"。不算缺陷。
- 内容：准确。简报中 (19) 是目标、(20) 是约束，"the optimization problem is formulated as follows" 之后接 (19)，与简报一致。

### 3. 选择性迁移表核查

| 稿中决定 | 判断 |
|---|---|
| 模仿 K16 s1：以前节结果的类别开段 | 对 |
| 不模仿 K16 s1 的 "constraints only on" | 对，"只约束某些参数"不是简报确认的步骤 |
| 模仿 K16 s2 的过渡位置，写成"剩下的是计算 θ" | 对，理由写明了功能差别 |
| 不模仿 K16 s3 的保证句 | 对 |
| 模仿 R13 s2：we 提出方法，并在同句说明怎样用前节产物 | 对 |
| 不模仿 R13 s1 的路线图 | 对 |
| 模仿 L03 s1–s2；不模仿 L03 s3 的理由从句 | 对 |
| 模仿 L03 的公式引出句 | 对 |
| 不执行 M12 "细节放到公式之后" | 对，方法卡片"How to use"第 1 条规定确认的步骤都要出现 |
| 表中未列："To this end" 的来源 | 漏列。这个衔接不来自任何卡片，是在表外加进来的 |

### 4. 差距与层级

| 差距 | 层级 |
|---|---|
| S3 "To this end"、S4 "this problem"：作者否定过的 this 类回指衔接 | 【粒度】三张主范例句（R13 s2、L03 s1、L03 引出句）都没有这种衔接，逐句对照时本应发现；次要原因是【内容】：作者要求 9–12 没有记下作者点名的 such/this/thus 用法，scientific-expression.md 第 30–34 行只有泛化的"有先行词不足以支持代词或泛称"，没有写到目的短语中的 this |

### 5. 最小改法

S3 改为 "We propose a learning algorithm, called the Stable Estimator of Dynamical Systems (SEDS), which computes $\theta$ by solving an optimization problem with (13) as its constraints."（我们提出一种学习算法，称为动力系统稳定估计器（SEDS），它以 (13) 为约束求解一个优化问题来计算 $\theta$。）
S4 改为 "Either the log-likelihood or the mean square error (MSE) can be used as the objective function of the optimization problem."（对数似然或均方误差（MSE）都可以作为该优化问题的目标函数。）
其余句子保留。改完后可以达到范例层次。

---

## A3　引入辅助矩阵与辅助向量 (10) 的段落

### 1. 逻辑步骤核对

| 简报步骤 | 稿中位置 | 判断 |
|---|---|---|
| 1. 有限时间收敛需要 θ̃ 的信息；θ 未知，θ̃ 不能直接得到 | S1、S2 | 有 |
| 2. 对 (8) 的滤波回归量做带遗忘因子的积分，构造只含可测信号的量；由 (8) 其中一个量等于 Dθ；它与 Dθ̂ 之差为 Dθ̃，携带估计误差信息 | S3、S4、S5 | 有 |
| 3. 引入 D、T、P（维数、h 的含义），式 (10)；ϑ 为正常数、遗忘因子、平衡鲁棒性与收敛速度 | S6、(10)、where 从句 | 有 |

步骤齐全，顺序正确，没有加入未确认的内容（P = Dθ̃ 的推导和更新律都留到了后文）。问题在表达层，以及为保住简报顺序而采用的补丁。

### 2. 逐句审查

**S1** "For the parameter estimate to converge in finite time, the update law must use information on the estimation error $\tilde{\theta}=\theta-\hat{\theta}$."
- 功能：对应 L03 s1（目的加所需的量），正确；没有照搬 "is usually defined"，处理正确。
- 句式：20 词，朴素。内容准确。

**S2** "Because $\theta$ is unknown, $\tilde{\theta}$ is not directly available."
- 功能与句式：与 M08 s1 "Because the environment dynamics are unknown, the gradient of reinforcement is not available." 同构、同长，达到范例层次。内容准确。

**S3** "Quantities that contain only measurable signals can be constructed by integrating the filtered regressor in (8) with a forgetting factor."
- 功能：迁移表说对应 C01 s7，并且要"按能力描述构造"。C01 s7 以事实作主语（"This fact can be exploited by augmenting"），构造用它能做什么来描述（"a virtual state that is capable of storing energy"）。本句主语 "Quantities" 是泛称，动词 "can be constructed by integrating" 是过程动词，没有说出构造能做什么。M11"Level of a sentence"写明，范例中构造的关键句以事实、方法或构造作主语，动词说它做什么，没有过程动词。本句低于 C01 s7 的层次。
- 内容：准确。

**S4** "By (8), one of these quantities is equal to $D\theta$, where $D$ is the matrix among them."
- 功能：对应 M11 推导句 "Comparing (16) and (17), we obtain"，句首部分对应得上。
- 句式与用词：D 在 (10) 之前就被使用，于是在句末挂了 "where D is the matrix among them" 来临时指明。这正是作者否定过的补丁类型："在原句末尾挂半句来补术语是补丁：'这个明显像打补丁，写的不符合顶会顶刊标准'"（067ebd5d 11-23 14:37，lessons0 第 2 节"逻辑组织"）；"不在句末追加从句"（1fa06017 11-25 07:19 作者复述的原则，lessons1 第 2.2 节）；"这是打补丁！"（aa9c4ed8 11-22 09:50）。"the matrix among them" 也不是本领域的常用说法，专家读者要回头去猜哪个是"那个矩阵"。另外，S6 又以 "the auxiliary matrix D" 正式引入 D，同一符号前后两次引入，读起来不顺。
- 内容：与简报一致（简报原文就是"由 (8) 可知其中一个量等于 Dθ"）。

**S5** "The difference between this quantity and $D\hat{\theta}$ is therefore $D\tilde{\theta}$, which carries the information on the estimation error."
- 功能：对应 C01 s8（构造使什么成为可能），正确。
- 句式与用词："this quantity" 是 this 回指；"therefore" 属作者要求少用的 thus 类连接词（lessons0 第 3 节否定 "thus form"）；句末 which 从句 "which carries the information on the estimation error" 重复了 S1 的 "information on the estimation error"，而 θ̃ 本身就是估计误差，这个从句几乎是同义反复。方法卡片"How to use"第 3 条要求"a fact is stated once in the paragraph"。
- 内容：准确（T − Dθ̂ = Dθ̃）。

**S6** "For this purpose, the auxiliary matrix $D\in\mathbb{R}^{h\times h}$ and two auxiliary vectors $T,P\in\mathbb{R}^{h}$ are introduced as follows:"
- 功能：对应 P05 的辅助项引出句，正确。
- 句式与用词：P05 原句是 "To improve the learning performance of the neural weights, the following auxiliary term is introduced to design the learning law:"，目的写得很具体；稿中把它换成 "For this purpose"，属于作者否定过的 this 类回指衔接（同 A2 S3 所引：04b9e2b7 11-25 03:50；"To preserve this information"）。简报中文写的是"为此"，但作者的否定针对的正是英文里的这种回指；应按 P05 把目的写出来。
- 内容：准确。

**where 从句** "where $h$ is the number of kinematic parameters, i.e., $\theta\in\mathbb{R}^{h}$, and the positive constant $\vartheta$ is the forgetting factor of the filtering matrix, which balances robustness and convergence speed."
- 功能：对应 M09 的 where 从句（身份、取值、理由），正确；与作者认可实例 "where S=[W_x 0 W_f] is the output weighting matrix, which balances trajectory tracking and integral force tracking through W_x and W_f"（04b9e2b7 11-25 03:00）同构。
- 句式：从句里的 "which" 紧跟 "the filtering matrix"，语法上会被读成"滤波矩阵平衡鲁棒性与收敛速度"，而简报说的是 ϑ 起平衡作用。改成 "the positive constant ϑ is the forgetting factor that balances robustness and convergence speed" 就没有歧义。【笔误】
- 内容："filtering matrix" 沿用简报原词，起草者已列为待确认的输入，处理得当。

### 3. 选择性迁移表核查

| 稿中决定 | 判断 |
|---|---|
| 模仿 L03 s1 的"目的—所需量"；不模仿 "is usually defined" | 对 |
| 模仿 M08 s1 原因句；不模仿 M08 s2 "is adopted" | 对（本段的量是作者构造的，不是借用的） |
| 模仿 C01 s7 的被动结构，"按能力描述构造" | 决定对，执行不到位：S3 写成了过程，没有写出能力 |
| 不模仿 "This fact can be exploited by"，理由是"本段没有前置的事实句" | 结论可以接受，理由不准。本段其实有可利用的事实（由 (8)，积分后的量保留了关于 θ 的线性关系），真正的理由是简报把构造排在这个关系之前 |
| 模仿 C01 s8；不模仿 C01 s9 的借用名称 | 对 |
| 模仿 P05 引出句；不模仿 "to design the learning law" | 后半对；但表中没有说明为什么丢掉 P05 句首的具体目的从句，实际改成了 "For this purpose"，这一步应列为"模仿 P05 的目的从句，并写出具体目的" |
| 模仿 M09 的 where 从句；不模仿 M11 所排除的口头复述 | 对 |
| 表中未列：D 在 (10) 之前就被使用时怎么处理 | 漏列。"where D is the matrix among them" 不来自任何卡片，是表外的补丁 |
| 整体：缝合 L03、M08、C01（两句）、M11、P05、M09 共五张卡片 | 违反作者要求 9（"Each part imitates a complete exemplar paragraph at the same position and with the same function"）以及作者原话"对于一个贡献点，逻辑不是乱学的，是模仿某一篇或者某几篇的贡献写法"（b24a0683 11-23 07:31）、助手自认的"两种逻辑凑在一条里，读起来不连贯"（07:33）。表中没有说明为什么找不到单一完整段落 |

### 4. 差距与层级

| 差距 | 层级 |
|---|---|
| S4 用句末 where 从句给尚未定义的 D 打补丁，D 前后两次引入 | 【粒度】M09 已写明 "What several parts form together is named in the construction sentence before the equation"，构造句里本可以先用"名称加符号"引入 D、T；技能里没有"简报顺序要求先用后定义"的示例，这一点见第 6 节第 1 项 |
| S6 "For this purpose"、S5 "this quantity / therefore"：作者否定的 this/thus 类衔接 | 【粒度】P05 原句的目的是具体写出的；次要原因【内容】同 A2 |
| S3 以泛称作主语、用过程动词，低于 C01 s7 | 【粒度】 |
| S5 句末 which 从句重复 S1 的"估计误差信息" | 【粒度】 |
| 缝合五张卡片，没有一个完整段落作主范例 | 【范例】同功能最贴切的 P05 §III-B（带遗忘常数的辅助项 (44)，再到 ε = PW̃ + εa (46)）在技能里只有表格中的一个片段，见第 6 节第 2 项 |
| where 从句中 "which" 的指代歧义 | 【笔误】 |

### 5. 达到范例层次的一种写法（供对照，保持简报顺序，不代替作者确认）

"For the parameter estimate to converge in finite time, the update law must use information on the estimation error $\tilde{\theta}=\theta-\hat{\theta}$. Because $\theta$ is unknown, $\tilde{\theta}$ is not directly available. Integrating the filtered regression (8) with a forgetting factor yields an auxiliary matrix $D$ and an auxiliary vector $T$ that contain only measurable signals. Since $T$ is equal to $D\theta$ by (8), the difference between $T$ and $D\hat{\theta}$ is equal to $D\tilde{\theta}$. To obtain $D\tilde{\theta}$ from measurable signals, $D\in\mathbb{R}^{h\times h}$, $T\in\mathbb{R}^{h}$ and the auxiliary vector $P\in\mathbb{R}^{h}$ are introduced as follows:"

（式 (10) 不变）

"where $h$ is the number of kinematic parameters, i.e., $\theta\in\mathbb{R}^{h}$, and the positive constant $\vartheta$ is the forgetting factor that balances robustness and convergence speed."

（要使参数估计在有限时间内收敛，更新律必须利用估计误差 $\tilde{\theta}=\theta-\hat{\theta}$ 的信息。由于 $\theta$ 未知，$\tilde{\theta}$ 无法直接得到。对滤波回归式 (8) 做带遗忘因子的积分，可以得到只含可测信号的辅助矩阵 $D$ 和辅助向量 $T$。由于由 (8) 可知 $T$ 等于 $D\theta$，$T$ 与 $D\hat{\theta}$ 之差等于 $D\tilde{\theta}$。为了由可测信号得到 $D\tilde{\theta}$，引入 $D\in\mathbb{R}^{h\times h}$、$T\in\mathbb{R}^{h}$ 和辅助向量 $P\in\mathbb{R}^{h}$，如下：（式 (10)）其中 $h$ 为运动学参数个数，即 $\theta\in\mathbb{R}^{h}$；正常数 $\vartheta$ 是遗忘因子，用于平衡鲁棒性与收敛速度。）

说明：第 3 句在构造句里以"名称加符号"引入 D、T（M09），第 4 句保留简报的"其中一个量等于 Dθ，差为 Dθ̃"，第 5 句按 P05 写出具体目的。"携带估计误差信息"由 Dθ̃ 本身表达，不再重复。"filtering matrix" 是否就是 D，仍需作者确认。

---

## 起草者所列"技能缺口"的判断

| 编号 | 起草者所列缺口 | 判断 | 依据或最小修补 |
|---|---|---|---|
| A1-1 | K01/E25 与 K04 的优先顺序没有直接写明 | 不是缺口 | robotics-contribution-examples.md"How to use"第 2 条末句 "An item that names the closest work follows K04."，K09 Length 也写明 K04 型条目可以比其他条目长 |
| A1-2 | 两类工作共有的是结果而非原理时怎么写 | 基本不是缺口，可选一句澄清 | K04 "the contrast clause names the principle they share"、作者要求 2 "described by its principle and the mechanism of its problem"、K02 "described by what it assumes, not by a judgment" 已经给出答案。起草者误判两类工作没有共同原理（实际共同原理是"学习后数值确定稳定性"）。因为起草者看到了问题仍然写错，可以在 K04 的"What transfers"里加一句："若想到的共同点是一项不足，写造成这项不足的共同做法。"【粒度】 |
| A1-3 | "理论条件"型贡献的概念名取 SEDS 还是"显式约束" | 不是缺口 | 卡片"How to use"第 1 条（先用中文定下设计与最接近工作）加上"不添加未确认内容"已经回答：概念名由作者确认的定位决定，本例简报给的是"显式约束"，SEDS 属第 V 节 |
| A2-1 | M12 "细节放到公式之后" 与简报冲突 | 不是缺口 | 方法卡片"How to use"第 1 条，起草者自己也引用了 |
| A2-2 | 没有"剩余任务"型过渡的范例句 | 不是缺口 | M12 只规定功能（前节结果、它允许或留下什么、设计），稿中 "It remains to compute" 已达到范例层次，没有因此产生缺陷 |
| A2-3 | 节首是否重新展开 SEDS 全称 | 不是缺口 | 术语表规则加 M11 "Method already proposed in the Introduction" 一行已经给出写法；输入未知时列为假设即可，起草者也这样做了 |
| A2-4 | 段落止于公式引出句、公式未给时怎样交付 | 不是缺口 | 简报写明止于引出句，稿中用冒号加注明的处理已经足够，属输出格式的个案 |
| A3-1 | 简报要求在 (10) 之前提到 D，与 M14 "先定义后使用" 冲突，没有示例 | 部分成立 | 方向已有：M09 "What several parts form together is named in the construction sentence before the equation"、M05（构造按能力描述），按此可以在构造句里先以"名称加符号"引入。缺的是冲突情形的一句话和短例；最小修补：在 M09 的"What transfers"末尾加一句"作者确认的逻辑须在公式前用到某个量时，在构造句中以名称加符号引入它，公式给出定义；不在句末补指代从句"。【粒度】 |
| A3-2 | P05 只有表格片段，没有完整段落 | 成立 | 【范例】P05 §III-B（辅助项 P、Q 带遗忘常数 γ (44)，预测误差 ε = Q − PŴ (45)，ε = PW̃ + εa (46)，Remark 4 说明遗忘因子）是"由可测量间接携带未知参数误差"这一段落功能最贴切的范例。最小修补：在 Layer 2 增一张卡片，引 P05 该段全文（含公式前后句），逐句标功能，并说明与"缺口—构造—公式"顺序的对应和差别。缺了它，本稿只能缝合五张卡片，违反要求 9 |
| A3-3 | 没有前置事实句时怎样改写 C01 s7 | 不是缺口 | M07 的 "In order to" 目的从句（需要加下一个构造），以及 P05、L03 的目的式引出句，已经给出"缺口到自己的构造"的写法；M08 的"What transfers"区分了借用与自建 |
| A3-4 | where 从句写理由与 M11"不口头解释参数作用"的界线 | 不是缺口 | 作者要求 10 "one where clause gives a symbol's identity, value and reason"，M09 "with its value or the reason for it"；M11 第 1 条排除的是 where 从句之外的口头解释；作者认可实例 "which balances trajectory tracking and integral force tracking through W_x and W_f" |

### 起草者没有列出、但本次评审发现的技能缺口

| 缺口 | 层级 | 最小修补 |
|---|---|---|
| 作者点名的 such/this/thus 回指衔接（"To preserve this information"、"thus form"，04b9e2b7 11-25 03:50；1fa06017 11-25 07:19 复述）没有进入作者要求文件。作者写作经验第五节原计划把第 9 条点名的用法改写成正向表述并入作者要求，但要求 10 只举了 "(15)"、where 从句和方法类主语三例。A2、A3 两稿都因此出现 "To this end"、"For this purpose" | 【内容】 | 在作者要求 10 的例子里加一句："a purpose or link names its object directly ('To obtain D θ̃ from measurable signals', 'To compute θ'), as the exemplars do, instead of pointing back with this, such or thus." |
| K04 的必查特征（对照从句只装原理）在卡片"How to use"第 3 条已经列出，起草者在自查表中却写成"按 K04 写共有特征"并放进了结果，说明逐句自查时没有把"必查特征"当作通过条件 | 【流程】 | 在贡献与方法卡片"How to use"第 3 条后加一句："If the defining feature is not kept, the sentence does not pass; record why in the selective-transfer table." |
