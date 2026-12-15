# 来源与许可

上游：https://github.com/Graphify-Labs/graphify
commit：27692ddcecec0e183315329e8f418a7c1ff62244
许可证：Apache-2.0
入库时间：2026 年 12 月 15 日，用 git clone --depth 1 抓取后复制，正文未改写。
SKILL.md 字节数与 SHA256：53089 字节 / 01182B9B326DA6183DEE5B861FDB75C17D88367AA44629360EA328229B936827

## 收了什么

SKILL.md 与 references 八份；未取仓库自带的 graphify/skill.md（其内部开发用技能，7 MB）与 Python 引擎源码

## 依赖与限制

引擎是独立 Python 包，需 pip install graphifyy，未装则只能读 references 不能真正建图

## 边界

这个技能只做它自己那一件事，别拿它替代已有的同类入口，冲突时的分界写在 skill-router 的映射表里。