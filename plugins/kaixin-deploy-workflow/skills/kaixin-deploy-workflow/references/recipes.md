# 可直接照抄的最小做法

按第 1 步判出的页面类型挑一条。命令里的仓库名、项目名、目录名换成自己的。

## 一、GitHub Pages，分支发布（纯静态）

适用：只有一个 `index.html` 加若干 css、js、图片，不需要构建。

1. 站点文件放仓库根目录，或放 `docs/` 目录。
2. 仓库 Settings 的 Pages 里，Source 选 `Deploy from a branch`，分支选 `main`，目录选 `/ (root)` 或 `/docs`。
3. 站点根放一个空的 `.nojekyll` 文件。没有它，Pages 按 Jekyll 处理，下划线开头的目录会被吃掉。
4. 等 Actions 里 `pages build and deployment` 变绿，再打开 `<用户名>.github.io/<仓库名>/`。

## 二、GitHub Pages，Actions 发布（要先构建）

适用：Vue、React、Flutter web 这类要先出产物的站点，产物在 `dist` 或 `build/web`。

仓库里放 `.github/workflows/pages.yml`：

```yaml
name: pages
on:
  push:
    branches: [main]
permissions:
  contents: read
  pages: write
  id-token: write
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 20
      - run: npm ci
      - run: npm run build
      - uses: actions/upload-pages-artifact@v3
        with:
          path: dist
  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment:
      name: github-pages
    steps:
      - uses: actions/deploy-pages@v4
```

构建失败时先看 `npm run build` 这一步的日志，本地能过、线上不过多半是 Node 版本或依赖锁文件不一致。

## 三、Flutter web 挂子路径

```bash
flutter build web --base-href /<仓库名>/ --release
```

产物在 `build/web`，把它作为 Pages 的发布目录。`--base-href` 首尾都要斜杠，且等于站点实际路径；挂到自定义域名根目录时写 `/`。漏写这一项的表现是首页白屏，控制台里 `main.dart.js` 请求 404。

## 四、Cloudflare Pages 直传

```bash
npm i -D wrangler
npx wrangler login
npx wrangler pages deploy dist --project-name <项目名>
```

Git 连接方式在后台上选仓库，构建命令与输出目录各填一行，之后每次 push 自动构建。登录那一步要本人完成。

## 五、单页应用在 GitHub Pages 上刷新 404

GitHub Pages 没有路由回退，`/login` 这类路径刷新会 404。两个办法，二选一。

改前端路由为 hash 模式，最省事，不需要额外文件。

或者放一份 `404.html` 在站点根，把路径转回首页：

```html
<script>
  var base = '/<仓库名>/';
  var path = location.pathname.replace(base, '');
  location.replace(base + '#' + path);
</script>
```

## 六、改完还是旧页面

- 加版本号：`app.js?v=2`，或直接换文件名。
- 无痕窗口看，或 Ctrl 加 F5 强刷。
- GitHub Pages 与 Cloudflare Pages 都有 CDN 缓存，部署完成到全网生效有几分钟延迟，先等再改。
- 交付时写清「在哪个时间、哪个网络看到的是新版本」，没看到就写待确认。
