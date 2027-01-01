# 具体化：把抽象句子降回地面

这一节管的是颗粒度，不是词汇难度，也不是句长。起因是 2026-12-28 作者提的一条：不要展示过高水平的写作，用具体的、有动作的文字替掉 AI 爱写的抽象句。

## 一、判据只有一条

读完这一句，能不能在脑子里看到谁对什么东西做了什么。看不到，就是抽象句。

抽象句的样子：主语是一个概念（the system、the process、management、communication），动词是一个功能（improves、enhances、facilitates、ensures），宾语是另一个概念（efficiency、transparency、quality、awareness）。整句没有一个能指出来的物件，也没有一个人。

## 二、三个维度要分开

改一段文字同时涉及三件事，混在一起就会互相打架。

| 维度 | 管什么 | 归哪一节 |
|---|---|---|
| 难度 | 这个词作者自己会不会用 | `register.md` 第一节 |
| 抽象度 | 这句话有没有落到人与物件上 | 本节 |
| 句长分布 | 整段的起伏够不够 | `rhythm.md` |

三件事可以同时往好里走：词更简单、句子更具体、长短更参差。真正要避免的是拿其中一个换另一个，例如为了显得学术把动作句改成名词句，或者为了具体硬塞没根据的细节。

## 三、五种改法

1. **主语换人换物。** 把概念主语换成做这件事的人或经手的物件。The system improves communication 换成 The panel head sees the request on the same screen the resident used。
2. **名词化还原成动词。** the implementation of the workflow 换成 the team set up the workflow；the management of requests 换成 someone reads each request。
3. **套话换成本课题的对象。** 不写 improve management、strengthen the mechanism，写清楚改的是哪一步、谁来做、什么时候做。这一条与卡片《降低学术写作中 AI 味的修改策略》里那句「拒绝空泛套话，照着前文分析出的问题写清楚到底要改什么」是同一件事。
4. **弱动词换实动词。** serves as、plays a role in、is able to、makes use of 换成 is、does、can、uses。宁可重复 is，也不要为了避重复去搬 represents 这类词。
5. **删掉评价尾巴。** 句末的 highlighting、underscoring、reflecting、showcasing 这类分词短语，以及 plays a vital role、underscores the significance，都是替读者下判断。删掉，或者换成一个具体后果。

## 四、可移植性测试

一句话如果原封不动搬到另一个课题、另一所学校、另一个系统上也成立，它就是空话。The proposed workflow improves efficiency and transparency 可以搬去任何一份报告，所以它不承载任何信息。换成只有这个课题才写得出的那句：每条申请留着同一个编号，居民一周后回来问，还能对上号。

## 五、一条硬护栏

具体化只能用原文已有的具体事实。稿子里没有的物件、时间、数字、角色，不许为了画面感补进去。要具体而手上没有材料时，写这句该有的样子，标成待补，让作者去填。编出来的细节比抽象句更糟，因为它会被当成事实读。

## 六、学术语域里的例外

- 方法段的被动语态可以留。Participants were asked to 这类句子，动作的对象是参与者，改成主动反而绕。要改的是没有施动者的被动，例如 It is believed that、Mistakes were made。
- 文献归属句的 the review reports、the authors found 照留，这是引用规范，不是抽象。
- 定义句本来就是概念对概念，例如 Scaffolding means the temporary support a more capable person gives。这类句子不必硬加动作。

## 七、改法样例

示意用，不是本课题的事实。

| 抽象句 | 具体句 |
|---|---|
| The system improves communication between residents and the management. | The resident posts a photo and a floor number, and the panel head hands it to whoever is free that morning. |
| Proper management of maintenance requests is essential for service quality. | A request that nobody claims by noon is the one that misses its target. |
| The implementation of the new workflow increases transparency. | Every request keeps one number from report to close, so a resident can ask about it a week later and get an answer. |
| The tool facilitates debugging for beginners. | The tool shows the line where the value went wrong, and the student explains why it went wrong before the fix is unlocked. |

