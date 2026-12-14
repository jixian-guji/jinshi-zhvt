# -*- coding: utf-8 -*-
"""抽取扩展区字在原文中的上下文，供定字研判。"""
import json, os, re

BASE = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE, "pua_scan.json"), encoding="utf-8") as f:
    scan = json.load(f)
with open(os.path.join(BASE, "vols.json"), encoding="utf-8") as f:
    vols = json.load(f)

ext = {int(k, 16): v for k, v in scan["ext"].items()}
chars = sorted(ext.keys())

out = {}
for ch in chars:
    s = chr(ch)
    ctxs = []
    for v in vols:
        for p in v["paras"]:
            for m in re.finditer(re.escape(s), p):
                a = max(0, m.start() - 12)
                b = min(len(p), m.end() + 12)
                ctxs.append((v["no"], p[a:b]))
    out["U+%05X" % ch] = {"count": ext[ch], "contexts": ctxs[:8]}

with open(os.path.join(BASE, "ext_context.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)

print("chars:", len(chars), "total:", sum(ext.values()))
