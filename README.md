# logo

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
