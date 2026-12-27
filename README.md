# mindstudio-profiler-docs

MindStudio Profiling Tools 文档托管仓库。

线上站点：<https://mindstudio-profiler-docs.readthedocs.io/zh-cn/latest/>

这个仓库用于聚合 Ascend 性能工具相关文档，并通过 MkDocs 统一对外提供站点。当前主要聚合的子工具包括：

- `msprof`：性能数据采集、导出与基础解析
- `mspti`：Profiling C API / Python API 接入
- `msmonitor`：在线监控、动态采集与运行时观测
- `msprof-analyze`：基于 Profiling 数据的分析、对比与调优定位
- `msinsight`：性能数据可视化分析
- `msagent`：面向 Ascend NPU 场景的性能问题定位 Agent
- `torch_npu_profiler`：PyTorch / `torch_npu` 场景的框架侧 Profiling（文档直接维护在本仓库，非子模块）

站点还包含本仓库手写维护的总览、指南、Profiling Cases 等页面。

## 你要找什么

| 需求 | 入口 |
| --- | --- |
| 第一次使用或不知道从哪个工具开始 | [快速入门](readthedocs/docs/getting-started/index.md) |
| 选择采集工具、理解数据层级 | [性能调优工具全景](readthedocs/docs/overview/index.md) |
| 按问题类型查找分析方法 | [性能分析与调优指引](readthedocs/docs/guides/index.md) |
| 查看完整工具文档 | [站点导航配置](readthedocs/docs/.nav.yml) |
| 参与文档聚合或本地构建 | 继续阅读本文的“本地准备”和“本地构建” |

