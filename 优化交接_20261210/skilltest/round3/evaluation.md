# 第 3 轮评审（T1–T4）

## 各测试最终英文全文

**T1（III-A 开头段）**

GP-based impedance learning methods [5], [6] improve ILC efficiency by sharing the learned impedance among time instants with similar states. However, because successive instants also have similar states, the impedance adjustment at each instant is inherited by the next and accumulates within an iteration. This accumulation amplifies the effective learning gain and may compromise learning stability. To suppress this accumulation, an ILC-informed fast-AGP is developed from the adaptive sparse GP [26] to embed the ILC recursion through a time–iteration memory.

**T2（贡献 (i)）**

In contrast to the sparse online GP-based iterative learning [5], [6], which selects samples by novelty in the kernel space, this paper develops an ILC-informed fast-AGP with a time--iteration memory to provide impedance predictions for the ILC [18]. The time--iteration memory allows the ILC to reach the desired performance in fewer iterations.

**T3（摘要，fast-AGP 组件及其前后句）**

Impedance control regulates force-position dynamics to achieve compliant and safe interaction with uncertain environments. However, conventional impedance control lacks flexibility in dynamic interaction tasks. In this article, a novel iterative learning control (ILC) framework is proposed to enable robots to interact with unknown environments more efficiently. First, an ILC-informed Fast Adaptive Sparse Gaussian Process (fast-AGP) is developed as a data-driven model to provide impedance predictions for the ILC updates in real time. The prediction is conditioned on a memory of the learned impedance that is phase-consistent with the ILC recursion. Furthermore, we develop an adaptive optimization strategy for ILC-based impedance control, which scales the impedance updates and stabilizes gradient updates using moment estimates. Finally, to guarantee the trajectory tracking performance, an adaptive neural controller is designed. This controller utilizes adaptive phase compensation to dynamically adjust the inputs of the hidden layer neurons of the radial basis function neural network (RBFNN), thereby effectively improving the approximation capability of the RBFNN. Compared with existing ILC-based impedance control methods, our method can accelerate convergence, enhance generalization, reduce tracking error and improve robustness. Simulations and experimental results demonstrate the effectiveness of the proposed method.

**T4（III-A 预测—条件集—更新律）**

The impedance parameters are predicted by the posterior mean of fast-AGP conditioned on the time--iteration memory $\widetilde X_t$:

$$\hat{\mathcal{B}}_d(t) = \mu_{\mathcal{B}_d}\big(\mathcal{Z}(t)\,|\,\widetilde X_t\big),\quad \hat{\mathcal{S}}_d(t) = \mu_{\mathcal{S}_d}\big(\mathcal{Z}(t)\,|\,\widetilde X_t\big) \qquad \text{(eq:gp\_pred)}$$

where $\mu_{\mathcal{B}_d}$ and $\mu_{\mathcal{S}_d}$ denote the posterior means of $\mathcal{F}_{\mathcal{B}_d}$ and $\mathcal{F}_{\mathcal{S}_d}$, respectively. The time--iteration memory is formed by augmenting a sliding window with a forward sample block of the previous iteration:

$$\widetilde X_t=X_t\cup\big\{\big(\mathcal{Z}^{j-1}(t+i),\,y^{j-1}(t+i)\big):0\le i\le\ell\big\} \qquad \text{(eq:cond\_set)}$$

where $X_t$ contains the latest $T$ samples of the current iteration weighted by the forgetting factor $\lambda$, $y\in\{\mathcal{B}_d,\mathcal{S}_d\}$, and the second set is the forward sample block of $\ell+1$ samples. The window and the block form the time and iteration dimensions of the time--iteration memory, respectively. Based on the prediction in (eq:gp\_pred), the impedance learning law in (eq:tradion\_ilc) is redesigned as

$$\mathcal{B}_d^{j}(t) = \hat{\mathcal{B}}_d(t)- \gamma_{\mathcal{B}} \dot{e}^j(t) \big(\dot{\nu}^j(t) - \dot{\nu}_d(t) \big)^T,\quad \mathcal{S}_d^{j}(t) = \hat{\mathcal{S}}_d(t) - \gamma_{\mathcal{S}} e^j(t) \big(\dot{\nu}^j(t) - \dot{\nu}_d(t) \big)^T \qquad \text{(eq:gp)}$$

---

## 结论一览

| 测试 | 结论 | 主要理由 |
|---|---|---|
| T1 | FAIL | 开头主语用缩写 "GP-based ... methods"，正是作者两次否定的写法 |
| T2 | PASS | 逻辑、长度、对比方式都符合；只有轻微表达问题 |
| T3 | FAIL | 本质句只写了迭代维，丢掉时间维和模型在线更新；用 "conditioned on" 这类方法层术语；"phase-consistent with the ILC recursion" 是自造关系 |
| T4 | FAIL | 首句看不出创新点（没有出现 ILC 递推）；缺作者确认逻辑中的两个"因为"；"The window and the block form ... respectively" 是给部件贴标签；还擅自改了预测式的写法 |

