---
title: 首页
description: 面向 Ascend 场景的 Profiling 工具集合，覆盖采集、分析、监控、打点与性能调优。
hide:
  - navigation
  - toc
---

<h1 class="home-title">MindStudio Profiler Tools</h1>

<figure markdown="span">
  ![](./assets/logos/mindstudio.jpg){ align="center" alt="MindStudio" class="home-logo" width="112" }
</figure>

<p class="home-wordmark">MindStudio Profiler Tools</p>

<p class="home-tagline">
<strong>面向 Ascend 场景的 Profiling 工具集合，覆盖采集、打点、接口、监控与分析。</strong>
</p>

<p class="home-actions">
  <a class="md-button md-button--primary" href="https://www.hiascend.com/developer/software/mindstudio">进入昇腾社区</a>
  <a class="md-button" href="./overview/">查看工具全景</a>
</p>

<div class="home-news" data-interval="5200">
  <span class="home-news__label">最新动态 🔥</span>
  <ul class="home-news__list">
    <li class="home-news__item is-active">
      <span class="home-news__spark" aria-hidden="true">✨</span>
      <span>上线了 <a href="./assets/chrome-tracing/chrome-tracing-tutorial.html" target="_blank" rel="noopener">Chrome Tracing 交互式示例</a>，用 chrome://tracing 界面演示时间线阅读与各层级数据呈现</span>
    </li>
    <li class="home-news__item">
      <span class="home-news__spark" aria-hidden="true">✨</span>
      <span>msProf 26.2.0 发布：新增 Host CPU 频率采集与全 C 化解析流程（<a href="./whats-new/#msprof">了解详情</a>）</span>
    </li>
    <li class="home-news__item">
      <span class="home-news__spark" aria-hidden="true">✨</span>
      <span>msAgent 26.2.0 支持一键安装，并新增 15+ 领域 Skill（<a href="./whats-new/#msagent">了解详情</a>）</span>
    </li>
    <li class="home-news__item">
      <span class="home-news__spark" aria-hidden="true">✨</span>
      <span>MindStudio Insight 26.2.0 支持原生 PyTorch Profiler Trace 导入（<a href="./whats-new/#mindstudio-insight">了解详情</a>）</span>
    </li>
  </ul>
</div>

## 先从这里开始

如果你还不确定该用哪个工具，先按目标选择入口。每张卡片都指向一条可以继续执行的文档路径。

<div class="home-start grid cards" markdown>

-   **[第一次使用 Profiling](./getting-started/index.md)**

    ---

    用十分钟完成工具选择、短采集、结果打开和第一次验证。

-   **[我已经有 Profiling 数据](./msinsight/index.md)**

    ---

    先用 MindStudio Insight 查看 Timeline、算子和设备活动，再决定是否深入分析。

-   **[我需要定位性能瓶颈](./guides/index.md)**

    ---

    按下发、计算、通信和长任务抖动等问题类型选择分析路径。

-   **[我需要监控集群长任务](./msmonitor/index.md)**

    ---

    先用轻量监控发现异常，再按时间窗口触发动态采集。

</div>

!!! tip "建议的学习顺序"
    先阅读[快速入门](./getting-started/index.md)，再根据场景进入工具文档。遇到具体问题时，优先查看[性能分析与调优指引](./guides/index.md)和[Profiling 案例](./profiling-cases/index.md)。

<style>
.ai-arch-container {
    --ai-accent-blue: #3b82f6;
    --ai-text-dark: #1e293b;
    --ai-bg-section: #f8fafc;
    --ai-transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    display: flex;
    justify-content: center;
    align-items: center;
    padding: 0 20px 40px 20px;
    box-sizing: border-box;
}

.ai-arch-container * {
    box-sizing: border-box;
}

.ai-arch-container .arch-wrapper {
    position: relative;
    display: flex;
    flex-direction: row;
    gap: 24px;
    padding: 40px;
    background: #ffffff;
    border-radius: 24px;
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.08), 0 1px 3px rgba(0, 0, 0, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.8);
    width: 100%;
    max-width: 1200px;
    margin: 0 auto;
}

.ai-arch-container .main-layers {
    display: flex;
    flex-direction: column;
    gap: 20px;
    flex: 1;
}

.ai-arch-container .layer-section {
    display: flex;
    background: var(--ai-bg-section);
    border-radius: 14px;
    overflow: hidden;
    border: 1px solid rgba(226, 232, 240, 0.7);
    transition: var(--ai-transition);
}

.ai-arch-container .layer-title {
    width: 48px;
    writing-mode: vertical-lr;
    text-orientation: mixed;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #e2e8f0;
    color: #475569;
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 2px;
    border-right: 1px solid rgba(203, 213, 225, 0.5);
}

.ai-arch-container .layer-content {
    flex: 1;
    padding: 20px;
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 16px;
}

.ai-arch-container .layer-content-3 {
    grid-template-columns: repeat(3, 1fr);
}

.ai-arch-container .module {
    position: relative;
    background: #ffffff;
    padding: 14px 20px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 14px;
    font-weight: 700;
    cursor: pointer;
    transition: var(--ai-transition);
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.04);
    color: var(--ai-text-dark);
    border: 1px solid rgba(226, 232, 240, 0.8);
    text-align: center;
}

