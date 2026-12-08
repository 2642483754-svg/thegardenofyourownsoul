# 大地尽头的宝藏 · GitHub Pages 部署版

## 首次部署
1. 在 GitHub 创建 Public 仓库（例如 personality-garden）。
2. 解压本 ZIP，将解压目录内所有文件上传到仓库根目录，确保 index.html 位于根目录。不要上传 ZIP 本身。
3. Settings → Pages → Build and deployment → Source: Deploy from a branch → main → /(root) → Save。
4. 部署成功后在 Pages 页面查看实际网址。

无需配置构建命令、依赖、API、数据库或环境变量。index.html 已内嵌全部题库、植物图片与代码。公开仓库会公开题库与计分规则。

## 后续更新
修改 src/、data/ 或 assets/ 后，在本地 Node.js 环境执行 npm test 和 npm run build；构建会同步更新 dist/index.html 与根目录 index.html。提交并推送更新即可重新发布。npm run dev 可本地预览。

---

# 大地尽头的宝藏｜人格花园 MVP

基于 PRD 1.0、V1.3 原始题库、1207PRD.xlsx 和 15 张透明纸雕植物图片实现的可运行静态网页。

## 直接体验

打开 `dist/index.html`（普通 Chrome、Edge、Firefox 或 Safari）。这是包含全部题库、CSS、JavaScript 和图片的独立 HTML 文件，不需要服务器、网络、API key 或安装依赖。若浏览器限制本地文件的存储或下载，请改用下方本地服务。移动端可使用静态托管地址；有些文件预览器不会执行 HTML 中的脚本。

## 本地开发

需要 Node.js 18+。项目没有第三方 npm 依赖。

```sh
npm run build
npm test
npm run dev
```

浏览器打开 `http://127.0.0.1:5173/`。`npm run dev` 启动时构建一次；修改源文件后重新运行 `npm run build` 并刷新网页。`npm run preview` 同样启动本地服务。Ctrl+C 关闭服务。可在环境变量 PORT 指定端口。

## 部署

上传 `dist/index.html` 至任意支持静态 HTML 的站点（例如 GitHub Pages 或 Cloudflare Pages），入口文件为 index.html。由于使用 hash 路由，无需重写路由规则；可部署在子目录。此交付未进行公开网络部署。

## 文件结构

- `PRD.md`：原始开发需求。
- `data/questions.json`：45计分节点、149计分选项、6个不计分探索步骤（24选项）。保持原文与原始分值。
- `data/story.json`：序章、九个篇章与转场、终章。
- `data/traits.json`：15项特质、植物、人格名称、文案及资源映射。
- `data/test-vectors.json`：原始四组回归样例。
- `assets/plants/`：原始透明WebP素材。
- `reference/`：原题库、Excel与界面参考图。
- `src/core.mjs`：数据验证、会话校验、选择确认、计分算法、权重分配及花园布局纯函数。
- `src/app.js`：页面路由守卫、状态持久化、DOM交互、SVG花园与Canvas纪念票生成。
- `src/style.css`：视觉设计系统及响应式样式。
- `src/index.html`：HTML构建模板。
- `build.mjs`：将以上源文件、JSON与图片打包为一个独立HTML。
- `dist/index.html`：可交互的最终构建产物。
- `tests/`：计分单元测试和完整流程浏览器测试。

## 实现范围及工程决策

为实现无需安装依赖、单文件离线体验，采用原生 HTML/CSS/JavaScript（ES modules 组织核心源代码），而不是 PRD 推荐的 React + TypeScript + Vite。通过 Node.js 进行构建和单元测试；页面不使用外部依赖。业务算法、内容、图片及交互规则保持 PRD 约束。原始数据未改写；使用转义后的文本渲染，不信任用户修改的存储结果，结果从合法答题记录重新计算。

已实现：九章45题与6探索步骤、返回改选、进度、本地自动保存逻辑、版本检查、路由守卫、确定性同分排序、15项特质/五维、五植物花园、5–15株及两套构图、完整文案、PNG高清票根预览与下载、支持时系统分享、重新测试、键盘原生单选、减少动态效果、移动端响应式。

不包含：P2账号、后端、社交、积分、赠送、浇水等功能；没有真实种子或幼苗素材，因此动画仅为成熟植物渐显。字体使用系统宋体回退，不附带第三方字体。答题记录存储在当前浏览器，不发送到服务器。用户可通过重测清除本应用记录。素材授权和题库心理测量效度仍需产品方确认。

## 测试与限制

`npm test` 运行 Node 自带测试工具，已通过6项测试，包括数据契约、四组原始样例（混合A、混合循环、最低、最高）以及探索改选、无效答案拒绝。`npm run build` 已通过。

浏览器端可复验：先运行 `npm run dev`；另外安装 Python 3、Playwright、Pillow，安装 Chromium（或设置 CHROMIUM_PATH），运行 `python tests/browser.py`。脚本走完整51个选择步骤，检查刷新恢复、两阶段题、花园、完整档案、PNG下载、响应式、重测及路由守卫。

交付环境 Chromium 的管理策略禁止导航到本地文件和 HTTP 地址，且限制下载。实际验收采用 about:blank 中载入完整构建HTML的受限浏览器模式 `GARDEN_RESTRICTED_BROWSER=1 python tests/browser.py`：已走通51个选择步骤、两阶段改选、五种植物及15项档案、5–15株调整、PNG编码并验证1080×1620尺寸、票根页在320/390/768/1440宽度无横向溢出、重测、非法跳转守卫，未出现页面JS错误。普通网页上下文的真实刷新持久化、操作系统下载与真实iOS/Android设备尚未复验。正式发布前需按PRD完整验收。
