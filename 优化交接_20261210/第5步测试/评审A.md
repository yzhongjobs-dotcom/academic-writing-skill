# 评审 A（SEDS 测试稿）

评审依据：测试稿A.md、简报A_SEDS.md、robotics-contribution-examples.md（K01–K09）、robotics-method-examples.md（M01–M11）、robotics-writing-examples.md 的 Author requirements（1–18）。未读原论文，不与任何参考答案比较。

层级标记：【内容】＝作者要求层；【范例选择】；【模仿粒度】；【流程/路由】。

---

## A1　贡献 1

草稿两句：s1 "Explicit constraints on the GMM parameters are derived such that the global asymptotic stability of the learned dynamical system at the target can be guaranteed."（25 词）；s2 "Then, the numerical stability checks of the heuristic approach in [21], [23] and the numerically determined region of local stability in BM [18] are no longer required."（27 词）。合计约 52 词。

对应卡句：K02 第 2 条 s1 "A novel adaptive law is proposed such that the boundedness of all the closed-loop signals can be proved."（18 词）；s2 "Then, the assumption that the weight estimation is bounded in recent fixed-time control research [23]–[25] can be relaxed."（18 词）。合计约 36 词。K04 s2 "In contrast to [12] and [13] which are based on ..., we propose a control structure which is based on ..."。

### 1. 逻辑推进

- 与 K02 第 2 条同构：设计＋保证，再以 "Then," 给出对已有工作的后果，推进方式一致，"Then" 的因果成立（参数受显式约束后稳定性由构造保证，数值检验与局部稳定区域自然不再需要）。
- 与简报的定位有一处偏移：简报的对照是两层原理对原理，即"显式约束 vs 数值检验"和"全局 vs 局部"。草稿 s2 只把数值检验写成被取消的对象；"局部"只在 BM 一侧以 "region of local stability" 出现，启发式方法"只得到局部稳定"被丢掉，全局对局部这一层只能靠读者从 s1 的 "global" 自行对照。【范例选择】K02 的模式是"放宽一个假设"，而简报的定位是"与最接近工作在原理上对照"，卡片自己写明 K04 才是 "the pattern for a contribution that must name the closest work"。草稿把 K04 当辅卡，只取了"写出各自真实机制"这一原则，没有取它的平行原理句式，因此全局对局部的对照没有落在句子结构上。用 K02 本身不算错，但 K04 更贴简报。

### 2. 句子功能

- s1：一个功能（构造＋保证），对应 K02 第 2 条 s1，吻合。
- s2：一个功能（对已有工作的后果），但宾语是两组工作、两种机制并列，比 K02 s2（一组工作、一个假设）重一倍。功能未越位，负载偏重。【模仿粒度】

### 3. 句式与用词

- s1 "are derived such that ... can be guaranteed"：K02 用 "is proposed such that"，"such that" 接设计动词是目的－结果关系；接 "derived" 稍别扭（推导出来的条件本身就保证，不是为了保证而推导）。可接受，但专家多写 "derived that guarantee" 或 "under which ... is globally asymptotically stable"。"guaranteed" 有定理 1 支撑，符合 K09 的"效果动词与证据匹配"。
- s1 名词化叠加："the global asymptotic stability of the learned dynamical system at the target"，三层 of/at 修饰，比卡句 "the boundedness of all the closed-loop signals" 长一倍。
- s2 主语是两个长名词短语并列："the numerical stability checks of the heuristic approach in [21], [23]" 和 "the numerically determined region of local stability in BM [18]"，属于 M11 所说的叠加修饰；"region of local stability" 在本领域通常称 "region of attraction"，"numerically determined" 通常作 "numerically estimated"。【模仿粒度：未按 How to use 第 3 步在长度上与卡对齐】
- 无程序性动词、无防御性或装饰性用词；"heuristic approach" 是简报原词，作描述而非评价，可留。
- 长度 52 词，超出 K09 给出的 20–40 词约三成。起因不是技能限制（K02 用 36 词完成同样的"设计＋保证＋点名已有工作"），而是 s2 两个宾语都展开了机制。

### 4. 内容准确性

