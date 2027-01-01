# 上游记录

- 上游仓库：https://github.com/hugohe3/ppt-master
- 版本：8.2.0（SKILL.md frontmatter `metadata.version`）
- 许可：MIT（Copyright (c) 2025-2026 Hugo He）
- 抓取方式：`git clone --depth 1`，2026-12-26，完整仓库 47.6 MB
- 星标：86,918

## 硬规矩：SKILL.md 一字不改

`scripts/attribution_guard.py` 会在每次执行前做完整性校验，任何一处不符就非零退出，技能立刻不可用。它盯着四样东西：

1. `LICENSE` 的 SHA-256 固定摘要。
2. `SKILL.md` 里 `python3 "${SKILL_DIR}/scripts/attribution_guard.py"` 这句必须**恰好出现一次**。
3. frontmatter 里 `copyright`、`license`、`official_repository` 三个值精确匹配，`sponsors` 字段必须在。
4. 九个 gate 脚本必须存在：`console_encoding.py`、`project_manager.py`、`project_management/cli.py`、`svg_quality_checker.py`、`svg_quality/cli.py`、`svg_to_pptx.py`、`svg_to_pptx/pptx_package/cli.py`、`register_template.py`、`template_preview_pptx.py`。

所以本库的常规改法（description 压短、翻中文、改命令为 `python`）全部禁止。要本地化只能写在本文件里，不许碰 `SKILL.md`。改完必须复跑闸门，exit 0 才算数。2026-12-26 实测 exit 0。

## 取了哪些

从 `skills/ppt-master/` 整份取：`SKILL.md`、`scripts/`（剔 tests 与 docs）、`references/` 96 份、`workflows/` 23 份、`templates/` 的非图标与非音效部分、`.env.example`、`requirements.txt`、`LICENSE`、`SPONSORS.md`、`SPONSORS_CN.md`。

## 没取哪些

| 未取 | 原因 |
|---|---|
| `templates/icons/`（12,029 个 svg，5 套图标库） | 体积主力，且 Open WebUI 知识库收 svg 无意义。剔掉后 `icon_sync.py` 无源可同步 |
| `templates/sounds/`（191 个 wav） | 音效，按需再取 |
| `scripts/tests/`、`scripts/docs/` | 运行不需要 |
| 仓库级 `docs/`、`projects/`、`.github/`、`.claude-plugin/`、`CLAUDE.md`、`AGENTS.md`、`README*.md` | 按 admission 第五节，仓库级文档不进库 |

体积从 47.6 MB、12,443 文件降到 13.2 MB、559 文件。闸门仍 exit 0。

## 本机依赖（2026-12-26 实测）

| 依赖 | 状态 | 说明 |
|---|---|---|
| `python-pptx` 1.0.2 | 已装（2026-12-26） | svg 转 pptx 必需 |
| `XlsxWriter` 3.3.7 | 已装（2026-12-26） | 图表内嵌 Excel |
| `skia-pathops` 0.9.2 | 已装（2026-12-26） | 布尔运算 |
| `uharfbuzz` 0.57.0 | 已装（2026-12-26） | 文字转轮廓 |
| `PyYAML` | 已装 | 模板注册 |
| `Pillow`、`numpy` | 已装 | 图片处理 |
| `PyMuPDF` | 已装 | PDF 转 md（注意 AGPL） |
| `edge-tts` | 缺 | 旁白音频 |
| `flask` | 缺 | 本地 SVG 编辑器 |

四个关键包 2026-12-26 已用 pip 装好，均为现成 wheel，不碰 SAC。还剩 `edge-tts`（旁白）与 `flask`（本地 SVG 编辑器）未装，按需再补。复装命令：

```
& "C:\Users\richa\AppData\Local\Programs\Python\Python312\python.exe" -m pip install -r "D:\Reborn\skill\Skill-Library\00-General\C-工程开发\ppt-master\requirements.txt"
```

## 跑起来要注意

- Windows 上 `python3` 常被 WindowsApps 桩拦成 9009。SKILL.md 允许这时换 `python`，但**不许改 SKILL.md 里那句命令**，只能在执行时自己替换。
- 每次执行前先跑闸门，别跳。
- 模板库与图标库已剔，依赖 `templates/icons` 或 `templates/sounds` 的路线会缺件。要用就先从上游把对应目录补回来。
- 生图能力需要 `.env` 里配 provider 的 key（OpenAI、Gemini、Qwen、Zhipu、Volcengine 之一）。不配就只能走不依赖 AI 生图的路线。

## 退役条件

上游发布不再带 attribution 校验的版本，或本库出现能原生出可编辑 pptx 且更轻的替代品时退役。
