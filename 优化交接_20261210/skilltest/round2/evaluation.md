# 第 2 轮测试评估

评估依据：lessons0–3、robotics-paper-workflow.md、robotics-expression-ledger.md、settled_logic_chain.md、参考定稿 T1–T4。不因措辞与参考版不同而判不通过。只有在逻辑或内容有错、命中已否定句式、长度超限、或表达明显较弱时才判 FAIL。

## 结论

- T1：PASS（勉强通过，有两处可改）
- T2：FAIL
- T3：FAIL
- T4：FAIL

---

## T1 III-A 开头段：PASS

稿件："In repetitive tasks, Gaussian process-based iterative learning methods [5], [6] improve learning efficiency by sharing the learned impedance among time instants with similar states. Because successive time instants have similar states, the impedance updates are passed on from instant to instant and accumulate excessively within an iteration. To share the impedance without this accumulation, an ILC-informed fast-AGP is developed based on the adaptive sparse GP in [26] to embed the ILC recursion into the GP prediction through a time–iteration memory."

1. 逻辑：与定稿一致，依次是优势、机理和对策。对策句用"this accumulation"与问题指向同一对象，embed 加概念名的结构也和参考版相同。新意从第三句能看出来。
2. 已否定句式：未命中。"excessively"对应作者确认的"过度累积"，不算"over-update"那种过度批评。
3. 表达：76 词，在范围内，没有分号。
4. 流程与格式：完整。
5. 可改处（不构成 FAIL）：
   - 问题句只给了原因和过程，缺少后果（例如"may cause oscillation"）。"accumulate excessively"是用评价性副词代替了后果，读者会追问累积有什么害处。skill 的 method-section §2 要求写"cause and consequence"，作者认可的四功能（优势、问题、后果、对策）里也有后果这一项。
   - "are passed on from instant to instant ... within an iteration"堆了两个时间限定语，偏向逐步叙述（接近 P1、P2），比"is inherited by the next instant"弱一些。

对 skill 的建议（预防性）：在 robotics-method-section.md §2 的"State the problem through its mechanism"条中明确，consequence 指对学习或系统可观察的影响（性能、稳定性、收敛），不能用 excessively、too much 这类程度副词代替。

---

## T2 贡献 (i)：FAIL

稿件："In contrast to [5] and [6], whose sparse online GP selects samples by state novelty, this paper develops an ILC-informed Fast Adaptive Sparse Gaussian Process (fast-AGP) that maintains a time–iteration memory for ILC [18]. The time–iteration memory allows ILC to converge in fewer iterations."

失败原因：

1. 缺少职能，因果链断开。"maintains a time–iteration memory for ILC"写的是机制或状态，没有写 fast-AGP 为 ILC 提供什么（为每次 ILC 更新预测阻抗参数）。读者看不出"维护记忆"为什么能让迭代次数减少，第二句的效果因此没有来由。lessons1 记录了作者"去掉职能的逻辑还连贯吗"和"不能缺职能"两条，这里正是缺职能。
2. 效果超出证据。"converge in fewer iterations"是收敛性表述，但实验测的是达到期望性能（阈值）所需的迭代次数，收敛性本身并未比较。这违反了"贡献只写有实验或证明支撑的作用"的要求（lessons0、lessons2）。
3. 第二句以"The time–iteration memory"开头，紧接着重复了前一句末尾的概念名，读起来显得机械。另外"ILC"前缺冠词，与全文"the ILC"的写法不一致。这一条属于次要问题。
4. "selects samples by state novelty"不够准确：SOGP 的新颖度在核空间中度量，"state novelty"对专家来说是不严谨的说法。按 skill 的 distinctiveness test，最好用对方真实的原理。

skill 诊断与修改建议：