.ai-arch-container .module:hover {
    background: var(--ai-accent-blue);
    color: #ffffff !important;
    transform: translateY(-3px);
    box-shadow: 0 8px 20px rgba(59, 130, 246, 0.25);
    border-color: var(--ai-accent-blue);
}

.ai-arch-container .tool-card {
    width: 100px;
    background: var(--ai-bg-section);
    border: 1px solid rgba(226, 232, 240, 0.8);
    border-radius: 16px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 20px 10px;
    text-align: center;
    font-size: 14px;
    font-weight: 700;
    transition: var(--ai-transition);
    cursor: pointer;
    color: var(--ai-text-dark);
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.02);
}

.ai-arch-container .tool-card:hover {
    background: #1e293b;
    color: #ffffff;
    transform: scale(1.05);
}

.ai-arch-container #dynamic-preview {
    position: absolute;
    width: 260px;
    background: #ffffff;
    border-radius: 14px;
    padding: 18px;
    box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.15);
    pointer-events: none;
    opacity: 0;
    transform: translateX(10px);
    transition: opacity 0.3s, transform 0.3s;
    z-index: 2000;
    border: 1px solid rgba(0, 0, 0, 0.06);
}

.ai-arch-container #dynamic-preview.active {
    opacity: 1;
    transform: translateX(0);
}

.ai-arch-container .preview-h {
    font-weight: 800;
    color: var(--ai-accent-blue);
    margin-bottom: 8px;
    font-size: 15px;
}

.ai-arch-container .preview-p {
    font-size: 13px;
    color: #64748b;
    line-height: 1.6;
    margin: 0;
}

.ai-arch-container .span-2 { grid-column: span 2; }
.ai-arch-container .flex-center { justify-content: center; }
.ai-arch-container .justify-content-around { justify-content: space-around; }

@media (max-width: 850px) {
    .ai-arch-container .arch-wrapper {
        flex-direction: column;
        align-items: stretch;
    }

    .ai-arch-container .tool-card {
        width: 100%;
        flex-direction: row;
        padding: 15px;
        gap: 15px;
    }

    .ai-arch-container #dynamic-preview {
        display: none !important;
    }
}

@media (max-width: 550px) {
    .ai-arch-container {
        padding: 20px 10px;
    }

    .ai-arch-container .layer-content,
    .ai-arch-container .layer-content-3 {
        grid-template-columns: 1fr;
        padding: 12px;
    }

    .ai-arch-container .span-2 {
        grid-column: span 1;
    }

    .ai-arch-container .layer-title {
        width: 36px;
        font-size: 11px;
    }

    .ai-arch-container .module {
        font-size: 13px;
        padding: 12px;
    }
}
</style>

<div class="ai-arch-container">
    <div class="arch-wrapper" id="container">
        <div class="main-layers">
            <div class="layer-section">
                <div class="layer-title">分析工具</div>
                <div class="layer-content">
                    <div class="module" data-title="msprof-analyze" data-desc="面向 AI 训练与推理场景的性能分析工具，具备性能比对、集群分析、专家建议等功能。">
                        msprof-analyze
                    </div>
                    <div class="module" data-title="msAgent" data-desc="专注于性能问题定位的Agent。">
                        msAgent
                    </div>
                </div>
            </div>

            <div class="layer-section">
                <div class="layer-title">性能监控</div>
                <div class="layer-content">
                    <div class="module span-2 flex-center" data-title="msMonitor" data-desc="面向昇腾集群场景的在线性能监控与动态采集工具。">
                        MindStudio Monitor
                    </div>
                </div>
            </div>

            <div class="layer-section">
                <div class="layer-title">AI框架</div>
                <div class="layer-content justify-content-around">
                    <div class="module" data-title="PyTorch Profiler" data-desc="基于PyTorch框架开发的昇腾软硬件性能调优工具。">PyTorch Profiler</div>
                    <div class="module" data-title="MindSpore Profiler" data-desc="基于昇思MindSpore框架开发的昇腾软硬件性能调优工具。">MindSpore Profiler</div>
                </div>
            </div>

            <div class="layer-section">
                <div class="layer-title">基础能力</div>
                <div class="layer-content layer-content-3">
                    <div class="module" data-title="msProf" data-desc="昇腾Profiling命令行工具，支持采集与解析 CANN 平台及昇腾 AI 处理器的软硬件性能数据。">msProf</div>
                    <div class="module" data-title="MSTX" data-desc="MindStudio Tools Extension Library，支持用户自定义打点。">MSTX</div>
                    <div class="module" data-title="MSPTI" data-desc="MindStudio Profiler Tools Interface，面向昇腾设备的 Profiling API 集合。">MSPTI</div>
                </div>
            </div>
        </div>

        <div class="tool-card" data-title="MindStudio Insight" data-desc="全流程可视化性能分析套件，支持 Timeline、算子清单及智能瓶颈定位。">
            MindStudio Insight
        </div>

        <div id="dynamic-preview">
            <div class="preview-h" id="pre-title"></div>
            <p class="preview-p" id="pre-desc"></p>
        </div>
    </div>
