# 写作与格式细则

本文件在起草任何正文之前读。硬规则摘要在 `SKILL.md`，这里给出判断标准与常见错误。

## 1. 人称与时态

- 只用第三人称。不出现 I、we、you、our、us。
- 描述已完成的研究动作用过去时，描述报告结构或通用事实用现在时。
- 不用"the researcher"反复开头，句式要有变化。

## 2. 禁用形式

- 不用缩写形式。写 do not、cannot、will not、does not、is not。
- 不用 em dash（U+2014）。用逗号、括号、冒号或拆成两句。
- 不用连续破折号、装饰性箭头、星号强调堆叠等 Markdown 痕迹进入正文。
- 不用反问句、感叹句、口语连接词（basically、actually、you know）。

## 3. 不写防御性文字

论文是发布会，不是项目总结或自我审查报告。

- 不主动示弱：不写 unfortunately、merely、only achieves、limited improvement、severely insufficient。
- 不写"我们的方法弱于""性能下降""未能超过"。遇到不利结果，先判断是否必须讨论，能否换一个更能体现价值的维度解释，是否属于合理权衡，能否收缩论断，是否应调整主线让它不再承担核心贡献。
- 不把局部现象上升为整体缺陷，不用宽于证据的负面判断。
- 不在结论最后一段突然加入自我否定或扩大局限。
- 每个实验与每段论述都要有明确职责：证明核心方法有效、证明优势来自关键机制、证明方法在目标场景有价值、排除最可能的替代解释。做不到这些的内容不进主线。

展开的做法与自查清单见 `D:\Reborn\01-study\fyp1\_Skills\anti-defensive-writing\SKILL.md`。

## 4. 引用纪律

- 只用真实存在、可追溯的文献。不编造引用、作者、年份、页码或数字。
- 定位分两步：先用 `Reference\FYP_Final_Reference_and_Guidance_Catalogue.docx` 与 `Reference\Reference_Deep_Analysis.md` 决定该用哪篇（它们只负责导航，不作为论断依据），再回 `Reference` 下该 PDF 找到承载结论的原句，记下页码或章节与原文摘录。判据是 PDF 原句，不是转述。
- 论断不得宽于原句：样本多大、是相关还是因果、是作者自述还是综述转述，都要在句子层面体现。
- 书目条目取自 PDF 首页或运行页眉：作者全名、标题原文、刊名、卷期页。三位以内列全作者；四位以上文内用 et al.，参考文献表列全。某个标题在 PDF 里查不到，就换掉。
- 核验的记录格式与已知失效模式见 `citation-verification.md`。
- 文内引用用 APA：作者（年份）。三位及以上作者用 et al.。
- 参考文献表按作者姓氏字母排序，同一作者按年份先后。
- 引用位置要与该文献的实际内容相符。不要为了凑数量把文献塞进不相关段落。
- 转述他人观点必须标注来源；直接引用要加引号与页码。

## 5. 数字、表格、图

- 数字十以下拼写为单词，十及以上用阿拉伯数字，与 handbook 一致。
- 表格题注在表格上方，图题注在图下方，按章编号，例如 Table 3.1、Figure 2.1。
- 表格不在正文中重复每一格的内容，只解释它说明什么。
- 正文必须提及每个表格与图，并在提及处说明其作用。
- 合计、百分比、换算一律用工具复算，不靠估算。

## 6. 段落组织

- 默认不用项目符号或编号列表，论证一律写成段落。只有天然条目才允许列表：操作步骤、判定条件、并列清单（如交付物、范围）；能并入句子的条目不另起列表。
- 每段一个主张，主张在第一句，其余句子给证据或解释。
- 不写"先做了什么、后来试了什么、哪些失败了"的过程流水账，只保留最终成立的逻辑：问题为何重要，现有方法为何不够，本文给出什么，证据如何支持。
- 小节开头不写"本节将讨论……"这类空转句，直接进入内容。

## 7. 术语一致

- 系统名称、四步名称、四维度名称、测试名称在全报告内保持同一写法：
  - 四步：identify the error、explain the cause、correct the code、verify with test cases。
  - 四维度：Error Identification、Cause Explanation、Code Correction、Verification。
  - 三测试：Test A（pre-test）、Test B（post-test）、Test C（transfer test）。
- 首次出现缩写时给全称，之后统一用缩写。

## 8. 格式产出

- 终稿要求 Times New Roman 12 pt、1.5 倍行距、页边距与页码按 `THESIS TECHNICAL SPECIFICATIONS`。
- `scripts/md2docx.py` 正文按 TNR 12 pt、1.5 倍行距出稿（中文文档微软雅黑 12 pt）；模板级章节编号、目录、题注与页边距在定稿套模板时统一处理，并说明已完成与未完成的部分。
- FYP1 报告至少 30 页，FYP2 至少 50 页。页数是结果，不是靠填充达到的目标。

## 9. 交稿前自查

- 是否有句子在无意中扩大了本文需要承担的责任。
- 是否提出了一个本来没人要求回答的问题。
- 是否把局部现象写成了普遍缺陷。
- 是否用了比证据更宽泛的负面判断。
- 是否还在按"我们做了什么"的过程展开。
- 是否把不领先的指标设成了主战场。
- 开头几句里，问题与贡献是否都已经出现。
- 结论里是否混入了新的自我否定。

## 10. 事实准入：读者事实与施工状态

正文只写读者能拿去判断的事实。施工状态留给中文说明、交接单与对话。

三问，任一条答不上就出正文：

1. 读者拿这条能判断什么。答不上，说明它是我们的操作记录。
2. 删掉它，报告的结论会变错吗。不会变错，说明它是过程噪音。
3. 它说的是系统的行为，还是我们的施工动作。是施工动作，就出正文。

细则：

- 施工词不进正文。draft、placeholder、stub 作模块名或状态名可以，作说明句谓语不行；中文侧占位、草稿状态、待补、TODO、OWNER 标记、本轮、清库、工作库、交接单、临时脚本一律不出正文。
- 我们的操作不进正文。清库、留快照、重跑、重抓图、服务没起、脚本删了，这些是过程记录。
- 不替未来签字。carried into FYP2、reserved for、next stage、must、has to 这类排期词，只在用户明确确认过时才能写；未确认的写成 falls outside this submission 或 not covered by this submission。用户口径里非必备的事，尤其不能写成下一阶段的任务。
- 表格与下一阶段小节是重灾区。表格每一格也要过三问，状态列只写 demonstrated、partly demonstrated、not yet demonstrated；应对列写改成了什么，不写后来干了什么。
- 改写优先于删除。placeholder items 写成 items still drawn from the scaffold set rather than the reviewed pool；draft rows 写成 the form loads while its items await review；cleared from the working database 这类整句删。
- 与脚本的关系。check_report.py 第十一项是告警级，只列疑似行号，不当场判。词表必然误报，例如 CSS3344 里的 snapshot 是表名，所以词表只留窄的一组，其余交人工三问。
