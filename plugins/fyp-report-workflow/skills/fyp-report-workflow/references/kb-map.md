# 资料地图

写任何一章之前，先按本表确认"这个问题该读哪个文件"。读不到就从别处找，不用记忆补。

## 1. 资料位置

### 1.1 `fyp-writing-guide\`（FYP 专属，优先级最高）

位置：`D:\Reborn\01-study\fyp1\fyp-writing-guide`（2026-11-13 从 `02-FYP` 迁到 03-knowledge，2026-11-15 迁入 `fyp1`；2026-11-16 与 `Administration` 重复的 handbook、briefing 只保留后者；Ch2 deck 只在本目录，按上表读取）。

| 文件 | 回答什么问题 |
|---|---|
| `Administration\Handbook_Template_Forms\HANDBOOK OF BCS FYP Sem Sept 26_27_v11.docx (1).pdf` | 报告结构、章节职责、格式规范、评分与流程。第 8 章讲报告组织，8.3.2 为 FYP1 结构，8.4.12 为 FYP2 结构，第 9 章讲正文内容与标准规则 |
| `Administration\Handbook_Template_Forms\FYP Briefing SE2627 (2).pdf` | 项目定位、里程碑、交付节奏 |
| `Chapter 1_introduction (1).pdf` | 第一章的教学期望与写法 |
| `fyp-writing-guide\Chapter 2_Literature Review_MrDanielTan.pptx` | 第二章的教学期望：技术背景，到相关系统对比，到方法论框架 |
| `Chapter 3_Research Methodology_DrTanalachimi.pdf` | 第三章的教学期望：研究哲学（positivism、pragmatism）、演绎与归纳、定量与定性与混合方法、抽样、数据收集、描述统计、效度与信度、伦理、章节结构 |
| `Getting & Writing Preliminary Results for FYP1 (Marcella).pdf` | 第四章「初步结果」写什么、怎么组织：结果先行、图表呈现、过程与结果分开 |
| `How to Write a Research Methodology.pdf` | 方法论章节的通用写法，与 Ch3 讲义互补 |
| `Practical Exercise_RM.pdf` | 方法论课堂练习框架与术语口径 |

### 1.2 `01-study\university\y3s1`（学术惯例与课程语言；2026-11-13 迁入）

路径前缀 `D:\Reborn\01-study\university\y3s1`。

| 课程文件夹 | 提供什么 |
|---|---|
| `CSS3163_SYSTEM-ANALYSIS` | SDLC 各阶段、方法论与项目管理、需求发现、需求规格。写第三章的 SDLC 部分与第四章的系统实现描述时用 |
| `CSS3453_IT-PROJECT-MANAGEMENT` | 项目概念化、项目章程与基线计划。写第五章 Gantt 与计划说明时用 |
| `CSS3153_SYSTEMS-FUNDAMENTALS` | 计算机系统与架构语言，用于技术描述的措辞一致性 |
| `CSS3344_MOBILE-APP-DEV` | 移动平台与架构、界面设计，参考其技术描述层次 |
| `MPU3212_ENTREPRENEURSHIP` | 与本项目无关，除需要课程横向引用外不必读 |

## 2. 官方文件：`D:\Reborn\01-study\fyp1\Administration\Handbook_Template_Forms`

| 文件 | 回答什么问题 |
|---|---|
| `HANDBOOK OF BCS FYP Sem Sept 26_27_v11.docx (1).pdf` | 与知识库同名文件的同一份，作为格式与结构的最终依据 |
| `FYP Template_V5.docx` | 官方排版模板，给出章节样式（`UTS-CHAPTER`、`UTS-CHAPTER-SUB1` 等）、表格与图示例、参考文献样式、附录样式。第三章在其骨架中为 Introduction、Chosen Methodology、Stage 1 至 Stage 3、Summary |
| `Milestones Verification Form (FYP I)_SEPT2627.docx` | 里程碑定义，M8 初步实现、M9 初步结果、M10 文档提交。决定原型与测试属于 FYP1 |
| `THESIS TECHNICAL SPECIFICATIONS (UNDERGRADUATE) Sem Sept 25_26.pdf` | 页数、字号、行距、装订等技术规范 |
| `FYP ORIGINALITY REPORT (UTS-QA-FYP-ORIGINALITY)_v2.docx` | 原创性声明格式 |
| `FYP Briefing SE2627 (2).pdf` | 与 Administration 同名文件重复，读一处即可；Ch2 deck 只在 `fyp-writing-guide` |

