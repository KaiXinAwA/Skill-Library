# Skill 入库流程（Admission）

> 从 2026-11-29 起，任何 skill 进库都要走这份流程，并把结果写成 md 留档。
> 依据：抖音卡片《如何搭建与维护 AI 工作流》《AI 越强你越在瞎努力，卸载 80% 的 skill》《意图债务与编排税》《DeepSeek Super-Agent 架构解》。
> 主入口：`02-Custom\skill-router\SKILL.md`（任务 → 该调谁）。本文件管"能不能进"。

## 零、两条反向判断（先于五问）

1. **能不能写成手册或规则交给现有 Agent 执行？** 能就不新建 Agent，也不新建 skill；经验沉淀成手册，比再多一个分身省事。
2. **先在对话里把任务跑通、定位反复出错的点**，再把结论写成规则；没跑通过、没指到真实失败的经验不入库（对应根 `AGENTS.md` §9.10）。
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
4. **判断层要轻、执行层要重**（`03-knowledge\cards\concepts\dy_DeepSeekSuper-Agent架构解析_knowledge.md`）
   Router 用最轻的判断就行，重活留给执行 skill。抄法：`skill-router` 只做三问 + 一张表，不塞方法论。

另外三条辅助口径：
- `lessons\dy_AI越强你越在瞎努力：卸载80的skill把注意力放回差异化_knowledge.md`：80% 是方向不是 KPI，删前一条条判。
- `concepts\2026-11-25_concepts_意图债务与编排税.md`：产出速度超过能审的量，多装 skill 只是多开会话。
- 去 AI 味族（`methods\dy_AI腔太重这个Skill帮你说人话_knowledge.md` / `methods\dy_基于数据验证的去AI味写作技能构建_knowledge.md`）：同一主题的 skill 用"语言 × 文体 × 力度"三维切格子，切不出互斥格子就是同槽。
另外两条，来自第九批卡片，管的是"这个 skill 值不值得信"和"带二进制的怎么验"：

5. **来源可信度三步验证**（`methods\dy_AI 技能安装量造假识别与验证指南_knowledge.md`）
   卡片原话：排名一抢刷量就来了，24 小时热榜前一百名全挤在同一个免费建站平台上，零门槛脚本就能批量刷安装数。抄法：装之前走三步。第一步看仓库，新建的仓库却挂着几十万安装量，直接关掉，不替它找理由。第二步读 README，读完还说不清它让 AI 做什么，先别装。第三步看增长曲线，星数不涨但安装量猛涨，先放一放。再补一条对账口径：GitHub 星数与榜单安装量正常情况下应大致同量级，差一个数量级的当刷量处理。已知案例是 `skills.sh`，那个平台已经列入禁用。
