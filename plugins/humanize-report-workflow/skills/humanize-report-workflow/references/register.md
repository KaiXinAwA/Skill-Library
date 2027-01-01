# 语言口径

作者是马来西亚 UTS 计算机科学本科生，英语是第二语言但学术读写熟练。正文字域按他讲得清的那一级写，不是按母语学术散文的密度写。

## 一、词汇：往上换一级，或改成描述

原则是先问“这个词他自己会不会用”。不会，就换。

| 原本不会的词 | 处理方式 | 例 |
|---|---|---|
| archive 类术语 | 换上级常见词 | archive 换成 file，file 再不行换成 information |
| telemedicine | 改成描述它干什么 | 写成 seeing a doctor through a video call |
| verbatim | 换成本人也会的说法 | 写成 word for word |
| unaided | 换成 without help | 标题里也不留 |
| scaffolding 这类术语 | 第一次出现给同义解释，之后保留 | the temporary support it had given students, which the studies call scaffolds |

纪律：只换局部。一段里换三五个词，读起来是同一支笔在写；整段替换会读成另一个人，或者小学生作文。高频词与家喻户晓的表达照留，不要为了“降级”把准确的词换成模糊的词。

## 二、句子：先立主干，再挂修饰

- 一句超过三十词，或挂三个以上从句，拆。
- 拆法：主干单独成句，修饰另起一句。不要靠逗号把三件事串成一句。
- 长句与短句交替。全短句显得碎，全长句显得机器排的。
- 动宾模板不要成串。studied、proposed、identified、analysed 一路排下来，读起来像文献清单的摘要。把其中两句改成谁做了什么，主语落回人或团队。

改前：Interventions improved debugging accuracy, students did not consistently adopt systematic strategies, and positive results did not always transfer once the scaffolding was removed.

改后：Some of the interventions raised accuracy. Students did not consistently adopt a systematic strategy, though, and the gains did not always survive once the scaffolding came away.

## 三、论证：引用先交代研究做了什么

不能把一般性观察直接接到文献结论上，中间要有一句交代那项研究是什么。

改前：The review also treats debugging as a separate skill, so courses should teach it.

改后：Yang et al. (2024) reviewed 43 debugging intervention studies published between 2010 and 2022, all of which taught debugging in some form and then measured it. The review reports that positive results did not always hold once an intervention withdrew the temporary support it had given students, which the studies call scaffolds.

## 四、口径：本报告的拆解要写成本报告的

凡是自己划的框、自己定的四步、自己分的层，都写成本报告的处理方式，不写成学界唯一标准。

改前：The four actions show whether a student understands the program.

改后：For the purposes of this report that understanding is broken down into four actions: find the error, say why it happened, fix it and check that the fix holds.

## 五、硬禁令

- 不用 em dash，改成逗号、冒号或另起一句。
- 第三人称，不出现 I、we、you，不用缩写形式。
- 正文写连贯段落，不排项目符号；步骤、判定条件、并列清单除外。
- 不用“首先、其次、最后”这类衔接词，让逻辑自己走。
- 不写“按照手册要求本章包含”这类元叙述。
- 不做整齐排比，不硬凑三个一组。
- 参考文献不并排堆名字，一条一句说清它管哪一段。
- 动词不得强于证据：shows 与 suggests 分开用，没有检验就不写 significantly。
- 未定的事不写进目标、范围、小结；评估范围写成以提交时已拿到的证据为限。

## 六、已核过的改法样例

出自 2026-12-23 FYP1 第一章 1.1 与 1.2，作者逐段点头过的版本。

| 原写法 | 问题 | 改后 |
|---|---|---|
| Computer science undergraduates are expected to write working programs. They are also expected to find and repair faults without help, and that second expectation is where most courses stop short. | 断言过宽，且把课程评价说成“止步” | Correct output can be checked directly, and the method behind a fix cannot. Coursework is therefore usually arranged so that the first is what gets graded. |
| A student may see where a traceback points but cannot say which value is wrong, another fixes the failing case but breaks an untested case, and a third accepts a correction without trying it. | 三个一组同构排比 | 拆成三句，各自一个场面，句长不一，其中一句用分号 |
| Assessment has to happen without AI, so that what is measured is the student's own skill. | 太斯文，没把话说完 | A test taken with AI at hand records how good the model is and how well the student can operate it. The same test with no help available records the student. |
| Each of these covers one part of the debugging process and reports evidence about that part. | 停在概括，没交代后果 | None of them follows the student past the point where the help was given, so the evidence says what the system did and not what the student can now do alone. |

## 七、平铺句法：新闻体的九条，用于证据密集段

2026-12-23 作者给了一段被判为人类写的报道（BBC 苏格兰高山植物）当样本，抽出九条。用在文献评述、结果陈述、系统对比这类引用与数字密集的段落上，连续用超过十段会读成通稿，叙述性段落不要套。

1. 一句一件事。整段平均十七八个词，最短可以到八个词，超过二十五词先想能不能断。
2. 顺序固定：发生了什么、谁做的、机制、例子、方法、规模、后果。先给结论句，再补细节。
3. 抽象换具体。不写 some species，写 snow pearlwort、alpine lady-fern；不写 the research group，写 BSBI。
4. 数字一句一个，单独成句。三百万条记录、2,555 个物种、四十年，平铺开，不在一句里堆三个数。
5. 归属用短句开头。Yang et al. (2024) built... 与 The authors report... 放句首，不放到句尾做分词。
6. 动词用最普通的。led to、relied on、found、took、published，不换书面大词。
7. 不加评价，不写 this shows that。让事实自己站住，判断留给读者。
8. 收尾落在具体事实，最好带对比。一半的群落消失、四十年，两件事放一起就够。
9. 主语老实重复。plants、scientists、species 反复出现没有关系，不追求同义替换。

改前：The evaluation covers engagement and exercise scores during AI-assisted use, with no unaided post-test and no transfer test, and OJ scoring is automatic while explanation quality is not assessed.

改后：The evaluation covers engagement and exercise scores while the AI is in use. No unaided post-test was run, and there is no transfer test. OJ scoring is automatic. Explanation quality is not assessed at all.

段落怎么写。这一节管的是句法，不是分段。段落仍然是意思的单位：先讲这批研究用了哪几种设计，再讲这些设计的共同弱点，再讲本课题怎么应对，三段正好。不要一个研究占一段，一段只有一两句。那种排法读起来像清单，段落的界线也失去意义。一句装一件事放在段内做，不靠换行。

与第二节不冲突。第二节管长句怎么拆，这一节管拆完之后按什么顺序摆、数字怎么放、收尾落在哪。降词仍按第一节，只降讲不清的那几个，不整段换。
