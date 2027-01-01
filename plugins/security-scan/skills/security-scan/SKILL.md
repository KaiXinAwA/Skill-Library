---
name: security-scan
description: 给本机代码做安全体检的固定流程，扫 SQL 注入、命令注入、硬编码密钥和依赖漏洞。用户说扫一下安全、查漏洞、提交前体检、安全检查、有没有密钥泄露时使用。上游首选 safe-anything，本机因系统策略拦截未签名程序，实际走 bandit 加 pip-audit 的 Python 方案。
---

# 安全体检（security-scan）

## 何时用

提交或交付前想确认没有明显漏洞；接手别人的项目想快速看风险点；装了第三方的 skill 或 MCP 之后想核对有没有埋东西；论文里要放安全性章节，需要一份可复现的扫描输出。

## 何时别用

只是改一个错别字或者跑一条命令，不需要体检。

需要渗透测试、逆向、绕过检测的，本技能只做静态检查，不做攻击验证。

## 本机的真实情况

上游是 erkamyaman/safe-anything，Rust 写的扫描器，110 条规则，覆盖代码、密钥、依赖和 Agent 配置，还能当 MCP 服务器用。

本机装上了 npm 包，但二进制被系统的应用控制策略拦住，报错是 An Application Control policy has blocked this file，CodeIntegrityPolicyEnforcementStatus 为 2，属于强制模式。venv 里生成的 exe 包装器同样被拦，所以一律用 python -m 调用。

2026 年 12 月 15 日与用户确认过：这台机器的 WDAC 是强制模式，safe-anything 没法放行，不要再花时间试安装或换版本，固定走下面这套 Python 方案。要恢复 110 条规则的覆盖，只能换一台没有 WDAC 的机器。

## 实际用法

环境在 D:\AI\security-scan\.venv，已装 bandit 与 pip-audit。

扫代码：

```
D:\AI\security-scan\.venv\Scripts\python.exe -m bandit -r <项目路径> -x .venv,node_modules,output -q
```

扫依赖：

```
D:\AI\security-scan\.venv\Scripts\python.exe -m pip_audit -r <requirements.txt>
```

外层包装脚本是 D:\AI\security-scan\scan.ps1，传一个路径即可，它先跑 bandit，再找 requirements 跑 pip-audit。

## 读数口径

先看 High 和 Medium，Low 一般不看。

第三方库和虚拟环境目录的告警直接排除，只看自己写的代码。

同一类问题合并成一条说，不逐行列。

每条都要能指出文件、行号、原因和改法，说不出改法的不算发现。

一条要算确认的发现，还得写清三件：受影响的主体、被动的资源、会造成什么后果。三件缺一件就只算待查，挪进候选区，不进发现列表。

扫描是体检不是治疗，报告里明确写误报和漏报都可能存在。

没在本机实际复现或实际验证过的结论，一律标 `needs_validation`。标了不等于错，但读的人要知道哪几条是推出来的。

## 与上游的差别

safe-anything 覆盖九种语言、十五种锁文件、还能查 Agent 配置里的 bypassPermissions 和提示注入。bandit 只管 Python，pip-audit 只管依赖 CVE，覆盖面窄。

要恢复完整能力，两个办法：在 Windows 安全中心的应用控制里放行该 exe，或者换一台没有强制代码完整性策略的机器，比如云主机。

## 两个角色分开

找问题和验证问题不要放在同一次里做。找的那一轮只列候选，给证据和可疑点；验证的那一轮另起上下文，逐条判真伪与严重度，判不实的降级或删掉。一个人既找又验，容易把自己顺着找出来的猜测当成结论。
## 产出要求

一段话结论，说明扫了什么、几处高危、能不能提交。

发现列表按文件分组，每条给行号和改法。

最后一行写这次没扫到什么，比如没扫前端、没扫依赖、没做动态测试。