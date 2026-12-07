---
name: norman-paper-ppt
description: 把论文图、截图、流程图、机制图重建成可编辑 PPT 对象，或把整篇论文转成 PPT。用户给论文图片、示意图或整篇论文要出 slides 时使用；不负责学术写作（用 academic 族）、不做文献精读（用 paper-reading-zh）。
metadata:
  source: "https://github.com/N-tongxue/norman-skill"
  upstream_stars: 1068
  fetched: "2026-11-29"
  vendored: "fig2ppt + paper2ppt (2 of 7)"
---

# 论文到可编辑 PPT（两个本地引擎）

上游是自带引擎的单文件程序，不是纯 prompt。上游 7 个里另 5 个（anti-defensive / humanize / manuscript-audit / paper-reading / research-idea）与本库现有学术 skill 职责重复，未收。

| 任务 | 引擎 |
|---|---|
| 单张图 / 机制图 / 流程图 / 截图 重建成可编辑 PPT 对象 | C:\KaiXin\tools\norman\norman-fig2ppt.exe |
| 整篇论文转 PPT | C:\KaiXin\tools\norman\norman-paper2ppt.exe |

用法：先跑引擎自带工作流，再照 references 原文执行。

    在 skill 根目录执行：
    & "C:\KaiXin\tools\norman\norman-fig2ppt.exe" guide
    & "C:\KaiXin\tools\norman\norman-paper2ppt.exe" guide

原文（references/fig2ppt.md、references/paper2ppt.md）里写的 `<skill-root>/xxx.exe` 一律换成 `C:\KaiXin\tools\norman\xxx.exe`。

纪律：

1. 两个引擎都要先 guide 再动手。
2. 必须关掉模型的 Fast mode（原文明确要求）。
3. Quick / Advanced 二选一要先问用户，不要替他决定。
4. 保留原文文字，不擅自翻译。
5. 两个 exe 未签名，但 2026-11-29 在本机实测未被 SAC 拦（guide 命令 exit 0）。若换机被拦，走签名渠道或加白名单，不要绕策略。