- 无添加、无夸大。"explicit constraints on the GMM parameters""global asymptotic stability""numerical checks""region of local stability" 都在简报内。
- 丢失：启发式方法"只局部稳定"；启发式方法"计算量大"（为简洁可删，不算错）。
- 轻微偏移：BM 的"稳定区域需数值确定、只能在示教附近使用"在简报里是 BM 的局限，草稿把它写成被取消的"requirement"。逻辑上说得通，但把"适用范围受限"改写成"一个步骤不再需要"，弱化了全局对局部的对照。【内容：作者要求 7，贡献给出与最接近工作的原理层面对照】
- 作者要求 7 的概念名：本条以 "Explicit constraints on the GMM parameters" 作主语，没有给出概念名；草稿在作者备注中把命名交给作者确认，处理得当。

### 是否与范例同一水平：接近

结构、动词和 "Then," 后果句都与 K02 同级，但比卡句长约三成，s2 主语叠加，简报的核心对照（全局对局部）没有落在句式上。

### 专家作者仍会做的最小改动

1. s2 "the numerically determined region of local stability in BM [18]" 改为 "the numerically estimated region of attraction in BM [18]"（用领域常用词，"局部"由 region of attraction 自带）。
2. s2 "the numerical stability checks of the heuristic approach in [21], [23]" 压缩为 "the numerical stability checks in [21], [23]"，或保留 "heuristic approach" 而删去 "numerical"。两者择一，使 s2 回到 20 词左右。
3. s1 "are derived such that the global asymptotic stability of the learned dynamical system at the target can be guaranteed" 可改为 "are derived that guarantee global asymptotic stability at the target"（去掉一层名词化，"learned dynamical system" 在引言已有上下文）。
4. 若作者希望显式对照全局与局部，s2 的 "are no longer required" 前可加 "and stability is no longer limited to a neighborhood of the demonstrations"，否则不加（取决于作者确认，见作者要求 1）。

---

## A2　第 V 节开头段

草稿四句：s1 "While Theorem 1 gives sufficient conditions for the global asymptotic stability of the model in (9), it does not determine the parameters θ of this model."（26 词）；s2 "To compute θ under the conditions in (13), we propose a learning algorithm, called the Stable Estimator of Dynamical Systems (SEDS), which solves an optimization problem constrained by (13)."（29 词）；s3 "Two objective functions, the log-likelihood and the mean square error (MSE), are considered for this problem and compared in Section VI-A."（21 词）；s4 "With the log-likelihood as the objective function, SEDS computes θ by solving the following optimization problem:"（16 词）。合计约 92 词。

对应卡句：M07 s1 "While the selective damping in Section III-A allowed selective energy dissipation, it can not drive the robot forward along the integral curves of f."；M07 s3 "In order to make the robot move along the integral curves of f without external input, we have to add some driving control to Eq. (2)."；M03 P17 s2 "To account for the influence of the unknown payload on the manipulator dynamics, an NN-based controller is designed to track the reference trajectory generated from the motion model in joint space."；M09/M11 式前句 "To gradually decrease Γ(t) by updating Cd(t) and Gd(t), the gradient-following scheme is employed and the following learning law is proposed:"、"Given a demonstration set D ..., we present the following neural energy function to capture demonstration preferences:"。

### 1. 逻辑推进

- 与简报完全同序：第 IV 节的充分条件 → 剩下要算 θ → 提出 SEDS（以 (13) 为约束的优化）→ 两个目标函数、第 VI-A 节比较 → 似然形式引出 (19)。无增删。
- 与卡片：s1–s2 按 M07 的"前一构造未尽之事 → 目的从句 → 新构造"推进，s4 按 M09/M11 的式前句收尾，整段推进与 M07＋M09 的组合一致。选 M07/M02 而不按作者要求 11 用"方法类开头"，理由成立（本节延续第 IV 节，而方法类局限已在引言写过）。
- 一处功能错配：M07 的 "While A allowed X, it can not Y" 指出的是前一构造的真实局限；定理 1 "不确定参数 θ" 不是局限，定理本就不负责计算参数。简报的说法是"剩下的是计算参数 θ"，是下一步而非缺陷。草稿照搬了 M07 的转折句式，却没有对应的内容功能。【模仿粒度：套用了句式而未核对该句在卡中的功能；M02 "names the earlier design it modifies" 的平铺承接更贴】

### 2. 句子功能

