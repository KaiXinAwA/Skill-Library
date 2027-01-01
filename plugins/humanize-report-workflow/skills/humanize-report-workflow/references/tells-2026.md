# 2026 下半年新增的几种 tell

这份文件收的是词表之外的那一批。原来的禁用词、弱动词、名词化、句长分布已经各自成文，这里只处理 2026 年中之后模型输出习惯变化带出来的形态，尤其是 GPT 系在生成较长英文正文时反复出现的那几种框架。
适用对象是学术英文正文，只取写法层，不取外部工具里的评分表，也不把检测器搬进来。

用法：第 2 步改稿时逐条对照，第 4 步验证只核对前三条与第七条。

## 1. 纠正式框架

形态：`X should be treated as Y rather than Z`、`this does not establish that`、`is not simply`、`rather than merely`、`should not be confused with`、`should be distinguished from`。

为什么会被认出来：模型学会了先立一个可能被误读的理解，再否掉它，读起来像在替自己辩护。一节里出现两三次，整段的语气就变了。

改成什么：先说结论，再给支撑；确实需要划边界时，把边界写成一句可检验的事实陈述。例如 `The sample covers two workshops only, so the figure does not describe the whole centre.`

什么时候保留：只在读者可能因为这句话得出错误结论时保留，一次，紧贴被限定的那句，不在别处重复。没有读者会误读的地方，这条边界就是多余的。

## 2. 重要性强标

形态：`matters because`、`this matters`、`this distinction matters`、`matters more than`、`the key point is`、`as you can see`。

为什么会被认出来：这类句子不出信息，只出判断，等于替读者决定该看重什么。人写论证时把重量放在证据上，机器把重量说出来。

改成什么：把「为什么重要」换成后果、数字或证据本身。`This matters because the queue stalls` 改成 `During the ten o'clock peak the queue stalls for twelve minutes`。

什么时候保留：讨论里确实要比较两条证据的强弱时，给出比较依据，例如样本量与时间跨度，不写「这一点更重要」。

## 3. 无代价承诺

形态：`without sacrificing`、`without losing`、`without compromising`、`without requiring`。

为什么会被认出来：真实的改动几乎都有代价，无代价说法是空的，而且常见于把优点堆满的段落。

改成什么：把交换写出来，一侧是得到什么，一侧是付出什么。`It cut handling time to four minutes, at the cost of one extra verification step.`

什么时候保留：原文已经写明代价，只是并列写在一起。

## 4. 对照框

形态：`less like a ___ and more like ___`、`less X, more Y`、`is not just a ___, it is ___`。

改成什么：直接写比较本身，或者只写要说的那一侧。

什么时候保留：确实存在两种做法在对照，而且两边都要交代。

## 5. 假跨度

形态：`from X to Y`，两端只是手势，中间没有真区间，例如 `from small tools to enterprise platforms`。

改成什么：列出实际包含的项，或给出真实区间。

什么时候保留：真区间（`from 12 to 40 records`）与领域内已成固定说法的用法。

## 6. 叙述性比喻

形态：用力一个比喻代替直白说法，例如用 `a dial worth turning` 代替 `a parameter worth varying`。

改成什么：有直白说法就用直白的，把要动的对象与动作直接写出来。

什么时候保留：这个比喻本身是领域术语，读者已经按术语在读。

## 7. 编辑自己加进去的小词

形态：`for instance`、`genuinely`、`roughly`、`essentially`、`simply`、`honestly`、`truly`。

为什么会被认出来：这类词是编辑动作的指纹。原文没有、改完冒出来，一眼能看出这一段被人润过。

改成什么：改完拿改前版本逐句对，原文没有的小词删掉；承载意义的留，例如 `roughly` 后面跟的是近似值时。

## 8. 谁在做事

形态：让没有生命的东西干人的动词，例如 `the data tells us`、`the survey wants to know`、`the framework decides`。

这一条与 stop-slop 的 false agency 是同一条，已经写在 `concreteness.md` 与 `reference-voice.md`，这里只做提醒，规则不重复。

改成什么：把真正做这件事的人或工具写出来。`The installer copies the file` 而不是 `The build decides where the file goes`。

## 出处

- `adenaufal/anti-slop-writing` 的 `english/AGENTS.md`：纠正式框架、重要性强标、无代价承诺、对照框、假跨度、叙述性比喻、小词回填七项，以及「保留条件写在命中条目旁边」的写法。取它的框架与例句结构，不取它的 125 条词表，词表我们已有自己的版本。
- `petergyang/no-ai-slop` 的 `SKILL.md`：无生命主语、可移植性测试、检测时只给模式名与原句不给分。取这三条，不取它的口语化建议，学术正文不适用。
- 两家都提到同一件事：笼统要求「写得像人一点」几乎无效，2026 年一项一千五百篇摘要的研究里，这类指令只把用词差异降了一到三成，必须落到具体的词与句。这条作为本文件的存在理由。