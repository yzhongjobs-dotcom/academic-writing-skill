# Jade 独立复审 · ru

**单稿判定为达标。** 按第 21 轮说明，七层均达到，无使动机不成立的硬伤。最需澄清的是空间索引、接触方程的未知量和参考指令与响应的关系。以下仅判断正文及其与贡献的衔接。

证据范围为写作仓 1ef8483 的 round2/papers/ru.md、references.md、第 21 轮评审说明和三份匿名范文，科学仓 d4460b1 的 1_研究现状.md 与 manuscript/method.md。段号按空行从 1 起，末段为目标与列表引导。文献页式号沿用所给摘记，未独立阅 PDF。匿名范文无题名、页码，不补猜。

## 一、科学事实核对

1. 方法 II-A 式 (1)–(4) 的固定表面、未知局部几何与刚度、粗略名义几何以及不同扫描路径上的恒力要求，支持 §1、§2 末及 §8。给定下一段名义路径不等于知道实际接触位置，§7 未混淆两者。
2. §2 的变速抛光记录对齐和刚度更新见 Zhang (32)–(35)。Chin (14)–(18)、Sun pp.3–5 支持两种分量处理，后者准确限定为人的阻抗。Balta 层间模型和 Olubodun §2 支持后续层输入或下一遍路径修正，未宣称几何加工工作验证了恒力跟踪。与研究现状 §§1、3–4 对应。
3. §3 中 Yang 的固定约束和单向正速度符合假设 1。其式 (18)、(21) 取无接触约束方向上的位移，紧随其后的沿路径行进距离并非这个量。原稿未直称 Yang 使用弧长，换路下弧长可能歧义也成立，但这个例子没有直接说明该方法的索引为何不足。
4. §3–5 与 §7 的 Xia 分区内力位变化、刚度和上一遍力误差进入修正，符合 (8)–(12)、(16)–(17)、(20)。Widanage pp.4、8–9 说明原法全访要求与放宽条件，访问信号和未访问区的历史记录写准了。p.12 逐遍末汇总与稿件无冲突。p.15 支持初始化时插值和平滑，给定摘要不足以确认具体平滑器；p.16 支持分区过大可能损失精度。研究现状 §§2、6 对应。跨界相邻点可能有相似响应是稿件有条件的推论。
5. §6 的 Mooren 属重复控制。按研究现状 §7 和给定摘要，所估扰动在位置域周期重复，position-dependent 概括较宽，建议写明周期性。PIC 归属与方法 II-B 相符。式 (8)–(9)、(16)、(20) 支持共享、局部条件残差及反复更新，任意坐标可查不保证跨块连续。式 (22) 支持有关联时可减少别处的预测方差，不能推得实测误差必降，稿中无此许诺。
6. §6 的单观测约束与方法 II-A 方向相符。具体为名义位置的力误差截距与有效刚度，几何偏差通过接触起点影响截距。式 (4) 与附录 (A1) 输入同一短时段内汇总的位移和力。§7 及贡献 2 说风险来自后验矩，与 II-D (23)–(25) 相符，实际用调整后的矩，(29)–(32) 尚有执行近似和变化惩罚。(27) 和 (35) 后文字支持同轮只改尚未提交的参考。文中没有声称具备硬件验证。

**必须复核或收窄的附带说法**　“Widanage et al. [Widanage25] employed interpolation and moving averages in constructing the initial reference, while their iterative update laws use the interaction records of the corresponding subregion.” 所给摘记只核到 smoothing，不能就此断定 moving averages 错误。若无更具体原文证据宜改为 interpolation and smoothing。未发现本稿明确否定前作真实能力的说法。

## 二、逐段阅读及主线复核

1. 从力控误差和跨遍校正收到不同速度、不同路径引起的时间错位，提出如何复用历史误差。
2. 罗列变速、扰动及对象演化下的复用办法，最后把固定表面的局部力位关系作为重复量，留下空间对应问题。
3. 由单向空间学习转向曲面分区，说明如何在同区由多遍数据估刚度并改参考，下一步要处理能否遍访所有区域。
4. 从全访要求和人引导下的跳区接入访问指示及记录保留，留下各区积累的信息能否外用。
5. 区分初始插值与迭代时的本区更新，解释跨界相邻和区内变化为何要求共享与局部解析能力兼备。
6. 给出位置记忆的先例，提出在同一点比较不同位移的力，转向接触方程约束和 PIC 两部分表示，留下预测何时用于控制。
7. 复述上一遍误差更新，指出本遍的新观测能改变前方预测，故利用后验矩滚动调整还能改的参考。
8. 重申目标，贡献 1 承 §5–6 的预测表示，贡献 2 承 §7 的同遍更新。两项任务分得开，但两次从 Xia 起笔，特别是第 2 条几乎重述 §7。

