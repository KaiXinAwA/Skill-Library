---
name: skill-router
description: 任务开始前先查这张表：这段活该调哪个 skill、什么时候不该调；新 skill 入库前也走这里的闸门。用于"该用哪个 skill""这件事走哪条路"类问题，以及任何多 skill 可能重叠的写作/科研任务。它只做分派与准入判断，不写内容、不改文本、不写代码。
---

# Skill Router（调度 skill）

## 它是什么

库里 skill 变多以后，最大的浪费不是不会用，而是**选错或叠用**：同一段文字被三个"去 AI 味"轮流改，最后连原意都变了。这个 skill 干两件事：

1. **分派**：任务来时指出**一个**该调的 skill，以及明确写出不该用谁（下表）
2. **准入**：新 skill 想进库，先过 `references/skill-admission.md` 的五问 + 冲突四查

它自己**不干活**：不改写文本、不写代码、不画图。调度者干活就变成第二份重复劳动（对应卡片《如何搭建与维护 AI 工作流》：调度 skill 只管分派；写与审要在不同上下文，否则灯下黑）。

## 先问三句，再决定调不调

1. 这活模型现在自己就能做好吗？能，就不调 skill（《卸载 80% 的 skill》：为补模型短板写的补丁型 skill 现在多半是绑手）
2. 库里有没有一个 skill 的**边界描述**正好覆盖这段？有才调，别拿一个近似顶
3. 有两个以上都沾边时，按「语言 → 文体 → 力度」三轴排序，选最窄的那一个，**不叠加**

## 映射表

| 任务 | 首选 | 别用 / 备选 |
|---|---|---|
| 英文论文、基金申请的文字打磨 | `academic-humanizer` | 中文不归它管 |
| 中/英论文的叙事取舍（不示弱、不写实验流水账、不替审稿人攻击自己） | `anti-defensive-writing`（英文用同目录的 `-en`） | 它不是词表工具，别拿它去"去 AI 词" |
| 中文通用文稿去 AI 腔（空话、重复、模板句） | `humanizer-zh` | 英文别用；也别指望它降检测率 |
| 英文散文、博客、内容稿去 AI 词 | 内置 `doubao-human-signal` | `stop-slop` 已归档（2026-11-29），中文无效 |
| 中文论文精读、要做可核对的阅读笔记 | `paper-reading-zh` | 要 deck 时才用 `paper-craft-skills\paper-deck` |
| 论文配图、期刊级图表 | `scipilot-figure-skill` | 必须自己核一遍数据：作者自审翻过车（方法名画错、空图没查出） |
| 参考文献真伪、题录与文内对应 | `doubao-reference-audit` | 不要再装 bib 小包，功能被它覆盖 |
| 投稿前审稿视角诊断 | `paper-review-assistant` | 要"红队 + 主编"模拟时用 `Meet-Reviewer-2` |
| 摸清一个学术方向、选题依据 | `doubao-academic-researcher` | 红榜里的 `arc` 在 GitHub 已 404，别照名字去找 |
| FYP 报告写作与维护（Ch1–Ch5、引文、格式） | `fyp-report-workflow` | 它管流程，文字打磨仍走上面两个 humanizer |
| AI 写完代码的**验收**（宣布完成前） | `code-acceptance` | 八步 + 交付三行，别交给审查 skill 代做 |
| 已提交代码的**审查**（diff 两轴：规范 vs 需求） | `code-review` | 另两个 vendor（`open-code-review` 需 `ocr` CLI、`gstack-review` 绑 gstack 安装）已归档，装上也跑不动 |
| 科研数值/统计计算 | `codex-claude-academic-skills\scientific-toolkit-skill` | 只留这一个域工具包，其余 22 个同包 references 是它的查找表 |
| 抖音链接 → 知识卡片 | `douyin-knowledge-pipeline` | 长视频走只取音频通道 |
| Obsidian vault 里的 md / Bases / Canvas / 网页剪藏 / CLI | `obsidian-skills` | 只管怎么写对格式；文字打磨走 humanizer 族，报告走 fyp-report-workflow |
| 技能库自身维护（改 skill、查镜像） | 本 skill + `check_mirrors.ps1` | 别手改镜像 |
| Agent 项目要不要算做完 / 该不该为它新开 skill | 本 skill 的 `references/agent-project-rubric.md` | 六标准缺三条以上先补工程，别加 skill |
| "一个 skill 把检索+精读+写作+画图全干" | 拆开走上面四行 | 聚合大库（5.7 万星那种）单个水平看命，不进库 |
**设计槽的分界（四个以上都沾边时按这张表，不叠加）**

| 任务 | 首选 | 别用 / 备选 |
|---|---|---|
| 界面长什么样：视觉方向、字体、版式、避免模板感 | `frontend-design` | 它不是风格预设；只要具体风格才用 `visual-style` |
| 点名某种视觉风格套上去（brutalist / glassmorphism 等） | `visual-style` | 只套风格，不做方向决策 |
| Apple 式手感、动效卡顿、评审别人写的动画 | `emil-design-engineering` | 一次只读一份 reference；它不写 GSAP 代码 |
| 用 GSAP 写动画 / ScrollTrigger / React 集成 | `gsap-skills` | 先读 quickref 再读单份；不决定视觉方向 |
| 中文交付物设计（原型 / PPT / 信息图 / 宣传图） | `huashu-design` | 强制先出三个方向；生产级 Web App 不归它 |
| 视频音频剪辑、字幕、响度、平台导出 | `ffmpeg-skill` | 需本机 ffmpeg 6.1+；不做创意脚本与拍摄 |
| 论文图或整篇论文 → 可编辑 PPT | `norman-paper-ppt` | 引擎在 `C:\KaiXin\tools\norman\`；Fast mode 必须关 |

## 使用纪律

1. **一次只调一个执行型 skill**；需要审核就另起一个上下文调审核型（避免灯下黑）
2. 调完记一行：任务 / 用了谁 / 结果落哪。攒够一个月，没被用到的 skill 就是下一轮归档候选
3. 表里没有的任务，先按第一句判断"模型自己能不能做"，判断不了再来问，别硬套一个近似的
4. 这张表是**唯一入口**：新增 skill 必须在这里加一行（含"别用"条件），加不了就不该进库
5. **入库闸门**：任何新 skill 先读 `references/skill-admission.md`——五问（任务锚点 / 模型做不到吗 / 边界唯一吗 / 有证据吗 / 不用会怎样）+ 冲突四查（同槽 / 上下游 / 依赖 / 行为），结论与登记字段写进 md 才算入库

## 来源

- `references/skill-admission.md`（入库流程，从卡片抄来的机制）
- 卡片 `03-knowledge\cards\methods\dy_如何搭建与维护AI工作流_knowledge.md`（调度 skill + state/log + 子智能体）
- 卡片 `03-knowledge\cards\lessons\dy_AI越强你越在瞎努力卸载80%的skill把_knowledge.md`（卸载补丁型 skill）
- 卡片 `03-knowledge\cards\concepts\2026-11-25_concepts_意图债务与编排税.md`（多开会话不解决审查瓶颈）
- `references/agent-project-rubric.md`（六标准 + 四能力 + 文档治理结构，从三张卡片压成）