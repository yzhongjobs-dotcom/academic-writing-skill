# 第三轮独立终校

两名此前独立审核者分别核查 `acf6bef08b798e1452153f2f17e65eb1e33a0776`，均接受进入统稿；实际输出如下。未宣称封存或实机验收。统稿只需局部精修，重点是组均值与最新单点、固定半响应省略的历史作用、请求幅值与执行限速差异、式(22)到风险、折线节点的作用及术语准确性。

## 终校一

**第 3 轮 Method 可以进入统稿。** 上次指出的两处主要逻辑缺口已得到实质性修正，未发现新增的数学硬伤或与冻结实现冲突的算法描述。距离优秀 T-RO 方法章节仍有几处值得修改的问题，主要集中在控制设计的解释深度和符号精确性。

## 一、上轮问题是否解决

| 上轮问题 | 本轮判断 | 原文依据 |
|---|---|---|
| 为什么学习联合高斯响应场 | **已解决** | 第 65–84 行从单次观测的辨识不足，推至控制所需二阶矩，再说明线性高斯条件允许直接更新这些矩，最后引出 PIC 的计算需求 |
| 半响应从何而来、怎样影响指令 | **主要解决** | 第 425–427 行明确其启发式性质，区分单步增益与规划增益，并用单点解说明补偿作用 |
| 理论保证是否越界 | **已解决** | 第 222、282–311、502 行分别限定批量等价、方差下降和单次优化唯一性 |
| 标准推导篇幅与核心设计解释失衡 | **明显改善** | 批量信息公式移入附录 B6，引入 \(G_\ast\) 简化局部条件推断，增加半响应的实质解释 |
| 协方差为何影响控制 | **已解决主要问题** | 第 330 行分别说明刚度方差、交叉协方差及截距方差的不同作用。上次建议的数值例子可以保留为备选，无须强行增加 |

本轮尤其值得保留第 69–82 行和第 427 行。前者让读者理解为什么需要这种预测，后者让读者看见控制公式实际改变了什么。与上次核读的 Xing T-RO 2023 第 4–5 页、Li T-RO 2025 第 4–5 页相比，这两处已具备相近的设计解释功能。

## 二、七层终校

| 层次 | 判断 | 主要理由 |
|---|---|---|
| 科学事实与数学正确性 | 达标 | 新增公式与冻结实现一致，限制条件清楚 |
| 整体问题与方案逻辑 | 达标 | 换路径恒力任务、间接观测、空间推断、风险决策与执行形成完整链条 |
| 局部推导与算法可复原性 | 达标 | 递推、局部修正、滚动优化和限幅回写均能复原 |
| 理论结论与证据边界 | 达标 | 保留了必要的条件与适用范围，没有推导出未经证明的闭环性能 |
| 读者理解顺序 | 达标 | 主要构造出现之前，读者基本已经知道需要解决什么 |
| 句间因果与承接 | 接近优秀水平 | 半响应的作用已解释，节点轨迹和固定增益的选择仍可更充分 |
| 文字与公式必要性 | 接近优秀水平 | 主体更集中，仍有少数重复解释和可以压缩的标准证明 |

## 三、仍建议修改的关键问题

**1. 第 427 行的单点例子正确，但应进一步限定“加倍”的含义。**

由式 (30) 得

\[
u^\ast-\zeta_t^q
=2\bigl(z^{\mathrm{stat}}-\zeta_t^q\bigr).
\]

加倍的是相对于预测队列末位移的请求偏差。执行限速依据的是前一实际施加指令，两者未必相等。建议改成：

> The unconstrained command therefore lies twice as far from the predicted queue-end displacement as the static target. Interpolation, smoothing, and execution limits can reduce this compensation.

这个例子应当保留。它是本轮最有价值的新增解释之一。

**2. 第 397–425 行还应交代固定半响应舍弃了什么。**

目前已明确 \(\alpha=1/2\) 是启发式选择，但读者还需要知道它与递归预测的实质差别。建议增加一句：

> Each candidate correction is evaluated against the same propagated displacement, so the prediction omits the accumulated effects of earlier candidate corrections.

