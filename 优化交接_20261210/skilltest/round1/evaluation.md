# 第 1 轮测试评估（T1–T4）

评估依据：lessons0–3（作者原话）、robotics-paper-workflow.md、robotics-expression-ledger.md、robotics-method-section.md、robotics-contributions-abstract.md、settled_logic_chain.md，以及作者最终认可的 T1–T3 参考稿和 T4 已确认逻辑。

## 总结

| 测试 | 结果 | 主要原因 |
|---|---|---|
| T1 III-A 开头 | FAIL | 约 125 词，超过 50–80 词且自知未改；没写出"为什么会沿时间累积"（相继时刻状态相似）；设计句用"沿迭代学习、沿时间共享"的叙述，即被否定的低级写法 |
| T2 贡献 (i) | FAIL | 对比的"原理"不具区分性（本文也在相似状态间共享）；缺职能（为 [18] 的 ILC 预测阻抗）和 [18]；效果句主语错、带实验细节、两种效果并列；约 64 词 |
| T3 摘要 | FAIL | 第二句叙述机制并隐含与前人问题对比（avoiding excessive accumulation）；缺"data-driven model"层级和记忆概念；自行新增稀疏计算量一句 |
| T4 条件集段 | FAIL | 缺"预测是以条件集为条件的后验均值，所以构造条件集就是嵌入 ILC 递推"这一高层理由；两个维度的作用只在 where 子句末尾补出；正文是逐项操作叙述，看不出创新 |

流程与格式四份基本合格（中文骨架、范文完整句、原文/修改/译文、理由、随之要改处都有），但四份的自查都给自己判了通过，而上述问题都在规则覆盖范围内，说明自查和独立审查没有起作用。

---

## T1（III-A 开头）：FAIL

**1. 逻辑**
- 认可稿的三步是：GP 方法的优势（在相似状态间共享，提高学习效率）→ 问题及其成因（相继时刻状态相似，每次更新被下一时刻继承并沿时间累积，可能引起振荡）→ 对策（基于 [26] 的 ILC-informed fast-AGP，经时间–迭代记忆把 ILC 递推嵌入 GP 预测）。
- 测试稿第 2 句的成因是"GP 预测只依据状态相似性，没有考虑时刻与迭代的对应"。这是"缺什么"的说法，不是机理。作者明确指出过"你没有点出来 sogp 为什么更新会沿时间累积"（lessons3，12-09 11:17），而且这一写法与 12-09 10:xx 被替换掉的 "due to ignoring the correspondence between time instants and iterations" 同型。
- 第 5 句 "Built on the iteration-domain learning of the ILC in (13), fast-AGP is designed to share the learned impedance in the time domain" 把对策写成"迭代方向 + 时间方向"两个方向的叙述，没有写出本质动作（把 ILC 递推嵌入 GP 预测）。
- 第 6 句效果句与第 3 句的问题重复，属于多出来的一步。

**2. 被否定的写法**
- 第 5 句与 ledger 中 "to learn the impedance along iterations and share it along time"（"不高级"，lessons3 12-09 11:17）同构，只换了词。
- 主语 "GP-based iterative impedance learning methods [5], [6]"：作者要求开头用 "Gaussian process methods"（lessons3 12-09 10:34、11:04）。
- "does not account for …" 对应作者否定过的 "due to ignoring …" 版本。

**3. 表达**
- 约 125 词，规则要求 50–80 词。报告中把"删最后一句"留给作者选择，没有自行压缩。
- "The resulting time–iteration memory uses … while suppressing …" 是挂在后面的效果句，信息重复。

**4. 流程/格式**：合格。范文 L10、P03 都是完整句，骨架逐句写了承接关系。

---

## T2（贡献 (i)）：FAIL

**1. 逻辑/内容**
- 对比句把 [5]、[6] 的原理写成 "share the learned impedance among similar robot states"。fast-AGP 的时间维同样在相似状态间共享，所以这不是两者不同的原理，对比失效。认可稿用的是数据保留原则（"retains data by their novelty in the kernel space"）对"time–iteration memory"，正好落在差异所在的维度上。
- 缺职能：没写 fast-AGP 为谁、做什么（为 [18] 的 ILC 预测阻抗参数）。lessons1："不能缺'职能'"（067e 15:41/15:45）。还删去了 [18]，作者要求贡献点名 [6] 和 [18]（lessons2 第 2 节）。
- 效果句 "fast-AGP requires fewer learning iterations than SOGP to reach the cost threshold and enables generalization across similar tasks" 有三个问题：减少迭代的应是 ILC 而不是 fast-AGP；"than SOGP"、"cost threshold" 是实验细节和点名比较；两种效果并列，使效果句变散。认可稿只写一个使能结果："This allows the ILC to reach the desired performance in fewer iterations."

