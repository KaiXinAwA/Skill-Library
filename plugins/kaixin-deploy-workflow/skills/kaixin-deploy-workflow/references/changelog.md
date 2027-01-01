# 变更记录

## 2026-12-30 建库

- 来源：第九批抖音卡片权重 5 的两张，`dy_免费全球部署网站方案`、`dy_为什么 AI 生成的网站发给别人打不开？`，路径 `D:\Reborn\03-knowledge\cards\methods\`。
- 吸收内容：五步工序、三类托管选型判据、六类打不开原因、对外解释的语言口径。
- 未吸收：卡片里「承接全球约 20% 流量」的占比说法未核到官方口径，不作为选型理由；「域名也给你免费配好了」与官方口径不符，改写为免费只给 `*.pages.dev` 子域，顶级域名要自己持有；「备案」收窄为只约束境内托管，不写成通用步骤。
- 核对口径与日期：Cloudflare Pages 定价与免费层，2026-12-22 看官方定价页与第三方文档；EdgeOne Makers 能力，读本机插件 SKILL.md 确认只有 `deploy-html` 一个能力。
- 安全闸门：SkillSpector v2.12.0，风险 0/100，SAFE，覆盖 100%，两条 ledger 例外是正文里 `localhost`、`index.html` 被当成文件路径的误报。
- 固定锚点：MyHanns 网页后台 2026-12-29 上线 GitHub Pages，地址 `https://winsonngu2005.github.io/madassignment/login`。

## 2026-12-30 优化（按 GitHub Pages 官方 limits 页与实战复盘）

- 新增 `references/recipes.md`：GitHub Pages 分支发布与 Actions 发布的最小 yaml、Flutter web 的 `--base-href`、Cloudflare Pages 的 `wrangler pages deploy`、单页应用的 `404.html` 兜底、旧版缓存处置。
- `SKILL.md`：第 1 步补构建产物位置（`dist`、`build/web`）；第 3 步补 `base href` 与站点路径一致性；第 4 步补重新部署后的新版本确认；反模式补两条（子路径不改 base href、用本机会话判断新旧）。
- `references/platforms.md`：GitHub Pages 额度按官方 limits 页重写（站点 1 GB、带宽软上限每月 100 GB、构建软上限每小时 10 次、Actions 构建不受该限制、部署 10 分钟超时、私有仓库要 Pro 及以上），补两种发布源、`CNAME` 自定义域名、单页应用无路由回退。Cloudflare Pages 补直传命令与默认路由回退。
- `references/troubleshoot.md`：六类扩成八类，补「部署完了还是旧页面」与「内页刷新 404」。
- 核对日期：GitHub Pages limits 于 2026-12-30 读官方文档；Cloudflare Pages 额度沿用 2026-12-22 的核对口径。
