## R

1. 变路径扫描要恒力，逐格独立学习用不到相邻格的相关信息（R 第2条，A09 G08 开篇与差异）。
2. 局部弹性模型下同位置响应系数跨轮复用。每组均值只给名义位置力误差与刚度一个联合约束，位移决定刚度项贡献（R 第2–3条，A07 第6句）。
3. 核心用递推高斯过程跨位置更新两场，前方预测让本轮尚未提交的参考可调（R 第3–4条，A09 P05 核心与 P17 交接）。
4. 代理仿真按全程合并误差对比逐格法（R 第1条，A09 P05、G03 验证）。八点窗口与代价留方法，协方差性质留分析。

This paper proposes a spatial iterative learning control method for a robot to maintain a constant contact force while repeatedly scanning a fixed surface along different paths. Learning the contact response independently in each grid cell precludes the use of correlations across cell boundaries. Under a local elastic model, the force error at the nominal tool position and the contact stiffness at a given surface location are assumed to remain unchanged across scans. Each observation formed by averaging successive samples constrains a linear combination of these quantities in which stiffness is weighted by the actual axial displacement from the nominal position. A recursive Gaussian process uses each such constraint to update estimates of both quantities at the observed and neighboring locations. Predictions along the path ahead allow the controller to revise the uncommitted portion of the axial reference trajectory during the same scan. Over ten scans simulated with a surrogate actuator model, the root mean square force error was 0.432 N versus 1.265 N for grid-based iterative learning control.

本文提出一种空间迭代学习控制方法，使机器人沿不同路径重复扫描固定表面时维持恒定接触力。各网格独立学习接触响应，无法利用跨网格边界的相关性。在局部弹性模型下，假定表面给定位置处的工具名义位置力误差和接触刚度跨轮保持不变。每条由连续样本取均值得到的观测约束这两个量的一种线性组合，其中刚度的权重是工具相对名义位置的实际轴向位移。递推高斯过程利用每条这样的约束，更新观测位置及邻近位置处这两个量的估计。沿前方路径的预测使控制器能在本轮扫描内修改轴向参考轨迹中尚未提交的部分。采用执行器代理模型仿真十轮扫描，全程力误差的均方根为 0.432 N，网格迭代学习控制为 1.265 N。

英文按空格计 169 词。上文已点明 SILC-GP 及核心逻辑，未读原稿，属知情回归。

## D2

1. 人机接触下跟踪要有柔顺性，已有阻抗自适应方案依赖已知机器人动力学，建模失配仍在（D2 a、b Ref-H，A07 第1–2句）。
2. 核心以运动误差学习人体阻抗和前馈力，按误差加强泄漏以允许偏离（D2 c、d，A05 第2句、A09 FVIC 核心）。
3. 同一误差信号分别驱动机器人参数与滑模增益更新，以处理其余两类未知量，交代有界保证（D2 d、e，A07 第5句、A09 G08 保证）。
4. 弹簧场比较跟踪，人机实验核对柔顺方向及偏差（D2 f，A05 第4–5句）。增益与评估传感器留实验，界的推导留分析。

This article presents an adaptive impedance controller for compliant trajectory tracking in physical human–robot interaction without interaction force feedback. When impedance adaptation relies on an accurate robot model, errors in the model can compromise tracking. The proposed controller uses position and velocity errors to estimate human stiffness, damping, and feedforward force and adjusts the robot’s impedance and feedforward force accordingly. As the filtered tracking error increases, stronger leakage in the adaptation laws allows the robot to yield to the operator. The same filtered error drives the adaptation of the robot parameter estimates and the sliding mode gains to compensate for parametric uncertainty and bounded modeling errors and disturbances, respectively. The filtered tracking error and the estimation errors are shown to be uniformly ultimately bounded. In experiments on a rehabilitation robot, the proposed controller reduced tracking errors in a spring force field compared with a conventional adaptive impedance controller. During circular tracking, the robot yielded in the direction of the operator’s force with deviations below 2.5 mm along each axis after adaptation.

本文提出一种用于物理人机交互的自适应阻抗控制器，无需交互力反馈即可实现柔顺轨迹跟踪。当阻抗自适应依赖精确的机器人模型时，模型误差可能影响跟踪性能。所提控制器利用位置和速度误差估计人体刚度、阻尼和前馈力，并据此调节机器人的阻抗与前馈力。随着滤波跟踪误差增大，自适应律中的泄漏作用增强，使机器人能够顺应操作者的施力。同一滤波误差驱动机器人参数估计值和滑模增益的自适应调节，分别用于补偿参数不确定性以及有界的建模误差和扰动。分析表明，滤波跟踪误差与估计误差一致最终有界。在康复机器人实验中，相较于传统自适应阻抗控制器，所提控制器减小了弹簧力场中的跟踪误差。跟踪圆形轨迹时，机器人沿操作者施力方向柔顺偏移，自适应调整后各轴偏差均小于 2.5 mm。

英文按空格计 171 词。未认出原论文。

## D3

1. 踝蹬地助力需随地形变化，固定助力无法反映足地阻抗变化（D3 a、b Ref-D，A09 P05 开篇、G08 差异）。
2. 缆力与运动偏差及其变化率的关系给出共同约束，核心二次规划据此联合调节刚度、阻尼并生成参考（D3 c、d，A07 第6句、A06 第5–6句）。
3. 内环补偿缆力、调节鲁棒项以跟踪参考，保证限于内环和给定增益条件（D3 d、e 定理2，A06 第6–7句、A09 G03 保证）。
4. 切换看参数重稳，三地形看跟踪峰值（D3 f、g，A05 第4–5句）。求解器与切换逻辑留方法，重复图疑点留核查，不宣称辨识真值。

This paper proposes an impedance learning method for a cable-driven soft exosuit to assist ankle plantar flexion during push-off on different terrains. A fixed level of assistance cannot account for changes in the impedance of the foot–ground interaction with terrain. In a spring–damper model of this interaction, the measured cable force depends on the difference between the desired and reference trajectories and its rate of change. This relation provides an equality constraint for a quadratic program that jointly estimates stiffness and damping subject to bounds on the estimation errors. The impedance model uses these estimates to generate the reference trajectory for the exosuit. To track this trajectory, an adaptive controller compensates for the measured cable force and adjusts the magnitude of a robust control term without requiring a dynamic regressor. Sufficient gain conditions are derived for asymptotic tracking in the inner loop. In walking experiments, the impedance estimates settled again after a transition from grass to a synthetic surface. Peak tracking errors decreased over time on both surfaces and on sand.

本文提出一种用于绳驱柔性外骨骼服的阻抗学习方法，为不同地形上的蹬地阶段提供踝关节跖屈助力。固定助力幅值无法适应足地交互阻抗随地形发生的变化。在描述这一交互的弹簧阻尼模型中，实测缆力取决于期望轨迹与参考轨迹之差及其变化率。该关系为二次规划提供等式约束，在估计误差的边界约束下联合估计刚度与阻尼。阻抗模型利用这些估计值生成外骨骼服的参考轨迹。为跟踪这条轨迹，自适应控制器补偿实测缆力并调节鲁棒控制项的幅值，无需动力学回归矩阵。本文推导了内环实现渐近跟踪的充分增益条件。行走实验表明，从草地过渡到塑胶地面后，阻抗估计值重新趋于稳定。在这两种地面及沙地上，跟踪误差峰值均随时间下降。

英文按空格计 171 词。未认出原论文。
