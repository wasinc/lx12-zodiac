#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CLI ↔ 网页版逐位一致性校验 · Web-parity check

从 `web/index.html`（官方单文件网页版）里抽出计分逻辑，用同一批答案
分别在 JS 与 Python 里算，逐项比对：三字码、冠军生肖、Top6 排名。

运行 / run:
    python3 tests/test_web_parity.py            # 需要 node；没有 node 则跳过
    CASES=2000 python3 tests/test_web_parity.py # 加大样本
"""

import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import lx12 as E        # noqa: E402

WEB_HTML = os.path.join(ROOT, "web", "index.html")
EXTRACTOR = os.path.join(HERE, "_diff_web_extract.js")
RESULTS = os.path.join(HERE, "_tmp", "lx12_web_results.json")


def main():
    node = shutil.which("node") or shutil.which("node.exe")
    if not node:
        print("⏭  node 不可用，跳过网页版一致性校验（scoring 自测请跑 tests/test_lx12.py）")
        return 0
    if not os.path.exists(WEB_HTML):
        print(f"❌ 找不到 {WEB_HTML}")
        return 1

    cases = os.environ.get("CASES", "500")
    print(f"抽取网页版计分逻辑并生成 {cases} 组随机答案…")
    proc = subprocess.run([node, EXTRACTOR, WEB_HTML, cases],
                          capture_output=True, text=True, encoding="utf-8")
    if proc.returncode != 0:
        print("❌ 抽取失败：")
        print(proc.stdout, proc.stderr)
        return 1

    with open(RESULTS, encoding="utf-8") as f:
        web_cases = json.load(f)

    bad_code, bad_top, bad_rank, bad_pct = [], [], [], []
    for c in web_cases:
        answers = [(i, tok[0], int(tok[1]))
                   for i, tok in enumerate(c["ans"].split())]
        r = E.score(answers)
        if r["code"] != c["code"]:
            bad_code.append((c["ans"], r["code"], c["code"]))
        if r["zodiac"] != c["top"]:
            bad_top.append((c["ans"], r["zodiac"], c["top"]))
        mine = [[x["zodiac"], x["total"]] for x in r["ranking"][:6]]
        if mine != c["ranking"]:
            bad_rank.append((c["ans"], mine, c["ranking"]))
        for key, ab in (("energy", ("A", "S")), ("social", ("X", "Y")),
                        ("decision", ("B", "C"))):
            web_key = {"energy": "en", "social": "so", "decision": "de"}[key]
            for side in ab:
                if abs(r["percentages"][key][side] - c[web_key][side]) > 0.05:
                    bad_pct.append((c["ans"], key, side,
                                    r["percentages"][key][side], c[web_key][side]))

    n = len(web_cases)
    print(f"\n样本 {n} 组：")
    print(f"  三字码不一致   {len(bad_code)}")
    print(f"  冠军生肖不一致 {len(bad_top)}")
    print(f"  百分比不一致   {len(bad_pct)}")
    print(f"  Top6 排名不一致 {len(bad_rank)}")
    for label, bad in (("code", bad_code), ("top", bad_top),
                       ("rank", bad_rank), ("pct", bad_pct)):
        for item in bad[:3]:
            print(f"  ! {label}: {item}")

    if bad_code or bad_top or bad_rank or bad_pct:
        print("\n❌ 网页版与 CLI 结果不一致 —— 改了题库/计分请同步两边。")
        return 1
    print(f"\n✅ {n}/{n} 组答案，网页版与 CLI 逐位一致")
    return 0


if __name__ == "__main__":
    sys.exit(main())
