## R

This paper proposes a spatial iterative learning control method for robots to maintain a constant contact force while scanning a surface along different paths. As the path changes, the same instant in successive scans may correspond to different locations. Learning independently in each grid cell overlooks correlations between nearby locations across cell boundaries. We model the force error at each location as locally linear in axial displacement and assume that this relation persists across scans. Each pair of force and actual axial displacement measurements averaged over eight samples thus provides one linear constraint on the local stiffness and the force error at the nominal tool position. A recursive Gaussian process uses this constraint to update estimates of both quantities at nearby locations. The controller uses the resulting predictions to revise axial reference positions for the remainder of the current scan, leaving committed commands unchanged. We simulated ten scans of a two-material saddle surface with a surrogate model of axial motion. The pooled root mean square force error was 0.432 N, compared with 1.265 N for grid-based iterative learning control.

本文提出一种空间迭代学习控制方法，使机器人沿不同路径扫描表面时维持恒定接触力。路径改变时，相邻两轮扫描中的同一时刻可能对应不同位置。各网格单元独立学习会忽略分属相邻单元的邻近位置之间的相关性。我们将各位置的力误差建模为轴向位移的局部线性函数，并假设这一关系在各轮扫描中保持不变。因此，将连续八个样本的力和实际轴向位移分别取平均，所得的一对观测量为局部刚度和工具处于名义位置时的力误差提供一条联合线性约束。递推高斯过程利用这条约束更新邻近位置这两个量的估计。控制器根据预测结果修正本轮后续的轴向参考位置，保持已提交的指令不变。我们采用轴向运动代理模型，在双材料鞍面上仿真了十轮扫描。合并计算的力均方根误差为 0.432 N，网格迭代学习控制的相应误差为 1.265 N。

提纲与依据

1. 变路径恒力扫描引出逐格独立更新割裂邻近信息（R 第 2 条，A09 G08 开篇及差异）。
2. 路径改变时同一时刻对应不同位置，局部弹性模型却允许按位置跨轮复用。每组平均观测对名义力误差与刚度给出一条联合线性约束，借高斯过程递推到邻域（第 2–4 条，A07 第 5–6 句）。
3. 预测交给同轮尚可调整的参考段，代理仿真与网格法比十轮合并误差（第 4、1 条，A06 第 6 句、A09 G03 验证）。分块近似与代价细节留方法。

英文 179 词（按空格计）。上级任务已明示 SILC-GP 身份与关键逻辑，未读原稿，按回归处理。

## D2

This paper proposes an adaptive impedance controller for compliant trajectory tracking in physical human–robot interaction without force feedback. Some existing controllers that adapt force and impedance assume that the robot dynamics are accurately known. The proposed controller uses a filtered tracking error to estimate the robot dynamic parameters together with the operator’s stiffness, damping, and feedforward force. The same error drives the adaptation of a sliding mode gain to compensate for unmodeled dynamics and disturbances. The controller adjusts its impedance and feedforward force using these estimates. Leakage terms proportional to the error magnitude relax the control action to allow compliant deviations from the desired trajectory. Under the assumed bounds on uncertainties and parameter variations, a Lyapunov analysis establishes uniform ultimate boundedness of the filtered tracking error and the estimation errors. In a spring field, a rehabilitation robot tracked a circle with smaller errors than a conventional adaptive impedance controller along both axes. With a human operator, the robot yielded in the direction of the applied force while keeping both errors below 2.5 mm after adaptation.

本文提出一种用于物理人机交互的自适应阻抗控制器，在无力反馈的条件下实现柔顺轨迹跟踪。一些已有的力与阻抗自适应控制器假设机器人动力学精确已知。本文控制器利用滤波跟踪误差同时估计机器人动力学参数以及操作者的刚度、阻尼和前馈力。同一误差还驱动滑模增益的自适应调节，以补偿未建模动态和扰动。控制器利用估计值调整自身阻抗与前馈力。与误差幅值成正比的泄漏项放松控制作用，允许机器人柔顺地偏离期望轨迹。在不确定性和参数变化满足所设界限的条件下，李雅普诺夫分析表明滤波跟踪误差和估计误差一致最终有界。在弹簧力场中，康复机器人跟踪圆形轨迹时沿两轴的误差均小于采用传统自适应阻抗控制器时的误差。与人交互时，机器人沿施力方向柔顺偏移，适应后两轴误差均保持在 2.5 mm 以下。

提纲与依据

1. 无力反馈下跟踪与柔顺并存，已有仿生法依赖准确动力学（D2 a–b，Ref-H，A07 第 1–2 句）。
2. 运动误差同时驱动人侧和机器人侧估计与鲁棒增益调节，误差加权泄漏调节柔顺程度（c–d，A05 第 2 句、A07 第 5–6 句）。
3. 限定最终有界的对象，用弹簧场比跟踪、用人机圆轨迹看顺力偏移（e–f，A09 G03 分析及验证、A05 末两句）。具体整定留实验。

英文 175 词（按空格计）。未认出原论文。

## D3

This paper proposes an impedance learning method for a cable-driven soft exosuit to adapt ankle assistance to different terrains during push-off. Although the impedance of the foot–ground interaction varies with terrain, some existing exosuits provide the same level of assistance across terrains. We formulate the simultaneous estimation of stiffness and damping as a quadratic program in which the measured cable forces constrain the two parameters through the desired ankle positions and velocities. The estimated stiffness and damping are used in the interaction model to generate a reference trajectory for each ankle. An adaptive controller compensates for the measured cable forces and tracks the reference trajectories without requiring a dynamic regressor. A Lyapunov analysis gives sufficient gain conditions for asymptotic tracking in the inner loop. In walking experiments, both estimates decreased and settled after the transition from grass to a synthetic surface. Peak tracking errors decreased during walking on grass, sand, and the synthetic surface.

本文提出一种用于绳驱柔性外骨骼服的阻抗学习方法，使蹬地阶段的踝关节助力适应不同地形。足地交互阻抗随地形变化，而部分现有外骨骼服在不同地形上提供相同幅度的助力。我们将刚度和阻尼的联合估计表述为二次规划问题，其中实测缆力通过期望踝关节位置和速度对这两个参数施加约束。交互模型利用估计的刚度和阻尼生成两侧踝关节各自的参考轨迹。自适应控制器补偿实测缆力并跟踪参考轨迹，无需动力学回归矩阵。李雅普诺夫分析给出了内环实现渐近跟踪的增益充分条件。行走实验中，从草地转到塑胶地面后，两项估计值均下降并趋于稳定。在草地、沙地和塑胶地面上行走时，跟踪误差峰值均逐渐减小。

提纲与依据

1. 地形改变足地阻抗，已有部分绳驱方案不随之改变助力（D3 a–b，Ref-D，A09 G08 差异）。
2. 缆力与运动关系约束阻尼、刚度联合估计，二次规划所得估计值决定助力参考，内环直接补偿缆力并自适应跟踪（c–d，A07 第 6 句、A06 第 5–7 句）。
3. 仅陈述内环有条件的跟踪结论，实测分别报告地形切换与三地形跟踪（e–g，A09 G03 分析、A05 末两句）。原对偶求解留方法，不把可调幅值称为已证上界。

英文 154 词（按空格计）。未认出原论文。