**2. 被否定的写法**
- lessons0/1：贡献点要"简短，约 50 词"，测试稿约 64 词。
- "With this memory" 是复述概念的连接，与"概念点出后不再复述机制"（lessons1 第 37 行）相悖。

**3. 表达**："In contrast to [5] and [6] which …" 缺逗号，非限定从句写成了限定从句。"this paper develops" 不符合 ledger 中"新方法作主语用 is developed"的规则。

**4. 流程/格式**：范文 C01 完整，格式齐全。"理由"写成了多句，不是规定的一句。

---

## T3（摘要）：FAIL

**1. 逻辑/内容**
- 认可稿是两句：职能（作为 data-driven model，为每次 ILC 更新预测阻抗参数）+ 本质（recency-weighted、phase-consistent 的记忆，随学习迭代更新）。不做比较。
- 测试稿第 2 句 "Built on the cross-iteration learning of ILC, fast-AGP shares the learned impedance among successive time instants, such that the learning results propagate along both iterations and time while avoiding excessive accumulation within an iteration" 有三处问题：一是叙述机制；二是 "avoiding excessive accumulation" 暗含与前人问题的对比，违反"摘要不与具体工作比较"（contributions-abstract §3）；三是"在相继时刻间共享"恰恰是累积问题的来源，读者会疑惑。
- 第 3 句 "Its sparse representation bounds the per-step computation" 是新增声明，作者从未要求，在摘要层面也不必写。lessons0 第 235 行：计算复杂度一类声明不必写。

**2. 被否定的写法**
- "propagate along both iterations and time" 与 "learn … along iterations and share … along time" 同构（"不高级"）。
- 缺 "data-driven model" 这一层级词。作者提出用它增加高级感（lessons1 第 84 行）。
- "Its" 指代，作者要求不用指代不清的代词（lessons3 第 262 行）。

**3. 表达**：fast-AGP 部分三句约 75 词，认可稿两句约 45 词，偏啰嗦。

**4. 流程/格式**：合格。范文 A07、A06、A02 都是完整句。fast-AGP 已放在优化策略之前，正确。

---

## T4（III-A 条件集段）：FAIL

**1. 逻辑**
- 作者确认的三步：(1) GP 预测是以条件集为条件的后验均值，所以嵌入 ILC 递推就是构造条件集；(2) ILC 沿迭代学习，因此上一轮前向样本块构成迭代维；滑动窗口保留本轮最新样本，构成时间维，阻抗经它在相似状态间共享；两者合为时间–迭代记忆；(3) 以此为条件预测，再给更新律。
- 测试稿首句 "The time–iteration memory is realized through the conditioning set of the fast-AGP prediction" 只给结论，没有给"为什么条件集就是嵌入点"（后验均值由条件集决定）。第 (1) 步的理由缺失。
- 第 (2) 步的两个"因为"都缺：没写 ILC 沿迭代学习，所以取上一轮样本；也没写窗口的作用是在相似状态间共享。两个维度的归属只在 where 子句末尾用 "respectively" 补出，这是补丁式写法。
- 读完首段看不出新意，读起来像数据结构定义。作者要求"写出创新性"（lessons3 12-09 14:04）。

**2. 被否定的写法**
- "At time instant $t$ of the $j$th iteration, a sliding window … retains the latest $T$ samples of the current iteration, weighted by a forgetting factor $\lambda$" 和 "the samples recorded during the previous iteration from time instant $t$ onward" 都是时间、迭代限定语的堆叠，与 "the previous-iteration impedance at the same time instant"（"极其扎眼"）属同类。
- 用 R13 "introducing … into the set" 句型：作者对 R13 式写法的评价是"逻辑对，但不高级，不如上一版"（lessons3 第 192 行）。

**3. 表达/内容**
- 预测式改成 $\mathbb E[\mathcal F(\mathcal Z(t))\mid\widetilde X_t]$，属于方法没变而改了公式记号，违反 method-section §4 "Do not change equations unless the method changed"。
- 报告冗长（含"检测到的轴"等无关项），违反"keep the reply short"。

**4. 流程/格式**：骨架、范文、译文齐全。前向块 $0\le i\le\ell$ 与 Algorithm 1、附录复杂度的同步修改列得正确，这是本份的优点。

---

## 技能问题诊断与通用修改建议

### 问题 A：长度限制没有成为硬门槛（T1、T2、T3）
- **位置**：robotics-paper-workflow.md §3 Checklist、§1 第 6 步；method-section §2 和 contributions-abstract §2 只给了建议长度。
- **现象**：测试者自查时发现超长，却把删减当作选项交给作者。
- **建议**：在 §3 Checklist 加一项 **Length**：超出该位置的目标长度即为不通过，必须先压缩再汇报；压缩时合并或删去重复信息和效果句，不把"删哪句"作为选项交给作者。

