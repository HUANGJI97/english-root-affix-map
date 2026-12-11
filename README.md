# 英语高频词根脑图

英语词根、前缀、后缀 A–Z 静态页面；首屏条目为人工整理，数据集条目来自 Morpheme Dataset。

## 本地预览

```bash
python3 -m http.server 8080
```

浏览器打开 `http://localhost:8080/`。直接用 `file://` 打开时，浏览器可能禁止读取本地 JSON。

## 数据更新

```bash
python3 scripts/build_morpheme_data.py
```

脚本会下载原始 `morphemes.json`，规范化为 `data/morphemes.normalized.json`，供页面静态加载；若本地 JSON 不存在，页面会回退到原始 Morpheme JSON，并在浏览器端完成同样的规范化处理。

## GitHub Pages

仓库默认分支为 `main`，Pages 发布目录为仓库根目录。

## 数据源与许可

- Morpheme Dataset: https://github.com/colingoldberg/morphemes
- License: MIT（见根目录 `LICENSE`）
