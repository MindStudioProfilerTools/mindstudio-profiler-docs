---
title: Ascend PyTorch Profiler
description: Ascend PyTorch Profiler 文档入口，覆盖性能采集、动态采集、离线解析和高级特性。
hide:
  - toc
---

<div class="torch-page">

<header class="torch-hero" aria-labelledby="torch-title">
  <div class="torch-hero__main">
    <p class="torch-kicker">ASCEND / PYTORCH PROFILER</p>
    <h1 id="torch-title"><span>Ascend</span><span>PyTorch Profiler</span></h1>
    <p class="torch-hero__summary">面向 PyTorch 训练与在线推理的性能采集工具，支持框架算子、CANN 软件栈、NPU 算子和显存数据采集。</p>
    <div class="torch-hero__links">
      <a class="md-button md-button--primary" href="./source/getting_started/quick_start/">快速入门</a>
      <a class="md-button" href="./source/user_guide/profile_api/">常规采集</a>
    </div>
  </div>
  <div class="torch-hero__meta" aria-label="工具支持范围">
    <span class="torch-hero__meta-label">PROFILE STACK</span>
    <div class="torch-hero__badges">
      <span>PyTorch</span>
      <span>CANN</span>
      <span>NPU</span>
    </div>
    <dl>
      <div><dt>采集对象</dt><dd>训练 / 在线推理</dd></div>
      <div><dt>输出数据</dt><dd>算子 / 设备 / 显存</dd></div>
      <div><dt>后续分析</dt><dd>Insight / msprof-analyze</dd></div>
    </dl>
  </div>
</header>

<section class="torch-section" aria-labelledby="torch-start-title">
  <div class="torch-section__heading">
    <div>
      <p class="torch-kicker">START HERE</p>
      <h2 id="torch-start-title">按任务进入</h2>
    </div>
    <p>选择与你当前工作最接近的入口。</p>
  </div>

  <div class="torch-entry-grid">
    <a class="torch-entry-card" href="./source/getting_started/quick_start/">
      <span class="torch-entry-card__index">01</span>
      <span><strong>第一次采集</strong><small>完成环境准备，运行第一条 Profiling 任务。</small></span>
      <span class="torch-entry-card__arrow" aria-hidden="true">→</span>
    </a>
    <a class="torch-entry-card" href="./source/user_guide/profile_api/">
      <span class="torch-entry-card__index">02</span>
      <span><strong>接入 profile 接口</strong><small>使用 <code>torch_npu.profiler.profile</code> 配置常规采集。</small></span>
      <span class="torch-entry-card__arrow" aria-hidden="true">→</span>
    </a>
    <a class="torch-entry-card" href="./source/user_guide/dynamic_profile/">
      <span class="torch-entry-card__index">03</span>
      <span><strong>动态触发采集</strong><small>在训练或推理过程中按需启停性能采集。</small></span>
      <span class="torch-entry-card__arrow" aria-hidden="true">→</span>
    </a>
    <a class="torch-entry-card" href="./source/user_guide/offline_analyse/">
      <span class="torch-entry-card__index">04</span>
      <span><strong>解析已有数据</strong><small>对采集结果执行离线解析并查看分析输出。</small></span>
      <span class="torch-entry-card__arrow" aria-hidden="true">→</span>
    </a>
  </div>
</section>

<section class="torch-section torch-section--flow" aria-labelledby="torch-flow-title">
  <div class="torch-section__heading">
    <div>
      <p class="torch-kicker">PROFILING FLOW</p>
      <h2 id="torch-flow-title">从采集到分析</h2>
    </div>
    <p>按顺序完成一次性能数据闭环。</p>
  </div>

  <ol class="torch-flow-list">
    <li><b>01</b><strong>准备环境</strong><span>安装 PyTorch、torch_npu 和依赖。</span></li>
    <li><b>02</b><strong>接入采集</strong><span>选择 profile 接口或 dynamic_profile。</span></li>
    <li><b>03</b><strong>生成数据</strong><span>执行训练或在线推理任务。</span></li>
    <li><b>04</b><strong>分析结果</strong><span>使用 Insight 或 msprof-analyze 查看数据。</span></li>
  </ol>
</section>

<section class="torch-section" aria-labelledby="torch-docs-title">
  <div class="torch-section__heading">
    <div>
      <p class="torch-kicker">DOCUMENTATION</p>
      <h2 id="torch-docs-title">文档分区</h2>
    </div>
  </div>

  <div class="torch-doc-grid">
    <a class="torch-doc-card" href="./source/user_guide/">
      <span class="torch-doc-card__tag">USER GUIDE</span>
      <strong>使用指南</strong>
      <small>profile 接口、动态采集、离线解析、数据交付件和 schedule 参考。</small>
      <span class="torch-doc-card__arrow" aria-hidden="true">→</span>
    </a>
    <a class="torch-doc-card" href="./source/advanced_features/">
      <span class="torch-doc-card__tag">ADVANCED</span>
      <strong>高级特性</strong>
      <small>MSTX 打点、子线程采集、环境变量采集和自定义元数据。</small>
      <span class="torch-doc-card__arrow" aria-hidden="true">→</span>
    </a>
  </div>

  <nav class="torch-reference-list" aria-label="常用参考">
    <a href="./source/user_guide/result_files/">性能数据交付件</a>
    <a href="./source/user_guide/schedule_reference/">schedule 参考</a>
    <a href="./source/advanced_features/mstx/">MSTX</a>
    <a href="./source/advanced_features/environment_variables/">环境变量</a>
    <a href="./source/advanced_features/metadata/">自定义元数据</a>
  </nav>
</section>

</div>
