---
name: skill-router
description: 任务开始前先查这张表：这段活该调哪个 skill、什么时候不该调；新 skill 入库前也走这里的闸门。用于"该用哪个 skill""这件事走哪条路"类问题，覆盖论文、课程作业、报告、案例分析、项目交付等任何多 skill 可能重叠的写作或开发任务。它只做分派与准入判断，不写内容、不改文本、不写代码。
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
| 英文论文、基金申请、英文课程报告的文字打磨 | `academic-humanizer` | 中文文稿不归它管 |
| 中/英论文、课程报告、案例分析的叙事取舍（不示弱、不写流水账、不替评审攻击自己） | `anti-defensive-writing`（英文用同目录的 `-en`） | 它不是词表工具，别拿它去"去 AI 词" |
| 中文通用文稿、课程报告、案例分析去 AI 腔（空话、重复、模板句） | `humanizer-zh` | 英文别用；也别指望它降检测率 |
| 英文散文、博客、内容稿去 AI 词 | 内置 `doubao-human-signal` | `stop-slop` 已归档（2026-11-29），中文无效 |
| 中文论文精读、要做可核对的阅读笔记 | `paper-reading-zh` | 要 deck 时才用 `paper-craft-skills\paper-deck` |
| 论文配图、期刊级图表 | `scipilot-figure-skill` | 必须自己核一遍数据：作者自审翻过车（方法名画错、空图没查出） |
| 参考文献真伪、题录与文内对应 | `doubao-reference-audit` | 不要再装 bib 小包，功能被它覆盖 |
| 投稿前审稿视角诊断 | `paper-review-assistant` | 要"红队 + 主编"模拟时用 `Meet-Reviewer-2` |
| 摸清一个学术方向、选题依据 | `doubao-academic-researcher` | 红榜里的 `arc` 在 GitHub 已 404，别照名字去找 |
| FYP 报告写作与维护（Ch1–Ch5、引文、格式） | `fyp-report-workflow` | 它管流程，文字打磨仍走上面两个 humanizer；其他课程作业与项目不调这个技能 |
| 已成稿的章节被判 AI 味重，要按本人水平重写并留下改前改后记录 | `humanize-report-workflow` | 管过程不管结果：从零写作、结构、引文核验、检测器指标都不归它；单段词层打磨仍走 humanizer 族，别叠加 |
| 授课型课程作业要按讲师 Rubric 找扣分点、按档改稿再看改了多少 | `kaixin-rubric-grader` | 只管课程作业的自评与改稿；FYP1 走 `fyp-report-workflow`，去 AI 腔走 humanizer 族，引文核验与翻译不归它 |
| 课程作业文稿（小组/个人报告、案例分析、商业计划书、问卷与调研分析、实验或技术报告、答辩陈述） | 先按语言选 humanizer 族：英文 `academic-humanizer`，叙事取舍 `anti-defensive-writing`，中文 `humanizer-zh` | 别把降检测率当目标；FYP 五章流程不走这一行 |
| 作业里的代码、移动应用原型、脚本与演示工程 | `code-acceptance` 八步验收；项目失控再 `project-rescue` | 一次性探查脚本可跳性能与回滚两步 |
| 课程 PPT、答辩演示、图文汇报 | 内容与论证走 `academic-pptx`；要原生可编辑 .pptx 走 `ppt-master`；论文图转 PPT 用 `norman-paper-ppt`；中文交付物设计用 `huashu-design`；出稿前读 `references/card-sources.md` 第四节 | 纯口播稿不走设计类；`ppt-master` 的 SKILL.md 不许改 |
| CV、求职材料 | 无专用槽，走 humanizer 族润色；方向判断只参考就业卡片 | 不把职业信息当结论 |
| AI 写完代码的**验收**（宣布完成前） | `code-acceptance` | 八步 + 交付三行，别交给审查 skill 代做 |
| 已提交代码的**审查**（diff 两轴：规范 vs 需求） | `code-review` | 另两个 vendor（`open-code-review` 需 `ocr` CLI、`gstack-review` 绑 gstack 安装）已归档，装上也跑不动 |
| 科研数值/统计计算 | `codex-claude-academic-skills\scientific-toolkit-skill` | 只留这一个域工具包，其余 22 个同包 references 是它的查找表 |
| 抖音链接 → 知识卡片 | `douyin-knowledge-pipeline` | 长视频走只取音频通道 |
| Obsidian vault 里的 md / Bases / Canvas / 网页剪藏 / CLI | `obsidian-skills` | 只管怎么写对格式；文字打磨走 humanizer 族，报告走 fyp-report-workflow |
| 技能库自身维护（改 skill、查镜像） | 本 skill + `check_mirrors.ps1` | 别手改镜像 |
| 提交前查隐私、判断能不能推到公开仓库 | `publish-guard` | 只判定不改写；要装钩子才用 `-Install` |
| 卡片库整理（去重 / 改名 / 镜像 / 索引重建） | `card-library-ops` | 抓取与成卡走 `douyin-knowledge-pipeline`，它不改卡正文 |
| AI 项目失控（跑偏、臃肿、bug 反复、不敢上线） | `project-rescue` | 按症状取十二条之一；一次只做一条，必须贴输出 |
| 提交前想查漏洞、密钥、依赖风险 | `security-scan` | 本机走 bandit 加 pip-audit，路径 `D:\AI\security-scan\.venv`；safe-anything 被 WDAC 拦住且无法放行，不再重试 |
| 嫌回答啰唆、要结论先行、省 token | `output-style` | ADHD 十条为主骨；`caveman` 与 `ponytail` 已于 2026-12-15 停用，归档在 `03-Archive\doubao-runtime-disabled`，别再调 |
| 会话收尾、换模型接力 | `handoff` | 只写五节，不堆历史；跨会话入口最终是 `00-meta\handoff.md` |
| 长程派活前，把模糊想法落成带验收、禁区和反作弊的目标书 | `leader` | 它只写书不执行；方案质询走 `grilling`，退出交接走 `handoff`，事后验收走 `code-acceptance` |
| 录屏 / 录音 / 讲座转逐字稿与笔记 | `lecture-to-notes` | 实时录音走 `doubao-record`；论文正文不归它 |
| 本机模型、端口、显存、服务开关 | `local-ai-manager` | 改完要同步状态表，别只报"已启动" |
| 查某个 skill 目录是不是半死（缺 SKILL.md、壳在下一层） | `skillspector` | 只查不改，修还是走本 skill 的准入 |
| Agent 项目要不要算做完 / 该不该为它新开 skill | 本 skill 的 `references/agent-project-rubric.md` | 六标准缺三条以上先补工程，别加 skill |
| "一个 skill 把检索+精读+写作+画图全干" | 拆开走上面四行 | 聚合大库（5.7 万星那种）单个水平看命，不进库 |
| 代码库整体结构、跨文件关系、改动影响面（要图谱，不要逐文件翻） | `graphify` | 先装 `pip install graphifyy` 才有引擎；三个文件的小活直接读，别为它建图 |
| 架构图、流程图、时序图、数据流图，要能点开操作的 HTML | `archify` | 要静态期刊级图走 `diagram-design`；仪表盘不做 |
| 五十四种成品图型（Sankey、Wardley、鱼骨、甘特、箱线） | `diagram-design` | 要交互讲解页走 `archify`；它只画图不写解释 |
| 前端界面设计审查、AI 味界面诊断、按 P0 到 P3 排修复顺序 | `impeccable` | 视觉方向决策仍归 `frontend-design`；后端问题不归它 |
| 写前端页面、组件、交互、动效、弹窗、导航 | `doubao-coding-develop-frontend-features`，动手前读 `references/card-sources.md` 第一节 | 视觉方向决策走 `frontend-design`；只审不改走 `impeccable` |
| 做管理后台、筛选器、看板、数据列表 | `doubao-coding-develop-frontend-features`，先读 `references/card-sources.md` 第二节 | 后端接口与权限归后端支 |
| 用户说卡、掉帧、首屏慢 | `doubao-coding-optimize-performance`，先读 `references/card-sources.md` 第三节的四问法 | 没有可测指标就别进性能活 |
| 一本书或一堆文档 → 按需加载的技能包（分章正文加术语表） | `book-to-skill` | 音视频转写走 `lecture-to-notes`；它不替你对书下结论 |
| 改现有代码库、加功能、写测试、提性能、发布前验收，且改动超过三个文件 | `coding-workflow` 排工序，每段再调具体 skill；收尾那一步仍是 `code-acceptance` | 单点改动、有明确报错、补错别字都不进这条线；选族仍归本表 |
| 画架构、流程、时序、状态、ER 图，或把一段代码结构变成图 | `diagram-workflow` 排工序，每段再调具体 skill；要能改的交付走 `code-to-diagram` | 配图级插图、两三步线性流程不进这条线；单张静态图直接用 `diagram-design` |
| 交付物要能被别人用 draw.io 打开再改出 `.drawio` | `code-to-diagram` | 要能点开逐层看走 `archify`；只要好看走 `diagram-design` |
| 图要嵌进 Markdown、PR、Obsidian 笔记 | 直接写 Mermaid 代码块 | 本机不装本地 Mermaid 渲染器；真要 PNG 才谈 `diagramsmith` |
| 做好的页面要让别人打开、链接发出去对方打不开 | `kaixin-deploy-workflow` 排工序，具体平台执行交给 `edgeone-pages` | 从零建应用走 `doubao-app-builder`；只出页面走 `html`；本地预览不进这条线 |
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
| 答辩、会议、seminar 的学术 deck，要先定论证与版式底线 | `academic-pptx` | 只出规范不生成文件；中文宣传与课程展示走 `huashu-design` |
| 要一份原生可编辑 .pptx（能套模板、加旁白、出动画） | `ppt-master` | SKILL.md 一字不许改；模板与图标库已剔，缺件时别假装能跑 |

