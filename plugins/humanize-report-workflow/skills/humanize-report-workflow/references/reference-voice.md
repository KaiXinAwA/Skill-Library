# 参考论文怎么写方法段与技术段

## 这份文件解决什么问题

句法改平之后，段落仍可能被判成机器写的。原因是句子只讲抽象判断，没有落到物件、数字、动作上。机器写得出的句子是「普遍成立、无需现场」的句子；人写的句子带现场痕迹：哪台机器、哪个界面、谁站在教室后面、哪一步失败过。这份文件从本课题引用的原文里摘出这类写法，供改写方法章（第三章）与技术内容较多的章节（第二、四章）时照抄结构。

## 取样范围

按 `Reference/_PDF_Text` 的原文，读了以下五篇的方法或系统章节，只取写法，不取结论。

| 论文 | 看的是哪一段 | 值得学的地方 |
|---|---|---|
| Bassner 等（2025），TUM 三臂实验 | 4 Methodology 至 4.6 Experimental procedure | 一张图带出整条流程，随后按时间讲准备、培训、执行、清洗；条件段把界面上有什么标志都写出来 |
| Li 等（2025），TutorLLM | 4 User study 的 Participants & Study Setup、Student Performance | 段首一行小标题，第一句就交代人数、身份、课程，接着写每组做了什么 |
| Xing 等（2026），ChartCode | 3 System Demonstration 至 3.3 | 按界面位置讲：上方是什么，下方是什么，按钮叫什么，示例里的变量叫 num、sum、i |
| Riztha 等（2026），LLM 与调试 | Methodology 与 Evaluation and scoring | 按测试阶段分述，每份卷子给的场景有具体名目，时间限制写在句里 |
| Ma 等（2024），HypoCompass | 评估部分的 Method 标注段 | 一致性只写四句：谁标、标多少、分歧怎么处理、算什么统计量 |

## 十二条共同特征

一、开篇先给设计名与目的，不铺垫。Bassner 第一句是 This study employed a randomized controlled trial (RCT) to investigate how different AI support modalities affect student performance, learning outcomes, and motivation in programming education，一句话说完设计、对象、问什么。不写「本章将说明方法背后的假定」这类交代写作意图的句子。

二、段落写动作顺序，不写逻辑分类。Bassner 讲流程是 design、prepare、train、run、clean、analyse、document，一路向前。分类清单留给表格，正文只讲先后。

三、每段都有可指认的物件。聊天窗口长什么样，界面上出现哪个标志表示分组，按钮叫 Upload、Download、Debug、Next、Prev。本课题对应的是：网页系统的哪一屏、讲师打开哪一页、沙箱返回什么、导出文件是什么格式。

四、数字带单位与限制，一句一个。Bassner 写 90-minute exercise、12 ECTS、35 tutorial sessions、19 different tutors；Ma 写两位作者各标注 10% of the generations。不写「样本较小」这种判断，写「一场活动三道题，前测留 10 分钟」。

五、条件用三句写完：用了什么、不许用什么、怎么看出来。Bassner 写 Iris 组：只用 Iris，界面里开，不许用网页与 ChatGPT，页面出现 Iris 标志即表示分组。三句都落在可观察的事实上。

六、选择理由写成要求清单再落一个选择。Bassner 先写这份练习要同时满足三个要求（足够复杂、贴合课程、90 分钟内做得完），再说最后只剩两个主题可选，于是选了并发那道。约束摆出来，选择就不像事后解释。

七、小标题可以做成行内标签。Li 与 Ma 用 Participants & Study Setup.、Method.、Result: 这种短标签开头，一段一件事。本报告不用加粗也行，保留同一节奏：段首第一句就是这件事的名字。

八、一致性只写四句。Ma 的 Method 段是：两位作者各标 10%，分歧讨论后更新标注手册；外部讲师按更新后的手册标同一批；算外评与合议之间的百分比一致与 Cohen 的 kappa；其余由一位作者标完。不解释 kappa 是什么，也不为样本量道歉。

九、局限写在原段落末尾，一句说完，不另起辩护段。Ma 用脚注交代 kappa 无法计算的情形，只说明规则，不加评价。

十、动词重复，不换同义词。用 used、took、ran、scored 反复出现，不为了避重复改成 employed、utilised、administered。换词是机器特征，重复是人特征。

十一、具体名目代替类别名。Riztha 不写「一份业务系统」，写 flawed Java-based E-Healthcare Management System，点出类、方法、集合、收入计算这些对象构造；Xing 不写「若干节点类型」，写 for 循环被拆成初始化、条件、更新、结束标记四块。类别名留给表头。

