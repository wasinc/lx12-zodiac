#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LX-12 引擎自测 · Self-tests (零依赖 / no dependencies)

运行 / run:
    python3 tests/test_lx12.py
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import lx12_data as D          # noqa: E402
import lx12 as E               # noqa: E402

FAILS = []


def check(name, cond, detail=""):
    if cond:
        print(f"  ok   {name}")
    else:
        print(f"  FAIL {name}  {detail}")
        FAILS.append(name)


def test_parse():
    print("parse")
    a = E.parse_answers("1=C3 2=A5 3=B2")
    check("带题号解析题数", len(a) == 3, a)
    check("题号 0 基", a[0][0] == 0)
    check("选项与强度", a[1] == (1, "A", 5), a[1])
    b = E.parse_answers("C3,A3,C2,B3,B3,B3,B3,A2,C4,C3,A3,B3")
    check("位置式解析 12 题", len(b) == 12, len(b))
    check("位置式首题", b[0] == (0, "C", 3), b[0])
    check("中文逗号兼容", len(E.parse_answers("1=C3，2=A3")) == 2)
    check("重复题号后答覆盖", E.parse_answers("1=A1 1=C5") == [(0, "C", 5)])
    check("非法输入返回空", E.parse_answers("hello") == [])
    check("强度越界收敛", E.parse_answers("1=C9")[0][2] == 5)


def test_mapping_integrity():
    print("data integrity")
    check("12 生肖齐全", len(D.ZODIAC) == 12, len(D.ZODIAC))
    check("12 道题", len(D.QUESTIONS) == 12, len(D.QUESTIONS))
    for i, q in enumerate(D.QUESTIONS, 1):
        keys = [o["k"] for o in q["options"]]
        check(f"Q{i} 选项 A/B/C", keys == ["A", "B", "C"], keys)
        for o in q["options"]:
            check(f"Q{i}-{o['k']} 生肖 key 合法",
                  all(z in D.ZODIAC for z in o["z"]), o["z"])
    # 三字码必须带横杠（历史 bug：AXB vs A-X-B 让 +5 加权静默失效）
    check("三字码带横杠格式",
          all(len(z["code"].split("-")) == 3 for z in D.ZODIAC.values()),
          [z["code"] for z in D.ZODIAC.values()])
    codes = {z["code"] for z in D.ZODIAC.values()}
    check("只用合法维度字母",
          all(set(c.replace("-", "")) <= set("ASXYBC") for c in codes), codes)
    check("三字码 12 生肖恰好 7 种组合", len(codes) == 7, sorted(codes))


def test_scoring():
    print("scoring")
    # 全 A5 → 主动/外向/理性 → A-X-B 家族
    r = E.score([(i, "A", 5) for i in range(12)])
    check("全 A5 → 三字码 A-X-B", r["code"] == "A-X-B", r["code"])
    check("全 A5 → 落在 A-X-B 生肖", D.ZODIAC[r["zodiac"]]["code"] == "A-X-B", r["zodiac"])
    check("全 A5 → 主动占比 >80%", r["percentages"]["energy"]["A"] > 80,
          r["percentages"]["energy"])

    r2 = E.score([(i, "C", 5) for i in range(12)])
    check("全 C5 → S-Y-C", r2["code"] == "S-Y-C", r2["code"])
    check("全 C5 → 猪", r2["zodiac"] == "pig", r2["zodiac"])

    r3 = E.score([(i, "B", 3) for i in range(12)])
    check("全 B3 → 中性落在 A-X-B/B 侧", r3["code"] == "A-X-B", r3["code"])

    # 码匹配加权确实生效：对手工构造的样本，冠军三字码必须等于结果码
    sample = "1=C3 2=A3 3=C2 4=B3 5=B3 6=B3 7=B3 8=A2 9=C4 10=C3 11=A3 12=B3"
    r4 = E.score(E.parse_answers(sample))
    check("样本冠军码 == 结果码",
          D.ZODIAC[r4["zodiac"]]["code"] == r4["code"],
          (r4["zodiac"], D.ZODIAC[r4["zodiac"]]["code"], r4["code"]))
    check("排名含码匹配加分",
          any(x["code_bonus"] == 5 for x in r4["ranking"]), r4["ranking"][:3])
    check("部分作答可算", E.score(E.parse_answers("1=A5"))["answered"] == 1)

    # 单调性：主动项越多，能量轴 A 占比越高
    few = E.score(E.parse_answers("1=C5 5=C5"))
    many = E.score(E.parse_answers("1=A5 2=A5 3=A5 5=C5"))
    check("A 项增加 → A 占比上升",
          many["percentages"]["energy"]["A"] > few["percentages"]["energy"]["A"],
          (few["percentages"]["energy"], many["percentages"]["energy"]))