**我的推论**　§5 第 4–7 句的跨界相关与区内差异解释为何需要共享模型和局部残差。§6 第 2 句直接提出在同一位置比较不同位移的后果，支持力位响应场。§7 第 3–4 句的前方预测变化与不确定性支持同轮重算风险。反查，时间错位有空间学习回应，分区局限有响应场回应，迭代时机有滚动参考回应。工件演化只是边界条件。尚未说明 PIC 相对完整 GP 的计算理由，亦未交代指令和位移为何有差别。前者是具体近似的选择，后者关乎执行细节；读者仍能说出两个核心设计用于何处，按评审说明列为可改进。

## 三、范文与七层判定

| 层次 | 判定 | 原文依据与局部差距 |
|---|---|---|
| 逻辑整体 | 达到 | P05 §§2–3 由刚持假设进入相对运动，§§5–7 再把权重收敛与激励问题交给具体设计。ru §§3–5 同样由全访限制推进到放宽全访后仍存在的区内、区间问题。L03 §§3–4 学到阻抗后再问怎样实施，ru §§6–7 先预测再控制也有这种依赖。 |
| 段落之间 | 达到 | G10 §§2–5 让在线与离线、时间与状态两组差别分别推进。ru §2 把变速对齐和分离、演化并列，§3 又回到变速，读者须自行把两种对应方法合起来。还可让 §7 与贡献 2 少重复。 |
| 段内句子之间 | 达到 | G10 §5 直接对照一阶结论与二阶对象。ru §3 在方向位移和路径距离之间换量，论证不够直接。§6 由接触系数转到几何偏差与刚度，未说明截距如何表示几何影响。前后文仍能读懂需按位移预测力。 |
| 单句内容 | 达到 | P05 §6 写明既有结论成立的激励和回归条件。ru §6 首句宜将 Mooren 限于位置域周期扰动，§5 第 3 句平滑细节见上。 |
| 表达整体 | 达到 | P05 §3 明示任务的不同指称。ru 的 subregion 与 grid cell 紧随 Xia，response field 与 learned response field 可追踪。 |
| 句型句式 | 达到 | L03 §3 也有一连串文献主语，但不同学习手段后接适用性说明。ru §2 作者作主语的句子集中，信息完整但略像清单。§6 第 2 句把决策动作置于句首，目的清楚。 |
| 用词与搭配 | 达到 | L03 §4 分别写期望轨迹及跟踪动作。ru §7 的 incorporate new contact observations into the uncommitted portion 容易显得在把观测装进轨迹，结合贡献 2 可知是以观测修正参考。可写 use new observations to revise the remaining uncommitted commands。 |

**连接词**　§1 however、therefore 与错位可能性相符。§2 whereas 对举层间输入与逐遍路径。§3 so that 在通常换路情境有道理，但接上句的空间量应一致。§5 while、Conversely、therefore 分别对举初始化与迭代、跨界相似与区内变化、分区过大的后果。§7 however、This allows 接前遍更新和本遍预测变化。未见足以推翻主线的因果错误。

**名称**　tool position 到 axial displacement from the nominal position 是位置与相对轴向位移，reference trajectory、reference position 和 reference correction 是整体、局部值和调节量，interaction history、interaction records 与 contact observations 为历史与观测。continuous-coordinate spatial response field 后称 learned response field，空间模型与控制器可辨。§3 的两种距离是论证涉及不同变量，已归段内逻辑。

## 四、按影响排序的三处修改

1. **§3 第 3–4 句，段内逻辑。** 直接接 Yang 的坐标写 “On different paths, the same displacement in the contact-free direction can correspond to different points on the surface.” 保留其单向正速度条件。
2. **§6 第 3–4 句，段内逻辑。** 明确模型和观测单位。“Within the effective contact range, we model the force error as an affine function of axial displacement. One observation, averaged over a short interval, constrains a linear combination of the force error at the nominal position and the local stiffness.” 由此读者能说清预测哪些量。
3. **§7 第 4–5 句，段内逻辑。** 在候选位移与参考风险之间补足执行关系。“Because the tool follows the reference with a delay, we approximate the displacements attainable with each candidate sequence of uncommitted commands.” 可再用 adjusted posterior moments 限定实际风险的来源。

原文共同点是用前作所需条件把下一个问题具体化。P05 的目标句重收、G10 的列表前集中引出和 L03 的分段引出各有用途，未把形式差别计为失分。