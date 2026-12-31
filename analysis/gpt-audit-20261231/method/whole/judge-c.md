# Method 整节匿名表达复判 C

固定提交 93fcb92f1f4600b79c0a46e0ccdab3870277dd3f。按第 23 轮评审说明的表达三层判定。题 1 用于第 1、3 对，题 2 用于第 2、4 对。下文 L 为匿名稿文件行号。各对按 A、B 顺序取读。首批显示时题卡和第 1 对 A 稿部分内容因输出过长被截，B 已部分可见，后按 A、B 次序完整复读该对文字。未查版本身份、其他评审或标准答案。可见上级委派中的 SILC-GP 科学提示、前一轮局部结果概述和本轮拟检验的代回问题，未见本批稿件归属或优选答案。故为稿件身份盲评，未隔离上级提示。

范文仅间接参照 sources.md 的定位。Yang 等 III-B (17)–(21) 以更新量为后句主语回接参考，Li 与 Ge II-B (5)–(6) 分清内外环动作，Zhang 等 III-C (31)–(35) 把处理前后不同的量分开命名，Li 等 2018 III-A (23)–(25) 用准确主语限制结论。本次未独立读 PDF。证据待补标记、公式排版、推导长短与理论强弱均不计入英文优选。以下“达到”仅指相应表达层面，不能据此判整节七层达标。

| 对 | A | B | 英文表达优选 |
|---|---|---|---|
| 1 | 1a | 1b | B，略优 |
| 2 | 2a | 2b | A |
| 3 | 3b | 3a | A，略优 |
| 4 | 4b | 4a | A，略优 |

## 第 1 对 · 装配

### A · 1a
- 整体达到。L18 的 motion / stiffness and damping increments 与 L141 的 nominal 和 prescribed 区分得当。L100 文中写预测 x，紧接的式 (9) 用带帽量，最好在正文也标成预测值。
- 句型达到。L77 依次以 actor、torque controller、reward and the next filtered state 作主语，交代谁做什么。L53 的 “both errors” 紧跟四类误差，需回看式 (4) 才能排除位置与姿态。可写 “The completion bonus requires both the depth and visual errors to fall below their thresholds.”
- 用词达到。L67 “assigns greater probability to actions with higher soft values” 清楚。L7 “how strongly they interact” 较泛，可写 “the wrist sensors measure the contact wrench”。

### B · 1b
- 整体达到。L9、37、119 分别指明任务坐标、观测位姿及速度映射，x 与带 obs 的 x 容易分辨。L7 的两种控制频率与 L78、82 的称谓相合。
- 句型达到。L7 两个 At … Hz 平行句，主语分别是 policy 和 controller。L139 用 Substituting、With、Thus 分开动作、条件和结果。L78 连续 “We update … We use two critics …” 可合并为 “To reduce overestimation, we train two critics alongside the actor on batches of transitions.” 软更新另述。
- 用词达到。L58 “both depth and appearance” 指向确切。L139 “a valid inverse on the command” 稍硬，可改为 “an inverse map satisfying the condition above for the commanded acceleration”。

**优选 B。** A 的策略更新段更流畅。B 在两个容易混读的地方直接点名奖励条件、分句表达控制结果，读者回找先行词或条件的次数较少。

**内容另记。** A 给六维右逆这一充分条件，B 把条件限制在所发指令上。两者都没有给出七关节实际采用的求逆算法。B 写出证据标记本身不加减分。

## 第 2 对 · 空中接触

### A · 2a
- 整体达到。L21–23、43、53–60 始终以 pass 指一次运动，以 task trajectory、reference、position command 区分三条轨迹。L188 的 “These bounds” 回扣同节标题，语气克制。
- 句型达到。L23 “At the end of each pass … During a pass …” 用两个时间状语分清调整和执行。L67 连用条件、物理含义与结论，主语明确。L107 的 “Adding the derivative … combines this term …” 可改为 “In the derivative of the total error energy, the coupling term combines with the wrench and filtered acceleration to give …”
- 用词达到。L60 “secant slope for a nonzero step” 与 L74 “discards the slope sign” 准确。L5 “Driving the vehicle farther into the surface” 易令人想到机身压入管面，可改用 “Increasing probe penetration”。

### B · 2b
- 整体达到。L23、27、59 的 trial、reference 和 command 一贯。L146 用 enters 和 uses 区分力测量的两种用途，写法简洁。
- 句型达到。L27 以更硬和更软的表面构成紧凑条件句。L68 “prevents identification of this factor with a contraction factor for the optimality gap” 有两层名词化，factor 重复。可写 “When the minimum is positive, the extra term in (7) prevents the same factor from scaling the optimality gap.”
- 用词达到。L78 “A positive rate reduces a positive cost only for a positive current slope” 限定词无误但重复，可写 “With a positive learning rate and nonzero cost, a decrease requires a positive current slope.” L150 “supplies one thrust” 宜用 “generates collective thrust”。

