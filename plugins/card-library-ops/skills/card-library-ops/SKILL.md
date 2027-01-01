---
name: card-library-ops
description: 抖音知识卡片库的运维流程：去重、改名、镜像、索引重建与自查。用户说"这批卡片入库 / 整理卡片库 / 卡片重复了 / 文件名是乱码 / 重建索引 / 卡片库体检"时使用。它只管卡片文件的流转与一致性，不负责抓取与成卡，也不改写卡片正文。
---

# 卡片库运维

卡片库是**派生品**：真源在 `D:\AI\douyin_text_extraction\output\`，`D:\Reborn\03-knowledge\cards\` 是镜像。任何改动先改源，再镜像，最后重建索引——顺序反了就会出现"库里改好了，下次一镜像又变回去"。

## 什么时候用 / 不用

用：一批新卡片入库、发现内容重复、文件名是 URL 或数字串、索引与卡片不一致、要给卡片库做体检。

不用：抓取视频与生成卡片正文（走 `douyin-knowledge-pipeline`）；改卡片内容（先改 output 源文件再镜像）。

## 五条不变量

1. **四类目录**：`methods` / `concepts` / `lessons` / `cases`。多出来的目录就是越界，检查会红。
2. **可读名优先**：文件名形如 `dy_<标题>_knowledge.md`；URL 与数字串名一律改掉，因为检索不到。
3. **内容唯一**：同一份正文只留一份，判重看内容指纹，不看文件名。
4. **镜像幂等**：连跑两次 `mirror_cards.py`，第二次必须是 0 改动。
5. **索引可丢弃**：`_INDEX.md` 随时能重建，重建后的张数必须等于磁盘卡片数。

## 标准流程（六步）

1. 源侧归一：`python D:\AI\douyin_text_extraction\normalize_tags.py --apply`，修 `tags: ["- xxx"]` 这种把 YAML 列表符号漏进字符串的脏 tag。
2. 清点重复与垃圾名：`pwsh -File D:\Reborn\00-meta\tools\card_cleanup.ps1` 默认 dry-run 只看计划，确认后加 `-Apply`。
3. 镜像：先 `python D:\AI\douyin_text_extraction\mirror_cards.py --dry-run` 看计划，再跑一次不带参数的。
4. 重建索引：`python D:\AI\douyin_text_extraction\build_cards_index.py`，应打印张数与权重分布。
5. 自查：`pwsh -File D:\Reborn\00-meta\tools\check-rules.ps1`，其中第 3、4、6、7、8 项是卡片专属，红灯必须清零。
6. 记账：按 `03-knowledge\_review.md` 的三行格式追加（改了哪些文件 / 影响哪些地方 / 跑过哪些验证）。
7. 同步到 vault：`pwsh -File D:\Reborn\00-meta\tools\sync_cards_to_brain.ps1`，把结果推到 `D:\Brain\70-Cards`。推完四个类目的 md 张数必须等于 `03-knowledge\cards` 的同名类目。

## 四个已经踩过的坑

**哈希要对归一化文本算，不能对原始字节算。** 镜像文件是 CRLF、源文件是 LF，直接 `read_bytes()` 算 MD5 会判成"内容不同"，于是复制出第二份。正确做法是 `read_text()` 之后 `encode("utf-8")` 再哈希。

**改名方向只有一个：垃圾名改可读名。** 早先的逻辑按源文件名生成目标名，结果把 `dy_AI「越用越傻」现象与换班交接法` 改回了 `dy_https___v_douyin_com_...`。可读名是资产，不许退化。

**类型换类目要连目录一起搬。** 只按"旧名可读就不改名、就地更新"，会把 `type: 案例` 的卡留在 `行业判断\` 里，越界检查一直红。判据补一条：目标目录不同就必须移动。

**只镜像不推 vault，vault 会悄悄落后。** 2026-12-30 实测源侧 430 张、vault 只有 284 张，差 146 张，最近一次同步停在 12-29。镜像和索引都绿了，vault 还是旧的。所以第 7 步不能省，做完顺手比一次张数。

**清理脚本的排序键方向要人工看一遍。** 排序写反会把想保留的可读名排到后面去删。dry-run 的保留名单必须逐条扫。

## 验收

- `check-rules.ps1`：重复内容 0、URL 命名 0、类目越界 0、索引比卡片新；必填节覆盖率是黄灯，只报数不拦。
- `mirror_cards.py` 连跑两次，第二次输出 `新增 0 | 更新 0 | 改名 0`。
- `_INDEX.md` 头部的张数等于磁盘卡片数。
- `D:\Brain\70-Cards` 四类张数等于源侧四类张数，不同就是第 7 步没跑或跑失败了。

## 退役条件

镜像与自查已经能一条命令跑完全流程，且连续三个月没有需要人工判断的情况 → 收成一条命令，本 skill 归档。

## 契约（2026-12-13）

槽位：知识库维护（卡片流转与一致性）
输入：一批待入库的卡，或待清理的 `03-knowledge\cards` 目录
交付：镜像后的卡片、重建的 `_INDEX.md`、`README.md` 计数更新
验收：`check-rules.ps1` 与 `check_mirrors.ps1` 双绿，索引行数等于磁盘实数