十二、结尾落在做过的事上，不落在意义判断上。Bassner 的 4.1 收在「452 人参加，清洗后 275 人进入分析」，不写这为研究奠定了坚实基础。

## 对照改写（左是本报告现句，右是照参考写法）

例一、抽象判断换成现场动作。
现句：Scoring responsibility is split so that checks that can be automated run automatically, and judgements that need a reader pass through two.
改写：The sandbox scores Code Correction by itself. Error Identification is matched against the prepared faulty line, and a match that lands between two prepared lines goes to the researcher. Cause Explanation is read by the researcher first and then confirmed by the lecturer.

例二、把「保持独立」这类主题句换成谁在什么时候看不到什么。
现句：Independence is kept where measurement needs it.
改写：For one response in five the lecturer scores before opening the suggested score, and that subset is the only place the agreement figure comes from.

例三、把条件写全三句。
现句：The participant completes Test A with AI answers unavailable.
改写：Test A opens in the same window the practice session uses. The tutor button is hidden for the whole form, the page carries no link out, and the lecturer watches the room during the session.

例四、把编号制度写成一次操作。
现句：The dataset reaches analysis under the participant code.
改写：Before scoring, the export is run once against the account table. The output keeps the code column and drops the account column, and the account table is deleted on the day scoring closes.

例五、把要求写成可验收的动作。
现句：The interface accepts a correction only after the error has been identified and the cause explained.
改写：The Correct button stays grey until the error line and the cause box both hold text. A failed run returns the student to the correction box with the failing case named.

## 不要照抄的地方

Riztha 那篇的形容词堆叠（comparable, scenario-based measures of debugging proficiency and higher-order problem-solving skill development）正是检测器偏好的写法，不学。Xing 用项目符号列节点类型，本报告正文禁项目符号，改成一句一类。Bassner 大量用 em dash，本报告禁用。Li 的段落偏短，整章照搬会显得零碎，只在证据密集段使用。

## 落地自查五项

一、这一段里有没有一个能在现场指认的物件或界面元素。
二、有没有一个带单位的数字，且它单独成句。
三、句子的主语是不是具体的人或物，而不是一个抽象名词。
四、段内有没有一处只讲先后、不讲因果的句子。
五、把这一段读给没看过系统的人听，他能不能说出学生下一步点哪里。

## 四类段落的骨架

方法开篇（Bassner 4 章首段）：一句给设计名与目的，一句说三个条件各是什么，一句指向流程图，然后按时间讲准备、培训、执行、清洗。全段不出现「本章将」「本节旨在」。

条件段（Bassner 4.2）：先用一句说怎么分组、怎么确认平衡，然后每个条件三句，用了什么、不许用什么、怎么看出自己属于哪一组。第三句往往落在页面上的一个可见标志。

程序段（Ma 的 Method 段、Riztha 的评估段）：谁做了、对多少比例的材料做、分歧怎么处理、算什么统计量、剩下谁做完。四到五句，不加评价，不为样本量道歉。

结果段（Li 的 Test Results）：先把三个组的均值按高低念一遍，再给检验名与两个统计量，再指图号，最后一句说这个结果支持什么、还需要什么，不写「这具有重要意义」。

## 句式从小处学

枚举用数量词开头，不用冒号堆清单：Two things rule it out at this stage. / There are three parts to the session.

把判断换成一次操作：不写 the export is de-identified，写 the export keeps the code column and drops the account column。

把因果留在句外，用先后代替：先写动作，再写结果，不写 because 从句成串。

段内允许一句极短的话收口，例如 Nothing else is offered. 这类句子是节奏，不是内容。

遇到需要说明「为什么不做」时，写两条具体挡住它的条件，再写一句设计自己承担的弱点，不写价值判断。

## 整篇论文的写法：开篇、转场、句子逻辑

上一节只管方法与系统段。这一节看整篇：六篇的第一句、缺口怎么点、问题怎么问、段与段怎么接、句子主语落在谁身上。取样仍是 `Reference/_PDF_Text` 的原文，只取写法。

### 一、第一句都在给一个能查的东西

| 论文 | 第一句 | 给的是什么 |
|---|---|---|
| Ma 等（2024） | LLMs are becoming an integral part of software development, and commercialized tools like GitHub Copilot are now advertised as "your AI pair programmer" and generate up to 46% of users' code | 一个产品名、一句广告词、一个百分比 |
| Bassner 等（2025） | Powerful generative artificial intelligence systems such as OpenAI's ChatGPT or GitHub Copilot have upended programming classrooms. Within months of its public release, millions of learners began pasting homework prompts into chat windows | 时间跨度、人数、一个具体动作 |
| Renzella 等（2024） | The ability to write, understand and debug code are essential components to becoming a computer programmer | 三件能力并列，八个词以内 |
| Riztha 等（2026） | 摘要先报 46.53% 升到 69.51%、18 分钟降到 10 分钟 | 两个前后对照的数 |
| Xing 等（2026） | This paper presents ChartCode, a web-based interactive programming environment | 系统名加一句话定性 |
| Li 等（2025） | AI techniques are increasingly affecting various aspects of daily life | 这一句是六篇里唯一像机器写的，它靠下一段点名 ChatGPT、Gemini、Llama 与三类缺陷才救回来 |

