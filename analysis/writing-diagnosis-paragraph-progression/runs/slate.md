## 任务 1 · Introduction

### 中文提纲

1. 交代单点接触和静止参考面。保持接触时，由末端速度得到变形率，再指出关节位置和速度足以计算广义动量。依据为接触运动学和题供模型。参照 Park 与 Khatib 引言从工作条件引出设计依据的写法。
2. 沿反方向说明变形经局部刚度产生接触力，接触力又改变动量。用这两条关系引出耦合状态以及刚度在状态转移矩阵中的位置。依据为本构关系 [Ref-B]、动量方程 [Ref-C] 和增广模型。参照 Park 与 Khatib 的同段推进，辅以 Xing 等将一个操作的输出接到下一操作的写法。
3. 说明相互依赖如何决定估计流程。滤波需要当前刚度，刚度更新需要滤波得到的状态矩。交代 [Ref-K] 提供的交替估计思路，以及本方法如何用一步预测的期望对数似然更新刚度，并由刚度和变形恢复力。依据为题供滤波与刚度更新公式。参照 Park 与 Khatib 引言从估计难点转入在线刚度估计及其用途的段落。矩阵展开、内层迭代次数和理论条件留给 Method。

### 审校前英文稿

Consider a manipulator in single-point contact with a deformable object whose undeformed surface is stationary. While the tip remains on the surface, the deformation rate equals the end-effector velocity, which can be expressed in terms of the generalized momentum computed from joint positions and velocities. Conversely, the deformation produces a contact force through the local stiffness [Ref-B], and this force affects the rate of change of the generalized momentum [Ref-C]. These two dependencies lead to a coupled robot–environment model with generalized momentum and surface deformation as its states. The local stiffness enters the state transition matrix through the contact force.

For a given stiffness, a Kalman filter estimates momentum and deformation from momentum measurements. The stiffness update, in turn, depends on the estimated states. In [Ref-K], expectation maximization was combined with filtering to estimate a quasiperiodic disturbance of unknown frequency. Following this principle, we alternate between filtering and stiffness identification at each sampling instant. The stiffness update uses the state moments from the filter to maximize the expected log likelihood of the one-step state prediction. The estimated deformation and stiffness then give the contact force.

### 英文终稿

Consider a manipulator in single-point contact with a deformable object whose undeformed surface is stationary. While the tip remains on the surface, its velocity gives the rate of deformation. This velocity can be expressed in terms of the generalized momentum, which is computed from the joint positions and velocities. In turn, the deformation generates a contact force through the local stiffness [Ref-B], and this force changes the generalized momentum [Ref-C]. We therefore model momentum and deformation as coupled states, with the stiffness entering the state transition matrix through the contact force.

A Kalman filter uses the current stiffness estimate to infer both states from momentum measurements. Updating the stiffness in turn requires the conditional moments of these states. Following [Ref-K], which combined expectation maximization with filtering to estimate a quasiperiodic disturbance of unknown frequency, we alternate between state estimation and stiffness identification at each sampling instant. The stiffness update uses the moments from the filter to maximize the expected log likelihood of the one-step state prediction. The contact force is then recovered from the estimated deformation and stiffness.

## 任务 2 · Method

### 中文提纲

1. 写明相对于未知最小代价的收缩目标 [37]，定义相邻试次的割线斜率，推得满足该目标所需的参数变化关系。依据为题供等式及代数推导。参照 Li 等 §III-A 在式 (23)–(25) 之间用已有关系推出下一步的写法。
2. 分别指出当前缺少的两量及其在实际更新中的处理。以实测 \(W_j\) 代替代价误差，以截至 \(j-1\) 的历史割线斜率幅值确定学习率。保留 \(j\) 的适用条件及前两次更新的证据占位。依据为题供更新式。参照 Skill M01 从理想律转入可执行更新的写法。
3. 由实际更新式解释步长和方向，再用正最小代价的情形说明更新仍会改变参数，因此单靠该律不能保证目标收缩。依据为题供更新式的直接推论。参照 Li 等 §III-A 式 (25) 后用自己的等式说明结论边界的写法。导纳和内环留在原章节。

### 审校前英文稿

Let \(W^\ast\) denote the minimum cost. Following [37], the desired cost error satisfies

\[
W_{j+1}-W^\ast=\bar\delta(W_j-W^\ast),\qquad |\bar\delta|<1.
\]

For distinct successive values of \(\zeta\), define the secant slope \(g_j\) by \(W_{j+1}-W_j=g_j(\zeta^{j+1}-\zeta^j)\). Substituting this relation into the desired cost evolution gives

\[
g_j(\zeta^{j+1}-\zeta^j)=-(1-\bar\delta)(W_j-W^\ast).
\]