## 3. 项目内文件：`D:\Reborn\01-study\fyp1`

| 文件 | 用途 |
|---|---|
| `Overview\FYP_AI_Sync_and_Master_Architecture.md` 与 `.docx` | 总架构与硬规则，任何任务的入口 |
| `Reference\FYP_Final_Reference_and_Guidance_Catalogue.docx` | 文献目录，含类别与用途，查"这篇文献用来支撑哪一段" |
| `Reference\Reference_Deep_Analysis.md` 与 `.docx` | 25 篇有效文献的逐篇拆解：APA 引用、研究问题、方法样本、带数字的发现、limitations 与 gaps、对本项目的用途、引用位置 |
| `Reference\*.pdf` | 25 个 PDF，命名为 `Author (Year) - Title.pdf` |
| `Reference\_PDF_Text\*.txt` | 现有 fitz/pypdf 抽取文本，引文 grep 与核验的主源；MinerU 只做表格/公式/双栏错乱时的补充对照，不替换本目录 |
| `Chapter_3_Methodology\Chapter_3_Methodology.md` 第 3.5 节 | 三卷题量与时长、四维 rubric、评分分工的权威口径 |
| `Chapter_3_Methodology\Chapter_3_引文核验与逐文分析.md` | 本章引用与逐文核验记录 |
| `_Archive\Superseded_Chapter3_Planning_2026-11-08\` | 旧规划文件（`Evaluation_Scoring_Procedure`、`Integrated_Evaluation_Plan`），只作历史证据，不当口径 |
| `Overview\Chapters_1_3_Review_Notes_中文说明.md` 与 `.docx` | 第一二章逐段写作理由与主文献分析；旧件 `Chapters1_2_Rationale_and_Top10_References.docx` 已归档 `_Archive\Superseded_Comm_2026-11-08` |
| `Review_Comments\FYP_Version_D_SV_Comments_Reviews_and_Responses_Master_Record.docx` | 导师审阅意见合集，改稿前必读；旧合并件 `_Merged_Master_Review_Comments.docx` 已归档 `_Archive\Superseded_Comm_2026-11-08` |
| `Reference\Reader\PyTutor_Reader.html`、`SLR_Debugging_Reader.html` | 两篇待发 SV 论文的双语批注阅读页 |
| `Record\` | 访谈与会议录音（m4a）、问答 PDF 与 `transcripts\` 转写；章节中文说明引用的访谈记录在这 |
| `_Archive\Old_Chapter_Versions\Plain_Draft_before_Tang_Interview_2026-11-23\` | 2026-11-13 那一轮 plain 旧稿；2026-11-23 三章原 revised 稿已提升为同名现行 `.md`，工作目录不再保留 `_revised` 后缀文件 |

## 4. 章节与资料的对应

| 要写的内容 | 必读 |
|---|---|
| Chapter 1 | handbook 第 9.1.1 节；`Chapter 1_introduction (1).pdf`；现行 `Chapter_1_Introduction.md`；catalogue 中与问题背景相关的文献 |
| Chapter 2 | handbook 第 9.1.2 节；`Chapter 2_Literature Review_MrDanielTan.pptx`；`Reference_Deep_Analysis`；现行 `Chapter_2_Literature_Review.md` |
| Chapter 3 | handbook 第 9.1.3 节与第 8 章；`Chapter 3_Research Methodology_DrTanalachimi.pdf`；现行 `Chapter_3_Methodology.md`；`Chapter_3_引文核验与逐文分析.md` |
| Chapter 4（FYP1） | `Milestones Verification Form` 的 M8 与 M9；SDLC 课程材料；原型与测试记录 |
| Chapter 5（FYP1） | `CSS3453_IT-PROJECT-MANAGEMENT` 的 `lectures`；`Administration\Gantt_Chart\FYP1_Gantt_Chart_Version5.xlsx`；`Limitations_Draft.md` |
| Reference 与引用核查 | catalogue；`Reference_Deep_Analysis.md`；原始 PDF |
| 格式与排版 | `FYP Template_V5.docx`；`THESIS TECHNICAL SPECIFICATIONS`；handbook 第 9.2 节 |

## 5. 读取注意

- 含空格或括号的路径若用工具读取报错，先复制到无空格的临时路径再读，不要放弃读取。
- docx 与 pdf 都要真正解析内容，不靠文件名推断章节要求。
- 教学 deck 与课堂笔记冲突时，以 handbook 的正式要求为准，并把冲突告诉用户。
