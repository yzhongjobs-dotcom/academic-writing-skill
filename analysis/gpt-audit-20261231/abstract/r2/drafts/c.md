## R

This paper proposes a spatial iterative learning control method for robots to maintain a constant contact force while repeatedly scanning a fixed surface along different paths. Learning independently in each grid cell precludes sharing information between nearby points across cell boundaries. The point reached at a given time varies with the path, but we assume that the local force–displacement relation at each point is repeatable across scans. In a local elastic model, short-term averages of force and actual axial displacement jointly constrain the local stiffness and the force error at the nominal tool position through one noisy linear equation. A recursive Gaussian process model uses these constraints to update continuous spatial estimates of both quantities across scans, so each observation informs predictions at neighboring points. During the same scan, the controller uses the predicted force errors along the path ahead to optimize axial reference positions yet to be committed. We simulated ten scans of a two-material saddle surface along different paths using a surrogate model of axial correction dynamics. The pooled root mean square force error was 0.432 N with the proposed method and 1.265 N with grid-based iterative learning control.

本文提出一种空间迭代学习控制方法，使机器人沿不同路径反复扫描固定表面时维持恒定接触力。各网格单元独立学习的方式使分属不同单元的邻近位置无法共享信息。机器人在给定时刻到达的位置随路径而变，但我们假设每个位置的局部力与位移关系在各轮扫描中可重复。在局部弹性模型下，力与实际轴向位移的短时均值通过一个含噪线性方程共同约束局部刚度与工具位于名义位置时的力误差。递推高斯过程模型利用这些约束跨轮更新两个量在连续空间上的估计，使每条观测都能为邻近位置的预测提供信息。控制器在当轮扫描中根据前方路径上的预测力误差，优化尚未提交的轴向参考位置。我们采用轴向修正执行动态的代理模型，仿真了沿不同路径对双材料鞍面的十轮扫描。本文方法与网格迭代学习控制的合并力误差均方根值分别为 0.432 N 和 1.265 N。

中文提纲

1. 说明变路径重复扫描中的恒力目标。〔R 第2段，A09 G08 开篇〕
2. 各格独立学习会切断跨格邻点的信息联系。〔R 第2段，A09 G08 对照〕
3. 路径改变使时刻与位置错位，但在局部弹性模型下，同一位置的响应可跨轮复用。〔R 第2、3段，A09 P05 核心〕
4. 实际位移与力的短窗均值合起来只给出名义力误差和刚度的一条线性约束。〔R 第3段，A09 FVIC 关系〕
5. 核心是递推地把这些约束用于两个连续空间场，使邻点可共享信息。〔R 第3、4段，A09 P05 核心〕
6. 沿前方路径预测力误差，当轮仅优化尚未提交的参考。〔R 第4段，A09 P17 交接〕
7–8. 代理仿真交代路径变化及合并误差对照。〔R 第1段，A09 P05、G05 验证〕

不写：分块近似、八点窗长及指令队列长度留方法，延迟更新消融留实验。

英文按空格计 191 词。上级任务已明示 SILC-GP 及摘要主线，未读取原摘要，不能视为盲写。

## D2

This paper proposes an adaptive impedance controller for robots to track a desired trajectory while yielding to human forces without interaction force feedback. Impedance adaptation schemes that assume known robot dynamics neglect the effect of errors in the robot model on trajectory tracking. The proposed controller adapts the robot’s impedance and feedforward force using estimates of human stiffness, damping, and feedforward force obtained from motion errors alone. The same motion errors drive the adaptation of robot dynamic parameters and sliding mode gains to compensate for parametric uncertainties and unmodeled dynamics, respectively. As the filtered tracking error increases, stronger leakage in the adaptation laws relaxes the control action to allow compliant deviations from the desired trajectory. The filtered tracking error and the estimation errors are shown to be uniformly ultimately bounded. In experiments on an upper limb rehabilitation robot under spring loading, the proposed controller reduced tracking errors compared with a conventional adaptive impedance controller. After adaptation, the robot yielded to the operator’s force during circular tracking with deviations below 2.5 mm along each axis.