### 问题 B："问题的成因"规则不够具体（T1）
- **位置**：robotics-method-section.md §2 Rules，"State the problem through its mechanism"。
- **现象**：测试者用"没有考虑 X / 只依据 Y"当作成因。这是对前人方法"缺什么"的描述，不是产生问题的机理。
- **建议**：补一条：成因要写成任务或数据本身的一个事实，说明问题如何产生（某个性质 → 发生了什么 → 后果）。"ignores / does not account for / depends only on" 一类缺失陈述不算机理，最多作为补充。成因与对策要用同一个对象衔接：对策句直接点名要消除的现象。

### 问题 C：被否定写法只按字面列出，测试者换词后照犯（T1、T3、T4）
- **位置**：robotics-expression-ledger.md §5 表格。
- **现象**："learn along iterations and share along time" 被改写成 "built on the iteration-domain learning … share in the time domain"、"propagate along both iterations and time"，结构完全一样。"previous-iteration … at the same time instant" 被改写成 "samples recorded during the previous iteration from time instant t onward"。
- **建议**：表格加一列 **Pattern**，把每条否定写法抽象成结构，例如"按设计作用的方向或维度逐一叙述"和"用时刻、迭代限定语定位数据"。§2 加一条自查：对每句话判断它是否落入这些结构，不只比对原词。

### 问题 D：设计句和核心构造缺少"高层动作"的写法指引（T1、T4）
- **位置**：robotics-method-section.md §2 第 3 步、§3 Skeleton 与 Novelty。
- **现象**：对策写成了"它在哪些维度上做什么"，或"条件集由哪些样本组成"，没有写出"把什么嵌入什么、经由哪个已命名构造"这一核心动作。
- **建议**：
  1. §2 第 3 步补一条：设计句 = 新方法 + 一个说明如何消除成因的核心动词（embed、integrate、augment 等），宾语是被嵌入的机理，再加经由的概念名。不在设计句里展开维度或组成。
  2. §3 第 1 步 insight 的写法：insight 应是所借工具的一个性质，正是这个性质让本文的想法得以实现（例如"预测由什么决定"），由此推出"做 X 就等于实现了本文的想法"。
  3. §3 加一条：组成部分各自的作用（为什么需要它、它提供什么）写在公式之前的正文句中，主语用组成部分的名称，因果来自方法原理。where 子句只给身份和规模，不在 where 子句末尾补作用。
  4. Novelty 加一个可操作检验：只读该段第一句，专家应能看出本文新在哪里；否则重写第一句。
- **范文说明**：§3 中 R13 "This issue can be solved by introducing …" 一例，应注明该句型适合单个样本的引入，用于多部分构造时容易写成低层叙述，此时优先采用 C01 式"exploited by augmenting …"加概念名的写法。

### 问题 E：贡献的对比原理没有"区分性"检验，也没要求写职能（T2）
- **位置**：robotics-contributions-abstract.md §2 Closest work、Form、Effect。
- **建议**：
  1. Closest work 加检验：归给最接近工作的原理，不能同样适用于本文方法。应选两者真正不同的那个方面（如数据如何保留或组织），原理对原理。
  2. Form 第一句写明三要素：原理对比 + 本文设计 + 职能（它为哪个基础方法做什么，引用该基础方法）。
  3. Effect：效果句的主语是受益的系统或基础方法，只写一个由证据支撑的使能结果，不写实验指标名、阈值或点名比较对象，比较细节放实验部分。

### 问题 F：摘要组件的"本质"被写成了机制和对比（T3）
- **位置**：robotics-contributions-abstract.md §3 Components、No comparisons；§4 Abstract 一项。
- **建议**：
  1. Components 写明：每个组件两句为宜，第一句是职能并点明所属的大类（如 data-driven model、controller），第二句是本质，用概念名加区分性修饰语表达性质，不叙述机制。
  2. No comparisons 补一条：也不写前人方法的问题或本方法"避免了什么"，因为这会隐含与具体工作的比较。
  3. Claims 补一条：不新增作者未要求、正文贡献也没有对应的声明（如计算量）。

### 问题 G：自查和独立审查流于形式（四份都有）
- **位置**：robotics-paper-workflow.md §1 第 6、7 步。
- **现象**：四份自查都判通过，与上面的问题矛盾。
- **建议**：第 6 步要求自查逐条引用规则并给出判定依据（原句 + 对应规则），不能只写"无分号、无 rather than"这类表层项。第 7 步的独立审查者要同时拿到 ledger 的 Pattern 列（问题 C）和长度门槛（问题 A），任一项不过即退回。汇报篇幅另设上限：报告正文只保留 §2 规定的各项，不写检测轴等过程信息。
