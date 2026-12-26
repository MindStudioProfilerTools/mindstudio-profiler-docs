---
title: 首页
description: 面向 Ascend 场景的 Profiling 工具集合，覆盖采集、分析、监控、打点与性能调优。
hide:
  - navigation
  - toc
---

<div class="home-page">

<section class="home-hero" aria-labelledby="home-title">
  <div class="home-hero__copy">
    <div class="home-brand">
      <img src="./assets/logos/mindstudio.jpg" alt="MindStudio" class="home-brand__logo" width="40" height="40">
      <span>MindStudio <strong>Profiler Tools</strong></span>
    </div>

    <p class="home-eyebrow">ASCEND PERFORMANCE TOOLKIT</p>
    <h1 id="home-title">让性能问题<br><span>更快被看见</span></h1>
    <p class="home-hero__lead">从数据采集到瓶颈定位，使用一套连贯的工具链理解训练与推理性能，找到可以验证的优化方向。</p>

    <div class="home-actions">
      <a class="md-button md-button--primary" href="./getting-started/">开始使用 <span aria-hidden="true">→</span></a>
      <a class="md-button" href="./overview/">了解工具全景</a>
    </div>

    <p class="home-hero__note"><span class="home-status-dot" aria-hidden="true"></span>覆盖采集、分析、监控、可视化与自定义打点</p>
  </div>

  <div class="home-hero__visual" aria-label="Profiling 工作流概览">
    <div class="home-visual__topline">
      <span>PROFILING WORKFLOW</span>
      <span class="home-visual__live"><i aria-hidden="true"></i> READY</span>
    </div>
    <div class="home-visual__chart" aria-hidden="true">
      <span class="home-chart__line home-chart__line--one"></span>
      <span class="home-chart__line home-chart__line--two"></span>
      <span class="home-chart__line home-chart__line--three"></span>
      <span class="home-chart__marker home-chart__marker--one"></span>
      <span class="home-chart__marker home-chart__marker--two"></span>
      <span class="home-chart__marker home-chart__marker--three"></span>
    </div>
    <div class="home-visual__metric">
      <span>Performance signal</span>
      <strong>采集 → 分析 → 优化</strong>
    </div>
    <div class="home-visual__steps">
      <div><b>01</b><span>采集</span><small>Capture</small></div>
      <div><b>02</b><span>分析</span><small>Analyze</small></div>
      <div><b>03</b><span>定位</span><small>Diagnose</small></div>
      <div><b>04</b><span>验证</span><small>Verify</small></div>
    </div>
  </div>
</section>

<section class="home-section home-section--start" aria-labelledby="start-title">
  <div class="home-section__heading">
    <div>
      <p class="home-overline">START HERE</p>
      <h2 id="start-title">你现在要解决什么？</h2>
      <p>从目标出发选择入口，比从工具名称开始更快找到正确路径。</p>
    </div>
    <a class="home-text-link" href="./getting-started/">查看快速入门 <span aria-hidden="true">↗</span></a>
  </div>

  <div class="home-task-grid">
    <a class="home-task-card" href="./getting-started/">
      <span class="home-task-card__index">01</span>
      <span class="home-task-card__body"><strong>第一次使用 Profiling</strong><small>从环境检查到第一次结果验证，十分钟走通最小路径。</small></span>
      <span class="home-task-card__arrow" aria-hidden="true">↗</span>
    </a>
    <a class="home-task-card" href="./msinsight/">
      <span class="home-task-card__index">02</span>
      <span class="home-task-card__body"><strong>我已经有 Profiling 数据</strong><small>打开 Timeline、算子和设备活动，先看见问题在哪里。</small></span>
      <span class="home-task-card__arrow" aria-hidden="true">↗</span>
    </a>
    <a class="home-task-card" href="./guides/">
      <span class="home-task-card__index">03</span>
      <span class="home-task-card__body"><strong>我需要定位性能瓶颈</strong><small>按下发、计算、通信和长任务抖动选择分析方法。</small></span>
      <span class="home-task-card__arrow" aria-hidden="true">↗</span>
    </a>
    <a class="home-task-card" href="./msmonitor/">
      <span class="home-task-card__index">04</span>
      <span class="home-task-card__body"><strong>我需要监控集群长任务</strong><small>先轻量观测，再按异常时间窗口触发动态采集。</small></span>
      <span class="home-task-card__arrow" aria-hidden="true">↗</span>
    </a>
  </div>