规则：第一句给一个能查的名字、数字或系统名。不写「随着……的发展」「……日益重要」。Li 那种开场不是不能写，但必须在紧接着的一句里落到具体产品与具体缺陷，否则整段就废了。

### 二、缺口靠被点名的资源，不靠形容词

Ma 等（2024）把缺口落在教师的时间预算上：instructors' limited time budget for developing specialized debugging materials and assessments。Bassner 等（2025）落在三个可查的现象上：high attrition、steep cognitive load、pronounced student frustration。Renzella 等（2024）落在一个趋势与一个被它压住的资源上：With increasing enrolments and larger class sizes, the demands on help resources grows.

写法：缺口是「谁缺什么资源，缺了之后哪个动作做不成」。不写 there is a paucity of research，也不写 limited attention has been paid。

### 三、研究问题单独成句，里面带一个约束

Ma 等（2024）的写法是一句问完：Can we train students to improve debugging skills by providing explicit and scaffolded practice with minimal cost to instructor time? 问句里有一个动作（train）、一个手段（scaffolded practice）、一个约束（minimal cost to instructor time）。Renzella 等（2024）拆成两条，一条问使用行为，一条问比较。

规则：问题里要有动作、有对象、有一个可检验的约束。约束不是形容词，是能被读成条件的东西，例如在没有 AI 答案的条件下、在一节课的时间内、在一位讲师能承担的工作量内。

### 四、转场靠名词接名词

Li 等（2025）连着用三个转场，每个后面都跟一个具体名词。Despite these advantages 之后是 hallucination、lack of personalization、varying content relevance 三样被点名的问题。In contrast 之后是 Knowledge Tracing 这个技术名。To bridge the gap 之后是 LLM 的适配性与推荐系统的个性化两个名词，桥的两头都看得见。Renzella 等（2024）用 Traditionally 起头讲旧做法，讲的是 drop-in help sessions 与 consultation hours 这些具体场所。

本报告可用的只有四种：Despite、In contrast、Traditionally、What none of them does。每种后面必须落一个具体名词，落不到就删掉这个词，直接写那句事实。

### 五、句子逻辑：主语是人、物或系统

Ma 等（2024）写 GPT-4 can still make mistakes 17% of the time in coding tasks for introductory and intermediate programming courses。主语是 GPT-4，动词是 make mistakes，比例与场景跟在后头。Renzella 等（2024）写 educators have explored utilising LLMs to generate error explanations，主语是 educators。

反例就在 Li 等（2025）同一段：AI offers significant opportunities to enhance both the learning process and efficiency for students。主语是 AI，宾语是 opportunities，读者拿不到一件可指的东西。

四条规则。主语尽量是系统、学生、讲师、某份文件。一句只放一个数字，数字带单位或分母。否定要否一个动作，例如 does not assess explanation quality，不否一个抽象。允许极短句做节奏，Bassner 等（2025）有 Universities reacted swiftly，五个词。

### 六、摘要与小结按数排，不按流程排

Riztha 等（2026）的摘要顺序是：前测 46.53%，后测 69.51%，迁移 58.40%，然后一句结论，然后一句局限。Bassner 等（2025）用 Introduction、Objectives、Methods、Results、Conclusion 五个标签，Results 里三组各念一遍分布。

规则：小结先给三到四个数或事实，再说它们合起来指向什么。不写「本章先做了 A，然后做了 B」这种按动作顺序的复述。

### 七、能借与不能借

能借：第一句给具体事实；缺口点名资源；研究问题单独一句带约束；转场名词接名词；主语落在人与物；数字带分母；短句做节奏。

不能借：em dash，Bassner 满篇都是；加粗的行内标签，Ma 的 Research Question 是加粗的；RQ1 与 RQ2 的编号，本报告用段落叙述；摘要五段标签；we are the first to 这类首创主张，Li 用过一次，本报告不主张首创。

### 八、自查六项

一、本章第一句有没有一个能查的名字、数字或系统名。
二、缺口那句有没有点名一个资源，例如时间、人力、题库、评分渠道。
三、研究问题有没有一个可检验的约束。
四、每个转场词后面是不是具体名词。
五、每段主语是不是人、物或系统。
六、本章有没有一处五到八词的短句。
