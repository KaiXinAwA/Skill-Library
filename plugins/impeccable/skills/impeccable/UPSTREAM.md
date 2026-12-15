# 来源与许可

上游：https://github.com/pbakaus/impeccable
commit：41a6f566f600a2519f80bb26ae4c17b4ce04693e
许可证：Apache-2.0
入库时间：2026 年 12 月 15 日，用 git clone --depth 1 抓取后复制，正文未改写。
SKILL.md 字节数与 SHA256：7915 字节 / FAF83745104910C9CA20737CABBA765DAB834DF0A45AB7F8F35C4BF75BAB297E

## 收了什么

.dsh/skills/impeccable 全量 62 文件（SKILL.md、reference 49 份、scripts 12 个）；未取仓库根 Rust 编译器源码与二十个平台的重复副本

## 依赖与限制

检测器与截图脚本走 npx impeccable 与包内 scripts，首次运行会联网下载

## 边界

这个技能只做它自己那一件事，别拿它替代已有的同类入口，冲突时的分界写在 skill-router 的映射表里。