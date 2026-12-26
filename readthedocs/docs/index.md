---
title: 首页
description: Ascend 性能调优工具索引，提供性能采集、分析、监控和问题定位文档。
hide:
  - navigation
  - toc
---

<div class="home-page">

<header class="home-hero" aria-labelledby="home-title">
  <div class="home-hero__main">
    <div class="home-hero__brand">
      <span class="home-hero__brand-official">
        <img src="./assets/logos/ascend-logo.svg" alt="Ascend" width="84" height="32">
      </span>
      <span class="home-hero__brand-divider">×</span>
      <span class="home-hero__brand-mindstudio">
        <img src="./assets/logos/mindstudio.jpg" alt="MindStudio" width="30" height="30">
        <span>MindStudio Profiler Tools</span>
      </span>
    </div>
    <p class="home-kicker">ASCEND NPU / PERFORMANCE TOOLCHAIN</p>
    <h1 id="home-title">Ascend 性能调优工具</h1>
    <p class="home-hero__summary">面向昇腾训练、推理与集群场景，覆盖性能采集、可视化分析、在线监控和问题定位。</p>
    <div class="home-hero__links">
      <a class="md-button md-button--primary" href="./getting-started/">快速入门</a>
      <a class="md-button" href="./overview/">工具全景</a>
    </div>
    <div class="home-hero__platforms" aria-label="支持场景">
      <span>TRAINING</span>
      <span>INFERENCE</span>
      <span>CLUSTER</span>
    </div>
  </div>
  <div class="home-hero__side" aria-label="工具能力分类">
    <span class="home-hero__side-label">ASCEND NPU / TOOL STACK</span>
    <a href="#capture"><b>01</b><span>采集与解析</span><i aria-hidden="true">↗</i></a>
    <a href="#analysis"><b>02</b><span>可视化与分析</span><i aria-hidden="true">↗</i></a>
    <a href="#monitor"><b>03</b><span>监控与动态采集</span><i aria-hidden="true">↗</i></a>
    <a href="#integration"><b>04</b><span>接口与自定义打点</span><i aria-hidden="true">↗</i></a>
  </div>
</header>

<section class="home-section home-section--tools" aria-labelledby="tools-title">
  <div class="home-section__heading">
    <div>
      <p class="home-kicker">TOOL INDEX</p>
      <h2 id="tools-title">工具目录</h2>
    </div>
    <p>按工具进入安装、使用和参考文档。</p>
  </div>

  <div class="home-tool-grid">
    <a id="capture" class="home-tool-item" href="./msprof/">
      <span class="home-tool-item__type">采集 / 解析</span>
      <strong>msProf</strong>
      <small>采集与解析 CANN、NPU 性能数据</small>
      <span class="home-tool-item__arrow" aria-hidden="true">→</span>
    </a>
    <a class="home-tool-item" href="./torch_npu_profiler/">
      <span class="home-tool-item__type">框架采集</span>
      <strong>PyTorch Profiler</strong>
      <small>采集 PyTorch 框架与昇腾软硬件性能</small>
      <span class="home-tool-item__arrow" aria-hidden="true">→</span>
    </a>
    <a id="analysis" class="home-tool-item" href="./msinsight/">
      <span class="home-tool-item__type">可视化分析</span>
      <strong>MindStudio Insight</strong>
      <small>查看 Timeline、算子和设备活动</small>
      <span class="home-tool-item__arrow" aria-hidden="true">→</span>
    </a>
    <a class="home-tool-item" href="./msprof-analyze/">
      <span class="home-tool-item__type">性能分析</span>
      <strong>msprof-analyze</strong>
      <small>性能对比、集群分析和专家建议</small>
      <span class="home-tool-item__arrow" aria-hidden="true">→</span>
    </a>
    <a id="monitor" class="home-tool-item" href="./msmonitor/">
      <span class="home-tool-item__type">在线监控</span>
      <strong>msMonitor</strong>
      <small>NPU 监控与动态性能采集</small>
      <span class="home-tool-item__arrow" aria-hidden="true">→</span>
    </a>
    <a class="home-tool-item" href="./msagent/">
      <span class="home-tool-item__type">问题定位</span>
      <strong>msAgent</strong>
      <small>辅助定位 Ascend 性能问题</small>
      <span class="home-tool-item__arrow" aria-hidden="true">→</span>
    </a>
    <a id="integration" class="home-tool-item" href="./mspti/">
      <span class="home-tool-item__type">开发接口</span>
      <strong>MSPTI</strong>
      <small>面向昇腾设备的 C / Python Profiling API</small>
      <span class="home-tool-item__arrow" aria-hidden="true">→</span>
    </a>
    <a class="home-tool-item" href="./torch_npu_profiler/source/advanced_features/mstx/">
      <span class="home-tool-item__type">自定义打点</span>
      <strong>MSTX</strong>
      <small>在代码中添加用户自定义时间线标记</small>
      <span class="home-tool-item__arrow" aria-hidden="true">→</span>
    </a>
  </div>
</section>

<section class="home-section home-section--resources" aria-labelledby="resources-title">
  <div class="home-section__heading">
    <div>
      <p class="home-kicker">DOCUMENTATION</p>
      <h2 id="resources-title">常用入口</h2>
    </div>
  </div>
  <nav class="home-resource-list" aria-label="常用文档入口">
    <a href="./getting-started/">快速入门</a>
    <a href="./overview/">性能调优工具全景</a>
    <a href="./guides/">性能分析与调优指引</a>
    <a href="./profiling-cases/">Profiling 调优案例</a>
    <a href="./whats-new/">版本更新</a>
  </nav>
</section>

</div>
