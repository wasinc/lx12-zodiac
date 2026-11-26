#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LX-12 生肖人格对齐评测 · 统一命令行引擎
LX-12 Chinese Zodiac Personality Alignment Assessment — one-file CLI engine.

刘师人学 LiuShi RenXue · MIT © 2026 Lew / LXgames
零依赖（Python 3.8+ 标准库），单文件可直接拷走运行。

快速开始 / Quick start:
    python3 scripts/lx12.py test                           # 交互式 12 题 / interactive 12 questions
    python3 scripts/lx12.py score --answers "1=C3 2=A3 ..." # 直接给答案 / score given answers
    python3 scripts/lx12.py report --birth-year 1990       # 完整报告 + 对齐度 / full report
    python3 scripts/lx12.py traditional --year 1990        # 传统生肖 / birth zodiac
    python3 scripts/lx12.py agent-prompt                   # Agent 适配指令 / system prompt snippet
"""

import argparse
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lx12_data as D  # noqa: E402

# Windows 控制台默认 cp936，不改成 utf-8 会崩在 emoji 上
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")  # py3.7+
    except Exception:
        pass

PROFILE_HOME = os.environ.get("LX12_HOME") or os.path.join(
    os.path.expanduser("~"), ".lx12")
PROFILE_PATH = os.path.join(PROFILE_HOME, "profile.json")

LANGS = ("zh", "en")


# ══════════════════════════════════════════════════════════════════════════════
# 解析 · Parsing
# ══════════════════════════════════════════════════════════════════════════════
def parse_answers(raw, lang="zh"):
    """把用户答案串解析成 [(题号0基, 选项, Likert), ...]

    支持两种写法 / accepts two forms:
      A) 带题号： "1=C3 2=A3 3=C2"        (推荐，可只答部分题)
      B) 仅选项： "C3,A3,C2,B3,B3,B3,B3,A2,C4,C3,A3,B3"  (必须 12 个，按题序)

    选项大小写不限；强度 1-5（缺省视为 3）。
    """
    raw = (raw or "").strip().replace("，", " ").replace(",", " ").replace(";", " ")
    if not raw:
        return []
    answers = []
    tokens = raw.split()

    if any("=" in t for t in tokens):                      # 形式 A
        for tok in tokens:
            if "=" not in tok:
                continue
            qpart, apart = tok.split("=", 1)
            ap = _parse_answer(apart)
            if not ap or not qpart.strip().isdigit():
                continue
            qn = int(qpart.strip()) - 1
            if 0 <= qn < len(D.QUESTIONS):
                answers.append((qn, ap[0], ap[1]))
    else:                                                   # 形式 B
        for i, tok in enumerate(tokens):
            ap = _parse_answer(tok)
            if ap and i < len(D.QUESTIONS):
                answers.append((i, ap[0], ap[1]))

    dedup = {}
    for qn, opt, lik in answers:                            # 同题后答覆盖前答
        dedup[qn] = (qn, opt, lik)
    return [dedup[k] for k in sorted(dedup)]


def _parse_answer(text):
    """'C3' / 'c 3' / 'C' → ('C', 3)"""
    text = text.strip().upper().replace(" ", "")
    if not text:
        return None
    opt = text[0]
    if opt not in ("A", "B", "C"):
        return None
    lik = 3
    if len(text) > 1:
        digits = "".join(ch for ch in text[1:] if ch.isdigit())
        if digits:
            lik = int(digits[0])
    return (opt, min(5, max(1, lik)))


# ══════════════════════════════════════════════════════════════════════════════
# 计分 · Scoring
# ══════════════════════════════════════════════════════════════════════════════
def score(answers):
    """answers: [(qn, 'A'|'B'|'C', likert1-5)] → 结果 dict"""
    dim = {"A": 0.0, "S": 0.0, "X": 0.0, "Y": 0.0, "B": 0.0, "C": 0.0}
    zod = {z: 0 for z in D.ZODIAC_ORDER}

    for qn, opt_key, lik in answers:
        w = lik / 3.0
        opt = D.QUESTIONS[qn]["options"]
        chosen = next(o for o in opt if o["k"] == opt_key)
        for d, v in chosen["ds"].items():
            dim[d] += v * w
        for z in chosen["z"]:
            zod[z] += lik

    # 维度百分比（保留 1 位，与官方网页版一致 → 同一组答案两边结果必然相同）
    # 两侧各自四舍五入（不要用 100-hi 反算，否则会出现 0.1% 的显示差异）
    pct = {}
    for d in D.DIMENSIONS:
        tot = dim[d["hi"]] + dim[d["lo"]]
        if tot:
            pct[d["key"]] = {d["hi"]: _round1(dim[d["hi"]] / tot * 100),
                             d["lo"]: _round1(dim[d["lo"]] / tot * 100)}
        else:
            pct[d["key"]] = {d["hi"]: 50.0, d["lo"]: 50.0}

    # 三字码：逐轴独立比较；并列（含浮点累加误差造成的并列）取主动/外向/理性
    # 注意必须用「带横杠」的三字码去比对生肖码，否则 +5 加权会静默失效
    code = "-".join([
        "A" if pct["energy"]["A"] >= pct["energy"]["S"] else "S",
        "X" if pct["social"]["X"] >= pct["social"]["Y"] else "Y",
        "B" if pct["decision"]["B"] >= pct["decision"]["C"] else "C",
    ])

    ranked = []
    for z in D.ZODIAC_ORDER:
        bonus = 5 if D.ZODIAC[z]["code"] == code else 0
        ranked.append({"zodiac": z, "total": zod[z] + bonus, "raw": zod[z],
                       "code_bonus": bonus})
    ranked.sort(key=lambda r: (-r["total"], D.ZODIAC_ORDER.index(r["zodiac"])))

    answered = {a[0] for a in answers}
    return {
        "version": D.VERSION,
        "code": code,
        "zodiac": ranked[0]["zodiac"],
        "dim_scores": dim,
        "percentages": pct,
        "ranking": ranked[:6],
        "answered": len(answered),
        "complete": len(answered) == len(D.QUESTIONS),
        "answers": [{"q": a[0] + 1, "option": a[1], "likert": a[2]} for a in answers],
    }


def _round1(x):
    """四舍五入到 1 位小数（对齐 JS toFixed(1)，避免浮点累加把并列判成失衡）"""
    return math.floor(x * 10 + 0.5) / 10 if x >= 0 else -math.floor(-x * 10 + 0.5) / 10


# ══════════════════════════════════════════════════════════════════════════════
# 传统生肖 & 对齐度 · Birth zodiac & alignment
# ══════════════════════════════════════════════════════════════════════════════
def traditional_zodiac(year):
    """公历年 → 传统生肖 key（2020 鼠年；春节前出生按上一年处理，本函数不做农历精算）"""
    if not year:
        return None
    return D.TRAD_ORDER[(int(year) - 4) % 12]


def alignment(actual_key, trad_key):
    """实际人格生肖 vs 传统生日生肖 的对齐度"""
    if not trad_key:
        return None
    a_code = D.ZODIAC[actual_key]["code"].split("-")
    t_code = D.ZODIAC[trad_key]["code"].split("-")
    diffs = sum(1 for x, y in zip(a_code, t_code) if x != y)
    if actual_key == trad_key:
        tier = "full"
    elif diffs == 0:
        tier = "family"
    elif diffs == 1:
        tier = "adjacent"
    elif diffs == 2:
        tier = "contrast"
    else:
        tier = "mirror"
    info = D.ALIGNMENT_TIERS[tier]
    return {
        "tier": tier, "score": info["score"],
        "label_cn": info["label_cn"], "label_en": info["label_en"],
        "note_cn": info["note_cn"], "note_en": info["note_en"],
        "actual": actual_key, "traditional": trad_key,
        "code_diffs": diffs,
        "actual_code": D.ZODIAC[actual_key]["code"],
        "traditional_code": D.ZODIAC[trad_key]["code"],
    }


# ══════════════════════════════════════════════════════════════════════════════
# 输出 · Rendering
# ══════════════════════════════════════════════════════════════════════════════
def bar(pct, width=18):
    filled = int(round(pct / 100 * width))
    return "█" * filled + "░" * (width - filled)


def zodiac_name(key, lang="zh"):
    z = D.ZODIAC[key]
    return f"{z['emoji']} {z['cn']}" if lang == "zh" else f"{z['emoji']} {z['en']}"


def render_report(result, lang="zh", birth_year=None, name=None):
    """把结果渲染成 Markdown 报告（终端/文件/聊天都能看）"""
    zh = lang == "zh"
    zk = result["zodiac"]
    z = D.ZODIAC[zk]
    p = z["profile"]
    m = z["mgmt"]
    L = []

    title = "你的 LX-12 生肖人格对齐报告" if zh else "Your LX-12 Zodiac Alignment Report"
    L.append(f"# {title}")
    if name:
        L.append(f"\n**{'姓名' if zh else 'Name'}**: {name}  ·  `v{D.VERSION}`")
    L.append("\n---\n")

    # 1. 结论
    L.append(f"## {'一、结论' if zh else '1. Verdict'}\n")
    L.append(f"**{z['emoji']} {z['cn'] if zh else z['en']}** · "
             f"{'三字码' if zh else 'Code'} `{result['code']}`")
    L.append("")
    L.append(f"- **{'原型' if zh else 'Archetype'}**: {p['a_cn'] if zh else p['a_en']}")
    L.append(f"- **{'优势' if zh else 'Strengths'}**: {p['s_cn'] if zh else p['s_en']}")
    L.append(f"- **{'盲区' if zh else 'Watch out'}**: {p['w_cn'] if zh else p['w_en']}")
    L.append(f"- **{'人生建议' if zh else 'Life advice'}**: {p['ad_cn'] if zh else p['ad_en']}")
    if not result["complete"]:
        L.append(f"\n> ⚠️ {'仅回答 %d/%d 题，结果只是趋势。' % (result['answered'], len(D.QUESTIONS)) if zh else 'Only %d/%d questions answered — directional only.' % (result['answered'], len(D.QUESTIONS))}")
    L.append("")

    # 2. 三维坐标
    L.append(f"## {'二、三维坐标' if zh else '2. Three-dimensional coordinates'}\n")
    L.append(f"| {'维度' if zh else 'Dimension'} | {'倾向' if zh else 'Leaning'} | % | {'分布' if zh else 'Spread'} |")
    L.append("|---|---|---|---|")
    for d in D.DIMENSIONS:
        pp = result["percentages"][d["key"]]
        hi_pct = pp[d["hi"]]
        side = d["hi"] if hi_pct >= 50 else d["lo"]
        side_cn = d["hi_cn"] if side == d["hi"] else d["lo_cn"]
        side_en = d["hi_en"] if side == d["hi"] else d["lo_en"]
        shown = max(hi_pct, 100 - hi_pct)
        L.append(f"| {d['label_cn'] if zh else d['label_en']} | {side_cn if zh else side_en} "
                 f"| {shown:.1f}% | `{bar(shown)}` |")
    L.append("")

    # 3. 对齐度
    if birth_year:
        trad = traditional_zodiac(birth_year)
        al = alignment(zk, trad)
        L.append(f"## {'三、对齐度：生日生肖 vs 实际人格' if zh else '3. Alignment: birth zodiac vs actual personality'}\n")
        L.append(f"| | {'生肖' if zh else 'Zodiac'} | {'三字码' if zh else 'Code'} |")
        L.append("|---|---|---|")
        L.append(f"| {'生日（传统）' if zh else 'Birth (traditional)'} | {zodiac_name(trad, lang)} | `{al['traditional_code']}` |")
        L.append(f"| {'实际（人格）' if zh else 'Actual (personality)'} | {zodiac_name(zk, lang)} | `{al['actual_code']}` |")
        L.append("")
        L.append(f"**{'对齐度' if zh else 'Alignment'}: {al['score']}/100 · "
                 f"{al['label_cn'] if zh else al['label_en']}**\n")
        L.append(f"> {al['note_cn'] if zh else al['note_en']}\n")

    # 4. 人生管理包
    L.append(f"## {'四、人生管理包' if zh else '4. Life management pack'}\n")
    L.append(f"- **{'最佳工作节奏' if zh else 'Work rhythm'}**: {m['rh'] if zh else m['rh_en']}")
    L.append(f"- **{'每天三件事' if zh else 'Three things a day'}**: {m['t3'] if zh else m['t3_en']}")
    L.append(f"- **{'压力模式' if zh else 'Stress pattern'}**: {m['st'] if zh else m['st_en']}")
    L.append(f"- **{'最佳恢复' if zh else 'Best recovery'}**: {m['rc'] if zh else m['rc_en']}")
    L.append(f"- **{'危险信号' if zh else 'Danger signal'}**: {m['dg'] if zh else m['dg_en']}")
    L.append(f"- **{'幸福配方' if zh else 'Happiness formula'}**: {m['hp'] if zh else m['hp_en']}")
    L.append("")

    # 5. Agent 适配指令
    L.append(f"## {'五、Agent 适配指令（复制给你的 AI）' if zh else '5. Agent adaptation (paste into your AI)'}\n")
    L.append("```text")
    L.append(agent_prompt(result, lang))
    L.append("```\n")

    # 6. 排名
    L.append(f"## {'六、完整排名' if zh else '6. Full ranking'}\n")
    L.append(f"| # | {'生肖' if zh else 'Zodiac'} | {'码' if zh else 'Code'} | {'得分' if zh else 'Score'} |")
    L.append("|---|---|---|---|")
    for i, r in enumerate(result["ranking"], 1):
        mark = " ←" if r["zodiac"] == zk else ""
        bonus = " *(码匹配+5)*" if r["code_bonus"] and i > 1 else ""
        L.append(f"| {i} | {zodiac_name(r['zodiac'], lang)} | `{D.ZODIAC[r['zodiac']]['code']}` | {r['total']}{bonus}{mark} |")
    L.append("")
    L.append("---\n")
    L.append(D.DISCLAIMER_CN if zh else D.DISCLAIMER_EN)
    return "\n".join(L)


def agent_prompt(result, lang="zh"):
    """生成可直接注入 system prompt 的适配指令"""
    zh = lang == "zh"
    zk = result["zodiac"]
    z = D.ZODIAC[zk]
    p = z["profile"]
    pct = result["percentages"]
    e_hi = "A" if pct["energy"]["A"] >= 50 else "S"
    s_hi = "X" if pct["social"]["X"] >= 50 else "Y"
    d_hi = "B" if pct["decision"]["B"] >= 50 else "C"

    tactics = {
        "A": ("并行给选项、节奏快、少铺垫多结论", "parallel options, fast pace, conclusion first"),
        "S": ("单线程推进、分步确认、给足验证时间", "one thread at a time, step confirmation, room to verify"),
        "X": ("多互动、可讨论、口语化、鼓励共创", "interactive, discussable, conversational, co-create"),
        "Y": ("少打扰、书面化、结论紧凑、深潜模式", "low interruption, written, compact, deep-dive mode"),
        "B": ("给数据、框架、量化对比与逻辑链", "data, frameworks, quantified trade-offs, logic chains"),
        "C": ("给故事、场景、感受与审美表达", "stories, scenarios, feeling and aesthetics"),
    }
    if zh:
        return "\n".join([
            f"用户人格坐标（LX-12 · 刘师人学）：{z['emoji']} {z['cn']} / 三字码 {result['code']}",
            f"原型：{p['a_cn']}",
            f"优势（用起来）：{p['s_cn']}",
            f"盲区（主动补）：{p['w_cn']}",
            f"沟通策略：能量→{tactics[e_hi][0]}；社交→{tactics[s_hi][0]}；决策→{tactics[d_hi][0]}",
            f"工作节奏：{z['mgmt']['rh']}",
            f"危险信号：{z['mgmt']['dg']}",
            "规则：先结论后细节；不谄媚也不说教；在盲区上给具体可执行的下一步，而不是空泛鼓励。",
        ])
    return "\n".join([
        f"User personality (LX-12 · LiuShi RenXue): {z['emoji']} {z['en']} / code {result['code']}",
        f"Archetype: {p['a_en']}",
        f"Strengths (leverage): {p['s_en']}",
        f"Blind spots (compensate): {p['w_en']}",
        f"Communication: energy→{tactics[e_hi][1]}; social→{tactics[s_hi][1]}; decision→{tactics[d_hi][1]}",
        f"Work rhythm: {z['mgmt']['rh_en']}",
        f"Danger signal: {z['mgmt']['dg_en']}",
        "Rules: conclusion first, detail after; no flattery, no lecturing; on blind spots give one concrete next step.",
    ])


# ══════════════════════════════════════════════════════════════════════════════
# 本地档案 · Local profile
# ══════════════════════════════════════════════════════════════════════════════
def save_profile(result, birth_year=None, name=None):
    os.makedirs(PROFILE_HOME, exist_ok=True)
    payload = {
        "name": name,
        "birth_year": birth_year,
        "updated": __import__("datetime").datetime.now().isoformat(timespec="seconds"),
        "result": result,
    }
    with open(PROFILE_PATH, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    return PROFILE_PATH


def load_profile():
    if not os.path.exists(PROFILE_PATH):
        return None
    try:
        with open(PROFILE_PATH, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


# ══════════════════════════════════════════════════════════════════════════════
# 交互式测试 · Interactive test
# ══════════════════════════════════════════════════════════════════════════════
def run_interactive(lang="zh"):
    zh = lang == "zh"
    print(("\n🐲 LX-12 生肖人格对齐评测 · 刘师人学  " if zh
           else "\n🐲 LX-12 Zodiac Personality Test · LiuShi RenXue  ") + f"v{D.VERSION}\n")
    print(("12 道题，每题三选项 + 强度 1-5。选择 A/B/C，再给强度，例如 `B4`。\n"
           if zh else
           "12 questions. Pick A/B/C then intensity 1-5, e.g. `B4`.\n"))
    print(("强度：1=完全不像 2=不太像 3=一般 4=比较像 5=非常像\n"
           if zh else "Intensity: 1=not me 2=not quite 3=neutral 4=mostly me 5=exactly me\n"))

    answers = []
    for i, q in enumerate(D.QUESTIONS, 1):
        print(f"── Q{i}/12 · {q['q_cn'] if zh else q['q_en']}")
        for o in q["options"]:
            print(f"   {o['k']}. {o['t_cn'] if zh else o['t_en']}")
        while True:
            raw = input(("   你的选择 (如 B4): " if zh else "   your pick (e.g. B4): ")).strip()
            ap = _parse_answer(raw)
            if ap:
                answers.append((i - 1, ap[0], ap[1]))
                break
            print("   " + ("请输入 A/B/C 加强度，如 B4" if zh else "Enter A/B/C plus intensity, e.g. B4"))
        print()
    return answers


# ══════════════════════════════════════════════════════════════════════════════
# CLI
# ══════════════════════════════════════════════════════════════════════════════
def _answers_from_args(args):
    if args.answers:
        return parse_answers(args.answers, args.lang), None
    prof = load_profile()
    if prof and prof.get("result", {}).get("answers"):
        ans = [(a["q"] - 1, a["option"], a["likert"]) for a in prof["result"]["answers"]]
        return ans, prof
    return [], None


def main(argv=None):
    ap = argparse.ArgumentParser(
        prog="lx12",
        description="LX-12 生肖人格对齐评测 · Chinese Zodiac Personality Alignment Assessment",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "例子 / examples:\n"
            "  lx12.py test\n"
            "  lx12.py report --answers \"1=C3 2=A3 3=C2 4=B3 5=B3 6=B3 7=B3 8=A2 9=C4 10=C3 11=A3 12=B3\" --birth-year 1990\n"
            "  lx12.py traditional --year 1988\n"
            "  lx12.py agent-prompt --json\n"
        ))
    ap.add_argument("command", nargs="?", default="test",
                    choices=["test", "score", "report", "traditional", "agent-prompt", "profile"],
                    help="test=交互答题 score=直接算分 report=完整报告 traditional=传统生肖 "
                         "agent-prompt=AI适配指令 profile=查看已存档案")
    ap.add_argument("--answers", "-a", help='答案，如 "1=C3 2=A3 3=C2" 或 "C3 A3 C2 ..."')
    ap.add_argument("--birth-year", "--year", "-y", dest="birth_year", type=int,
                    help="出生公历年（算传统生肖与对齐度）")
    ap.add_argument("--name", help="姓名（写进报告）")
    ap.add_argument("--lang", "-l", default="zh", choices=list(LANGS), help="zh / en")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    ap.add_argument("--out", "-o", help="把报告/Markdown 写到文件")
    ap.add_argument("--no-save", action="store_true", help="不写入本地档案")
    args = ap.parse_args(argv)

    # ── traditional ──────────────────────────────────────────────────────────
    if args.command == "traditional":
        year = args.birth_year or 1990
        key = traditional_zodiac(year)
        z = D.ZODIAC[key]
        if args.json:
            print(json.dumps({"year": year, "zodiac": key, "cn": z["cn"], "en": z["en"],
                              "emoji": z["emoji"], "code": z["code"]}, ensure_ascii=False, indent=2))
            return 0
        print(f"\n{year} 年 · 传统生肖：{z['emoji']} {z['cn']}（{z['en']}）  "
              f"该生肖对应的 LX-12 三字码：{z['code']}")
        print({"zh": "（按公历年近似；春节前出生者属上一年）",
               "en": "(Approximated from Gregorian year; births before Lunar New Year belong to the previous year)"}[args.lang])
        print({"zh": "\n下一步：跑 `lx12.py test` 看你实际是哪一型，再看差多少。",
               "en": "\nNext: run `lx12.py test` to see your actual type and the gap."}[args.lang])
        return 0

    # ── profile ──────────────────────────────────────────────────────────────
    if args.command == "profile":
        prof = load_profile()
        if not prof:
            print("尚无本地档案。先跑 `lx12.py test`。" if args.lang == "zh"
                  else "No local profile yet. Run `lx12.py test` first.")
            return 1
        if args.json:
            print(json.dumps(prof, ensure_ascii=False, indent=2))
        else:
            r = prof["result"]
            print(f"\n档案：{PROFILE_PATH}")
            print(f"更新：{prof.get('updated')}  姓名：{prof.get('name') or '-'}  出生年：{prof.get('birth_year') or '-'}")
            print(f"结果：{zodiac_name(r['zodiac'], args.lang)} / {r['code']}")
        return 0

    # ── 需要答案的命令 ────────────────────────────────────────────────────────
    if args.command == "test":
        answers = run_interactive(args.lang)
        prof = None
    else:
        answers, prof = _answers_from_args(args)
        if not answers:
            print({"zh": "没有答案。用 --answers 提供，或直接跑 `lx12.py test`。",
                   "en": "No answers. Pass --answers, or run `lx12.py test`."}[args.lang])
            return 1

    if not answers:
        print("No answers provided." if args.lang == "en" else "没有答案。")
        return 1

    result = score(answers)
    birth_year = args.birth_year or (prof or {}).get("birth_year")
    name = args.name or (prof or {}).get("name")

    if not args.no_save:
        try:
            save_profile(result, birth_year, name)
        except Exception as e:  # 只读环境不致命
            print(f"[warn] profile not saved: {e}", file=sys.stderr)

    if args.command == "agent-prompt":
        out = agent_prompt(result, args.lang)
    elif args.command in ("report", "test"):
        out = render_report(result, args.lang, birth_year, name)
    else:  # score
        if args.json:
            payload = {
                "code": result["code"],
                "zodiac": result["zodiac"],
                "zodiac_cn": D.ZODIAC[result["zodiac"]]["cn"],
                "zodiac_en": D.ZODIAC[result["zodiac"]]["en"],
                "emoji": D.ZODIAC[result["zodiac"]]["emoji"],
                "percentages": result["percentages"],
                "ranking": result["ranking"],
                "complete": result["complete"],
                "answered": result["answered"],
            }
            if birth_year:
                payload["birth_year"] = birth_year
                payload["traditional_zodiac"] = traditional_zodiac(birth_year)
                payload["alignment"] = alignment(result["zodiac"], traditional_zodiac(birth_year))
            print(json.dumps(payload, ensure_ascii=False, indent=2))
            return 0
        out = "\n".join([
            f"{'三字码' if args.lang == 'zh' else 'Code'}: {result['code']}",
            f"{'结果' if args.lang == 'zh' else 'Result'}: {zodiac_name(result['zodiac'], args.lang)}"
            f" ({D.ZODIAC[result['zodiac']]['code']})",
        ])
        for d in D.DIMENSIONS:
            pp = result["percentages"][d["key"]]
            out += (f"\n{d['label_cn'] if args.lang == 'zh' else d['label_en']}: "
                    f"{d['hi']}={pp[d['hi']]:.1f}% / {d['lo']}={pp[d['lo']]:.1f}%")
        out += ("\n" + ("排名: " if args.lang == "zh" else "Ranking: ") +
                " > ".join(zodiac_name(r["zodiac"], args.lang) for r in result["ranking"][:5]))

    if args.json and args.command in ("report", "test", "agent-prompt"):
        payload = {
            "version": D.VERSION,
            "code": result["code"],
            "zodiac": result["zodiac"],
            "emoji": D.ZODIAC[result["zodiac"]]["emoji"],
            "percentages": result["percentages"],
            "ranking": result["ranking"],
            "complete": result["complete"],
            "answers": result["answers"],
        }
        if birth_year:
            payload["birth_year"] = birth_year
            payload["traditional_zodiac"] = traditional_zodiac(birth_year)
            payload["alignment"] = alignment(result["zodiac"], traditional_zodiac(birth_year))
        if args.command == "agent-prompt":
            payload["agent_prompt"] = out
        else:
            payload["report_markdown"] = out
        out = json.dumps(payload, ensure_ascii=False, indent=2)

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(out)
        print(f"saved → {args.out}")
    else:
        print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