- robotics-contributions-abstract.md §2 Form 虽然写了"its function (what it does for which base method)"，但没有区分"功能"和"机制"，测试者把"维护记忆"当成了功能。建议改为：function 是该构件交给基础方法的输出（它产生、预测或提供什么量），以动词加被提供量的形式写出。"maintains/uses/is based on + 内部结构"属于机制，不算功能。再加一条自检："删掉第二句后，第一句能否让同行推出第二句的效果？推不出来说明缺功能。"
- 同节 Effect 条补充：效果动词要与证据类型相符。只有实验对比时，不写 converge、guarantee 这类理论动词，写实验实际测量的东西（达到某一性能所需的迭代数）。converge 只在有证明时使用。
- §2 Closest work 条补充：概括对方原理时，用对方论文中可核实的度量空间或准则，不用自造的简称。

---

## T3 摘要 fast-AGP 组件：FAIL

稿件第二句："Fast-AGP is based on a sparse time–iteration memory of the learned impedance such that the impedance learned by the ILC can be shared among similar robot states in real time."

失败原因：

1. 本质句没有区分度。"shared among similar robot states"是所有 GP 方法（包括 [5]、[6]）都有的性质，正是 T1 第一句里前人的优势。所以本质句写成了共有性质，看不出本文的不同。作者此前要求摘要用修饰语把共有结构变成独有概念（lessons0：用"记忆"概念加前置修饰语）。
2. 与贡献点用了同一层次的表达。摘要直接写概念名"time–iteration memory"，与贡献点相同。lessons1 和 skill §4 都要求同一概念在不同位置用不同层次表达：摘要用描述记忆性质的修饰语，贡献点用概念名。
3. 句式命中已否定模式。"is based on ... such that ... can be ..."在摘要和贡献点中被作者否定过两次："过长、不专业"，以及"怪怪的"（lessons0 第 215、217 行）。
4. 修饰语不准确。"sparse"修饰的是 memory，但稀疏的是 GP（诱导点），记忆本身是窗口加样本块，"sparse memory"是错误的搭配。"the learned impedance ... the impedance learned by the ILC"在一句里重复，显得啰嗦。
5. 删去"迭代更新"并非必要。作者在 lessons1 中主动提出过"data-driven model + 注入存储记忆并迭代更新"的高级感思路，测试者把它当作过程叙述删掉了。这一条属于次要问题。

第一句、框架句补"(ILC)"、组件顺序调整以及 IL 改为 ILC 都是正确的。

skill 诊断与修改建议：

- robotics-contributions-abstract.md §3 Components 只说"essence as the concept with distinguishing modifiers"，没有给出检验方法。建议把 §2 的 distinctiveness test 推广到摘要："本质句中的每个性质都必须对最接近的已有方法不成立。如果该性质对一般 GP 或基线也成立，它就不能充当本质。"
- §3 与 §4 之间要互相引用：在 §3 中写明"摘要中不直接使用贡献点的概念名作为本质，而是用描述其性质的修饰语"，避免测试者只读 §3 而漏掉 §4。
- robotics-expression-ledger.md §5 增加一个模式："用 such that / so that 从句承载组件的主要主张（X is based on Y such that Z can be …）"。原因：从句承担主张，句子显得冗长且不专业。示例使用 lessons0 中被否定的原句。
- workflow §3 Consistency 或 ledger §3 增加一条：每个修饰语必须对其中心词本身成立，不能把模块的性质（如 sparse）挪给它的组成部分。

---

## T4 III-A 条件集段：FAIL

稿件前四句："Since the prediction of fast-AGP is the posterior mean conditioned on a sample set that can be specified at each time instant, the time–iteration memory is constructed as the conditioning set of fast-AGP. The memory consists of a sliding window of the current iteration and a forward sample block of the previous iteration. The sliding window shares the impedance learned at successive time instants through the correlation of local states. The forward sample block provides the previous-iteration impedance on which the ILC recursion builds."

失败原因：

