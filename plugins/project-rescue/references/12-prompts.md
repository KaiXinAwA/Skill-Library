# 十二组提示词原文

来源：一篇讲如何拯救 Vibe Coding 项目的文章，社区里被整理成 12 条。原文为英文，直接复制使用，不要翻译后发给模型。

## 1. 方向跑偏

Review all available historical conversations and original requirements for this project, identify my underlying intent rather than blindly following my literal instructions, prioritize recent decisions, and distinguish essential requirements from outdated or unnecessary ones

产出：真实意图对照表，哪些是你要的，哪些是它加戏加的。

## 2. 怀疑架构

Forget the current implementation and reconsider this project from first principles, explain how you would design it if starting from scratch today, and identify the architectural decisions that deserve to be challenged

产出：一份从零设计，加一张值得推翻的决定清单。

## 3. 简单需求被复杂化

Explore ten fundamentally different approaches to achieving the same goal, ranging from conventional to unconventional, prioritize solutions that eliminate unnecessary work rather than merely optimizing existing work

产出：十个方案，看哪个能删掉工作，不是哪个更优雅。

## 4. 无用模块

Audit every abstraction, cache, retry mechanism, queue, configuration option, dependency and extension layer, determine whether each is genuinely necessary, and verify through isolated experiments and tests what can safely be removed

产出：每个抽象的存在理由，加可删清单。

## 5. Bug 反复

Assume this project has accumulated layers of AI-generated patches and locally reasonable but globally flawed decisions, identify the underlying structural problems and fix their root causes instead of adding another layer of workarounds

产出：结构性根因，不是又一层补丁。

## 6. 代码膨胀

Aim to reduce the codebase by 50% without sacrificing functionality, performance or reliability, prefer removing over modifying and modifying over adding, measure simplicity by how easily the system can be understood rather than lines of code alone

产出：砍半后的代码与可读性说明。

## 7. 改一处动多处

Identify duplicated state, business logic, data structures and sources of truth across the project, consolidate them into a coherent design that eliminates unnecessary synchronization and consistency problems

产出：重复真相来源清单，合并方案。

## 8. 产品难用

Experience the product from scratch as a first-time user, inspect every major workflow across different screen sizes, identify unnecessary cognitive friction and simplify the interface until each primary action becomes immediately understandable

产出：每个主流程的步数与摩擦点。

## 9. 假装修好

Do not assume anything works, execute realistic end-to-end tests, inspect raw outputs and execution traces, compare results before and after changes, explicitly distinguish verified facts from assumptions and untested behavior

产出：已验证与未验证分开列，附原始输出。

## 10. 不敢上线

Identify what is missing, what we mistakenly believe already exists, what performs worse than expected, and what important questions have never been considered, rank these findings by their real-world impact

产出：缺口清单，按真实影响排序。

## 11. 规则越来越多越笨

Audit all project instructions, including AGENTS.md and CLAUDE.md, eliminate redundant, contradictory, obsolete and unnecessarily restrictive rules, preserve only the objectives and constraints that demonstrably improve results

产出：删减后的规则文件，附保留理由。

## 12. 新会话重新解释

Have a fresh agent with no previous conversation context independently inspect the project, evaluate whether its architecture is understandable, its behavior reproducible and its decisions justified, then identify the most valuable opportunities for simplification

产出：新人视角的看不懂清单，按位置排序。