[冻结预测代码](https://github.com/yzhongjobs-dotcom/silc-gp/blob/61ad2e44fa9dddc3e03fe0a3ab37898478a6e5ca/independent-field-ilc/realtime-precision/validation/servo_study.py#L11-L32)直接支持该描述。两采样点的规划对齐也应与仿真执行代理的 30 ms 延迟明确区分。

**3. 第 63、65、397 行应重新明确单点位移和组均值。**

本轮删去了上一版在运动预测处明确区分两者的句子。式 (4) 的 \(z_i\) 是组均值，式 (29) 前的 \(z_{t-1}\) 是最近单次采样。虽然上下文可以推断，但存在实际复现风险。建议恢复一句：

> The motion prediction uses the latest displacement sample, whereas the field update uses the group mean in (A1).

[冻结实现第 145–163 行](https://github.com/yzhongjobs-dotcom/silc-gp/blob/61ad2e44fa9dddc3e03fe0a3ab37898478a6e5ca/independent-field-ilc/realtime-precision/validation/rolling.py#L145-L163)确认了这个区别。

**4. 第 278 行有一处轻微的论断过强。**

“Contacts elsewhere still affect (20)”宜改为“Contacts elsewhere can still affect (20)”。式 (22) 已准确说明条件互协方差决定是否发生严格下降，前文也应保持这种精度。

此外，第 45 行的“A single contact”建议改成“A single force observation at a given displacement”。一次持续接触可以包含多个位移下的观测。

**5. 第 381 行可以用一句话解释为何采用折线节点。**

当前说明了怎样插值以及如何连接已提交指令，却没有充分说明这种参数化的作用。可以直接指出，48 个未来采样点仅需优化 6 个新增节点，并让修正轨迹从已提交值连续过渡。这个事实由式 (28) 和附录参数直接得到，比继续扩展正定性证明更有价值。

## 四、科学核验与最终结论

对照上轮稿件，编号公式的实质变化集中于 (13)、(18)、(19) 和附录 (B6)。初始化与批量表达分开是正确的。新增 \(G_\ast\in\mathbb R^{2\times n_g}\) 后各矩阵乘积维度和条件协方差均正确。其余控制公式与冻结代码吻合。

仍须保留[仿真章节表 II 及其解释](https://github.com/yzhongjobs-dotcom/silc-gp/blob/d4460b19c4bf333003236094d922a0f3911eca40/manuscript/simulation.md#L109-L124)给出的证据范围。窗口平均风险在四次短程比较中均略优，递归一阶预测在条件 B 第二遍也更优。因此，现有证据支持整体方案在测试工况中的表现，尚不足以证明半响应、逐点风险和局部残差分别具有性能优势。本轮 Method 没有越过这一边界。

**终校决定：接受进入统稿，建议在统稿中完成上述局部修改。** 核心构造已经能够由读者独立复述，主要结论有明确的数学依据和适用范围。无需再进行整节结构性重写。

本轮使用[第 3 轮完整英文稿](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/acf6bef08b798e1452153f2f17e65eb1e33a0776/analysis/gpt-audit-20261231/method/method.en.md)，沿用上次核读的期刊原文，未重跑实验、未读取其他审核意见、未修改仓库。

## 终校二

**终校结论：第 3 轮 Method 可以通过，进入统稿。** 上轮最重要的科学解释缺口已经实质解决。未发现新引入的公式错误、执行逻辑错误或实验证据越界。仍有少量值得在统稿时完善的地方。

[第 3 轮完整英稿](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/acf6bef08b798e1452153f2f17e65eb1e33a0776/analysis/gpt-audit-20261231/method/method.en.md)

### 一、上轮问题是否解决

| 上轮问题 | 终校判断 |
|---|---|
| MILC 与本文的机制差异 | **解决。** 第21行从逐格独立更新推到邻格参考无法利用当前接触，再引出空间预测，因果完整。 |
| 单次观测为何有用 | **解决。** 第45–65行通过零位移与非零位移解释观测方向，同时准确限定局部辨识条件。 |
| 为何需要联合响应场 | **明显改善。** 第69–84行先提出决策所需的三个二阶矩，再引出联合 GP，使读者提前理解后续推导的目的。 |
| 半响应近似如何改变控制动作 | **解决。** 第425–429行区分经验增益与一阶传播增益，通过 \(u^\ast=2z^{\rm stat}-\zeta_t^q\) 解释指令变化及限幅风险。这是本轮最有价值的修改。 |
| 执行时序和理论范围 | **解决。** 第371、397、498–502行准确交代历史数据、延迟队列、限幅回写和保证边界。 |
| 标准推导占据过多正文 | **部分解决。** 批量信息方程移至附录合适，式(34)–(35)仍可压缩，但不影响通过。 |

### 二、七层判断

| 层次 | 判断 |
|---|---|
| 内容① 任务与科学事实 | 达标 |
| 内容② 整体逻辑链 | 达标 |
| 内容③ 关键机制与设计理由 | 达标 |
| 内容④ 理论条件与可复现性 | 达标 |
| 表达① 章节与段落组织 | 达标 |
| 表达② 句间与公式间承接 | 达标 |
| 表达③ 精确、简洁与信息必要性 | 基本达标 |

本轮尤其接近此前核读的 Xing T-RO 2023 和 Li T-RO 2018 范例。读者可以从理想解出发，理解缺少什么信息、如何利用已有观测、如何生成可执行参考，以及结论止于何处。

### 三、仍值得修改的三个具体问题

**1. 式(22)到式(23)的联系略有退步。** 第317行直接展开二阶矩，读者需要自行还原上一节证明的预测方差如何进入风险。建议增加一个等式或一句解释：

\[
\mathcal R(z)=(\mu_a+(k_0+\mu_{\delta k})z)^2+
\mathbf h^\mathsf T\boldsymbol\Sigma\mathbf h.
\]

这样式(22)的作用立即明确，同时避免读者误以为预测方差下降必然带来风险下降。

**2. 第397行应恢复组均值和最新采样的明确区分。** 这两种位移现在均写作 \(z\)，含义能从上下文判断，但容易在复现时混淆。建议补一句：

> The predictor uses the latest displacement sample, whereas the field update uses the group mean in (A1).

[冻结代码第145–163行](https://github.com/yzhongjobs-dotcom/silc-gp/blob/61ad2e44fa9dddc3e03fe0a3ab37898478a6e5ca/independent-field-ilc/realtime-precision/validation/rolling.py#L145-L163)明确采用这一区分。

**3. 式(30)的解释已充分，但可增加一句选择该形式的计算理由。** 固定半响应保留候选指令到预测位移的仿射关系，因而能直接形成后续小规模二次优化。注意递归一阶预测同样可以保持仿射性，不应宣称只有半响应才具备这一性质。

### 四、科学与证据复核

新增 \(\mathbf G_\ast\) 的维度及式(18)–(20)正确。式(13)改为初始化后，附录(B5)–(B6)仍完整支持递推等价。主文35个公式及附录16个公式编号连续、无重复。

半响应特例与[冻结设计说明](https://github.com/yzhongjobs-dotcom/silc-gp/blob/61ad2e44fa9dddc3e03fe0a3ab37898478a6e5ca/independent-field-ilc/realtime-precision/feedback.md#L21-L27)及[实现](https://github.com/yzhongjobs-dotcom/silc-gp/blob/61ad2e44fa9dddc3e03fe0a3ab37898478a6e5ca/independent-field-ilc/realtime-precision/validation/servo_study.py#L11-L32)一致。稿件没有把经验增益描述为真实轴向动力学，也没有宣称逐点风险、PIC 分解或半响应具有已独立验证的性能优势，符合[仿真证据范围](https://github.com/yzhongjobs-dotcom/silc-gp/blob/d4460b19c4bf333003236094d922a0f3911eca40/manuscript/simulation.md#L120-L124)。

**最终建议：接受第 3 轮作为统稿基础。** 剩余修改属于局部精修，无需再进行整节重构。此判断针对 Method 的科学表述与写作质量，实机验证、闭环稳定性及创新性证据仍需在全稿层面分别评估。