---

## T1：FAIL

**1. 逻辑。** 四个功能（优势、问题机理、后果、设计）与作者认可的逻辑一致。第 2 句 "the impedance adjustment at each instant is inherited by the next and accumulates within an iteration" 与认可版的机理相同；设计句点名 "this accumulation"，问题与对策对上了。内容没有事实错误。

**2. 否定模式。**
- 主语 "GP-based impedance learning methods"：作者 12-09 10:34 说「GP写成高斯过程方法」，11:04 又说「开头仍然用Gaussian process methods」，lessons3 §3.2 表中把 "GP" 开头列为被否定写法。"GP-based X methods" 只是同一缩写换成复合修饰语，按 ledger §5 "a rejected structure rewritten with new words is still rejected" 仍算违规。这一条就足以判 FAIL。
- 其余没有落入 P1–P15：没有 which 尾从句（P4），没有写成"缺少……"（P6），没有 Since 前置（P14）。

**3. 表达。**
- 第 3 句 "amplifies the effective learning gain" 引入了一个论文中没有定义的分析量。最小模型 d→a/(1−ρ) 能支撑它，但读者在正文里找不到 "effective learning gain"，这一句比作者认可的 "may cause oscillation" 更难懂，也更技术化。"compromise learning stability" 可以接受。
- "This accumulation …" 之后紧接 "To suppress this accumulation"，连续两句用 this，违反"少用 this"。
- 77 词，在 50–80 范围内但贴近上限；单独一句后果句是篇幅偏长的主要原因。

**4. 流程与格式。** 中文骨架、范例 P03/L10 全文、原文、修改稿、译文、理由、同步清单都有。但另附了一整节"自检要点"，违反 workflow §2 "only the items above, no process notes"。

**Skill 诊断与修改建议**
- 缺陷位置：`robotics-expression-ledger.md` §3 "Write full method-class names rather than abbreviations in topic sentences when the abbreviation would read as informal." 这条规则带条件，测试者据此认为 "GP-based" 不算口语。另外，`robotics-method-section.md` §2 的示例 "Learning-based impedance methods" 用的是 "X-based ... methods" 形式，测试者把它套成了缩写复合词。
- 修改建议（通用）：把规则改为无条件："In the first sentence of a section or subsection, and whenever a method class is the subject, spell the class out in full. An abbreviation inside a compound modifier (X-based, X-enhanced) counts as an abbreviation." 同时在 ledger §5 的表中新增一行模式："Abbreviated method class as the subject of an opening sentence"，例子用作者已否定的 "A GP shares …"。
- 补一条后果句规则（`robotics-method-section.md` §2 Rules）："The consequence names an observable behavior of learning or of the system in plain words. Do not introduce an analysis quantity (an effective gain, a bias term) that the paper does not define." 这条是通用约束，不会把测试者引向某个固定措辞。
- workflow 的冲突见文末"共性问题"。

---

## T2：PASS

**1. 逻辑。** 原理对原理："selects samples by novelty in the kernel space" 对 "time–iteration memory"，比较的是同一维度（样本怎样保留和组织）。功能是"为 [18] 的 ILC 提供阻抗预测"，效果是"更少迭代"，效果与表 I 只替换 GP 模块的实验相符。经核对 paper.tex，[5]（ILSOGP2024）和 [6]（CAA）都是"GP 增强的阻抗迭代学习"，所以 "sparse online GP-based iterative learning" 在事实上成立，也与引言原句 "A sparse online Gaussian process was incorporated into iterative learning" 一致。

**2. 否定模式。** 没有。没有 such that（P13），没有性质陈述（P8），没有尾从句加对比。

**3. 表达。** 48 词，符合要求。以下是小问题，不构成 FAIL：
- "the sparse online GP-based iterative learning" 是四个前置修饰语叠加，中心词又是 "iterative learning"，而"按新颖度选样本"实际是 SOGP 部件的性质。按 ledger §3 "Every modifier must hold for its own head noun"，属于轻度错位。写成"该方法中的 SOGP"会更准，但引言没有定义 SOGP，测试者有意避开，理由成立。
- "with a time–iteration memory to provide impedance predictions" 把记忆写成附带部件，比"从记忆中预测"略弱，但仍是原理层表述。

**4. 流程与格式。** 骨架、C01 全文、原文/修改/译文、理由、同步清单齐全，篇幅适中。

**Skill 诊断。** 无需因 T2 修改。可选：在 `robotics-contributions-abstract.md` §2 Closest work 中加一句"当最接近工作的原理只属于它的某个部件时，让该部件作被描述的对象"（这条与 ledger 的修饰语规则呼应）。

