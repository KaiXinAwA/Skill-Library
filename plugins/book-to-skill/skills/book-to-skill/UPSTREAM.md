# 来源与许可

上游：https://github.com/virgiliojr94/book-to-skill
commit：9b81bceb3ea9637e1aaadc600957753a462c0054
许可证：MIT
入库时间：2026 年 12 月 15 日，用 git clone --depth 1 抓取后复制，正文未改写。
SKILL.md 字节数与 SHA256：32297 字节 / A851037639D170C53AA267957751E25BE51E56EEEA15ED77E1C5E4A6F68EC3BB

## 收了什么

SKILL.md、references、scripts、book_to_skill 包，共 27 文件；未取 tests、docs、evals、多语言 README

## 依赖与限制

提取器 scripts/extract.py 依赖 Python 与 pyproject 里的库，未装依赖时不能抽取 PDF

## 边界

这个技能只做它自己那一件事，别拿它替代已有的同类入口，冲突时的分界写在 skill-router 的映射表里。