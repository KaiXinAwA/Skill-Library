# Skill 入库流程（Admission）

> 从 2026-11-29 起，任何 skill 进库都要走这份流程，并把结果写成 md 留档。
> 依据：抖音卡片《如何搭建与维护 AI 工作流》《AI 越强你越在瞎努力，卸载 80% 的 skill》《意图债务与编排税》《DeepSeek Super-Agent 架构解》。
> 主入口：`02-Custom\skill-router\SKILL.md`（任务 → 该调谁）。本文件管"能不能进"。

## 一、五个问题：它真的有用吗

一条不通过就不进。五问按顺序问，越往后越贵，所以前两问先答。

1. **任务锚点**：说出一个具体任务，能立刻想起"下次就靠它"。说不出具体场景，只说"这个方向很热门"→ 不进。
2. **模型现在做不到吗**：把我能做好的部分划掉，剩下的才是 skill 的价值。只在"补我的短板"才进（《卸载 80%》那张卡的原话：为补短板写的补丁型 skill，模型能力一涨就成了绑手）。
3. **边界唯一吗**：一句话写清"它负责什么、不负责什么"。写不出"不负责"的部分 → 说明边界没想清，B 类同槽冲突就要开始了。
4. **有证据吗**：来源（GitHub 星数/作者实测/自写经历）+ 至少一条别人踩过的坑。红榜那种"作者自曝第一轮画错、自审没查出"就是好证据，它同时告诉你**使用时必须自己核什么**。
5. **不用它会怎样**：如果答案是"也没差"，就不进——它只是给未来的自己增加选择成本。

## 二、冲突四查（放进库前必跑）

冲突不是"名字像"，是四种真冲突：

| 类型 | 表现 | 判定 | 处理 |
|---|---|---|---|
| 同槽（同一格子） | 两个 skill 干同一件事，如都是中文成稿去 AI 腔 | 各自 description 的"适用/不适用"是否能切出互斥边界 | 只能留一个；另一个归档 |
| 上下游（一个是另一个的子集） | A 的每条规则都在 B 里出现 | 逐条比对，重合 > 60% 即子集 | 留覆盖广的那个，或只留 A 当 B 的一节 |
| 依赖冲突 | 要外部 CLI / 自己的 API key / 未签名二进制 | 本机能不能装（SAC 会拦未签名 exe）、要不要额外凭证 | 装不上就归档，"清单漂亮但跑不起来"最贵 |
| 行为冲突 | 两个口径互相抵消，如一个"不许改数字"、一个"可微调措辞" | 同一段输入被两个 skill 轮流处理会怎样 | 明确先后顺序，或禁止叠加 |

扫描动作（每次入库都跑，按关键词扫全库已有的 description）：

```powershell
# 例：新来一个"降 AI 味"类 skill，扫同槽
Select-String -Path "D:\Reborn\skill\Skill-Library\00-General\*\*\SKILL.md" -Pattern 'AI 味|humaniz|slop|defensive' -Encoding UTF8 |
  Select-Object Path,LineNumber
```

结论必须落到一句话："与 X 同槽，保留 X，因为 Y"或"与 X 可共存，分工是 A 管语言 / B 管文体"。

## 三、从抖音卡片复制过来的方法

卡片不是"灵感"，是可以照抄的机制。能抄的四条：

1. **调度与执行分离**（`03-knowledge\cards\methods\dy_如何搭建与维护AI工作流_knowledge.md`）
   卡片原话：一个"调度 Skill"管若干子 skill，自己不干活。抄法 = `skill-router`：只输出"该调谁 + 不该调谁"，不改文本。
2. **状态与日志**（同一张卡）
   `state.json` 记"未开始 / 进行中 / 已完成"，`log.md` 记每次执行。抄法：入库也要有状态（本文件 + `_Catalog` 索引），每次调用记一行，季度清理时按"90 天没被调用"判死。
3. **写与审必须换上下文**（同一张卡）
   "同一个上下文既写又审会灯下黑"。抄法：`code-acceptance` 八步 + `code-review` 两轴，都要求另起视角；入库时也要分开写"适用"和"什么时候它会骗你"。
4. **判断层要轻、执行层要重**（`03-knowledge\cards\concepts\dy_DeepSeekSuper-Agent架构解_knowledge.md`）
   Router 用最轻的判断就行，重活留给执行 skill。抄法：`skill-router` 只做三问 + 一张表，不塞方法论。

另外三条辅助口径：
- `lessons\dy_AI越强你越在瞎努力卸载80%的skill把_knowledge.md`：80% 是方向不是 KPI，删前一条条判。
- `concepts\2026-11-25_concepts_意图债务与编排税.md`：产出速度超过能审的量，多装 skill 只是多开会话。
- 去 AI 味族（`methods\dy_AI腔太重这个Skill帮你说人话_knowledge.md` / `methods\dy_基于数据验证的去AI味写作技能构建_knowledge.md`）：同一主题的 skill 用"语言 × 文体 × 力度"三维切格子，切不出互斥格子就是同槽。

## 四、入库登记（写进 `_Catalog\README.md` 一行 + AGENTS 一节）

必填七项，缺一项不算入库：

```
| Skill | 位置 | 语言 | 来源与证据 | 唯一职责 | 它与谁不重（冲突结论） | 退役条件 |
```

- **唯一职责**：一句话，含"不负责什么"。
- **冲突结论**：写和谁比过、怎么切的。
- **退役条件**：谁替代它，或什么情况下删（写不出来就别进）。
- 另加：三端镜像四处哈希、marketplace 条数、`check_mirrors.ps1` 与 `check-sync.ps1` 结果。

## 五、执行顺序（照做）

1. 五问 + 冲突四查，结论先写在这份 md 的"待入库"段（不通过就停在这里，别下载）
2. 下载 → 只取插件本体（`SKILL.md` + `agents` + `references` + `LICENSE`），仓库级 docs/evals/assets 不进库
3. 落正本到 `00-General\<类目>\<name>\` 或 `02-Custom\<name>\`
4. 建三端镜像：`GitHub-Sync\plugins\<name>\`（`.codex-plugin\plugin.json`）、`GPT-Export\marketplace\plugins\<name>\`、`OpenWebUI-Export\skills\<类目>\<name>\`
5. 三份 `marketplace.json` 各加一条，条数必须等于 `plugins\` 目录数
6. `skill-router` 映射表加一行（含"别用"列）；加不了这一行，说明它没有边界，退回第 1 步
7. 跑 `check_mirrors.ps1` + `00-meta\tools\check-sync.ps1`，两项全绿
8. 写 `_Catalog\README.md` 登记行 + `AGENTS.md` 记录节；git commit / push 由 Richard 决定

## 六、回滚

归档一律 `Move-Item` 到 `03-Archive\<批次>\<类目>\`，镜像一并搬到 `03-Archive\<批次>\_mirrors\`。不删。要回滚：把目录搬回原位、恢复 marketplace 条目、重跑两项校验。

## 待入库（当前）

- `arc`（引用网络溯源）：GitHub 404，**不补**（2026-11-29 决定），缺口由 `doubao-academic-researcher` 顶上。