## 降级候选（2026-12-13，待执行）

判据：skill 只该装"模型不知道的事"（本机路径、私有状态、验收标准、我的约定）。只装"怎么写更好"的，应该变成规则或模板。

| skill | 为什么不该独占一槽 | 去处 |
|---|---|---|
| `assignment-translator` | 只有脚本没有 SKILL.md，本质是工具 | 用法写进 `01-study\AGENTS.md` 一行 |
| `grilling` / `grill-with-docs` | 质询是模型原生会做的，稀缺的是"何时强制" | 抽成触发器，本体归档 |
| `prototype` | 原型成本已低，值钱的是"用完就删" | 纪律进 `habits.md` |
| `writing-for-agents` | 内容是写文档的口径，属规则 | 并入根 `AGENTS.md` 指针区 |
| `domain-modeling` | 方法模型自带，只有 GLOSSARY 格式不可替代 | 留模板 |
| `filee` | 外部 CLI 封装，先确认这台机器还在用 | 三个月零调用进 `99-cold` |


状态（2026-12-13）：六项已在各自 `SKILL.md` 顶部标「状态」块，未物理移动；`assignment-translator` 的用法记在 `01-study\AGENTS.md`。

执行前置：删或归档都要先问，且四处镜像与三份 `marketplace.json` 同步。

