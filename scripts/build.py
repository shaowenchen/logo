#!/usr/bin/env python3
"""生成 logos.json 并组装 dist/（静态站产物）。

用法：
  python3 scripts/build.py           # 生成 logos.json + dist/
  python3 scripts/build.py --manifest-only
"""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
DIST = ROOT / "dist"
STATIC = ["index.html", "app.js", "style.css"]

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".svg", ".gif", ".ico"}
# 文件名里出现这些词时补成标签，便于搜索
TAG_HINTS = {
    "k8s": ["kubernetes", "k8s", "云原生"],
    "kubernetes": ["kubernetes", "k8s", "云原生"],
    "docker": ["容器", "container"],
    "cloud": ["云", "cloud"],
}


def tags_for(stem: str) -> list[str]:
    low = stem.lower()
    tags = [stem]
    for key, extra in TAG_HINTS.items():
        if key in low:
            tags.extend(extra)
    return sorted(set(tags))


def build_manifest() -> list[dict]:
    items = []
    for p in sorted(ASSETS.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in IMAGE_EXTS:
            continue
        rel = p.relative_to(ROOT).as_posix()
        items.append(
            {
                "name": p.stem,
                "file": rel,
                "ext": p.suffix.lower().lstrip("."),
                "size": p.stat().st_size,
                "tags": tags_for(p.stem),
            }
        )
    return items


def main() -> int:
    items = build_manifest()
    manifest = {"count": len(items), "items": items}
    (ROOT / "logos.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    print(f"logos.json: {len(items)} 个 logo")

    if "--manifest-only" in sys.argv:
        return 0

    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)
    for name in STATIC:
        src = ROOT / name
        if src.exists():
            shutil.copy2(src, DIST / name)
    shutil.copy2(ROOT / "logos.json", DIST / "logos.json")
    shutil.copytree(ASSETS, DIST / "assets")
    total = sum(f.stat().st_size for f in DIST.rglob("*") if f.is_file())
    print(f"dist/: {total / 1048576:.1f} MB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
