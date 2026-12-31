# 摘要候选 · 第二轮

## Abstract

This paper proposes a spatial iterative learning control method for maintaining a constant contact force as a robot scans a surface along different paths. Local deviations from a coarse geometric model and contact stiffness are unknown. Updating each grid cell independently limits the use of measurements from neighboring cells. Under a local elastic contact model, we assume that the relation between axial displacement from the nominal tool position and force error at each location is repeatable across passes. Each pair of averaged force and displacement measurements provides one linear constraint on the local stiffness and the force error at the nominal position. A recursive Gaussian process uses these constraints to reconstruct a spatial response field. Spatial correlations link nearby locations, while local residuals capture variations within each region. The updated field predicts force errors for different displacements along the path ahead. During the same pass, the controller uses these predictions and their uncertainty to revise only the uncommitted axial reference corrections over a rolling horizon. We simulated ten passes over one surface using a servo proxy for axial corrections. The pooled root-mean-square force error was 0.432 N with the proposed method and 1.265 N with mesh iterative learning control.

## 中文对照

本文提出一种空间迭代学习控制方法，使机器人沿不同路径扫描表面时维持恒定接触力。表面相对于粗略几何模型的局部偏差及接触刚度未知。逐格独立更新限制了对相邻网格测量数据的利用。采用局部弹性接触模型时，我们假设各位置上相对于工具名义位置的轴向位移与力误差之间的关系可跨轮复用。每对经平均的力和位移测量值为局部刚度与名义位置处的力误差提供一个线性约束。递推高斯过程利用这些约束重建空间响应场。空间相关性联系邻近位置，局部残差刻画各区域内部的变化。更新后的响应场可预测前方路径上不同位移所对应的力误差。在同一轮扫描中，控制器根据这些预测及其不确定性，在滚动时域内仅修订尚未提交的轴向参考修正量。我们在同一表面上进行了十轮仿真，用伺服代理模型模拟轴向修正的执行。合并全部样本计算的力均方根误差，所提方法为 0.432 N，网格迭代学习控制为 1.265 N。