**新 skill 入库前先答一句**：这件事不写 skill，模型自己做会差在哪？答不出来就是规则或模板，不是 skill。

## 使用纪律

1. **一次只调一个执行型 skill**；需要审核就另起一个上下文调审核型（避免灯下黑）
2. 调完记一行：任务 / 用了谁 / 结果落哪。攒够一个月，没被用到的 skill 就是下一轮归档候选
3. 表里没有的任务，先按第一句判断"模型自己能不能做"，判断不了再来问，别硬套一个近似的
4. 这张表是**唯一入口**：新增 skill 必须在这里加一行（含"别用"条件），加不了就不该进库
5. **入库闸门**：任何新 skill 先读 `references/skill-admission.md`——五问（任务锚点 / 模型做不到吗 / 边界唯一吗 / 有证据吗 / 不用会怎样）+ 冲突四查（同槽 / 上下游 / 依赖 / 行为），结论与登记字段写进 md 才算入库
6. **质量自查**：写完先过 `references/skill-quality.md` 第一部分六条（尤其说明写虚、什么都往里写两条）；装好了叫不动，过第二部分六项排查表，从任务范围往下查，查到哪项改哪项
7. **先看卡片再动手**：命中前端界面、后台界面、卡顿、PPT、知识库、项目阶段这六类时，先读 `references/card-sources.md` 对应一节，看有没有现成方法可抄。卡片只提供做法，不改变本节选的 skill
8. **没读过不算用过**：在回复里说"用了某个 skill"，必须真的读过它的 SKILL.md 正文。只看过目录名、只凭描述猜它大概干什么，不能说用过

## 来源

- `references/skill-admission.md`（入库流程，从卡片抄来的机制）
- 卡片 `03-knowledge\cards\methods\dy_如何搭建与维护AI工作流_knowledge.md`（调度 skill + state/log + 子智能体）
- 卡片 `03-knowledge\cards\lessons\dy_AI越强你越在瞎努力：卸载80的skill把注意力放回差异化_knowledge.md`（卸载补丁型 skill）
- 卡片 `03-knowledge\cards\concepts\2026-11-25_concepts_意图债务与编排税.md`（多开会话不解决审查瓶颈）
- `references/agent-project-rubric.md`（六标准 + 四能力 + 文档治理结构，从三张卡片压成）
- `references/skill-quality.md`（写的六个错误 + 不生效的六项排查，来自第九批两张卡）
- `references/card-sources.md`（六类动手前参考：前端交互、后台界面、性能、PPT、知识库、项目阶段，2026-12-30 建）

## 契约（2026-12-13）

槽位：调度与准入（任务开始前、新 skill 入库前）
输入：任务描述，或一份新 skill 提案
交付：一个首选 skill 与明确的别用条件；新 skill 的五问四查结论
验收：表内命中且不叠加、一句话能说清、加不了行就不该进库
