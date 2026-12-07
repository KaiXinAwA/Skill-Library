---
name: obsidian-skills
description: Obsidian 笔记体系七件套（官方）。要在 Obsidian vault 里写改 Markdown（wikilink / embed / callout / properties）、建 Bases 数据库视图、画 Canvas 白板、网页剪藏转干净 Markdown、或用 CLI / Headless 批量操作 vault 时使用。不替代 Obsidian 本体与同步服务，也不改本库 03-knowledge 的卡片口径。
metadata:
  source: "https://github.com/obsidianmd/obsidian-skills"
  upstream_stars: 54877
  fetched: "2026-11-29"
  vendored: "7 of 7 skills"
---

# Obsidian 七件套（官方）

来源 obsidianmd/obsidian-skills（54.9k★，Obsidian 官方）。这份是按 Richard 的用法收的：**手机 / 平板只读，电脑改**，所以重点在"写对 md、建对视图、别把库写坏"，不在花式自动化。

| 任务 | 读 |
|---|---|
| 在 vault 里写/改 Markdown：wikilink、embed、callout、properties、frontmatter | references\obsidian-markdown\SKILL.md（配 references\obsidian-markdown\references\ 三份） |
| Bases 视图：筛选、公式、汇总（.base） | references\obsidian-bases\SKILL.md（配 FUNCTIONS_REFERENCE.md） |
| Canvas 白板 / 脑图 / 流程图（.canvas） | references\json-canvas\SKILL.md（配 EXAMPLES.md） |
| 网页 → 干净 Markdown（剪藏进库） | references\defuddle\SKILL.md |
| 模板 + JSON/CSV → 批量生成笔记 | references\knap\SKILL.md |
| 用 Obsidian CLI 批量读/建/搜 vault、插件与主题开发 | references\obsidian-cli\SKILL.md |
| 无桌面端同步/发布 vault（Obsidian Sync / Publish） | references\obsidian-headless\SKILL.md |

纪律：

1. 一次只读一份，按任务选。
2. 本库 `03-knowledge\cards` 是自动写入、只读不手改；要动它先问。
3. `obsidian-cli` 与 `obsidian-headless` 依赖 Obsidian 账号或本地服务，没装就先问，不要假装能跑。
4. 它管"怎么写"，不管"写什么"：文字打磨走 humanizer 族，报告走 fyp-report-workflow。