</section>

<section class="home-workflow" aria-labelledby="workflow-title">
  <div class="home-workflow__intro">
    <p class="home-overline">ONE CONNECTED WORKFLOW</p>
    <h2 id="workflow-title">一条连贯的性能分析路径</h2>
    <p>不同工具各司其职，结果可以沿着同一条路径继续深入。</p>
  </div>
  <div class="home-workflow__steps">
    <a href="./msprof/" class="home-workflow__step"><b>01</b><span>采集</span><small>msProf · PyTorch Profiler</small></a>
    <span class="home-workflow__connector" aria-hidden="true">→</span>
    <a href="./msinsight/" class="home-workflow__step"><b>02</b><span>可视化</span><small>MindStudio Insight</small></a>
    <span class="home-workflow__connector" aria-hidden="true">→</span>
    <a href="./msprof-analyze/" class="home-workflow__step"><b>03</b><span>定位</span><small>msprof-analyze · msAgent</small></a>
    <span class="home-workflow__connector" aria-hidden="true">→</span>
    <a href="./guides/" class="home-workflow__step"><b>04</b><span>验证</span><small>对比基线 · 复核指标</small></a>
  </div>
</section>

<section class="home-section home-section--tools" aria-labelledby="tools-title">
  <div class="home-section__heading">
    <div>
      <p class="home-overline">TOOLKIT</p>
      <h2 id="tools-title">按能力认识工具</h2>
    </div>
    <a class="home-text-link" href="./overview/">查看完整工具全景 <span aria-hidden="true">↗</span></a>
  </div>

  <div class="home-tool-grid">
    <a class="home-tool-card" href="./msprof/"><span class="home-tool-card__tag">CAPTURE</span><strong>msProf</strong><small>采集与解析 CANN / NPU 性能数据</small></a>
    <a class="home-tool-card" href="./torch_npu_profiler/"><span class="home-tool-card__tag">FRAMEWORK</span><strong>PyTorch Profiler</strong><small>采集框架层与昇腾软硬件性能</small></a>
    <a class="home-tool-card" href="./msinsight/"><span class="home-tool-card__tag">VISUALIZE</span><strong>MindStudio Insight</strong><small>查看 Timeline、算子和瓶颈证据</small></a>
    <a class="home-tool-card" href="./msprof-analyze/"><span class="home-tool-card__tag">ANALYZE</span><strong>msprof-analyze</strong><small>对比分析、集群分析与专家建议</small></a>
    <a class="home-tool-card" href="./msmonitor/"><span class="home-tool-card__tag">MONITOR</span><strong>msMonitor</strong><small>在线监控与动态采集长任务</small></a>
    <a class="home-tool-card" href="./msagent/"><span class="home-tool-card__tag">DIAGNOSE</span><strong>msAgent</strong><small>辅助定位 Ascend 性能问题</small></a>
  </div>
</section>

<section class="home-section home-section--updates" aria-labelledby="updates-title">
  <div class="home-section__heading">
    <div>
      <p class="home-overline">WHAT'S NEW</p>
      <h2 id="updates-title">最近更新</h2>
    </div>
    <a class="home-text-link" href="./whats-new/">查看全部更新 <span aria-hidden="true">↗</span></a>
  </div>
  <div class="home-update-list">
    <a class="home-update" href="./assets/chrome-tracing/chrome-tracing-tutorial.html" target="_blank" rel="noopener"><span class="home-update__date">NEW</span><span><strong>Chrome Tracing 交互式示例</strong><small>用一个可操作的时间线示例理解各层级数据。</small></span><span aria-hidden="true">↗</span></a>
    <a class="home-update" href="./whats-new/#msprof"><span class="home-update__date">26.2.0</span><span><strong>msProf</strong><small>新增 Host CPU 频率采集与全 C 化解析流程。</small></span><span aria-hidden="true">↗</span></a>
    <a class="home-update" href="./whats-new/#msagent"><span class="home-update__date">26.2.0</span><span><strong>msAgent</strong><small>支持一键安装，并新增 15+ 领域 Skill。</small></span><span aria-hidden="true">↗</span></a>
    <a class="home-update" href="./whats-new/#mindstudio-insight"><span class="home-update__date">26.2.0</span><span><strong>MindStudio Insight</strong><small>支持原生 PyTorch Profiler Trace 导入。</small></span><span aria-hidden="true">↗</span></a>
  </div>
</section>

</div>
