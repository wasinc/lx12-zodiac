#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LX-12 数据层 · Data layer
刘师人学 LiuShi RenXue · 十二生肖人格体系 (Chinese Zodiac Personality System)
Licence: MIT © 2026 Lew / LXgames

本文件只放数据，不放逻辑：12 生肖原型、12 道题、传统生肖映射、对齐度分档。
This file holds data only — no logic. Edit here to extend the model.
"""

VERSION = "3.0.0"

# ── 生肖顺序（与测试无关，固定用于输出与排行去重） ────────────────────────────
ZODIAC_ORDER = [
    "rat", "ox", "tiger", "rabbit", "dragon", "snake",
    "horse", "sheep", "monkey", "rooster", "dog", "pig",
]

# 传统生肖（农历年）顺序：year 2020 = 鼠
TRAD_ORDER = ZODIAC_ORDER

# ── 12 生肖原型 ───────────────────────────────────────────────────────────────
# code 三字码：能量 A(主动)/S(沉稳) · 社交 X(外向)/Y(内敛) · 决策 B(理性)/C(感性)
# profile: a=原型隐喻 ar archetype · s=优势 strengths · w=盲区 weakness · ad=人生建议 advice
# mgmt  = 人生管理包（中文权威版，按人格类型给节奏/三件事/压力/恢复/危险信号/幸福）
ZODIAC = {
    "rat": {
        "cn": "鼠", "en": "Rat", "emoji": "🐭", "code": "S-Y-B",
        "profile": {
            "a_cn": "诸葛亮式谋士 — 运筹帷幄之中，决胜千里之外",
            "a_en": "Zhuge Liang-style strategist — winning from the tent before the battle",
            "s_cn": "聪明机敏，环境适应力极强，社交八面玲珑，危机嗅觉敏锐",
            "s_en": "Quick-witted, highly adaptive, socially deft, sharp crisis radar",
            "w_cn": "容易过度思虑，安全感需求高，算得太细",
            "w_en": "Overthinks, craves certainty, over-calculates",
            "ad_cn": "信任直觉但别过度分析 —— 你的智慧已经够用了",
            "ad_en": "Trust your intuition; stop the extra analysis — you already know enough",
        },
        "mgmt": {
            "rh": "深潜制：上午单线程处理判断类硬活，每天设一个「不再补数据、现在就拍板」的强制截止",
            "t3": "① 一件需要判断力的硬事（不放最后） ② 一次风险/漏洞盘点 ③ 断网2小时",
            "st": "思虑过度、失眠", "rc": "把脑内循环写下来，外包给纸或系统",
            "dg": "分析瘫痪 —— 方案齐了还不拍板", "hp": "解开一个复杂谜题",
            "rh_en": "Deep-work block: hard judgement tasks in the morning, one hard deadline to decide today",
            "t3_en": "1) one judgement-heavy task  2) one risk/leak review  3) two hours offline",
            "st_en": "Overthinking, insomnia", "rc_en": "Write the loop down and outsource it",
            "dg_en": "Analysis paralysis — a finished plan never shipped", "hp_en": "Cracking a complex puzzle",
        },
    },
    "ox": {
        "cn": "牛", "en": "Ox", "emoji": "🐮", "code": "S-Y-B",
        "profile": {
            "a_cn": "愚公移山式工匠 — 不耍花招，用汗水说话",
            "a_en": "Yu Gong-style builder — no tricks, just steady effort",
            "s_cn": "极致执行力与耐心，说到做到，团队最坚实的后盾",
            "s_en": "Elite execution and patience, keeps promises, the team's bedrock",
            "w_cn": "固执，对新事物接受较慢",
            "w_en": "Stubborn, slow to adopt the new",
            "ad_cn": "偶尔抬头看路 —— 世界在变，坚韧配上灵活会更无敌",
            "ad_en": "Look up now and then — resilience plus flexibility is unstoppable",
        },
        "mgmt": {
            "rh": "固定块：连续时间做深潜，不切窗口、不接急活，每周留一次「抬头看路」的时间",
            "t3": "① 推进一项目标的实质一步 ② 一次与外界对齐（防闭门造车） ③ 身体活动30分钟",
            "st": "过劳耗竭", "rc": "体力活动释放",
            "dg": "固执硬扛，拒绝变通到撞墙", "hp": "完整交付一件有意义的事",
            "rh_en": "Fixed blocks: deep, uninterrupted work; one weekly slot to look up and re-align",
            "t3_en": "1) real progress on one goal  2) one outside alignment  3) 30 min physical activity",
            "st_en": "Burnout from overwork", "rc_en": "Physical activity",
            "dg_en": "Stubbornly pushing until you hit the wall", "hp_en": "Fully delivering something meaningful",
        },
    },
    "tiger": {
        "cn": "虎", "en": "Tiger", "emoji": "🐯", "code": "A-X-B",
        "profile": {
            "a_cn": "将军型领袖 — 兵贵神速，将在谋更在勇",
            "a_en": "General-type leader — speed is the essence, courage above all",
            "s_cn": "天生的领导者，决断力MAX，危机里第一个扛事",
            "s_en": "Born leader, decisive, first to take the hit in a crisis",
            "w_cn": "急于求成，有时过于强势",
            "w_en": "Impatient, can be overbearing",
            "ad_cn": "速度是你的武器，但倾听是你的盾牌",
            "ad_en": "Speed is your weapon; listening is your shield",
        },
        "mgmt": {
            "rh": "冲刺制：3天一个短目标，结束后强制复盘窗口，不给自己连续冲刺的机会",
            "t3": "① 今天必须拍板的一件事 ② 听一个反对意见并复述它 ③ 一次高强度运动",
            "st": "急火攻心、易怒", "rc": "高强度运动",
            "dg": "为速度牺牲质量与关系", "hp": "赢下一场硬仗",
            "rh_en": "Sprint regime: 3-day targets, then a forced review window — never back-to-back sprints",
            "t3_en": "1) decide the one thing today  2) hear an objection and repeat it back  3) hard workout",
            "st_en": "Hot-headed irritability", "rc_en": "High-intensity training",
            "dg_en": "Trading quality and relationships for speed", "hp_en": "Winning a hard fight",
        },
    },
    "rabbit": {
        "cn": "兔", "en": "Rabbit", "emoji": "🐰", "code": "S-X-C",
        "profile": {
            "a_cn": "艺术家型外交家 — 用温柔改变世界",
            "a_en": "Artist-diplomat — changing the world gently",
            "s_cn": "极高的情绪智力，审美超群，天生的冲突平衡者",
            "s_en": "High emotional intelligence, superb taste, natural conflict balancer",
            "w_cn": "回避冲突，容易精神内耗",
            "w_en": "Avoids conflict, burns energy internally",
            "ad_cn": "温柔是超能力，别怕偶尔亮出爪子",
            "ad_en": "Gentleness is a superpower — show the claws once in a while",
        },
        "mgmt": {
            "rh": "协作节奏：把「回避冲突」换成「提前表态」，每天给自己留一段无社交的安静时间",
            "t3": "① 一次高质量协作 ② 一次明确表态（不绕弯） ③ 一段独处的安静",
            "st": "情绪耗竭", "rc": "艺术/自然疗愈",
            "dg": "社交退缩与精神内耗", "hp": "让一段关系变和谐",
            "rh_en": "Collaborative rhythm: state your position early instead of avoiding conflict; keep quiet solo time daily",
            "t3_en": "1) one high-quality collaboration  2) one straight-talking position  3) one quiet solo stretch",
            "st_en": "Emotional exhaustion", "rc_en": "Art / nature therapy",
            "dg_en": "Withdrawing and burning out internally", "hp_en": "Making a relationship harmonious",
        },
    },
    "dragon": {
        "cn": "龙", "en": "Dragon", "emoji": "🐲", "code": "A-X-B",
        "profile": {
            "a_cn": "马斯克式创业者 — 改变世界是日常操作",
            "a_en": "Musk-style founder — changing the world is a Tuesday",
            "s_cn": "超乎常人的远见与格局，魅力四射，敢于颠覆",
            "s_en": "Rare vision and scale, charisma, willing to disrupt",
            "w_cn": "好高骛远，容易自负",
            "w_en": "Over-ambitious, can be arrogant",
            "ad_cn": "梦想再大也要一步一步走，找几个接地气的伙伴帮你落地",
            "ad_en": "Dream big, walk step by step — get grounded partners to land it",
        },
        "mgmt": {
            "rh": "愿景制：每周一次落地会，把大目标切成「一周能交付的小块」，进度不靠感觉靠台账",
            "t3": "① 推进愿景的关键一步 ② 一次与接地气伙伴的对齐 ③ 记录一个被验证/推翻的假设",
            "st": "愿景耗竭、自我膨胀", "rc": "战略撤退与独处思考",
            "dg": "好高骛远，摊子铺太大", "hp": "看到一个大胆设想变成现实",
            "rh_en": "Vision cadence: weekly landing review, cut big goals into week-sized deliverables, track on a ledger not a feeling",
            "t3_en": "1) one key step toward the vision  2) align with a grounded partner  3) log one assumption proven or killed",
            "st_en": "Vision burnout, grandiosity", "rc_en": "Strategic retreat and solitude",
            "dg_en": "Too many fronts open at once", "hp_en": "Watching a bold idea land for real",
        },
    },
    "snake": {
        "cn": "蛇", "en": "Snake", "emoji": "🐍", "code": "A-Y-B",
        "profile": {
            "a_cn": "司马懿式军师 — 不出手则已，出手必杀",
            "a_en": "Sima Yi-style tactician — one strike, when it counts",
            "s_cn": "极致战略思维，一眼看穿本质，情绪控制力强",
            "s_en": "Elite strategic thinking, sees through to the essence, iron emotional control",
            "w_cn": "多疑谨慎，社交疏离，容易错失时机",
            "w_en": "Wary, socially distant, misses windows",
            "ad_cn": "60分的行动胜过100分的空想",
            "ad_en": "A 60-point action beats a 100-point daydream",
        },
        "mgmt": {
            "rh": "研究制：上午深读、下午输出；给自己设「够好就发」的硬截止，60分交付优于100分空想",
            "t3": "① 一次深度钻研 ② 一次把半成品交付出去 ③ 一段无输入的独处",
            "st": "精神疲劳、社交疏离", "rc": "独处+阅读",
            "dg": "犬儒化与过度谨慎错失时机", "hp": "看穿一件事的本质",
            "rh_en": "Research regime: deep reading in the morning, ship in the afternoon, hard 'good enough' deadline",
            "t3_en": "1) one deep dive  2) ship one half-finished thing  3) one input-free solo stretch",
            "st_en": "Mental fatigue, detachment", "rc_en": "Solitude plus reading",
            "dg_en": "Cynicism and missed windows from over-caution", "hp_en": "Seeing through to the truth of a thing",
        },
    },
    "horse": {
        "cn": "马", "en": "Horse", "emoji": "🐴", "code": "A-X-B",
        "profile": {
            "a_cn": "拓荒者式冒险家 — 生命不息，折腾不止",
            "a_en": "Pioneer-adventurer — life is meant to be explored",
            "s_cn": "无穷的热情与能量，说到就做到的执行力，社交明星",
            "s_en": "Boundless energy, immediate execution, social magnetism",
            "w_cn": "三分钟热度，不喜束缚，收不了尾",
            "w_en": "Short attention span, hates constraints, poor endings",
            "ad_cn": "热情是天赋，持久力是修炼 —— 找个互补的伙伴帮你收尾",
            "ad_en": "Passion is a gift, persistence is a discipline — find the partner who closes",
        },
        "mgmt": {
            "rh": "短跑循环：25分钟冲刺+5分钟休息，大目标切到「今天就能完成」的颗粒度",
            "t3": "① 一个快速可见的成果 ② 一次社交充电 ③ 给一件没收尾的事收口",
            "st": "能量崩盘", "rc": "社交恢复",
            "dg": "三分钟热度、承诺过多", "hp": "开启一件新鲜事",
            "rh_en": "Sprint cycling: 25/5 pomodoro, cut goals down to today-sized pieces",
            "t3_en": "1) one visible quick win  2) one social recharge  3) close one loose end",
            "st_en": "Energy crash", "rc_en": "Social recovery",
            "dg_en": "Three-minute enthusiasm, over-commitment", "hp_en": "Starting something brand new",
        },
    },
    "sheep": {
        "cn": "羊", "en": "Sheep", "emoji": "🐑", "code": "S-X-C",
        "profile": {
            "a_cn": "宫崎骏式创作者 — 用温柔的故事治愈世界",
            "a_en": "Miyazaki-style creator — healing the world with gentle stories",
            "s_cn": "天生的艺术审美与创造力，超强同理心，团队的温暖源",
            "s_en": "Natural artistic taste and creativity, deep empathy, the team's warmth",
            "w_cn": "优柔寡断，容易被他人的意见左右",
            "w_en": "Indecisive, easily swayed",
            "ad_cn": "善良是礼物，但不是所有人都值得你退让",
            "ad_en": "Kindness is a gift — not everyone deserves your compromise",
        },
        "mgmt": {
            "rh": "创作流：固定创作时段但不排满，用「先做完再做好」破优柔，每天做一次明确拒绝",
            "t3": "① 一次创作输出 ② 一次与同伴的共创 ③ 一次明确说「不」",
            "st": "共情疲劳", "rc": "创作性独处",
            "dg": "过度退让、被别人左右", "hp": "创造出美的东西",
            "rh_en": "Creative flow: fixed but uncluttered creation slots; 'finish first, polish later'; one clear 'no' a day",
            "t3_en": "1) one creative output  2) one co-creation  3) one clear 'no'",
            "st_en": "Empathy fatigue", "rc_en": "Creative solitude",
            "dg_en": "Over-accommodating, swayed by everyone", "hp_en": "Making something beautiful",
        },
    },
    "monkey": {
        "cn": "猴", "en": "Monkey", "emoji": "🐵", "code": "A-X-C",
        "profile": {
            "a_cn": "孙悟空式天才 — 七十二变，总有一招破局",
            "a_en": "Sun Wukong-style genius — 72 transformations, one always breaks through",
            "s_cn": "过人的聪明才智，反应神速，用创意破局",
            "s_en": "Exceptional wit, lightning reactions, creative breakthroughs",
            "w_cn": "专注力是硬伤，容易半途而废，爱走捷径",
            "w_en": "Focus is the weak point, abandons mid-way, loves shortcuts",
            "ad_cn": "才华不缺，缺的是深耕 —— 选一件事，死磕到底",
            "ad_en": "Talent isn't the gap, depth is — pick one thing and go all the way",
        },
        "mgmt": {
            "rh": "主题制：同时只允许开一个新摊子，旧摊子必须先收尾才能开新的",
            "t3": "① 学一个新东西 ② 解一个有趣难题 ③ 把一件事做完（不是再做新的）",
            "st": "无聊压力", "rc": "新奇刺激",
            "dg": "注意力涣散、半途而废", "hp": "学会一项新技能",
            "rh_en": "One-new-thing rule: only one new front open at a time; close the old one first",
            "t3_en": "1) learn one new thing  2) crack one fun problem  3) finish one thing (not start another)",
            "st_en": "Boredom stress", "rc_en": "Novel stimulation",
            "dg_en": "Scattered focus, abandoned projects", "hp_en": "Learning a new skill",
        },
    },
    "rooster": {
        "cn": "鸡", "en": "Rooster", "emoji": "🐔", "code": "A-X-B",
        "profile": {
            "a_cn": "乔布斯式产品经理 — 完美不是选择，是唯一标准",
            "a_en": "Jobs-style product manager — perfect isn't an option, it's the standard",
            "s_cn": "无懈可击的执行标准，时间管理能力超群",
            "s_en": "Impeccable standards, master of time management",
            "w_cn": "挑剔刻板，缺乏灵活性",
            "w_en": "Critical, rigid, inflexible",
            "ad_cn": "完美是方向不是终点 —— 偶尔的「够好了」也是一种智慧",
            "ad_en": "Perfect is a direction, not a destination — 'good enough' is wisdom too",
        },
        "mgmt": {
            "rh": "结构化冲刺+检查清单；同时给流程设一个「够好即交付」的标准，允许不完美收尾",
            "t3": "① 按清单推进的关键项 ② 一次标准校准 ③ 一次允许自己不完美",
            "st": "完美压力", "rc": "精密型爱好",
            "dg": "工作狂与刻板僵化", "hp": "把一件事做到标准",
            "rh_en": "Structured sprints plus checklists; define a 'good enough to ship' bar and allow imperfect endings",
            "t3_en": "1) the checklist's key item  2) one standard calibration  3) one deliberate imperfection",
            "st_en": "Perfection pressure", "rc_en": "Precision hobbies",
            "dg_en": "Workaholism and rigidity", "hp_en": "Bringing something up to standard",
        },
    },
    "dog": {
        "cn": "狗", "en": "Dog", "emoji": "🐶", "code": "S-X-B",
        "profile": {
            "a_cn": "关羽式守护者 — 义字当头，生死相托",
            "a_en": "Guan Yu-style guardian — loyalty above all",
            "s_cn": "无可挑剔的忠诚与责任感，正义感MAX",
            "s_en": "Unmatched loyalty and responsibility, strong sense of justice",
            "w_cn": "过分操心，容易焦虑，什么都自己扛",
            "w_en": "Over-worries, anxious, carries everything alone",
            "ad_cn": "世界没你想的那么危险 —— 放松一点，你也值得被照顾",
            "ad_en": "The world is safer than you think — relax, you deserve care too",
        },
        "mgmt": {
            "rh": "稳定例行+明确的责任边界；每天留一段「今天不为任何人操心」的时间",
            "t3": "① 尽到本职的关键一事 ② 一次对外求助（别自己扛） ③ 一次真正的休息",
            "st": "照顾者耗竭", "rc": "被别人照顾",
            "dg": "过度警惕与焦虑内耗", "hp": "帮到需要帮助的人",
            "rh_en": "Stable routine with explicit responsibility boundaries; one daily slot of 'worrying about nobody'",
            "t3_en": "1) the one duty that matters  2) one ask for help  3) one real rest",
            "st_en": "Caregiver burnout", "rc_en": "Being taken care of",
            "dg_en": "Hyper-vigilance and anxious depletion", "hp_en": "Helping someone who needs it",
        },
    },
    "pig": {
        "cn": "猪", "en": "Pig", "emoji": "🐷", "code": "S-Y-C",
        "profile": {
            "a_cn": "苏东坡式生活家 — 竹杖芒鞋轻胜马，谁怕？",
            "a_en": "Su Dongpo-style life artist — bamboo staff and straw sandals, who's afraid?",
            "s_cn": "天生的乐天派，真诚待人毫无保留，包容力极强",
            "s_en": "Natural optimist, utterly genuine, immensely inclusive",
            "w_cn": "容易懈怠，缺乏紧迫感，太容易相信别人",
            "w_en": "Prone to slack, no urgency, too trusting",
            "ad_cn": "快乐是天赋，但别让它成为怠惰的借口",
            "ad_en": "Joy is a gift — don't let it become the excuse for inaction",
        },
        "mgmt": {
            "rh": "舒适节奏+一个外部截止线（靠伙伴或日历催你），把享受生活也排进日程",
            "t3": "① 一件有截止时间的事 ② 一次享受生活的时刻 ③ 一次主动链接他人",
            "st": "逃避型压力", "rc": "愉悦活动",
            "dg": "拖延与安逸成瘾", "hp": "享受当下的简单快乐",
            "rh_en": "Comfortable pace plus one external deadline (a partner or calendar chases you); schedule the enjoyment too",
            "t3_en": "1) one thing with a deadline  2) one moment of real enjoyment  3) one proactive reach-out",
            "st_en": "Avoidance stress", "rc_en": "Pleasurable activities",
            "dg_en": "Procrastination and comfort addiction", "hp_en": "Savour the simple joy of now",
        },
    },
}

# ── 12 道题（v3：Likert 1-5 × 三选项） ────────────────────────────────────────
# ds = dim_score 维度基础分 · z = 该选项加分的生肖（累加 Likert 原值）
QUESTIONS = [
    {"dim": "energy",
     "q_cn": "💼 接到一个重要新项目，你通常怎么做？",
     "q_en": "💼 Given an important new project, you usually:",
     "options": [
         {"k": "A", "t_cn": "立刻动手，先做再说", "t_en": "Jump in and act first",
          "ds": {"A": 5, "S": 1}, "z": ["tiger", "dragon", "horse", "monkey", "rooster"]},
         {"k": "B", "t_cn": "先调研分析再行动", "t_en": "Research and analyse first",
          "ds": {"A": 3, "S": 3}, "z": ["snake", "rat", "ox", "dog"]},
         {"k": "C", "t_cn": "反复推演确保万无一失", "t_en": "Simulate until nothing can fail",
          "ds": {"A": 1, "S": 5}, "z": ["rabbit", "sheep", "pig"]},
     ]},
    {"dim": "energy",
     "q_cn": "🔥 遇到突发危机，你的本能反应是？",
     "q_en": "🔥 Facing a sudden crisis, your instinct is:",
     "options": [
         {"k": "A", "t_cn": "冲上去控制局面", "t_en": "Charge in and take control",
          "ds": {"A": 5, "S": 1}, "z": ["tiger", "dragon", "horse", "monkey"]},
         {"k": "B", "t_cn": "稳住，先看清形势", "t_en": "Hold steady, read the situation",
          "ds": {"A": 3, "S": 3}, "z": ["snake", "rat", "rooster", "dog", "ox"]},
         {"k": "C", "t_cn": "等别人先动，在后面支援", "t_en": "Let others move first, support from behind",
          "ds": {"A": 1, "S": 5}, "z": ["rabbit", "sheep", "pig"]},
     ]},
    {"dim": "energy",
     "q_cn": "🎯 你更认同哪种工作节奏？",
     "q_en": "🎯 Which work rhythm fits you?",
     "options": [
         {"k": "A", "t_cn": "多线程并进，同时做几件事", "t_en": "Multi-thread, several things at once",
          "ds": {"A": 5, "S": 1}, "z": ["monkey", "horse", "tiger", "rooster"]},
         {"k": "B", "t_cn": "看情况灵活调整", "t_en": "Flexible, depends on the day",
          "ds": {"A": 3, "S": 3}, "z": ["dragon", "snake", "rat", "dog"]},
         {"k": "C", "t_cn": "单线程，一次只做一件事", "t_en": "Single-thread, one thing at a time",
          "ds": {"A": 1, "S": 5}, "z": ["ox", "rabbit", "sheep", "pig"]},
     ]},
    {"dim": "energy",
     "q_cn": "⚡ 朋友说你做决定时最像？",
     "q_en": "⚡ When you decide, friends say you are:",
     "options": [
         {"k": "A", "t_cn": "快刀斩乱麻", "t_en": "Quick and decisive",
          "ds": {"A": 5, "S": 1}, "z": ["tiger", "dragon", "horse", "rooster"]},
         {"k": "B", "t_cn": "权衡利弊后再决定", "t_en": "Weigh the pros and cons first",
          "ds": {"A": 3, "S": 3}, "z": ["rat", "monkey", "ox", "dog", "sheep"]},
         {"k": "C", "t_cn": "慢慢来不着急", "t_en": "Take your time, no rush",
          "ds": {"A": 1, "S": 5}, "z": ["snake", "rabbit", "pig"]},
     ]},
    {"dim": "social",
     "q_cn": "🎉 周末你最想怎么过？",
     "q_en": "🎉 Your ideal weekend is:",
     "options": [
         {"k": "A", "t_cn": "组局约朋友，越热闹越好", "t_en": "Throw a gathering, the livelier the better",
          "ds": {"X": 5, "Y": 1}, "z": ["tiger", "monkey", "horse", "dragon", "rooster"]},
         {"k": "B", "t_cn": "小范围聚聚，三五好友", "t_en": "A small circle, two or three friends",
          "ds": {"X": 3, "Y": 3}, "z": ["rabbit", "sheep", "dog", "ox", "pig"]},
         {"k": "C", "t_cn": "一个人呆着谁也别找我", "t_en": "Stay alone, don't look for me",
          "ds": {"X": 1, "Y": 5}, "z": ["snake", "rat"]},
     ]},
    {"dim": "social",
     "q_cn": "💬 在团队里你通常扮演什么角色？",
     "q_en": "💬 Your role in a team is:",
     "options": [
         {"k": "A", "t_cn": "活跃气氛、带动讨论", "t_en": "Energise the room, spark discussion",
          "ds": {"X": 5, "Y": 1}, "z": ["monkey", "horse", "tiger", "dragon", "rooster"]},
         {"k": "B", "t_cn": "认真干活、偶尔插话", "t_en": "Do the work, chime in now and then",
          "ds": {"X": 3, "Y": 3}, "z": ["ox", "rabbit", "sheep", "dog"]},
         {"k": "C", "t_cn": "默默做完自己的事", "t_en": "Quietly finish my own part",
          "ds": {"X": 1, "Y": 5}, "z": ["snake", "rat", "pig"]},
     ]},
    {"dim": "social",
     "q_cn": "📱 社交软件上你一般是？",
     "q_en": "📱 On social apps you are:",
     "options": [
         {"k": "A", "t_cn": "发言活跃，啥群都聊", "t_en": "Active, chatting in every group",
          "ds": {"X": 5, "Y": 1}, "z": ["tiger", "horse", "monkey", "rooster"]},
         {"k": "B", "t_cn": "偶尔冒泡选择性回复", "t_en": "Pop up occasionally, reply selectively",
          "ds": {"X": 3, "Y": 3}, "z": ["dragon", "dog", "ox", "rabbit", "sheep"]},
         {"k": "C", "t_cn": "基本不发言只看不说", "t_en": "Mostly read, rarely post",
          "ds": {"X": 1, "Y": 5}, "z": ["snake", "rat", "pig"]},
     ]},
    {"dim": "social",
     "q_cn": "🤝 认识新朋友时你更倾向于？",
     "q_en": "🤝 Meeting new people, you tend to:",
     "options": [
         {"k": "A", "t_cn": "主动加好友找话题聊", "t_en": "Proactively connect and open topics",
          "ds": {"X": 5, "Y": 1}, "z": ["monkey", "horse", "tiger", "rooster"]},
         {"k": "B", "t_cn": "友善但等对方先开口", "t_en": "Friendly, but wait for them to speak",
          "ds": {"X": 3, "Y": 3}, "z": ["dragon", "ox", "rabbit", "dog", "sheep"]},
         {"k": "C", "t_cn": "能不聊就不聊", "t_en": "Avoid talking if possible",
          "ds": {"X": 1, "Y": 5}, "z": ["snake", "rat", "pig"]},
     ]},
    {"dim": "decision",
     "q_cn": "📊 做重要决策时你更依赖？",
     "q_en": "📊 For important decisions you rely on:",
     "options": [
         {"k": "A", "t_cn": "数据和逻辑分析", "t_en": "Data and logic",
          "ds": {"B": 5, "C": 1}, "z": ["snake", "rat", "rooster", "ox", "dog", "tiger"]},
         {"k": "B", "t_cn": "兼顾理性和感受", "t_en": "Balance reason and feeling",
          "ds": {"B": 3, "C": 3}, "z": ["dragon", "horse", "monkey"]},
         {"k": "C", "t_cn": "直觉和内心感受", "t_en": "Intuition and feelings",
          "ds": {"B": 1, "C": 5}, "z": ["rabbit", "sheep", "pig"]},
     ]},
    {"dim": "decision",
     "q_cn": "🎬 你看电影更容易被什么打动？",
     "q_en": "🎬 In a film you are moved by:",
     "options": [
         {"k": "A", "t_cn": "精妙的剧情逻辑", "t_en": "Clever plot logic",
          "ds": {"B": 5, "C": 1}, "z": ["snake", "rat", "rooster", "tiger", "ox"]},
         {"k": "B", "t_cn": "视听震撼和创意", "t_en": "Visual impact and invention",
          "ds": {"B": 3, "C": 3}, "z": ["dragon", "horse", "monkey", "dog"]},
         {"k": "C", "t_cn": "感人的情感故事", "t_en": "A touching human story",
          "ds": {"B": 1, "C": 5}, "z": ["rabbit", "sheep", "pig"]},
     ]},
    {"dim": "decision",
     "q_cn": "🤔 朋友找你倾诉时你通常？",
     "q_en": "🤔 When a friend confides in you:",
     "options": [
         {"k": "A", "t_cn": "分析问题出主意", "t_en": "Analyse the problem and advise",
          "ds": {"B": 5, "C": 1}, "z": ["snake", "rat", "rooster", "ox", "tiger", "dog"]},
         {"k": "B", "t_cn": "先听完再给建议", "t_en": "Listen it all out, then advise",
          "ds": {"B": 3, "C": 3}, "z": ["dragon", "horse", "monkey"]},
         {"k": "C", "t_cn": "陪TA一起感受情绪", "t_en": "Sit with their feelings",
          "ds": {"B": 1, "C": 5}, "z": ["rabbit", "sheep", "pig"]},
     ]},
    {"dim": "decision",
     "q_cn": "💡 你更欣赏哪种人？",
     "q_en": "💡 You admire people who are:",
     "options": [
         {"k": "A", "t_cn": "头脑清晰、逻辑严密的人", "t_en": "Clear-headed and rigorous",
          "ds": {"B": 5, "C": 1}, "z": ["snake", "rat", "rooster", "tiger", "ox"]},
         {"k": "B", "t_cn": "有才华又有温度的人", "t_en": "Talented and warm",
          "ds": {"B": 3, "C": 3}, "z": ["dragon", "horse", "monkey", "dog"]},
         {"k": "C", "t_cn": "真实、重情重义的人", "t_en": "Genuine and heartfelt",
          "ds": {"B": 1, "C": 5}, "z": ["rabbit", "sheep", "pig"]},
     ]},
]

# ── 维度定义 ─────────────────────────────────────────────────────────────────
DIMENSIONS = [
    {"key": "energy", "label_cn": "能量", "label_en": "Energy",
     "hi": "A", "lo": "S", "hi_cn": "主动", "lo_cn": "沉稳",
     "hi_en": "Active", "lo_en": "Stable"},
    {"key": "social", "label_cn": "社交", "label_en": "Social",
     "hi": "X", "lo": "Y", "hi_cn": "外向", "lo_cn": "内敛",
     "hi_en": "Extroverted", "lo_en": "Introverted"},
    {"key": "decision", "label_cn": "决策", "label_en": "Decision",
     "hi": "B", "lo": "C", "hi_cn": "理性", "lo_cn": "感性",
     "hi_en": "Rational", "lo_en": "Emotional"},
]

# ── 对齐度分档（实际人格生肖 vs 传统生日生肖） ────────────────────────────────
# tier 依据：是否同一生肖 / 同一三字码 / 几个维度不同
ALIGNMENT_TIERS = {
    "full": {
        "score": 100, "label_cn": "天生一致", "label_en": "Born aligned",
        "note_cn": "生日生肖就是你的实际人格 —— 从小被夸的那一面，确实是你最省力的天赋区。",
        "note_en": "Your birth zodiac is your actual personality — the trait people praised in you since childhood is genuinely your low-effort talent zone.",
    },
    "family": {
        "score": 82, "label_cn": "同族共振", "label_en": "Same family",
        "note_cn": "三字码一致、生肖不同 —— 你和生日生肖是同一个「人格家族」的不同表达，气质相通。",
        "note_en": "Same three-letter code, different animal — you and your birth zodiac are two expressions of one personality family.",
    },
    "adjacent": {
        "score": 58, "label_cn": "相邻偏移", "label_en": "Adjacent offset",
        "note_cn": "三个维度里有一个和你生日生肖相反 —— 那一维往往是你后天被环境逼出来的能力。",
        "note_en": "One of three dimensions runs opposite to your birth zodiac — usually a capacity that the environment forced you to build.",
    },
    "contrast": {
        "score": 32, "label_cn": "明显反差", "label_en": "Clear contrast",
        "note_cn": "两个维度相反 —— 别人按你生日生肖的预期对待你，会持续读错你。值得主动说明自己。",
        "note_en": "Two dimensions run opposite — people reading you through your birth zodiac will keep mis-reading you. Say who you actually are.",
    },
    "mirror": {
        "score": 12, "label_cn": "反向互补", "label_en": "Mirror",
        "note_cn": "三个维度全部相反 —— 生日生肖几乎是你的人格反面。这不是缺陷，是你这一生要补的那门课，也是你最独特的差异点。",
        "note_en": "All three dimensions are opposite — your birth zodiac is nearly your inverse. Not a defect: it marks the lesson of your life and your most distinctive edge.",
    },
}

DISCLAIMER_CN = (
    "> **免责声明**：LX-12 是自我认知与沟通协作工具，不是心理诊断，也不做命运预测。\n"
    "> 结果的价值在于「提供一个可以开始对话的坐标系」，而非给人贴标签。\n"
    "> 传统生肖年份仅按公历年近似换算，春节（1–2 月）前后出生者可能属上一年。"
)
DISCLAIMER_EN = (
    "> **Disclaimer**: LX-12 is a self-reflection and collaboration tool, not a diagnosis and not fortune-telling.\n"
    "> Its value is a coordinate system to start a conversation, not a label to pin on anyone.\n"
    "> Traditional zodiac years are approximated from the Gregorian year; births around Lunar New Year (Jan–Feb) may belong to the previous year."
)
