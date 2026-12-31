## R

This paper proposes a spatial iterative learning control method for maintaining a constant contact force as a robot scans a surface along paths that vary from pass to pass. Learning a separate correction for each grid cell ignores both variations within a cell and correlations across cell boundaries. Under a local elastic contact model, the force error at the nominal tool position and the contact stiffness at a given surface location are assumed to remain unchanged across passes. The controller learns both quantities as continuous functions of position. Each observation pairs the mean contact force with the mean axial displacement of the tool from its nominal position, providing one noisy linear constraint on the two quantities. A recursive Gaussian process uses this constraint to update predictions of the contact response at nearby locations. These predictions allow the controller to revise the axial position reference for the uncommitted portion of the current path. In simulations with a surrogate actuator model, the robot scanned a two-material saddle surface along ten different paths. The pooled root mean square force error was 0.432 N with the proposed method and 1.265 N with grid-based iterative learning control.

本文提出一种空间迭代学习控制方法，使机器人在逐轮改变扫描路径时保持恒定的接触力。逐格独立学习修正量忽略了格内变化和跨格相关性。在局部弹性接触模型下，假设对给定的表面位置，工具处于名义位置时的力误差和接触刚度在各轮之间保持不变。控制器将这两个量作为位置的连续函数进行学习。每条观测将平均接触力与工具相对名义位置的平均轴向位移配对，为这两个量提供一个含噪线性约束。递推高斯过程利用该约束更新邻近位置的接触响应预测。控制器据此在本轮内修改当前路径中指令尚未提交部分的轴向参考位置。在采用执行器代理模型的仿真中，机器人沿十条不同的路径扫描双材料鞍面。本文方法与网格迭代学习控制的合并力均方根误差分别为 0.432 N 和 1.265 N。

提纲与依据

1. 目标为换路径扫描时保持恒力。独立网格割裂相邻响应且忽略格内差异。〔R 第2段，A09 G08 开篇与差异〕
2. 核心是局部弹性模型下同位置系数跨轮不变，故可按空间位置复用。每组平均力与实际位移只给名义力误差与刚度一个联合线性约束，递推高斯过程据此更新邻近位置预测。〔R 第2–4段，A09 P05 核心、P17 工具〕
3. 据前方预测在本轮调整尚可改的轴向参考。代理仿真报十轮合并力误差。〔R 第4、1段，A06 第6句，A09 G05 验证〕分块近似、优化细节留方法。

英文按空白分词计 192 词。任务上下文已明确为 SILC-GP，并透露核心论证方向，未读取稿件。该项只能作为已知任务回归，不能视为未受提示的独立写稿。

## D2

This paper proposes an adaptive impedance controller for a robot to track a desired trajectory while remaining compliant during physical human–robot interaction. Some force and impedance adaptation schemes require accurate knowledge of the robot’s dynamic parameters. In the proposed controller, the position and velocity errors are used to estimate the human operator’s stiffness, damping, and feedforward force without force feedback. The robot adjusts its impedance and feedforward force according to these estimates. The same errors drive updates to the estimates of the robot’s dynamic parameters and the sliding mode gains used to compensate for modeling errors and disturbances. Leakage terms weighted by the magnitude of the filtered tracking error reduce the control effort to allow compliant deviations from the desired trajectory. The filtered tracking error and the estimation errors are shown to be uniformly ultimately bounded. In a circular tracking experiment, a rehabilitation robot yielded in the direction of the operator’s force. After adaptation, the tracking error remained below 2.5 mm along each axis.

本文提出一种自适应阻抗控制器，使机器人在物理人机交互中跟踪期望轨迹并保持柔顺性。部分力与阻抗自适应方法要求准确获知机器人的动力学参数。所提控制器利用位置和速度误差估计操作者的刚度、阻尼与前馈力，无需力反馈。机器人根据这些估计值调整自身阻抗和前馈力。同一组误差还驱动机器人动力学参数估计值及滑模增益的更新，滑模增益用于补偿建模误差和扰动。以滤波跟踪误差的大小为权重的泄漏项减弱控制作用，使机器人能柔顺地偏离期望轨迹。理论分析表明，滤波跟踪误差和估计误差一致最终有界。在圆形轨迹跟踪实验中，康复机器人沿操作者的施力方向柔顺偏移。适应后，各轴跟踪误差均保持在 2.5 mm 以内。

提纲与依据

1. 持续人机交互需兼顾跟踪与柔顺。已有力与阻抗自适应依赖准确的机器人动力学参数。〔D2 a、b Ref-H，A09 P05 开篇与差异〕
2. 核心是用同一运动误差驱动人体阻抗及前馈力、机器人参数和鲁棒增益的更新，因而无需力反馈且能处理模型失配。误差加权泄漏放松控制作用。〔D2 c、d，A09 P09 核心、P05 按需引出设计〕
3. 给出滤波跟踪误差和估计误差的一致最终有界性。用人机圆轨迹实验检验受力偏移和跟踪。〔D2 e、f 实验二，A09 G03 保证与验证〕弹簧对照留实验。

英文按空白分词计 164 词。未认出原论文。

## D3

This paper proposes an impedance learning controller for a cable-driven soft exosuit to assist ankle plantar flexion during push-off. Controllers that prescribe a fixed level of assistance do not account for changes in foot–ground impedance across terrains. A spring–damper model relates the measured cable force to the differences in position and velocity between the desired and reference trajectories. This relation yields an equality constraint for a quadratic program that estimates stiffness and damping jointly. The impedance model uses these estimates to generate the reference trajectory. To track this trajectory, an adaptive controller compensates for the measured cable force and adjusts the magnitude of a robust control term without requiring a dynamic regressor. We derive sufficient conditions on the controller gains for asymptotic tracking in the inner loop. In walking trials, the stiffness and damping estimates decreased as the wearer moved from grass to a synthetic surface. Peak tracking errors decreased over time on grass, sand, and the synthetic surface.

本文提出一种用于绳驱柔性外骨骼服的阻抗学习控制器，在蹬地阶段辅助踝关节跖屈。采用固定助力幅值的控制器未考虑足地交互阻抗随地形的变化。弹簧阻尼模型将实测缆力与期望轨迹和参考轨迹之间的位置差、速度差联系起来。由此得到二次规划的等式约束，用于联合估计刚度和阻尼。阻抗模型利用这些估计值生成参考轨迹。为跟踪该轨迹，自适应控制器补偿实测缆力并调整鲁棒控制项的幅值，无需动力学回归矩阵。本文推导了内环实现渐近跟踪的控制器增益充分条件。行走实验中，穿戴者从草地走到塑胶地面时，刚度和阻尼估计值均下降。在草地、沙地和塑胶地面上，跟踪误差峰值均随时间减小。

提纲与依据

1. 外骨骼服蹬地助力面对地形引起的足地阻抗变化，固定助力幅值难以随之调整。〔D3 a、b Ref-D，A09 G08 开篇与差异〕
2. 核心是用缆力与运动偏差的关系约束二次规划，联合估计刚度和阻尼，再由阻抗模型生成参考。〔D3 c、d 外环，A09 P05 核心、P17 设计交接〕
3. 内环补偿实测缆力并调节鲁棒项幅值，无需动力学回归矩阵。只述内环条件性结论。〔D3 d、e 定理2，A06 第6–7句，A09 G03 保证〕
4. 分别报告地形切换后估计变化和三地形跟踪。〔D3 f，A09 G03 验证〕求解器留方法，未把鲁棒幅值写成已验证的动力学上界。

英文按空白分词计 159 词。未认出原论文。