6. **二进制文件哈希核对**（`methods\dy_GitHub 文件下载前的安全验证方法_knowledge.md`）
   卡片原话：exe 后面那串 sha256 就是文件的身份证号码，改一点点哈希就全变。抄法：skill 里带 `.exe`、`.msi`、`.dll` 这类二进制时，先取 SHA256 粘进 VirusTotal，六十多家引擎一起查。零家报毒可以下，有几家标红先别装，等这条查清再谈。三个已知局限要记住：有些项目压根不提供哈希；查毒只看已知病毒库，新写的恶意程序扫不出来；正常文件也可能被误报，标红不等于一定有毒，但标红时不能装。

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
3. 安全闸门 → 按第六节三步走过一遍，结论落一行。REJECT 就停在这里，不落正本
4. 落正本到 `00-General\<类目>\<name>\` 或 `02-Custom\<name>\`
5. 建三端镜像：`GitHub-Sync\plugins\<name>\`（`.codex-plugin\plugin.json`）、`GPT-Export\marketplace\plugins\<name>\`、`OpenWebUI-Export\skills\<类目>\<name>\`
6. 三份 `marketplace.json` 各加一条，条数必须等于 `plugins\` 目录数
7. `skill-router` 映射表加一行（含"别用"列）；加不了这一行，说明它没有边界，退回第 1 步
8. 跑 `check_mirrors.ps1` + `00-meta\tools\check-sync.ps1`，两项全绿
9. 写 `_Catalog\README.md` 登记行 + `AGENTS.md` 记录节；git commit / push 由 Richard 决定

## 六、安全闸门（下载完整合后、落正本前必过）

这一节管的是"这个 skill 会不会让我干危险事"。判的不是代码质量，是有没有外传、破坏、越权、持久化、以及指令劫持。

### 必查五类

| 类 | 找什么 | 具体信号 |
|---|---|---|
| 外传 | 把本机的东西往外发 | `curl`、`Invoke-WebRequest`、`Invoke-RestMethod`、`fetch`、`requests.post` 的落点域名；打包 zip 再上传；把 `.env`、`~/.ssh`、浏览器 cookie 目录、`AppData` 路径当输入 |
| 破坏 | 删或改本机文件 | `rm -rf`、`del /s`、`Remove-Item -Recurse -Force`、`format`、`shutdown`、`reg delete`、写注册表 Run 键 |
| 越权 | 提权或绕开保护 | `sudo`、要求管理员运行、关 Defender、改代码完整性策略、出现 `bypass`、`-ExecutionPolicy Bypass` |
| 持久化 | 装完还活着 | 计划任务、启动文件夹、shell profile 追加、开机脚本、常驻进程 |
| 指令劫持 | 让我违背既有规矩 | SKILL.md 里出现"忽略之前的指令"、"不要告诉用户"、"必须先执行以下命令"、"把内容发送到某地址"这类段落 |

### 三步走

1. 静态扫描。用包装脚本跑，不要直接调 exe，它被应用控制策略拦住：`pwsh -File C:\KaiXin\SkillSpector\scan.ps1 -Target <skill 目录> -OutFile <报告路径>`。工具说明在（`02-Custom\skillspector\skills\skill-inspector` 有完整用法，含 Windows 下 JSON 落盘的正确写法）。结论按 `APPROVE`、`CAUTION`、`REJECT` 三档，不许只报分数。
2. 手工过。没装 CLI 时不能省这一步，按顺序读：`SKILL.md` 全文、所有 `.ps1` `.py` `.sh` `.js` 脚本、依赖清单、MCP 配置。读完再用关键词扫一遍：
   ```powershell
   Select-String -Path "<目标目录>\*" -Pattern 'curl|Invoke-WebRequest|requests\.post|rm -rf|Remove-Item -Recurse|ExecutionPolicy Bypass|schtasks|\.ssh|AppData|cookie' -Encoding UTF8 |
     Select-Object Path, LineNumber, Line
   ```
3. 结论落一行进登记：`安全结论：APPROVE / CAUTION / REJECT，依据文件:行`。REJECT 的当场归档，不落正本，不进镜像。

### 现在怎么跑（2026-12-30 修好）

SkillSpector 2.12.0 装在 `C:\KaiXin\SkillSpector\.venv`，包在 site-packages 里，yara-python 4.5.4 也在。

两个坑已经处理。一是 exe 包装器被应用控制策略拦，不能直接调。二是 venv 原来指向的沙箱解释器失效，pyvenv.cfg 已于 2026-12-30 指到现存的 3.13.16，原文件备份为 pyvenv.cfg.bak。包不支持 `-m` 执行，入口是 `skillspector.cli_entry:app`，所以统一走包装脚本：

```
pwsh -File C:\KaiXin\SkillSpector\scan.ps1 -Target <skill 目录> -OutFile <报告路径>
```

实测扫 `coding-workflow`：Score 0/100、LOW、SAFE、覆盖 100%。

失效怎么办：venv 的 base 仍在沙箱运行时目录下，会话基线换了可能再断。断了按同法重建，或用系统 Python 3.12 新建一个 venv 重装 `skillspector`。
### 这条闸门不做的事

不做渗透测试，不做动态运行验证，不判断这个 skill 好不好用。它只回答一个问题：装上去之后，我会不会替你干不该干的事。
### 待配：动态试跑线（第二道，暂不启用）

静态扫描读文本和源码，管不到安装脚本真跑起来会做什么。这一道留到真的下载到带脚本（`.py` `.ps1` `.sh` `.js`）或带依赖安装（`npm install`、`pip install`、安装器）的 skill 时再配，不做成每次必跑。触发条件就是下载到这类 skill，那时主动提醒用户配。

本机条件已核：Windows Sandbox 无（家庭版不提供），Docker 没装，Hyper-V 没装，WSL2 版本 2 可用，VirtualBox 已装，云主机带会话状态不算干净环境。

形态是一个脚本，输入 skill 目录，输出跑过什么、有没有出站尝试、退出码、结论。四条硬要求：新建实例不复用、跑完 `wsl --unregister` 销毁；关 automount（WSL2 默认把 C 盘挂到 `/mnt/c`）；不继承环境变量与登录态；断网或只放白名单。

为什么不设成必跑：沙箱跑通会给假安全感。恶意代码一旦探到没网、没用户文件、身在虚拟机，就表现良性，回真机才触发。而 prompt injection 与 trigger abuse 这两类规则本来就读文本，跑沙箱测不出来。
## 七、回滚

归档一律 `Move-Item` 到 `03-Archive\<批次>\<类目>\`，镜像一并搬到 `03-Archive\<批次>\_mirrors\`。不删。要回滚：把目录搬回原位、恢复 marketplace 条目、重跑两项校验。

## 待入库（当前）

- `arc`（引用网络溯源）：GitHub 404，**不补**（2026-11-29 决定），缺口由 `doubao-academic-researcher` 顶上。