# IV. Conclusion

We developed a spatial iterative learning controller for constant force tracking along varying scanning paths. Given a coarse geometric reference, the controller learns how contact force varies with axial displacement despite unknown local geometric deviations and stiffness. The controller combines a shared spatial model with local residuals to reconstruct the response field from measured forces and axial displacements. This allows observations at one location to inform predictions at nearby locations and repeated contacts to refine local predictions. As observations update the field during a pass, the controller uses a force-error risk criterion derived from posterior moments to revise the uncommitted reference corrections over a rolling horizon.

We tested two sets of scanning paths and disturbance realizations on the same simulated surface. For the set evaluated over ten passes, the pooled force RMSE was 0.432 N with the proposed controller and 1.265 N with mesh iterative learning control. To assess the effect of update timing, we delayed field updates until the end of each cell visit while keeping the rolling reference calculation unchanged. Delaying the updates increased the first-pass RMSE in both sets. On the second pass, the delay increased the RMSE in the set evaluated over ten passes and reduced it in the other.

The simulation used a transverse-axis servo model to approximate the axial response to reference corrections alone. The simulation therefore did not capture how errors in tracking the nominal axial position affect force tracking. Further work will characterize the physical axial response and evaluate force tracking with the corrections applied to the full nominal trajectory.

## 中文对照

我们提出了一种空间迭代学习控制器，用于在扫描路径变化时跟踪恒定接触力。在给定粗略几何参考、局部几何偏差和刚度未知的条件下，控制器学习接触力随轴向位移变化的关系。控制器结合共享空间模型与局部残差，根据测得的力和轴向位移重建响应场。这样，一处的观测可用于预测邻近位置的响应，重复接触则能细化局部预测。同一轮扫描中，随着观测不断更新响应场，控制器利用由后验矩导出的力误差风险准则，调整滚动时域内尚未提交的参考修正量。

我们在同一仿真表面上测试了两组扫描路径与扰动实现。在接受十轮评估的那一组中，本文控制器的合并力均方根误差为 0.432 N，网格迭代学习控制为 1.265 N。为考察更新时机的影响，我们保持滚动参考计算不变，将响应场更新推迟至每次网格单元访问结束。推迟更新使两组的首轮均方根误差均增大。第二轮中，推迟更新使接受十轮评估的那一组误差增大，另一组的误差减小。

仿真采用横向轴伺服模型，仅近似轴向对参考修正量的响应。因此，仿真未体现跟踪名义轴向位置时产生的误差对力跟踪的影响。后续工作将辨识实际轴向响应，并在完整名义轨迹上叠加修正量，评价力跟踪表现。

## 中文提纲

变路径任务和粗几何前提 → 从位移和力重建响应、预测及同轮风险决策（引言两项贡献、式 4、20、25、27、35，Pan 与 Jin）→ 同一表面两组，十轮总体差异、首轮时机对照与次轮反向结果（表 I–II，Yang 按任务分证据）→ 代理只对修正量起作用，名义轴向运动误差尚待实测（III-A.2，Liu 与 Jin 的局限到计划）。完整原稿及译文见上级 [Conclusion.md](../Conclusion.md)。仅供审阅。
