# 性能分析与调优指引

这是一份面向实际排障的工作台。先用低成本方式确认问题范围，再逐步增加采集深度，避免一开始就进行全量 Profiling。

## 推荐工作流

```text
确认现象 → 轻量筛查 → 定向采集 → 分层分析 → 建立基线 → 验证优化
```

| 阶段 | 建议动作 | 主要入口 | 产出 |
| --- | --- | --- | --- |
| 确认现象 | 记录吞吐、时延、利用率和复现条件 | [快速入门](../getting-started/index.md) | 可复现的最小场景 |
| 轻量筛查 | 观察 NPU 利用率、带宽、空闲和通信异常 | [msMonitor](../msmonitor/index.md) | 问题所在的层级和时间窗口 |
| 定向采集 | 只采集必要的迭代、进程或 rank | [msProf](../msprof/index.md)、[PyTorch Profiler](../torch_npu_profiler/index.md) | 可分析的 Profiling 结果 |
| 分层分析 | 先看 Timeline，再看算子、通信和下发 | [MindStudio Insight](../msinsight/index.md) | 热点与瓶颈证据 |
| 深入定位 | 做版本对比、集群分析或专家建议 | [msprof-analyze](../msprof-analyze/index.md)、[msAgent](../msagent/index.md) | 根因假设和优化方向 |
| 验证优化 | 用同一配置重复采集并比较关键指标 | [Profiling 案例](../profiling-cases/index.md) | 可复核的优化结论 |

## 按问题类型查找

### 下发慢或 Host 侧耗时高

优先查看 Host 线程、Python 调用栈和 CANN Trace，缩小到具体线程、函数或同步点。需要系统级证据时，参考 [Host Profiling 常用检测工具](../profiling-cases/host-profiling-tools/index.md)。

### 计算利用率低或算子耗时高

先在 MindStudio Insight 中确认算子时间线和 AI Core 指标，再结合 [Operator MFU 调优指南](../profiling-cases/operator_mfu_guide/operator_mfu_guide.md) 判断计算效率是否达到预期。

### 通信拖慢整体训练

先确认通信是否与计算重叠，再检查通信带宽、数据量和 rank 间差异。集群场景可直接参考[集群场景动态 Profile 性能数据采集与分析指导](../profiling-cases/dynamic-profile-case/index.md)。

### 长任务偶发抖动

先用 msMonitor 找到异常时间窗口，再用 dynamic_profile 只采集该窗口。这样可以降低数据量，也更容易复现和对比。

## 采集前的最小准备

- 记录软件版本、卡数、batch size、输入长度和关键环境变量。
- 先在不采集的情况下跑通同一命令，排除模型或环境本身的问题。
- 用最短可复现窗口验证采集命令，再扩大范围。
- 将原始结果、分析导出物和本次配置放在同一目录，保留可追溯关系。

## 结果复核清单

- [ ] 优化前后使用了相同的输入、迭代区间和采集配置。
- [ ] 结论同时有时间线、指标或日志证据支持。
- [ ] 已区分框架、Host、CANN、Device 和通信层问题。
- [ ] 已记录结果目录、工具版本和生成时间。
- [ ] 已说明下一步验证动作，而不是只给出“性能变好”结论。

## 关联入口

- [快速入门](../getting-started/index.md)
- [性能调优工具全景](../overview/index.md)
- [Profiling 调优案例](../profiling-cases/index.md)
