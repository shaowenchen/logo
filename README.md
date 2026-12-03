# logo

个人 logo 资源库：收集技术/产品标识，静态页面展示 + 搜索，点击复制路径。

- 站点：GitHub Pages（从 `gh-pages` 分支发布）
- 分支：`dev`（代码与资源，工作分支）、`master`（仅此 README）、`gh-pages`（构建产物）
- 资源：`assets/`（png / svg / webp / jpg / jpeg），当前 83 个
- 清单：`logos.json`（构建时由 `scripts/build.py` 生成：名称、路径、格式、大小、标签）

## 本地预览

```bash
python3 scripts/build.py      # 生成 logos.json 与 dist/
python3 -m http.server -d dist 8000
# 打开 http://localhost:8000
```

## 新增 logo

1. 把文件放进 `assets/`（文件名用小写英文，如 `argocd.png`）
2. `python3 scripts/build.py` 重新生成清单
3. 提交并推到 `dev`，CI 自动构建并发布到 `gh-pages`

## 页面功能

- 关键字搜索：匹配名称、标签、路径
- 格式筛选：PNG / SVG / WebP / JPG
- 点击卡片复制 `assets/xxx.png` 路径
