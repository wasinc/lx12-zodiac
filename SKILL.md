---
name: lx12-zodiac
description: "LX-12 生肖人格对齐评测（刘师人学）。测出你/用户的实际生肖人格，按类型适配沟通、管理决策、保护人格。"
version: 3.0.0
author: Lew (刘师人学 LiuShi RenXue) + LXgames
license: MIT
platforms: [windows, linux, macos]
required_commands: [python3]
metadata:
  hermes:
    tags: [personality, zodiac, chinese-culture, agent-adaptation, decision-making, self-knowledge]
    category: research
---

# LX-12 生肖人格对齐评测 · Zodiac Personality Alignment

> **刘师人学 LiuShi RenXue** — 重新定义你的「实际生肖」：人格决定你活成什么样子，而非生日。
> Redefine your "actual zodiac" — personality, not birthday, decides who you are.

## 什么时候用这个技能 · When to use

- 用户想了解自己/他人的性格类型，或问"我是什么样的人""我属 X 但不像"
- 需要为某个用户**定制 AI 的沟通方式**（语气、节奏、深度、产出形态）
- 需要**决策支持**（按人格给决策清单，而不是通用鸡汤）
- 团队协作排班、搭班子、找互补
- 用户提到 生肖 / 人格 / MBTI / 刘师人学 / LX-12

## 核心机制 · How it works

三轴 → 三字码 → 12 生肖原型之一：

| 轴 | 取值 | 含义 | 题号 |
|---|---|---|---|
| 能量 Energy | **A**ctive / **S**table | 主动 / 沉稳 | Q1–Q4 |
| 社交 Social | E**x**troverted / Introverted(**Y**) | 外向 / 内敛 | Q5–Q8 |
| 决策 Decision | **B**rational / Emotional(**C**) | 理性 / 感性 | Q9–Q12 |

12 道题 × Likert 1–5，逐轴独立计分，生肖加分 + 三字码匹配加权 +5。
**完整算法见 `references/v3-scoring.md`；12 原型见 `references/zodiac-profiles.md`。**

### 12 原型速查

| 码 | 生肖 | 一句话 |
|---|---|---|
| `S-Y-B` | 🐭鼠 · 🐮牛 | 谋士与工匠 —— 算得深、做得久 |
| `A-X-B` | 🐯虎 · 🐲龙 · 🐴马 · 🐔鸡 | 领袖家族 —— 主动、外向、讲逻辑 |
| `S-X-C` | 🐰兔 · 🐑羊 | 治愈系 —— 高情商与审美 |
| `A-Y-B` | 🐍蛇 | 战略军师 —— 一眼看穿本质 |
| `A-X-C` | 🐵猴 | 点子王 —— 聪明、跳、破局 |
| `S-X-B` | 🐶狗 | 守护者 —— 忠诚、责任感 |
| `S-Y-C` | 🐷猪 | 生活家 —— 乐天、真诚、包容 |

## 怎么跑 · Usage

```bash
# ① 交互式答题（12 题，推荐给真人用户）
python3 scripts/lx12.py test

# ② 已有答案，直接算分（对话里收集答案时用这个）
python3 scripts/lx12.py score --answers "1=C3 2=A3 3=C2 4=B3 5=B3 6=B3 7=B3 8=A2 9=C4 10=C3 11=A3 12=B3"

# ③ 完整 Markdown 报告（含对齐度 + 人生管理包 + Agent 适配指令）
python3 scripts/lx12.py report --birth-year 1990 --name "张三"

# ④ 传统生肖（文化入口）
python3 scripts/lx12.py traditional --year 1990

# ⑤ 生成可直接注入 system prompt 的适配指令
python3 scripts/lx12.py agent-prompt

# ⑥ 机器可读
python3 scripts/lx12.py report --json
```

结果会自动存到 `~/.lx12/profile.json`（可用 `LX12_HOME` 改目录，`--no-save` 关掉）。
网页版：直接用浏览器打开 `web/index.html`（单文件、零依赖、离线、手机优先）。

## 对话里当管理员 · LLM-as-admin mode

当你在聊天里主持这个测试时：

1. 一次问一题，给出三个选项的文字（**不要只给 A/B/C 字母**），再问强度 1–5。
2. 收答案用紧凑格式记录：`1=C3 2=A3 ...`。
3. 12 题收齐后跑 `score` / `report`，**不要自己心算** —— 生肖归属逐题不同，手推必错。
4. 把报告里的「Agent 适配指令」贴回对话，声明你后续会怎么配合。

## 对齐度 · Alignment（这个技能的独特价值）

传统生肖是**文化身份**，LX-12 是**实测人格**。两者一比，反差就是信息：

| 对齐度 | 情形 | 意味着什么 |
|---|---|---|
| 100 天生一致 | 同一生肖 | 从小被夸的那面，确实是最省力的天赋区 |
| 82 同族共振 | 同码不同生肖 | 同一人格家族的不同表达 |
| 58 相邻偏移 | 差 1 维 | 那一维是环境逼出来的后天能力 |
| 32 明显反差 | 差 2 维 | 别人按生日生肖预期对待你会持续读错你 |
| 12 反向互补 | 差 3 维 | 生日生肖几乎是你的反面 —— 一生的补课，也是最独特的差异点 |

## 三件必须遵守的事 · Rules

1. **不做诊断、不做命运预测**。LX-12 是自我认知与协作工具。永远带上这句免责。
2. **不拿类型当借口**。"我是猪型所以我拖延"是错误用法 —— 类型用来说明摩擦来源，不用来免除责任。
3. **盲区要给下一步，不给评价**。说"这次缺一个反方意见，要不要我扮反方？"，而不是"你太固执"。

## 文件 · Files

| 文件 | 内容 |
|---|---|
| `scripts/lx12.py` | 命令行引擎：test / score / report / traditional / agent-prompt / profile |
| `scripts/lx12_data.py` | 数据层：12 原型、12 道题、对齐度分档。**改内容改这里** |
| `web/index.html` | 单文件网页版（零依赖、离线、手机优先、分享图） |
| `references/v3-scoring.md` | 计分规范、边界情况、扩展题库 |
| `references/zodiac-profiles.md` | 12 原型详解（中英） |
| `references/agent-adaptation.md` | Agent 适配指南、系统提示模板、团队配置 |
| `references/life-management.md` | 人生管理包（节奏/三件事/压力/恢复/预警/幸福）+ 决策管理 |
| `templates/integration.yaml` | 集成模板 |
| `tests/test_lx12.py` | 引擎自测（97 项，零依赖） |
| `tests/test_web_parity.py` | CLI 与网页版逐位一致性校验（需 node） |

## 授权 · License

MIT © 2026 Lew / LXgames · 刘师人学 LiuShi RenXue