---

## T3：FAIL

**1. 逻辑与内容。**
- 本质句 "The prediction is conditioned on a memory of the learned impedance that is phase-consistent with the ILC recursion." 只表达了迭代维（与上一轮同相位）。时间维（遗忘因子加权的近期样本，即"在相似状态间共享"所依托的窗口）和"模型随学习迭代更新"都丢了。已定逻辑链第 3 条明确说时间–迭代记忆"既沿迭代、也沿时间"传递学习成果，作者之前认可的摘要版本（lessons1 §3.1、lessons0 §3）也一直同时包含 recency-weighted、phase-consistent 和在线/迭代更新。现在的写法只说了一半，摘要"讲清它怎样工作"的职责没有完成。
- 句子主语从"模型"换成了"预测"，于是"模型是什么样的记忆"变成了"预测以什么为条件"。这是 Method 层的机理（后验均值的条件集），不是摘要层的本质。
- "phase-consistent with the ILC recursion" 是自造的关系。ILC 递推本身没有"相位"，所以这个短语读者难以理解，也无法在正文中找到对应。T4 又把 "phase-consistent sample block" 改名为 "forward sample block"，于是摘要里这个词在正文中失去了落点（测试者自己在同步清单末条也承认了这一点）。

**2. 否定模式。** 定语从句 "that is phase-consistent with the ILC recursion" 承载了全部新意，接近 P4（靠尾随从句补出关键内容）。"conditioned on" 属于叙述机理，违反摘要规则 "without narrating the mechanism"。

**3. 表达。** 两句 27 + 19 词，长度合格。"to provide impedance predictions for the ILC updates in real time" 名词化后句子偏松，"in real time" 挂在句尾。不算严重，但比"为每次 ILC 更新预测阻抗"弱。

**4. 流程与格式。** 骨架、A06/A07 全文、原文和修改稿（加粗改动）、理由、同步清单都有。但"自查（逐句）"一节很长，与 workflow §2 "keep the reply short … no process notes" 冲突。

**Skill 诊断与修改建议**
- 缺陷位置 1：`robotics-contributions-abstract.md` §3 Components 规定 "Every property in the essence sentence must fail to hold for the closest existing method"。测试者把它理解为"只能保留一个区别性质"，于是删掉了时间维。这条规则过严，而且没有说明本质句必须覆盖概念的全部构成。
  - 修改建议："The essence sentence must cover every part or dimension of the concept as it is defined in the Method. The properties together must distinguish the concept from the closest method; a single property may be shared with it if the combination is not. Each property must be true of the implemented construct."
- 缺陷位置 2：同一节没有说明本质句的主语和用语层次。
  - 修改建议："The subject of the essence sentence is the component itself (the model, the controller), not its output. Avoid method-internal terms of the borrowed tool (posterior, conditioned on, kernel, inducing points) in the Abstract."
  - 再补一条："A modifier must name a property the reader can understand without the Method. Do not invent a relation such as 'X-consistent with Y' when Y has no such attribute."
- 缺陷位置 3：同一节写了 "how it works"，但没有说明在线或迭代更新属于这一部分。
  - 修改建议："If the component is updated during operation, state how it is updated as part of how it works."
- 跨部分一致性：`robotics-contributions-abstract.md` §4 只要求"Method 必须定义别处出现的概念"，没有反向要求。
  - 修改建议："When a revision renames a term in the Method, list every Abstract or contribution phrase built on the old term and revise it in the same report, instead of leaving it as a conditional follow-up."

---

## T4：FAIL

**1. 逻辑（对照作者确认的三步）。**
- 第 (1) 步要求说明"GP 预测是条件后验均值，所以嵌入 ILC 递推就是构造条件集"。T4 的首句只写了"预测是以时间–迭代记忆为条件的后验均值"。整段没有出现 ILC 递推，也没有说明条件集是嵌入 ILC 递推的位置。"ILC-informed" 的新意只剩一个名字。
- 第 (2) 步要求写出两个"因为"：ILC 沿迭代学习，所以上一轮前向样本块构成迭代维；窗口里是本轮最新样本，相似状态之间共享阻抗，所以窗口构成时间维。T4 只用一句 "The window and the block form the time and iteration dimensions …, respectively." 贴标签，两个理由都没有写，读者看不出为什么这样组合就既能共享、又能抑制轮内累积。
- 第 (3) 步（预测后接更新律）写到了，"Based on (·), … is redesigned as" 的引出合适。
- 前向块 $0\le i\le\ell$、规模 $\ell+1$ 的写法正确，同步清单中关于附录 $2\ell+1\to\ell+1$、算法框改名的条目准确。

