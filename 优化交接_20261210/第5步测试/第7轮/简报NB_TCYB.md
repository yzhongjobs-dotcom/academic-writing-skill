# 测试简报 NB（计数用 B 组）：本论文中 skill 未收入的两处

论文：机器人与未知环境交互的迭代学习阻抗控制（IEEE TCYB）。稿件上下文见同文件夹的 paper_NB.tex（两处测试位置的原文已删去，用 TEST POSITION 注释标出）。只能读 paper_NB.tex、本简报和 skill。以下逻辑取自作者原稿的内容，视为作者已确认。

## NB1 III-C：CRBFNN 神经元输入的构造（新构造的引入段）
位置：TEST POSITION NB1，即近似式 (eq:2) 及其 where 从句之后、Theorem 1 之前。前文已给出控制输入 (eq:control) 和带纯时延理想输入的近似式。
确认的逻辑：
1. 为提高非线性逼近能力，所提 CRBFNN 对 RBFNN 隐层每个神经元的每一维输入做基于纯时延的自适应相位补偿。
2. 第 l 个神经元的输入由各维参考信号分别按自己的时延平移得到，即式 (eq:s)：\bar\varphi^l_d(t) = [\varphi_{d1}(t+\hat\theta_{l1}), \varphi_{d2}(t+\hat\theta_{l2}), …, \varphi_{dp}(t+\hat\theta_{lp})]^T；其中 −θ_max ≤ \hat\theta_{lp} ≤ 0 是第 l 个神经元第 p 维输入的时延，θ_max > 0，l = 1, …, N，N > 1 为神经元个数。
3. 每个神经元用高斯激活函数，式 (eq:si(xrt))：s_l(\bar\varphi^l_d) = exp[−(\bar\varphi^l_d − μ_l)^T(\bar\varphi^l_d − μ_l)/ξ_l^2]，ξ_l、μ_l 为宽度和中心；中心用 K-means [new_3] 从上一次迭代的参考轨迹数据中选取 [ref35]。
4. 所有基函数输出组成 S(\bar\varphi_d) = [s_1(\bar\varphi^1_d), …, s_N(\bar\varphi^N_d)]^T；控制输入 (eq:control) 中用估计输入 \hat{\bar\varphi}_d 代替 \bar\varphi_d。
（时延的更新律 (eq:adaptive2) 在附录，不在本段。）

## NB2 III-B：AdamW 策略开头段之后的概述段
位置：TEST POSITION NB2，即 III-B 开头三句（已写，止于 "inspired by AdamW [25]."）之后、梯度项 (eq:gradient_following_terms) 之前。之后各式依次给出梯度项、一阶矩、二阶矩、偏差修正、矩归一化项和更新律。
确认的逻辑：
1. 该策略用矩估计、偏差修正和解耦权重衰减，在动态环境下迭代调整阻抗参数。
2. 第 j 次迭代中，一阶矩 m^j_B(t)、m^j_S(t) 以指数衰减累积过去各次迭代中同一时刻的梯度，给出平滑的更新方向。
3. 二阶矩 v^j_B(t)、v^j_S(t) 以同样方式累积梯度的平方，给出在每个时刻对更新做归一化的缩放因子。
4. 偏差修正用于校正零初始化带来的偏差。
5. 解耦权重衰减用于防止参数漂移。