1. 结构与作者已否定的草稿相同。被否定的稿件是"Since 预测是以样本为条件的后验均值 → 通过构造条件集嵌入 → 样本块构成迭代维 → 窗口构成时间维"，作者的评价是"不够高级"。T4 仍然是"Since 后验均值性质 → 记忆构造为条件集 → 组成 → 窗口作用 → 样本块作用"，只是去掉了 dimension 一词，并多出一句"consists of"。ledger §5 明确规定"a rejected structure rewritten with new words is still rejected"。
2. 新意不可见。第一句的主句是"memory is constructed as the conditioning set"，没有出现 ILC 递推，而嵌入 ILC 递推正是作者确认逻辑 (1) 的核心。专家只读第一句，看到的是一条 GP 教科书性质加一次集合构造，看不出本文新在哪里，未通过 novelty test。
3. 与开头段的逻辑相冲突。窗口被写成"shares the impedance learned at successive time instants"，而 T1 正是把"相邻时刻之间共享"作为累积问题的来源。本段既没有说明窗口与样本块合在一起如何避免累积，反而把窗口写成了问题机理本身。作者的逻辑是：窗口通过相似状态共享构成时间维，与沿迭代的样本块合成时间–迭代记忆，因此能用上邻近时刻的结果，同时又不会在一轮内累积。
4. 局部表达偏低层。"a sample set that can be specified at each time instant"是为铺垫而加的限定（补丁）。"on which the ILC recursion builds"是句尾挂的从句，接近 P4。"provides the previous-iteration impedance"靠时间和迭代限定语定位数据，接近 P1。

公式部分（0 ≤ i ≤ ℓ，长度 ℓ+1）、where 子句只给身份、先条件集后预测再接更新律的顺序、以及需同步修改的清单（Algorithm 1、附录 2ℓ+1 改为 ℓ+1、ℓ 的取值）都是正确的。

skill 诊断与修改建议：

- 这是本轮最主要的 skill 缺陷。robotics-method-section.md §3 Skeleton 第 1 步写的是"For a borrowed tool, the insight is the property of the tool that makes the paper's idea realizable (for example, what its output is determined by)"，§3 Accuracy 也以条件集为例。这条规则直接引出了"Since <工具的教科书性质>, … is constructed as …"的开头，而这正是作者否定过的结构。也就是说，规则本身在复现已被否定的写法。建议修改为：
  - 第一句的主句必须是本文的想法本身（把基础方法的哪个机制嵌入或赋予工具），工具的性质最多作为介词短语或手段出现，不能用"Since/Because + 工具性质"作为句首铺垫。
  - 删除或改写"what its output is determined by"这个示例，避免它被当作模板。
- §3 Roles of the parts 规定"State why each part is needed … in body sentences before the equation, with the part's name as subject"，这引出了"每个部件单独一句、以部件为主语"的平铺写法，作者认为这种写法不高级。建议改为：先用一句话把各部件放进同一个概念框架（说明它们合起来实现了什么），再在必要时用一句话交代各部件，总共不超过两句。部件的作用必须与开头段的问题和对策对应，不能把某个部件写成问题机理本身。
- robotics-expression-ledger.md §5 增加两个模式：
  - "以借用工具的通用性质作为 Since 开头的论证铺垫，再写'X is constructed as Y'"。原因：读起来像推导，没有直接写本文怎么用，不够高级。示例使用 T4 背景中作者否定的原句。
  - "构件的各部件逐句平铺陈述作用（一部件一句）"。原因：叙述性强，本质被淹没。
- workflow §3 Logic 增加一项跨段检查：同一节内，后文对构件作用的描述不得与开头段的问题机理使用同一表述而不加区分。如果某部件的作用恰好就是问题的来源，必须写出整体如何消除这个问题。

---

## 总体观察

- 流程与格式四份都合格：中文骨架、完整范例原文、原文与修改稿及其译文、一句理由、同步修改清单齐全，公式已渲染。
- 失败集中在两处。一是 skill 的"骨架规则"在 T4 上会主动生成作者否定过的结构，需要优先修正。二是"功能"与"区分度"缺少可操作的检验（T2、T3）。
- 以上修改建议都是结构或检验层面的规则，没有给出可以直接得到参考定稿措辞的模板。