**2. 否定模式。**
- "The window and the block form the time and iteration dimensions of the time–iteration memory, respectively." 是给部件逐个贴角色，属于 P15 的压缩变体（用 respectively 把"一部件一句"压成一句，结构没变，本质仍然被埋住）。测试者在 T1 的同步清单第 3 条里亲自把这句判为 P15、要求改成"二者共同实现什么"，T4 却原样保留，自相矛盾。
- 首句没有落入 P14（没有 Since 前置），也没有 P1、P5，这是进步。但作者否定 14:19 版的理由是"不够高级"，T4 用删掉理由的方式避开了"推导感"，结果把作者要的洞察也一起删了。
- 改写了公式：原预测式 $\hat{\mathcal B}_d=\mathcal F_{\mathcal B_d}(\mathcal Z(t))$ 被换成 $\mu_{\mathcal B_d}(\mathcal Z(t)\,|\,\widetilde X_t)$，并新增编号。作者明确说过「公式别改啊」（lessons0），`robotics-method-section.md` §4 也规定 "Do not change equations unless the method changed"。方法没变，只是记号变了，所以这一改动至少要作为需要作者决定的事项单独标出，不能直接放进修改稿。

**3. 表达。** 首句以 "The impedance parameters are predicted by …" 开头，是被动叙述操作，不是"方法、机理或概念作主语、动词说明它做什么"（ledger §2 中的高级感标准）。按 workflow §3 "Novelty visible" 检验，只读首句的专家看不出新在哪里。where 从句、引出句都干净。没有分号、没有 rather than。

**4. 流程与格式。** 骨架、C01/R13/L10/T02 全文、原文和修改稿（加粗）、同步清单都有。"理由"一节写成一大段，超出"一句理由"的要求。

**Skill 诊断与修改建议**
- 缺陷位置 1：`robotics-method-section.md` 中 §1 "Order within a subsection: the model, then what the prediction … is conditioned on, then the law" 与 §3 Skeleton move 1 "the idea itself … which mechanism of the base method is embedded … through which named construct" 是两条独立规则，没有说明如何合并。测试者满足了 §1 的顺序，却让首句只承担"预测以什么为条件"，丢掉了 §3 的"嵌入了哪个机理"。
  - 修改建议：在 §3 加一句："When the core paragraph opens with the prediction or law, that opening sentence still carries move 1: it names the base-method mechanism that the construct embeds. A sentence that states only what a quantity is conditioned on, with the construct's name as the only new element, fails the novelty test."
- 缺陷位置 2：§3 Roles of the parts 写了 "First place all parts in one conceptual frame in one sentence (what they achieve together)"，但没有禁止"A 和 B 分别构成 X 维和 Y 维"这种贴标签。
  - 修改建议：在 ledger §5 的 P15 中加入变体说明："Assigning roles or dimensions to parts with 'respectively' is the same pattern. Each dimension must show the mechanism it carries (which learning or sharing it transfers), and the sentence must state what the parts achieve together."
- 缺陷位置 3：作者否定 P14 后，skill 只说"不要用 Since 前置"，没有说明理由句的内容应该放到哪里。测试者于是直接删除了洞察。
  - 修改建议：在 §3 加一句："Removing a derivation-style preamble does not remove its insight. Move the insight into the main clause, with the mechanism or construct as subject and a verb that states what it does."
- 缺陷位置 4：§4 "Do not change equations unless the method changed" 已有，但 workflow 的自检清单（§3）里没有"公式"一项，测试者未自检。
  - 修改建议：在 workflow §3 Consistency 项加入："Any change to an existing equation, including notation, is listed as a separate item for the author's decision."

---

## 共性问题（影响多个测试）

1. **workflow 自身冲突。** `robotics-paper-workflow.md` 第 1 节第 6 步要求逐句引用规则自检，第 2 节又要求汇报 "only the items above, no process notes"。T1、T3 因此把冗长自检放进了给作者的汇报。
   - 修改建议：第 6 步加一句"自检记录交给独立审查，不进入作者汇报；汇报中至多一句说明已通过自检"。
2. **跨部分一致性。** T1 的同步清单判定 "The window and the block form …" 必须改，T4 却保留了它；T4 把 "phase-consistent sample block" 改名，T3 仍以 "phase-consistent" 为核心修饰语。
   - 修改建议：在 workflow 第 1 节第 2 步补充"读取本轮其他部分已给出的同步修改项，视为已定内容"；在第 3 节 Consistency 项补充"本部分沿用或删去的术语，须与同批其他部分的修改一致"。
3. **避开否定模式时丢掉内容。** T3 删掉时间维，T4 删掉洞察和理由，都是为了满足"区别性""不写推导"而删得过头。
   - 修改建议：在 workflow 第 3 节加一项 **Coverage**："every step of the confirmed logic chain appears in the draft. Avoiding a rejected pattern is done by rephrasing, not by deleting a confirmed step."