def test_traditional():
    print("traditional zodiac")
    check("2020 = 鼠", E.traditional_zodiac(2020) == "rat", E.traditional_zodiac(2020))
    check("1990 = 马", E.traditional_zodiac(1990) == "horse", E.traditional_zodiac(1990))
    check("1988 = 龙", E.traditional_zodiac(1988) == "dragon", E.traditional_zodiac(1988))
    check("1992 = 猴", E.traditional_zodiac(1992) == "monkey", E.traditional_zodiac(1992))
    check("无年份返回 None", E.traditional_zodiac(None) is None)


def test_alignment():
    print("alignment")
    a = E.alignment("dragon", "dragon")
    check("同生肖 → full/100", a["tier"] == "full" and a["score"] == 100, a)
    b = E.alignment("tiger", "dragon")     # 同为 A-X-B
    check("同码不同生肖 → family", b["tier"] == "family" and b["score"] == 82, b)
    c = E.alignment("snake", "dragon")     # A-Y-B vs A-X-B → 差 1 维
    check("差 1 维 → adjacent", c["tier"] == "adjacent" and c["code_diffs"] == 1, c)
    d = E.alignment("pig", "tiger")        # S-Y-C vs A-X-B → 差 3 维
    check("差 3 维 → mirror", d["tier"] == "mirror" and d["code_diffs"] == 3, d)
    check("无传统生肖 → None", E.alignment("pig", None) is None)


def test_render():
    print("render")
    r = E.score(E.parse_answers(
        "1=C3 2=A3 3=C2 4=B3 5=B3 6=B3 7=B3 8=A2 9=C4 10=C3 11=A3 12=B3"))
    md = E.render_report(r, "zh", birth_year=1990, name="测试")
    check("报告含标题", "生肖人格对齐报告" in md)
    check("报告含对齐度", "对齐度" in md)
    check("报告含人生管理包", "人生管理包" in md)
    check("报告含免责声明", "免责声明" in md)
    md_en = E.render_report(r, "en", birth_year=1990)
    check("英文报告", "Zodiac Alignment Report" in md_en and "Disclaimer" in md_en)
    prompt = E.agent_prompt(r, "zh")
    check("适配指令含三字码", r["code"] in prompt)
    prompt_en = E.agent_prompt(r, "en")
    check("英文适配指令", "LX-12" in prompt_en)


def test_cli():
    print("cli")
    import io
    import contextlib
    import tempfile

    def run(argv):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = E.main(argv)
        return code, buf.getvalue()

    with tempfile.TemporaryDirectory() as td:
        os.environ["LX12_HOME"] = td
        E.PROFILE_HOME = td
        E.PROFILE_PATH = os.path.join(td, "profile.json")

        code, out = run(["traditional", "--year", "1990"])
        check("traditional 退出码 0", code == 0)
        check("traditional 输出马", "马" in out, out[:80])

        code, out = run(["score", "--answers", "1=A5 2=A5 3=A5 4=A5 5=A5 6=A5 7=A5 8=A5 9=A5 10=A5 11=A5 12=A5"])
        check("score 输出三字码", "A-X-B" in out, out[:120])

        code, out = run(["report", "--answers",
                         "1=C3 2=A3 3=C2 4=B3 5=B3 6=B3 7=B3 8=A2 9=C4 10=C3 11=A3 12=B3",
                         "--birth-year", "1990"])
        check("report 输出 Markdown", out.startswith("# "), out[:60])

        code, out = run(["agent-prompt"])
        check("agent-prompt 读本地档案", "LX-12" in out, out[:80])

        code, out = run(["profile"])
        check("profile 可读回", "档案" in out, out[:80])

        out_path = os.path.join(td, "r.md")
        code, out = run(["report", "--out", out_path])
        check("--out 落盘", os.path.exists(out_path) and os.path.getsize(out_path) > 500)

    # JSON 输出可被解析
    code, out = run(["score", "--json", "--answers",
                     "1=A5 2=A5 3=A5 4=A5 5=A5 6=A5 7=A5 8=A5 9=A5 10=A5 11=A5 12=A5"])
    import json
    try:
        payload = json.loads(out)
        check("JSON 合法", payload["code"] == "A-X-B", payload.get("code"))
    except Exception as ex:
        check("JSON 合法", False, ex)


def main():
    print(f"LX-12 self-test · data v{D.VERSION}\n")
    for t in (test_parse, test_mapping_integrity, test_scoring,
              test_traditional, test_alignment, test_render, test_cli):
        t()
        print()
    if FAILS:
        print(f"❌ {len(FAILS)} 项失败: {FAILS}")
        return 1
    print("✅ 全部通过 / all tests passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
