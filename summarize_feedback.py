#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把读者导出的 library-feedback.json 整理成一份中文摘要（打印到终端）。"""
import json
import sys
from collections import Counter
from pathlib import Path

FILES = [Path(p) for p in sys.argv[1:]] or [Path("library-feedback.json")]
items = []
for f in FILES:
    if not f.exists():
        print(f"[跳过] 找不到 {f}")
        continue
    try:
        data = json.loads(f.read_text(encoding="utf-8"))
        if isinstance(data, list):
            items.extend(data)
        else:
            print(f"[跳过] {f} 不是反馈列表")
    except Exception as e:
        print(f"[跳过] {f} 解析失败：{e}")

if not items:
    print("没有可整理的反馈。请先把导出的 library-feedback.json 放到当前目录。")
    sys.exit(0)

print(f"共 {len(items)} 条反馈\n")
print("按类型统计：")
for t, n in Counter(i.get("type", "未分类") for i in items).most_common():
    print(f"  - {t}: {n} 条")

print("\n明细：")
for idx, i in enumerate(items, 1):
    print(f"\n[{idx}] {i.get('type', '未分类')} | {i.get('title', '无标题')}")
    print(f"    时间：{i.get('time', '未知')}")
    if i.get("contact"):
        print(f"    联系：{i.get('contact')}")
    body = str(i.get("content", "")).replace("\n", " ")
    print(f"    内容：{body[:300]}{'…' if len(body) > 300 else ''}")