本文提出一种自适应阻抗控制器，使机器人无需交互力反馈即可在跟踪期望轨迹的同时顺应人的施力。假设机器人动力学已知的阻抗自适应方法忽略了机器人模型误差对轨迹跟踪的影响。所提控制器仅从运动误差估计人体刚度、阻尼及前馈力，并据此调整机器人的阻抗与前馈力。同一组运动误差还驱动机器人动力学参数与滑模增益的自适应调整，分别补偿参数不确定性和未建模动态。随着滤波跟踪误差增大，自适应律中增强的泄漏作用放松控制，允许机器人柔顺地偏离期望轨迹。分析表明，滤波跟踪误差与估计误差一致最终有界。在上肢康复机器人承受弹簧负载的实验中，所提控制器的跟踪误差低于一种传统自适应阻抗控制器。完成自适应调节后，机器人在圆形轨迹跟踪中顺应操作者的施力，各轴偏差均小于 2.5 mm。

中文提纲

1–2. 给出人机交互中兼顾跟踪与柔顺的任务，指出理想机器人模型下的阻抗自适应忽略了同样影响运动误差的动力学偏差。〔D2 a–d、Ref-H，A09 P05 开篇与对照〕
3. 利用运动误差估计人的阻抗与前馈力以调整机器人，无需测力反馈。〔D2 c、d，A09 P09 核心、G08 能力〕
4. 核心区别是用同一误差信息更新机器人参数及滑模增益，分别处理动力学参数偏差与未建模影响。〔D2 d，A09 P05 核心、P17 补偿〕
5. 误差加权的泄漏项抑制过强补偿，允许柔顺偏离。〔D2 d、g，A09 FVIC 作用〕
6. 给出滤波跟踪误差和估计误差的一致最终有界性。〔D2 e，A09 G03 保证〕
7–8. 弹簧负载下比较跟踪，人机圆轨迹下核验偏离。〔D2 f，A09 G05、G03 验证〕

不写：回归形式、增益整定留方法，额外测力与三角轨迹留实验。

英文按空格计 174 词。未认出原论文。

## D3

This paper proposes an impedance learning method for a cable-driven soft exosuit to assist ankle plantar flexion on different terrains. A fixed assistance profile does not account for changes in the impedance of the foot–ground interaction with terrain. In a spring–damper model of this interaction, the cable force depends on the difference between the desired and reference ankle trajectories and the rate of change of this difference. We use this relation as an equality constraint in a box-constrained quadratic program to estimate stiffness and damping jointly from measured cable forces and trajectory data. The impedance model uses both estimates to generate the reference trajectory. To track this trajectory without a dynamic regressor, an adaptive controller compensates for the measured cable force and adjusts a robust control gain online. We derive sufficient gain conditions for asymptotic tracking in the inner loop. In walking experiments, both estimates settled at lower values after a transition from grass to a synthetic surface. Peak tracking errors decreased over time on grass, sand, and the synthetic surface.

本文为绳驱柔性外骨骼服提出一种阻抗学习方法，以辅助人在不同地形上完成踝关节跖屈。固定的助力曲线未考虑足地交互阻抗随地形的变化。在足地交互的弹簧阻尼模型中，缆力取决于踝关节期望轨迹与参考轨迹之差及该差值的变化率。我们将这一关系作为带箱约束二次规划的等式约束，根据实测缆力与轨迹数据联合估计刚度和阻尼。阻抗模型利用两项估计生成参考轨迹。为在不使用动力学回归矩阵的情况下跟踪该轨迹，自适应控制器直接补偿实测缆力，并在线调整鲁棒控制增益。我们推导了内环实现渐近跟踪的充分增益条件。行走实验中，从草地转到塑胶地面后，两项估计均稳定在较低值。草地、沙地和塑胶地面上的跟踪误差峰值均随时间下降。

中文提纲

1–2. 引出踝部助力，指出固定助力与地形相关的足地阻抗变化不匹配。〔D3 a、b、Ref-D，A09 P05 开篇、G08 对照〕
3–4. 核心是把缆力与轨迹偏差及其变化率之间的物理关系作为等式约束，用有界二次规划联合估计刚度与阻尼。〔D3 c、d，A09 FVIC、P05 核心〕
5–6. 两项估计产生参考轨迹，测得的缆力还可直接补偿，配合可调鲁棒项实现无动力学回归矩阵的跟踪。〔D3 d，A09 P17 交接及补偿〕
7. 只述内环渐近跟踪的充分条件。〔D3 e 定理2，A09 G03 保证〕
8–9. 草地转塑胶后看两参数重稳定，三种地面上看跟踪误差峰值。〔D3 f、g，A09 G03 验证〕

不写：原对偶算法留方法，参数单位歧义及重复图留核查，不从鲁棒增益推出动力学上界。

英文按空格计 171 词。未认出原论文。