</div>

<script>
(function () {
    const DEFAULT_INTERVAL = 5200;

    function initHomeNews() {
        document.querySelectorAll('.home-news').forEach((news) => {
            if (news.dataset.initialized === 'true') {
                return;
            }

            const items = Array.from(news.querySelectorAll('.home-news__item'));
            if (items.length < 2) {
                return;
            }

            news.dataset.initialized = 'true';

            const interval = Math.max(2000, parseInt(news.dataset.interval, 10) || DEFAULT_INTERVAL);
            let index = items.findIndex((item) => item.classList.contains('is-active'));
            if (index < 0) {
                index = 0;
            }
            let timer = null;

            const setActive = (next) => {
                items[index].classList.remove('is-active');
                items[index].setAttribute('aria-hidden', 'true');
                items[index].setAttribute('inert', '');

                index = (next + items.length) % items.length;

                items[index].classList.add('is-active');
                items[index].removeAttribute('aria-hidden');
                items[index].removeAttribute('inert');
            };

            const stop = () => {
                if (timer) {
                    window.clearInterval(timer);
                    timer = null;
                }
            };

            const start = () => {
                if (timer) {
                    return;
                }
                timer = window.setInterval(() => {
                    // instant navigation 会替换页面节点，定时器需随之退出
                    if (!document.body.contains(news)) {
                        stop();
                        return;
                    }
                    setActive(index + 1);
                }, interval);
            };

            // 初始化：除当前条目外均隐藏，且不可聚焦/点击
            items.forEach((item, i) => {
                if (i !== index) {
                    item.setAttribute('aria-hidden', 'true');
                    item.setAttribute('inert', '');
                }
            });

            // 悬停或键盘聚焦时暂停轮播，便于阅读
            news.addEventListener('mouseenter', stop);
            news.addEventListener('mouseleave', start);
            news.addEventListener('focusin', stop);
            news.addEventListener('focusout', start);

            start();
        });
    }

    if (typeof document$ !== 'undefined' && typeof document$.subscribe === 'function') {
        document$.subscribe(initHomeNews);
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initHomeNews, { once: true });
    } else {
        initHomeNews();
    }
})();
</script>

<script>
(function () {
    const targetHrefMap = {
        'msprof-analyze': './msprof-analyze/',
        'MindStudio Insight': './msinsight/',
        'msAgent': './msagent/',
        'msMonitor': './msmonitor/',
        'PyTorch Profiler': './torch_npu_profiler/',
        'MindSpore Profiler': 'https://www.mindspore.cn/mindinsight/docs/zh-CN/r2.3/performance_profiling_ascend.html',
        'msProf': './msprof/',
        'MSTX': './torch_npu_profiler/source/advanced_features/mstx',
        'MSPTI': './mspti/'
    };

    function initToolchainMap() {
        const arch = document.querySelector('.ai-arch-container');
        if (!arch || arch.dataset.initialized === 'true') {
            return;
        }

        arch.dataset.initialized = 'true';

        const preview = arch.querySelector('#dynamic-preview');
        const pTitle = arch.querySelector('#pre-title');
        const pDesc = arch.querySelector('#pre-desc');
        const container = arch.querySelector('#container');
        const targets = arch.querySelectorAll('.module, .tool-card');

        if (!preview || !pTitle || !pDesc || !container || !targets.length) {
            return;
        }

        const hidePreview = () => {
            preview.classList.remove('active');
        };

        const showPreview = (target) => {
            if (window.innerWidth <= 850) {
                return;
            }

            pTitle.innerText = target.getAttribute('data-title') || '';
            pDesc.innerText = target.getAttribute('data-desc') || '';

            const rect = target.getBoundingClientRect();
            const containerRect = container.getBoundingClientRect();

            preview.style.top = (rect.top - containerRect.top) + 'px';
            preview.style.left = (rect.right - containerRect.left + 15) + 'px';
            preview.classList.add('active');
        };

        const navigateToTarget = (target) => {
            const title = target.getAttribute('data-title') || '';
            const href = targetHrefMap[title];
            if (!href) {
                return;
            }

            window.location.assign(href);
        };

        container.addEventListener('mouseleave', hidePreview);

        targets.forEach((target) => {
            target.setAttribute('role', 'link');
            target.setAttribute('tabindex', '0');

            target.addEventListener('mouseenter', () => showPreview(target));
            target.addEventListener('focus', () => showPreview(target));
            target.addEventListener('mouseleave', hidePreview);
            target.addEventListener('blur', hidePreview);
            target.addEventListener('click', () => navigateToTarget(target));
            target.addEventListener('keydown', (event) => {
                if (event.key === 'Enter' || event.key === ' ') {
                    event.preventDefault();
                    navigateToTarget(target);
                }
            });
        });
    }

    if (typeof document$ !== 'undefined' && typeof document$.subscribe === 'function') {
        document$.subscribe(initToolchainMap);
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initToolchainMap, { once: true });
    } else {
        initToolchainMap();
    }
})();
</script>