- s1：承接＋引出待做之事，一个功能；但如上，用了"局限"的句式。
- s2：目的从句＋所提算法＋其本质，一个功能，与 M07 s3／M03 P17 s2 对应。
- s3：目标函数候选及比较位置，一个功能；卡片中无直接对应（草稿借 L03 "先定义后详述"，功能并不相同，但句子本身简单，不构成问题）。
- s4：式前引导，一个功能，但与 s2 内容重复："SEDS computes θ by solving the following optimization problem" 重述了 s2 的 "which solves an optimization problem constrained by (13)"。M11 的式前句只给目的或输入（"To ...""Given ..."），不重述机制。

### 3. 句式与用词

- 重复：(13) 在 s2 内出现两次（"under the conditions in (13)" 与 "constrained by (13)"）；"compute θ … by solving an optimization problem" 在 s2 和 s4 各说一次；s1 "of the model in (9)" 与 "of this model" 也重复。这三处重复约占 15 词，是全段 92 词超出作者要求 11 的 50–80 词的主要原因。
- 作者要求 10 要求式号直接写 "(9)"；"the model in (9)" 可写作 "model (9)"。
- "we propose a learning algorithm, called ..." 主语为作者，动词 propose 用于新构造，符合 K09/M08。
- s3 "are considered for this problem and compared in Section VI-A" 被动并列，可接受。
- s4 用 "With ... as ..." 避免分词开头，可接受，但比 M11 的 "To ..., the following ... is proposed:" 弱：没有给出目的或输入，只重复了机制。
- 无程序性动词、叠加修饰、防御性或装饰性用词。

### 4. 内容准确性

- 无添加、无夸大；"sufficient conditions""constrained by (13)""log-likelihood and MSE""Section VI-A" 均与简报一致。约束 (20) 的其余三条 GMM 约束与 SQP 按简报不在本段，草稿正确留到式后。
- 轻微偏移：s1 "does not determine the parameters θ" 把简报的"剩下的是计算 θ 使模型满足这些条件"改成了定理的一种"不足"，意思偏向批评自己的定理。【模仿粒度】
- 草稿未说 θ 从示教数据中学习；简报本段也未要求，不算遗漏。

### 是否与范例同一水平：接近

推进与卡片和简报都一致，句子各做一件事，但 s1 借了"局限"句式而内容不是局限，s2 与 s4 重复机制，全段约 92 词，超出要求 11。

### 专家作者仍会做的最小改动

1. s1 "While Theorem 1 gives ..., it does not determine the parameters θ of this model." 改为平铺承接，如 "Theorem 1 gives sufficient conditions for the global asymptotic stability of (9); it remains to compute the parameters θ such that these conditions hold."。
2. s2 删去 "under the conditions in (13)"，目的从句只留 "To compute θ"（或 "To this end"），(13) 只在 "constrained by (13)" 中出现一次。
3. s4 "SEDS computes θ by solving the following optimization problem:" 改为 "this problem reads:" 或 "the optimization problem becomes:"，不再重述机制。
4. "the model in (9)" 改为 "(9)"；SEDS 全称若引言已定义，此处只写 "SEDS"（由作者确认）。
改后约 70 词，落入 50–80 词。

---

## 过程层的一个附带发现

草稿 A1 说明中引用的 K02 句是 "the assumption that fuzzy weight estimates are bounded in recent fixed-time control research [23]–[25] can be relaxed"，而 K02 卡片原文是 "the assumption that the weight estimation is bounded in recent fixed-time control research [23]–[25] can be relaxed"。若这个差异来自 E26 的另一份引文，说明同一原句在两处卡片中文字不一致；若是草稿误引，说明起草者没有对照卡片原文逐句核对。两种情况都支持草稿关于"两套重叠材料"的抱怨。【流程/路由】

---

## 对草稿第 4 节抱怨的判断

### A1