站点读者无需克隆本仓库。直接访问线上站点即可从[快速入门](https://mindstudio-profiler-docs.readthedocs.io/zh-cn/latest/getting-started/)开始。只有需要修改文档、验证构建或同步子模块时，才需要准备本地环境。

## 目录说明

```text
.
├── readthedocs/
│   ├── docs/                          # MkDocs 文档根目录
│   │   ├── <tool>/                    # 由子模块自动生成，勿手工修改（已被 .gitignore 忽略）
│   │   ├── whats-new/                 # 由脚本自动生成（已被 .gitignore 忽略）
│   │   └── getting-started|overview|guides|profiling-cases|torch_npu_profiler/  # 本仓库手写维护
│   ├── mkdocs.yml                     # MkDocs 配置（主题、i18n、插件、导航翻译）
│   ├── hooks.py                       # MkDocs 钩子：语言切换链接与英文页相对资源修正
│   ├── overrides/                     # 主题覆盖（关闭头部语言切换器）
│   ├── requirements.txt               # 文档依赖（范围约束）
│   ├── requirements.lock.txt          # 锁定版本，Read the Docs 实际安装此文件
│   └── scripts/
│       ├── build_docs.py              # 预构建：同步子工具文档、过滤、生成导航与首页
│       ├── fetch_release_notes.py     # 预构建：聚合 GitCode Releases 生成「新特性」页
│       ├── release_feature_docs.json  # 新特性条目 → 站内文档的「使用说明」映射表
│       └── release_notes_cache.json   # Releases 抓取失败时的回退缓存
├── .readthedocs.yaml                  # Read the Docs 构建配置
└── .gitmodules                        # 子模块配置
```

> 注意：`readthedocs/docs/` 下的工具目录与 `whats-new/` 都是构建期生成的，修改它们会在下次构建时被覆盖。
> 工具文档请到各自源码仓（`gitcode.com/Ascend/<tool>`）修改。

## 本地准备

建议使用 Python 3.10+，并在仓库内创建虚拟环境，避免影响系统 Python。

先拉取仓库和子模块：

```bash
git clone --recurse-submodules <repo-url>
cd mindstudio-profiler-docs
git submodule sync --recursive
git submodule update --init --recursive
python3 -m venv .venv
source .venv/bin/activate
```

安装文档依赖：

```bash
python -m pip install --upgrade pip
python -m pip install -r readthedocs/requirements.lock.txt
```

`requirements.txt` 只写范围约束，`requirements.lock.txt` 是锁定版本（Read the Docs 安装的就是它）。
调整依赖后需要重新生成锁定文件（需要先安装 [uv](https://docs.astral.sh/uv/)，例如 `python -m pip install uv`）：

```bash
uv pip compile readthedocs/requirements.txt --python .venv/bin/python -o readthedocs/requirements.lock.txt
```

如果需要同步各工具仓库的最新文档，再显式执行：

```bash
git submodule update --remote --recursive
```

该命令会更新子模块工作树，建议在单独分支中执行并检查差异。

## 本地启动服务

本地预览前需要先执行一次预构建脚本。这个脚本会：

- 从各子工具仓库同步文档（会对每个子模块执行一次 `git fetch`，因此需要能访问 gitcode.com）
- 过滤需要展示的目录与页面
- 生成工具导航与首页入口
- 重写部分站内链接
- 抓取各工具 Releases，生成「新特性」（whats-new）页面（抓取失败时回退到 `scripts/release_notes_cache.json`）

执行命令：

```bash
python3 readthedocs/scripts/build_docs.py
```

如果只想确认手写页面和配置是否可构建，也可以在不更新子模块的情况下直接运行上述脚本。默认本地模式在上游暂时不可达时会保留已有内容并输出警告。

然后启动本地服务：

```bash
mkdocs serve -f readthedocs/mkdocs.yml -a 127.0.0.1:8000
```

启动后浏览器访问：

```text
http://127.0.0.1:8000
```

如果 `8000` 端口已被占用，可以改成别的端口，例如：

```bash
mkdocs serve -f readthedocs/mkdocs.yml -a 127.0.0.1:8001
```

## 本地构建

如果只想检查能否成功构建静态站点，可以执行：

```bash
python3 readthedocs/scripts/build_docs.py
mkdocs build -f readthedocs/mkdocs.yml
```

> 构建结束时会输出 2 条 `mkdocs-static-i18n` 关于 `navigation.instant` 的兼容性提示。
> 这是已知的预期提示，不影响站点功能，因此不要加 `--strict`（加 `--strict` 会以非零状态退出）。

构建产物默认输出到：

```text
readthedocs/site/
```

## 与 RTD 的一致性

Read the Docs 上的构建流程定义在 [.readthedocs.yaml](.readthedocs.yaml)，主要步骤是：

1. 同步并更新子模块
2. 执行 `python readthedocs/scripts/build_docs.py --strict-sync`（脚本会重试拉取各子模块的 `origin/master`，导出最新文档并生成本站页面）
3. 使用 `readthedocs/mkdocs.yml` 构建站点

Read the Docs 使用严格同步模式，任何工具文档未能完成同步都会终止本次发布，避免静默发布旧内容。上游导出采用临时目录完成后再替换现有文档，拉取失败不会破坏上一份可用内容。GitHub Actions 每天 00:00（北京时间）触发一次 RTD webhook，并等待与当前仓库提交一致的构建完成后才报告成功。也可以在 Actions 页面手动运行 `Refresh Read the Docs`。

本地调试时，建议尽量复用同样的顺序。需要模拟 CI 的严格行为时运行：

```bash
python3 readthedocs/scripts/build_docs.py --strict-sync
mkdocs build -f readthedocs/mkdocs.yml
```

## 常见问题

### 1. `mkdocs serve` 提示 `Address already in use`

说明默认端口被占用了。可以：

- 结束占用 `8000` 端口的进程
- 或者直接换端口启动，例如 `8001`

### 2. 构建时出现锚点告警

例如：

- `contains a link '#xxx', but there is no such anchor on this page`
- `does not contain an anchor '#xxx'`

这类通常是文档内部链接与标题锚点不一致导致的，不一定会阻塞站点启动，但建议逐步修复。

### 3. 为什么修改了脚本但页面没变化

因为导航和聚合内容不是纯手写的，很多页面是在预构建阶段生成的。修改脚本后需要重新执行：

```bash
python3 readthedocs/scripts/build_docs.py
```

再运行 `mkdocs serve` 或 `mkdocs build`。

预构建会整体重写 `readthedocs/docs/`。如果 `mkdocs serve` 已经在运行，建议停止并重新启动，避免 serve 进程继续使用旧的目录索引而出现 404 或旧内容。
