# 上游记录

- 上游仓库：https://github.com/Gabberflast/academic-pptx-skill
- 许可：MIT（仓库内 `LICENSE`，Copyright (c) 2026 Gabberflast）
- 抓取方式：`git clone --depth 1`，2026-12-26
- 星标：1,943

## 取了哪些文件

| 文件 | 处理 |
|---|---|
| `SKILL.md` | 改了五处，见下 |
| `content_guidelines.md` | 原文照搬 |
| `slide_patterns.md` | 原文照搬 |
| `LICENSE` | 原文照搬 |
| `README.md` | 原文照搬，仅作来源说明 |

## 没取的文件

- `Academic_Presentation_Best_Practices_DH_built_with_Claude_2_2026.pdf`（194 KB）：仓库级 assets，按 admission 第五节不进库。需要时从上游直接读。

## 改动的五处

1. frontmatter `license` 由 `Proprietary. LICENSE.txt has complete terms` 改为 `MIT`。上游把许可写错了，盘上只有 MIT `LICENSE`，没有 `LICENSE.txt`。
2. frontmatter `description` 由 801 字符全英文压到约 240 字符中文，补中文触发词（答辩 PPT、学术汇报、会议 slides）。原描述末尾那句"再去读 pptx SKILL.md"删掉，避免路由期制造二次跳转。
3. Quick Reference 表里指向 `pptxgenjs.md` 与 `editing.md` 的两行删掉。这两份文件在官方 pptx skill 的新版里已不存在（现为 python-pptx 加 scripts 架构），本地四份 pptx 副本都没有，照原表去找必然落空。改为指向本库的 `ppt`（飞书幻灯片，默认交付）与 `pptx`（原生 .pptx）。
4. Step 4 的三道 QA 加了本机实测状态：`markitdown`、`soffice`、`pdftoppm` 都没装，缺件时不许报"已做视觉 QA"。
5. 新增 `Boundary` 一节，写清与 `huashu-design`、`norman-paper-ppt` 的边界，避免同槽。

## 已知上游缺陷（保留在原文里，未改）

- `slide_patterns.md` 里的代码示例是 PptxGenJS 语法。本机没有 `pptxgenjs`，该文件只能当版式与字号的参考，代码不能直接跑。
- 上游的 Step 1 判型、Step 2 大纲与 ghost deck 测试、Step 3 设计规范都可以直接用；Step 4 的自动化部分依赖外部工具，本机未装。

## 退役条件

出现同时满足下面三条的中文或中英双语学术演示技能时退役：有行动式标题与 ghost deck 测试、有学术设计底线、且能在本机跑通至少一项自动化 QA。
