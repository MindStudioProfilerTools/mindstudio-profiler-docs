---
title: 快速入门
description: 用最短路径选择合适的 Profiling 工具，并完成第一次采集、分析与验证。
---

# 快速入门

如果你第一次接触 MindStudio Profiling Tools，建议先按本页完成工具选择，再进入对应工具的安装和示例。整套工具按 **采集 → 分析 → 定位 → 优化** 组织，不需要一次学完所有工具。

!!! tip "先回答一个问题"
    你现在手里有什么，以及你想得到什么结果？

## 1. 按目标选择入口

| 你的目标 | 首选入口 | 适合的下一步 |
| --- | --- | --- |
| 第一次采集 PyTorch 模型性能 | [PyTorch Profiler](../torch_npu_profiler/index.md) | 阅读“快速开始”，先跑通最小采集示例 |
| 采集 CANN / NPU 底层数据 | [msProf](../msprof/index.md) | 查看采集与解析说明，按场景选择采集配置 |
| 已有 Profiling 数据，想定位瓶颈 | [MindStudio Insight](../msinsight/index.md) 或 [msprof-analyze](../msprof-analyze/index.md) | 先看可视化结果，再用专家建议或对比分析定位问题 |
| 长任务或集群在线观测 | [msMonitor](../msmonitor/index.md) | 从轻量监控开始，需要时再触发动态采集 |
| 在代码中接入自定义打点 / Profiling API | [MSPTI](../mspti/index.md) | 选择 C API 或 Python API，并先运行样例 |
| 希望通过 Agent 辅助定位问题 | [msAgent](../msagent/index.md) | 先完成安装，再按快速上手准备输入数据 |

## 2. 十分钟最小路径

下面的路径适合首次体验。具体参数以对应工具文档中的示例为准。

1. **准备环境**：在目标 Ascend Linux 环境中确认 CANN、Python / AI 框架和目标模型可以正常运行。
2. **选择采集入口**：PyTorch 模型优先从 PyTorch Profiler 开始，其他框架或需要底层控制时选择 msProf。
3. **执行一次短采集**：只采集一个短 batch 或少量迭代，先验证流程，再扩大采集范围。
4. **打开结果**：使用 MindStudio Insight 查看 Timeline、算子和设备活动，或使用 msprof-analyze 生成汇总与专家建议。
5. **记录基线**：保存采集配置、软件版本和关键指标，后续优化时用同一配置进行对比。

!!! success "完成标志"
    你应当能得到一个可打开的 Profiling 结果目录，并且能回答三个问题：哪一层耗时最高、主要瓶颈属于计算 / 通信 / 下发中的哪一类、优化后哪个指标发生变化。

## 3. 常见场景路径

### 单卡训练或推理

```text
PyTorch Profiler / MindSpore Profiler
        ↓
MindStudio Insight 查看 Timeline 与算子
        ↓
msprof-analyze 做对比、专家建议和进一步定位
```

### 集群长任务

```text
msMonitor 轻量监控
        ↓ 发现异常后
dynamic_profile 动态采集
        ↓
msprof-analyze 集群分析 + MindStudio Insight 下钻
```

### 自定义代码与算子分析

```text
MSTX / MSPTI 接入打点或 API
        ↓
PyTorch Profiler 或 msProf 采集
        ↓
MindStudio Insight / msprof-analyze 验证结果
```

## 4. 开始前的检查清单

- [ ] 已确认目标机器、CANN 和驱动版本满足所用工具的要求。
- [ ] 已确认模型可以在不采集的情况下正常运行。
- [ ] 已准备可复现的短输入或最小训练配置。
- [ ] 已预留 Profiling 数据的磁盘空间，并知道结果目录的位置。
- [ ] 已记录工具版本、框架版本、卡数和关键运行参数。

## 5. 遇到问题时怎么查

1. **没有生成结果**：先回到对应工具的安装指南，确认采集命令、权限和输出目录。
2. **结果无法打开**：确认使用的查看器与数据格式匹配，并保留完整的结果目录结构。
3. **采集开销过高**：缩短采集窗口、减少迭代次数，或先用 msMonitor 做轻量筛查。
4. **看不懂 Timeline**：先阅读[性能调优工具全景](../overview/index.md)中的数据类型说明，再参考[Profiling 案例](../profiling-cases/index.md)。

!!! note "版本与平台"
    具体支持的 CANN、驱动、Python、PyTorch 和 MindSpore 版本由各工具文档维护。进入工具页面后，优先阅读“安装指南”“快速上手”和“版本与兼容性”（如果该工具提供）。

## 继续阅读

- [性能调优工具全景](../overview/index.md)
- [性能分析与调优指引](../guides/index.md)
- [Profiling 调优案例](../profiling-cases/index.md)