本课题真实一行。取自 `Chapter_3_Methodology.md` 3.7.1 第一句，2026-12-28 现行版。

原句：Construct validity rests on one dimension mapping to one part of debugging done alone.

改后：Each of the four dimensions scores one part of the work the student does without help. A correct final line cannot pass as an understanding of the cause.

改动只有两处。rests on one dimension mapping 换成 scores one part of the work，宾语变成学生做的动作；后面一句把原文末句的意思写成情景，正确结果不能顶替对原因的理解。没有加任何原文没有的事实。整章复跑得名词化 4%、弱动词 1 处、句末尾巴 0，说明这一章基本已经落地，剩下的是句长与一处对偶。

## 八、两类独立的高危形态

前七节讲的是句子内部怎么落地。有两类形态不在句子层，是整块出问题，命中率比单句更高。这一节的依据是作者 2026-12-18 提交的三份 Turnitin 报告，第一章 31%、第二章 69%、第三章 96%，合计 69 个被判片段。

### 1. 编号列表

三份报告里出现三处编号列表，全部被判，没有一处例外：1.3 Objectives 的三条、3.2.3 的 Stage 1 到 Stage 3、3.5.1 的 Test A 到 Test C。

原因是列表把句长的变化清零了。每项都写成完整句，都以动词或名词短语开头，都落在十五到三十词之间，整块读下来句长几乎没有起伏，而句长起伏是人写的文字里最稳定的统计特征。人的写法在列表里通常不齐，会有一项只写半句，会有一项忽然长出一截，也会有一项干脆不在列表里而在正文补一句。

改法三条：

1. 三项以上的列表改成叙述段。用先、再、最后的顺序句串起来，或者只留两项做列表，第三项并进正文。Objectives 那三条本身就是按 design、develop、evaluate 的顺序排的，改成一段顺序叙述不损失任何信息。
2. 必须留列表时，把各项长度差拉开。允许一项是短名词短语，一项是完整句，不要让三项都停在同一个词数区间。
3. 各项开头不要落在同一语法位置。原文三处列表都是动词加宾语开头，同构是列表里最容易中的一种。

### 2. 超过四十词的图注

被判的图注只有三条：Figure 2.5、Figure 3.1、Figure 3.2。没被判的有 Figure 2.1、2.2、2.4、2.8、2.9、2.10、2.11、2.12、2.13。两组之间别的差别没有，被判的三条都在四十词以上，一句里套三到四个分句，例如 `user source and sanitised source are compiled, error messages and executables are sent to a model endpoint, and explanations return to the web interface`。

图注长到这个程度，就会被当成正文一起抓。原因不难想到：图注在文档里是标注，人写图注通常只写一句短的，交代图里是什么，然后接 `(source: ...)`。四十词的长图注不是图注的写法，是段落被塞进了图注的位置。

改法：图注只留一句，一行以内，说清图里有什么。要交代流程细节，放进正文那一段，不要塞进图注。`(source: ...)` 单独留着，不要并进长句。

### 3. 这两类怎么核

`scripts/rhythm_check.py` 只统计正文段落，列表与图注都不进它的数字。这两类靠人眼扫：改完一遍，把所有编号列表与所有图注单独列出来，逐条看长度分布与开头是否同构。每一项都齐整，就是还没改。

## 九、怎么核

脚本 `scripts/rhythm_check.py` 除了句长，还会数四样：名词化词尾（tion、ment、ance、ency 收尾的词占实词比例）、弱动词短语、句末 -ing 评价尾巴、极端泛指词（every、always、never、all）。数字偏高的段落拿回本节逐句看一遍。

人眼再抽查三句：随机挑三句，问自己能不能指出主语是谁、他对什么做了什么。三句里有两句指不出来，整段就还没落地。
