# LX-12 生肖人格对齐评测 · Zodiac Personality Alignment

> **刘师人学 LiuShi RenXue** — 重新定义你的「实际生肖」：**人格决定你活成什么样子，而不是生日。**
>
> 一个从中国传统生肖文化出发的现代人格工具：12 道题，测出你真正的生肖人格，
> 给出**沟通适配 / 决策管理 / 人格保护**的可执行方案，并直接生成让 AI 配合你的指令。

[![License: MIT](https://img.shields.io/badge/License-MIT-e8c547.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![零依赖](https://img.shields.io/badge/dependencies-0-brightgreen.svg)](#安装)
[![Agent Skill](https://img.shields.io/badge/Agent_Skill-Claude_Code_·_Codex_·_Hermes-8a2be2.svg)](#二当作-ai-agent-技能使用)

---

## 这是一个什么问题 · The question

中国人从小知道自己属什么。但几乎每个人都说过这句话：

> **"我属虎，可我一点都不像虎。"**

传统生肖是一套**文化身份**：它由出生年份决定，与你是谁无关。
LX-12 把它翻过来：用三个维度、12 道题，测出你**实际活成的那个生肖**。

两者一对比，反差本身就成了信息 —— 我们把它叫做**对齐度**。

| 对齐度 | 情形 | 意味着什么 |
|---|---|---|
| **100** 天生一致 | 同一生肖 | 从小被夸的那一面，确实是你最省力的天赋区 |
| **82** 同族共振 | 三字码相同、生肖不同 | 同一个「人格家族」的不同表达，气质相通 |
| **58** 相邻偏移 | 三个维度差 1 个 | 那一维往往是被环境逼出来的后天能力 |
| **32** 明显反差 | 差 2 个 | 别人按你生日生肖的预期对待你，会持续读错你 |
| **12** 反向互补 | 差 3 个 | 生日生肖几乎是你的反面 —— 一生的补课，也是最独特的差异点 |

---

## 三字码 · The code

LX-12 用三个独立维度定位人格，输出一个三字码（例如 `A-X-B`）：

| 轴 | 取值 | 一句话 |
|---|---|---|
| 能量 Energy | **A**ctive / **S**table | 主动出击 / 沉稳深潜 |
| 社交 Social | E**x**troverted / Introverted(**Y**) | 向外充电 / 向内回血 |
| 决策 Decision | **B**rational / Emotional(**C**) | 讲逻辑证据 / 讲感受直觉 |

| 三字码 | 生肖 | 原型气质 |
|---|---|---|
| `S-Y-B` | 🐭 鼠 · 🐮 牛 | 谋士与工匠 —— 算得深、做得久 |
| `A-X-B` | 🐯 虎 · 🐲 龙 · 🐴 马 · 🐔 鸡 | 领袖家族 —— 主动、外向、讲逻辑 |
| `S-X-C` | 🐰 兔 · 🐑 羊 | 治愈系 —— 高情商与审美 |
| `A-Y-B` | 🐍 蛇 | 战略军师 —— 一眼看穿本质 |
| `A-X-C` | 🐵 猴 | 点子王 —— 聪明、跳、破局 |
| `S-X-B` | 🐶 狗 | 守护者 —— 忠诚、责任感 |
| `S-Y-C` | 🐷 猪 | 生活家 —— 乐天、真诚、包容 |

12 个原型的完整说明（中英）见 [`references/zodiac-profiles.md`](references/zodiac-profiles.md)。

---

## 30 秒上手 · Quick start

### 一、网页版（最省事）

下载本仓库，双击 `web/index.html`。

单文件、零依赖、**完全离线**、手机优先：一屏一题、强度点选、反差卡、分享图、邀请好友合拍。

### 二、命令行

```bash
git clone https://github.com/wasinc/lx12-zodiac.git
cd lx12-zodiac

python3 scripts/lx12.py test          # 交互式 12 题
```

只依赖 Python 3.8+ 标准库，**没有任何第三方包**。

```bash
# 已有答案直接算分（1=C3 表示第1题选C、强度3）
python3 scripts/lx12.py score --answers "1=C3 2=A3 3=C2 4=B3 5=B3 6=B3 7=B3 8=A2 9=C4 10=C3 11=A3 12=B3"

# 完整报告：对齐度 + 人生管理包 + Agent 适配指令
python3 scripts/lx12.py report --birth-year 1990 --name "张三"

# 只看传统生肖（文化入口）
python3 scripts/lx12.py traditional --year 1990

# 生成让 AI 配合你的系统提示
python3 scripts/lx12.py agent-prompt

# 机器可读
python3 scripts/lx12.py report --json
```

真实输出（节选）：

```text
## 一、结论

**🐲 龙** · 三字码 `A-X-B`

- **原型**: 马斯克式创业者 — 改变世界是日常操作
- **优势**: 超乎常人的远见与格局，魅力四射，敢于颠覆
- **盲区**: 好高骛远，容易自负

## 二、三维坐标

| 维度 | 倾向 | % | 分布 |
|---|---|---|---|
| 能量 | 主动 | 77.1% | `██████████████░░░░` |
| 社交 | 外向 | 52.4% | `█████████░░░░░░░░░` |
| 决策 | 理性 | 65.6% | `████████████░░░░░░` |

## 三、对齐度：生日生肖 vs 实际人格

| | 生肖 | 三字码 |
|---|---|---|
| 生日（传统） | 🐴 马 | `A-X-B` |
| 实际（人格） | 🐲 龙 | `A-X-B` |

**对齐度: 82/100 · 同族共振**
```

### 三、当作 AI Agent 技能使用

仓库根目录就是一份标准 **Agent Skill**（`SKILL.md` + `scripts/` + `references/`）。
放进对应目录，AI 就会在合适的时候自己调用（含"帮我测一下人格""我属虎但不像虎""给我做决策清单"等场景）：

```bash
# Claude Code / 兼容 Agent Skills 的客户端
git clone https://github.com/wasinc/lx12-zodiac.git ~/.claude/skills/lx12-zodiac

# Hermes Agent
git clone https://github.com/wasinc/lx12-zodiac.git "$LOCALAPPDATA/hermes/skills/lx12-zodiac"

# Codex CLI
git clone https://github.com/wasinc/lx12-zodiac.git ~/.codex/skills/lx12-zodiac
```

---

## 它能帮你做什么 · What you get

### 1. 沟通适配 —— 让 AI 不再用错语气

`agent-prompt` 生成的指令可直接粘进任何 LLM 的系统提示：

```text
用户人格坐标（LX-12 · 刘师人学）：🐲 龙 / 三字码 A-X-B
优势（用起来）：超乎常人的远见与格局，魅力四射，敢于颠覆
盲区（主动补）：好高骛远，容易自负
沟通策略：能量→并行给选项、节奏快、少铺垫多结论；社交→多互动、可讨论；决策→给数据、框架、量化对比
规则：先结论后细节；不谄媚也不说教；在盲区上给具体可执行的下一步。
```

### 2. 人生管理包 —— 按类型给节奏，不给鸡汤

每型一份：**最佳工作节奏 / 每天三件事 / 压力模式 / 最佳恢复 / 危险信号 / 幸福配方**。
例（🐲 龙）：愿景制 —— 每周一次落地会，把大目标切成「一周能交付的小块」，进度不靠账本靠台账。
完整 12 型见 [`references/life-management.md`](references/life-management.md)。

### 3. 决策管理 —— 别用别人的方式做自己的决定

- **B 型（理性）**容易把"算清楚"当成"决定"→ 强制自问：*如果数据完全一样，我内心的偏好是什么？*
- **C 型（感性）**容易把"我想要"当成"值得要"→ 强制自问：*三年后失败了，这代价我扛得住吗？*
- **A 型（主动）**拍板太快 → 决策前必须点名一个人说反方意见。
- **S 型（沉稳）**容易错过窗口 → 给决策设硬截止时间。

### 4. 人格保护 —— 别让环境持续逼你扮演反面

连续 3 周以上被迫使用你的**盲区维度**（例如沉稳型被迫天天多线程救火），是耗竭前兆，比加班时长更值得警惕。
每 3–6 个月重测一次：**结果的变化本身就是信息** ——它说明这段时间你被环境塑造成了什么样子。

---

## 项目结构 · Layout

```
lx12-zodiac/
├── SKILL.md                        # Agent 技能主文件（Claude Code / Codex / Hermes 通用）
├── web/index.html                  # 单文件网页版：零依赖、离线、手机优先
├── scripts/
│   ├── lx12.py                     # 命令行引擎（test/score/report/traditional/agent-prompt/profile）
│   └── lx12_data.py                # 数据层：12 原型、12 道题、对齐度分档 ← 改内容改这里
├── references/
│   ├── v3-scoring.md               # 计分规范、边界情况、如何扩展题库
│   ├── zodiac-profiles.md          # 12 原型详解（中英）
│   ├── agent-adaptation.md         # Agent 适配指南、系统提示模板、团队配置
│   └── life-management.md          # 人生管理包 + 决策管理 + 人格保护
├── templates/integration.yaml      # 集成模板
└── tests/
    ├── test_lx12.py                # 引擎自测（97 项，零依赖）
    └── test_web_parity.py          # CLI ↔ 网页版逐位一致性校验（需 node）
```

## 开发 · Development

```bash
python3 tests/test_lx12.py        # 引擎自测，无需任何依赖
python3 tests/test_web_parity.py  # 网页版与 CLI 结果必须逐位一致（随机 2000 组答案）
```

计分实现有三个坑，已写进 [`references/v3-scoring.md`](references/v3-scoring.md)：
三字码必须带横杠再比对（否则 +5 加权静默失效）、百分比先四舍五入到 1 位再判轴
（否则浮点累加会把并列判成失衡）、生肖归属逐题不同（不可由权重表反推）。

> 想让网页版和 CLI 保持一致：改题库时两边同步，然后跑 `test_web_parity.py`。

## 免责声明 · Disclaimer

LX-12 是**自我认知与沟通协作工具**，不是心理诊断，也不做命运预测。
它的价值在于提供一个可以开始对话的坐标系，而不是给人贴标签。
传统生肖年份按公历年近似换算，春节（1–2 月）前后出生者可能属上一年。

## 关于刘师人学 · About

**刘师人学（LiuShi RenXue）** 由 Lew 创立，LX-12 十二生肖人格体系是其核心模型，
由 Lew（创意与理论）× LXgames 项目部（设计与工程）共同实现。

License: [MIT](LICENSE) © 2026 Lew / LXgames

English version: [`README.en.md`](README.en.md)
