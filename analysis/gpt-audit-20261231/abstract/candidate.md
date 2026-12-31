# SILC-GP 摘要审阅候选

关键动机是路径即使改变，固定表面上同一位置的位移与力误差关系仍可复用。一次接触虽不足以确定斜率和截距，却能约束二者，帮助预测前方不同位移对应的力误差。

## Abstract

This paper proposes a spatial iterative learning control method for maintaining a constant contact force as a robot scans a surface along different paths. Local geometric deviations from a coarse surface model and contact stiffness are unknown. Learning reference corrections independently for each grid cell limits the use of measurements from neighboring cells. On a fixed surface, the local relation between axial tool displacement and force error is repeatable even when the scanning path changes. A single measurement of force and axial displacement from the nominal position constrains this relation without uniquely determining its slope and intercept. A recursive Gaussian process uses these constraints to reconstruct a spatial response field at arbitrary surface coordinates. Spatial correlations transfer information between nearby locations, while local residuals account for variations within each region. The updated field predicts force errors for different displacements along the path ahead. The controller uses these predictions and their uncertainty to revise axial reference corrections over a rolling horizon during the same pass. We simulated ten passes over one surface using a servo proxy for axial corrections. The pooled root-mean-square force error was 0.432 N with the proposed method and 1.265 N with mesh iterative learning control.

## 中文对照

本文提出一种空间迭代学习控制方法，使机器人沿不同路径扫描表面时维持恒定接触力。表面相对于粗略几何模型的局部偏差及接触刚度未知。各网格独立学习参考修正量，限制了对相邻网格测量数据的利用。在固定表面上，即使扫描路径变化，工具轴向位移与力误差的局部关系仍具有重复性。一次接触测得的力及相对于名义位置的轴向位移，虽不能唯一确定这一关系的斜率和截距，却能对其施加约束。递推高斯过程利用这些约束重建可在任意表面坐标处求值的空间响应场。空间相关性使邻近位置共享信息，局部残差则描述各区域内部的变化。更新后的响应场可预测前方路径上不同位移所对应的力误差。控制器利用这些预测及其不确定性，在同一轮扫描中滚动修订轴向参考修正量。我们在同一个表面上进行了十轮仿真，采用伺服代理模型模拟轴向修正的执行。全部样本合并计算的力均方根误差，所提方法为 0.432 N，网格迭代学习控制为 1.265 N。

仅为审核者依据全文重写的候选，未写回论文。英文按空格计 198 词。与独立写稿测试分开，原文、逐句取舍和复算见 audit.md。