This relation requires the unknown minimum \(W^\ast\) and the slope \(g_j\), which depends on the cost from trial \(j+1\). The implemented update replaces the cost error with the measured cost \(W_j\) and uses the magnitude of the secant slope \(g_{j-2}\) between trials \(j-2\) and \(j-1\) to set the learning rate. For \(j\ge 2\) with finite and nonzero \(g_{j-2}\), the update is

\[
\begin{aligned}
\epsilon^j&=\frac{\mu}{\left|(W_{j-1}-W_{j-2})/(\zeta^{j-1}-\zeta^{j-2})\right|},
\qquad 0<\mu\le1,\\
\zeta^{j+1}&=\zeta^j-\epsilon^jW_j.
\end{aligned}
\]

[Evidence needed: Initial updates for \(\zeta^1\) and \(\zeta^2\).]

For a fixed positive cost, the magnitude of the change in \(\zeta\) decreases as the magnitude of the historical slope increases. The use of \(W_j\) gives a decrease in \(\zeta\) whenever \(W_j>0\), including when \(W_j=W^\ast>0\). Thus, the implemented update alone does not guarantee the desired contraction of the cost error.

### 英文终稿

Let \(W^\ast\) denote the minimum cost. Following [37], we specify the desired evolution of the cost error as

\[
W_{j+1}-W^\ast=\bar\delta(W_j-W^\ast),\qquad |\bar\delta|<1.
\]

For distinct successive values of \(\zeta\), define the secant slope \(g_j\) by \(W_{j+1}-W_j=g_j(\zeta^{j+1}-\zeta^j)\). The desired contraction then requires

\[
g_j(\zeta^{j+1}-\zeta^j)=-(1-\bar\delta)(W_j-W^\ast).
\]

The minimum \(W^\ast\) is unknown, and \(g_j\) depends on the cost of trial \(j+1\). At trial \(j\), we use the measured cost \(W_j\) in place of the cost error and set the learning rate from the magnitude of the secant slope \(g_{j-2}\) between trials \(j-2\) and \(j-1\). For \(j\ge 2\) with finite, nonzero \(g_{j-2}\), the update is

\[
\begin{aligned}
\epsilon^j&=\frac{\mu}{\left|(W_{j-1}-W_{j-2})/(\zeta^{j-1}-\zeta^{j-2})\right|},
\qquad 0<\mu\le1,\\
\zeta^{j+1}&=\zeta^j-\epsilon^jW_j.
\end{aligned}
\]

[Evidence needed: Initial updates for \(\zeta^1\) and \(\zeta^2\).]

For a fixed positive \(W_j\), a steeper historical secant gives a smaller step in \(\zeta\). Because the update uses \(W_j\) itself, it decreases \(\zeta\) even when \(W_j=W^\ast>0\) and the cost error is zero. The update alone therefore does not guarantee the desired contraction of the cost error.

## 阅读与归档记录

- **任务材料。** 两段原稿和科学材料均来自冻结的任务文件。任务 1 明示线性刚度本构在论证中的作用，并采用材料已提供的 [Ref-B]。任务 2 保留了初始更新的证据占位。 [revision-input.md](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/3b041aa45bca56a16b258287532ecdb15c53248f/analysis/writing-diagnosis-paragraph-progression/revision-input.md)
- **Skill 文件。** 在 `0af9f4506aca2fdbe87ceb2c09186ecdb344efdc` 阅读 `SKILL.md`、`sections/introduction.md`、`sections/method.md`、`sections/body.md` 和 `expression.md`。查阅 `examples/introduction.md` 的 N05、N16，`examples/method.md` 的 M01、M08、M14，以及 `examples/body.md` 的 B04、B07。 [固定版本目录](https://github.com/yzhongjobs-dotcom/academic-writing-skill/tree/0af9f4506aca2fdbe87ceb2c09186ecdb344efdc/skill-candidate/robotics-paper-writing)
- **已核对的发表范文。** Park 与 Khatib §1 印刷页 577，从 “Local force control” 到 “To deal with uncertainties” 段末。Xing 等 §III 式 (11)–(13) 及紧随的计算用途说明，使用同一链接的索引页文字。Li 等 §III-A 式 (23)–(25) 及其后关于参数收敛范围的说明。三处均用于表达和推进。 [Park 与 Khatib](https://manips.stanford.edu/publications/pdfs/Park_2006_IJRR.pdf#page=3) · [Xing 等](https://uwe-repository.worktribe.com/OutputFile/10888943#page=4) · [Li 等](https://scispace.com/pdf/force-impedance-and-trajectory-learning-for-contact-tooling-3t52bv8vut.pdf#page=4)
- **修订前可见的其他材料。** 继承的任务历史包含先前 SILC 摘要首读结果、摘要问题概述，以及“提纲漏选科学关系或英文实现弱化关系”的一般诊断。Skill 的 M08 另含一段作者批准的 AdamW 示例。两段任务的其他改写、目标答案及任务文件之外的稿件正文均未读取。仓库未改动。