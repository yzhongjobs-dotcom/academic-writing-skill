# 测试材料 Y：TCYB 稿件中待写的两处（作者笔记，无序）

稿件上下文：同文件夹 Y_paper_NB.tex（两处原文已删，用 TEST POSITION 注释标出）。只给段落提纲，不写英文。

## Y1：III-C，近似式 (eq:2) 及其 where 从句之后、Theorem 1 之前（TEST POSITION NB1）
作者笔记中与此处有关的事实（顺序无意义）：
- 每个神经元用高斯激活：s_l(\bar\varphi^l_d) = exp[−(\bar\varphi^l_d − μ_l)^T(\bar\varphi^l_d − μ_l)/ξ_l^2]，ξ_l、μ_l 为宽度和中心。
- 代码里中心 μ_l 用 K-means（引用 [new_3]）从上一次迭代的参考轨迹数据中选取（做法来自 [ref35]）。
- 控制律 (eq:control) 中实际使用的是估计输入 \hat{\bar\varphi}_d，理想输入 \bar\varphi^*_d 只出现在近似式 (eq:2)。
- 时延估计 \hat\theta_{lp} 的自适应律 (eq:adaptive2) 和权重更新律 (eq:adaptive1) 写在附录稳定性证明前；Theorem 1 引用这两条律。
- CRBFNN 来自 [ref31]：对 RBFNN 隐层每个神经元的每一维输入做基于纯时延的自适应相位补偿，目的是提高非线性逼近能力。
- 第 l 个神经元的输入：\bar\varphi^l_d(t) = [\varphi_{d1}(t+\hat\theta_{l1}), …, \varphi_{dp}(t+\hat\theta_{lp})]^T，−θ_max ≤ \hat\theta_{lp} ≤ 0，θ_max > 0，l = 1, …, N，N > 1 为神经元数。
- 基函数向量 S(\bar\varphi_d) = [s_1(\bar\varphi^1_d), …, s_N(\bar\varphi^N_d)]^T。

## Y2：III-B，开头三句（已写，止于 "inspired by AdamW [25]."）之后、梯度项 (eq:gradient_following_terms) 之前（TEST POSITION NB2）
之后各式依次为：梯度项 → 一阶矩 → 二阶矩 → 偏差修正 → 矩归一化项 → 更新律。
作者笔记中与此处有关的事实（顺序无意义）：
- 偏差修正：\hat m = m/(1−β_1^j)、\hat v = v/(1−β_2^j)，因为矩从 0 初始化，早期迭代估计偏小。
- 二阶矩 v^j_B(t)、v^j_S(t) 按 β_2 指数衰减累积梯度的平方，用作每个时刻的归一化缩放。
- 一阶矩 m^j_B(t)、m^j_S(t) 按 β_1 指数衰减累积过去各次迭代中同一时刻 t 的梯度，给出平滑的更新方向。
- 解耦权重衰减项 δ·B^j(t)、δ·S^j(t) 与梯度项分开加在更新律里，作用是抑制参数漂移；实验中 δ = 0。
- 所有矩按时刻 t 逐点保存，跨迭代累积（迭代域，而非时间域）。
- 参数（实验节已给出）：β_1 = 0.9，β_2 = 0.999，δ = 0，归一化常数 ε = 0.05；学习率缩放 γ_B = 4500、γ_S = 220。
- 开头三句已说明：[ref19]、[CAA] 用固定学习率，固定学习率难以兼顾学习效率与更新稳定性。
