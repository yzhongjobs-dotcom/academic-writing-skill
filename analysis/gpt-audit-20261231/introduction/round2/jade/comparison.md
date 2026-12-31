# Jade 匿名比较 · 第 1 对

第一读 qi、第二读 ru。比较前已分别提交 first.md（0f2c72a）和 second.md（3525e14）。两份独立审读均判达标，无硬伤。本次依第 21 轮中性说明从头重读两稿，以正文及其对两条贡献的支撑为范围。

## 总评

**qi 更好，把握高。** 我更能从 qi 复述为何需要学一个响应场，又为何需要在本遍内用它。§5 的 “Two nearby points on successive paths may lie on opposite sides of a subregion boundary.” 给出会被分区隔开的具体信息，§6 的 “with a local intercept and stiffness” 说清了要学的量。到 §8 的 “we approximate the axial displacements they would produce”，我知道控制器如何从可改的命令走到能用场评估的量。ru 同样讲清跨界共享和区内变化，但从候选位移到修正量须自行补足一步。

**ru 的长处。** §5 直接问 “how much information a contact provides about the response at other locations”，把已有工作的分区细节转成一个预测问题。§6 的 “at the same surface location” 也突出了在同处比较不同位移的需要。

## 逻辑

**qi 更好，把握高。** §2 先问 “which part of the interaction is repeatable”，§3 再把同一重复量怎样对应到位置单独处理，变速问题的两种解法因此直接可比。qi 的 “the same displacement in one direction” 沿用 Yang 的变量，ru 紧接单向正速度条件却改用 “the distance traveled along a path”，后者的歧义不能直接说明前者为何不够。qi §7 的 “a covariance matrix whose dimension grows with each observation” 给出了在需要跨区共享时还要分块的理由。qi §8 又用 “the tool follows the reference with a delay” 说明哪一段参考可改、改后为何仍需估计位移，补全同轮控制的执行依据。

**ru 的长处。** §4 单独处理访问不足，§5 明分 “in constructing the initial reference” 与 “their iterative update laws”，较容易看出 Widanage 已经处理何事，剩下哪一层问题。

## 表达

**qi 更好，把握中。** qi §1 的 “At the same elapsed time in two successive passes” 直接把两个接触位置并置，ru 的 “The force error recorded at a given time in one pass may therefore correspond to a different surface location in the next pass.” 需读者自行补出是同一时间索引换了位置。qi §2 用 “In batch processes” 和 “In physical human–robot interaction” 后接不同机制，读者较容易跟踪重复和变化的分量。qi §8 的 “revise the uncommitted reference corrections” 也比 ru 的 “incorporate new contact observations into the uncommitted portion” 更准确地点明控制器修改的对象。两稿句法整体均流畅，差别小于逻辑项。

**ru 的长处。** §5 的 “Conversely, the contact response may vary appreciably within a single subregion.” 让两类空间现象对照鲜明。§7 的 “During a pass, however” 简短地标出更新时机的变化。

## 正文接续两条贡献的缺口

| 接口 | qi | ru |
|---|---|---|
| 贡献 1，观测提供什么，跨点如何利用 | §6 的 measured pair 易被读成每个原始样本。按 (A1) 应点明短时聚合。分别辨识需要位移变化宜限于只用同处测量的情形。保留连续坐标可查与 PIC 归属，勿推成块间连续。 | §6 的 spatially varying coefficients 没有点名截距及刚度，又转到几何偏差，读者需推算观测约束什么。共享与残差各有动机，但没有交代为何采用分块近似；观测也宜指汇总量。 |
| 贡献 2，如何由响应场选择参考 | §8 的平方误差期望与贡献中的 adjusted 相容。可在正文提前点出使用调整后的准则，并精简末句与列表的重复。保留滞后、未提交区间与位移近似。 | §7 的 posterior moments 给出信息来源，未说明如何从参考修正推到可达位移，亦未说明准则由后验平方误差期望调整而来。贡献 2 再复述 Xia，未补这一步。 |

上述比较区分了同稿中两项设计和各自理由，不据此归因于任何写作规则或模型。