1. 路由重叠（SKILL.md 说引言任务不读 robotics-writing-examples.md，而该文件的任务索引把贡献指向 robotics-contribution-examples.md；K01/K02 与 E25/E26 引同一批原句）：真实缺口。contribution 文件开头写明它 "is selected from the task index of robotics-writing-examples.md, whose common instructions and author requirements stay in force"，即默认后者已读；若 SKILL.md 确如所述，两处路由互相矛盾。上面 K02 引文不一致也是这一重叠的实际后果。【流程/路由】（SKILL.md 本评审未读，此判断以草稿转述为准。）
2. 作者要求 8 "on what evidence" 与引言索引"贡献中不写实验结果"冲突：部分真实，属措辞不清而非实质冲突。K09 末段已给出解法："The effect verb matches the evidence: 'proved' and 'guaranteed' follow a proof, measured improvements follow experiments"，即证据由效果动词承载，不必写结果。建议在要求 8 处加一句指向 K09，而非另立规则。对本条无影响。【内容】
3. "没有一张卡同时在单条内完成设计＋保证＋点名最接近工作"：不成立。K02 第 2 条正是两句完成设计、可证明的性质和点名 [23]–[25]，K04 是一条三句完成原理对照，K07 是一句完成对照＋方法＋保证。草稿约 55 词不是技能所迫，K02 用 36 词做了同样的事。真实的只有一小点：只写单条、前面没有 K01 那样的定位段时，比较放条内还是段内，卡片未明说；但 K02 已示范放条内，影响很小。
4. 作者要求 7 的概念名对理论条件类贡献如何取：部分真实。要求 6、7 针对"核心构造"，没说非核心构造的贡献条目是否需要概念名。但按作者要求 1，这属于应交作者确认的内容决定，草稿已在作者备注中提出，流程正确；技能可补一句"非核心构造的条目以其对象作主语，概念名留给核心构造那一条"。【内容】
5. E24/P17 I08（以及 K03，同样出自 P17，评价 SEDS [3] 的推导增加了学习复杂度）与测试论文内容重合、有串入风险：观察属实，但这是测试设计问题，不是技能缺口；卡片已多次声明 "The scientific content of an exemplar never transfers"。草稿未见串入。可在测试方案中避免用与测试论文直接相关的范例，而不必改技能。

### A2

1. 作者要求 11（以已有做法或方法类开头）与 M02/M07（以前节结果或前一构造的未尽之处开节）的关系未说明：真实缺口，且是本次最有价值的一条。要求 11 与 M03 都写成通则，M02、M07 却是另一种开法，两者何时适用没有分工。建议在要求 11 或 M 卡用法中补一句："延续本文前一节构造的小节，以前节结果及其留下的待做之事开头（M02、M07）；引入新组件的小节，以方法类及其局限开头（M03）。"同时应提醒 M07 的转折句只用于真实局限（见上文 A2 第 1 点）。【内容＋范例选择】
2. 50–80 词是否含式前引导句：部分真实但次要。不论怎么算，本段超出的部分来自 s2/s4 与 (13) 的重复，删重复即落入范围；在要求 11 中注明"含式前句"即可。【内容】
3. 缺少"列出两个候选目标函数、比较放实验节"的前向指引句范例：真实但次要。这类句子结构简单，草稿写得也无问题；可在 M11 表中加一行"前向指引"，优先级低。【范例选择】
4. 约束 (20) 含五条约束，属式后说明还是另起一段：对本段不构成缺口（本段止于 (19)）。M09 的 where 从句只交代符号身份，多条约束通常在式中以 "subject to" 列出，式后一句说明来源即可；可在写下一段时再看是否需要卡片。
5. SEDS 全称在 Method 是否重展开、术语表规则与要求 7 是否冲突：不成立。要求 7 讲的是概念名在各位置保持一致，与缩写何时展开无关；术语表"首次出现时定义"已足够，是否重展开是期刊惯例，交作者确认即可。

### 总体

真实且值得改技能的：A1-1（路由重叠，含引文不一致）、A2-1（要求 11 与 M02/M07 的分工）。值得补一句说明的：A1-2、A1-4、A2-2、A2-3。不成立或不属技能问题的：A1-3、A1-5、A2-4、A2-5。另外本评审发现的两个问题草稿未自述：A1 选 K02 而非 K04，导致简报的全局对局部对照没有落在句式上；A2 套用 M07 的"局限"转折句而内容不是局限。两者都说明起草者按句式而不是按卡中该句的功能取用卡片，技能的 How to use 第 2 步可补一句"先核对卡中该句的功能与本句内容功能一致，再取句式"。【模仿粒度】