**优选 A。** 两稿都区分试次内外。A 在解释非零最小值和斜率符号时用具体动作与条件句，B 在同一段落中连续出现抽象名词和重复修饰，理解代价略高。

**内容另记。** 两稿式 (8) 或 (7) 均将代价与最优差距分开，也都只把跟踪结论写到最终有界。A 额外指出指令姿态反过来进入控制输入的计算，实际求值顺序需核实。此项不用于英文裁决。

## 第 3 对 · 装配

### A · 3b
- 整体达到。L15 的 v、v_d 到 L131–142 的 task acceleration command 保持对应，L117 按维数区分 pose Jacobian 与 task Jacobian。L17、46 的一般奖励和状态奖励可用一句 “Here the reward depends only on the state.” 明确关联。
- 句型达到。L27 “We encode … so that …” 同句交代同一编码的两种用途。L59 以 “the same relation … To vary this relation …” 接回所需改动。L5 首句 “with … with …” 可将末尾改为 “each with n joints”。
- 用词达到。L106 “At each torque update” 与 L140 “nonunique even at full row rank” 都切题。L92 “interpolate the position from the measured position and velocity” 略显生硬，可写 “The cubic starts at the measured position and velocity …”。

### B · 3a
- 整体达到。L15 的频率与 L84 的周期一贯。L28–32 用 h 表示观测位姿、用 x 的导数表示速度，直到 L106 才说明后者采用六维任务坐标。可在首次出现时称 “the pose vector and six-dimensional task velocity”。两者并非同一量换名。
- 句型达到。L69 “Reaching the specified depth … only if …” 准确突出必要条件。L28 “With … where … the observation and the Kalman filter correction …” 在主句前插入定义，L80 又把 KL 两端压在一个多重介词结构中。后者可拆为 “The target density is proportional to … . At each state, we fit the new policy by minimizing its KL divergence to this density.”
- 用词达到。L130 “free-motion torque” 准确。L13 “desired minus actual end-effector displacement” 可改为 “the difference between the desired and actual end-effector poses in task coordinates”，避免让读者只想到平移。

**优选 A。** B 在完成条件和控制频率两处很好。A 描述状态、策略和速度映射时，动作与对象更紧邻，主线上的量较容易按名称一路跟到扭矩。

**内容另记。** B 明写条件阻抗式 (14) 并限制保证，A 用末句回指 (1)。是否保留显式代回结果应由科学完整性决定。B 观测速度采用六维还是七维、两稿的坐标转换究竟如何实现，都应回到材料核实。

## 第 4 对 · 空中接触

### A · 4b
- 整体达到。L26 在同段以 controller 和 cost 作主语分别指向指令与任务路径。L86、180 仍沿用 commanded attitude。L58、63 的 reference parameter 与 displacement coefficient 指同一量，统一为 displacement scale 会更顺。
- 句型达到。L98 “Filtering introduces … To remove this term …” 先点名误差项再接设计。L113 “Adding … to the contribution of the last two terms to …” 两个 to 需要回读，可写 “In the energy derivative, the last two terms of (12a) combine with the coupling term to give …”
- 用词达到。L136 “opposes” 和 “leakage term” 简洁具体。L82 的 “gives no bound on the next slope or its sign” 对 sign 用 bound 略勉强，可写 “A past slope magnitude neither bounds the next slope nor determines its sign.”

### B · 4a
- 整体达到。L25、29 的 reference 和 position command 分得清。L144 “complete the reference in (10)” 把此前称作 command 的 q_c 称为 reference，式号与姿态分量足以消歧，宜用 “complete the pose command …”。
- 句型达到。L106 直接列 coupling、external wrench、filtered acceleration，优于 A 的连续回指。L148 “Applying … to this product bounds its sum with the contribution of the last feedback term …” 需追索 product、its 和 contribution。可写 “Let r denote this norm product. The last feedback term contributes −r²/√(r²+η₂²), so the two terms together are bounded above by η₂.”
- 用词达到。L64 “secant slope” 与 L134 “collective thrust” 准确。L55 “shortens the stroke” 可换为 “reduces the reference displacement”，更贴合飞行器运动。

**优选 A。** B 在合并三项时更易读，但在回接指令和证明余项时出现名称漂移、连续指代。A 在控制反馈与结论段对对象的称谓更稳定。

**内容另记。** 两稿均有代价和最优差距的恒等式，均未把误差界写成渐近跟踪。A 把实现广义输入的限制写在 L180，B 放在 L146 的命题条件中。B 的条件更近，属于科学论证组织方面的优点。

## 复判边界

没有一处英文表达问题达到说明中“影响理解或认可”的门槛。四次相对优选反映局部可读性，不能据此断言某一指导版本更好。两道题中的验算是否充分、事实是否完整、执行顺序是否成立须另判。
