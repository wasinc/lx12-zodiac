# LX-12 China Zodiac Personality Alignment

> **Lew RenAi (刘师人学)** — Redefine your "actual zodiac": **personality, not birthday, decides who you are.**
>
> A modern personality tool built on traditional Chinese zodiac culture. 12 questions,
> the animal you *actually* live as, plus a practical plan for communication,
> decision-making and protecting your personality — and a ready-to-paste prompt that makes your AI adapt to you.

[![License: MIT](https://img.shields.io/badge/License-MIT-e8c547.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![Zero dependencies](https://img.shields.io/badge/dependencies-0-brightgreen.svg)](#quick-start)
[![Agent Skill](https://img.shields.io/badge/Agent_Skill-Claude_Code_·_Codex_·_Hermes-8a2be2.svg)](#3-use-it-as-an-ai-agent-skill)

---

## The question

Every Chinese kid knows their zodiac animal. And almost everyone has said this:

> **"I'm born in the Year of the Tiger, but I'm nothing like a tiger."**

The traditional zodiac is a **cultural identity** — assigned by birth year, unrelated to who you are.
LX-12 flips it: three dimensions, 12 questions, and out comes the animal you **actually** live as.

Comparing the two turns the mismatch into information — we call it **alignment**.

| Alignment | Case | What it means |
|---|---|---|
| **100** Born aligned | Same animal | The trait praised in you since childhood is genuinely your talent zone |
| **82** Same family | Same 3-letter code | Two expressions of one personality family |
| **58** Adjacent offset | 1 dimension differs | Usually a capacity the environment forced you to build |
| **32** Clear contrast | 2 dimensions differ | People reading you via your birth zodiac will keep mis-reading you |
| **12** Mirror | All 3 differ | Your birth zodiac is nearly your inverse — the lesson of your life, and your rarest edge |

## The code

| Axis | Values | Meaning |
|---|---|---|
| Energy | **A**ctive / **S**table | charge forward / deep and steady |
| Social | E**x**troverted / Introverted (**Y**) | recharged by people / recharged alone |
| Decision | **B**rational / Emotional (**C**) | logic and evidence / feeling and intuition |

| Code | Animals | Flavour |
|---|---|---|
| `S-Y-B` | 🐭 Rat · 🐮 Ox | Strategist and craftsman — think deep, build long |
| `A-X-B` | 🐯 Tiger · 🐲 Dragon · 🐴 Horse · 🐔 Rooster | Leader family — active, outgoing, logical |
| `S-X-C` | 🐰 Rabbit · 🐑 Sheep | Healers — high EQ and taste |
| `A-Y-B` | 🐍 Snake | Strategist — sees the essence at a glance |
| `A-X-C` | 🐵 Monkey | Idea machine — quick, playful, breaks through |
| `S-X-B` | 🐶 Dog | Guardian — loyalty and responsibility |
| `S-Y-C` | 🐷 Pig | Life artist — optimistic, genuine, inclusive |

Full bilingual profiles: [`references/zodiac-profiles.md`](references/zodiac-profiles.md).

## Quick start

**Web (easiest):** open `web/index.html` in any browser. Single file, zero dependencies,
fully offline, mobile-first (one question per screen, intensity picker, contrast card, share image).

**CLI:**

```bash
git clone https://github.com/wasinc/lx12-zodiac.git
cd lx12-zodiac

python3 scripts/lx12.py test                        # interactive, 12 questions
python3 scripts/lx12.py report --birth-year 1990    # full report + alignment
python3 scripts/lx12.py traditional --year 1990     # birth zodiac
python3 scripts/lx12.py agent-prompt                # prompt for your AI
python3 scripts/lx12.py report --json               # machine readable
```

Python 3.8+ standard library only — **no third-party packages**.

**3. Use it as an AI Agent Skill.** The repo root *is* a skill (`SKILL.md` + `scripts/` + `references/`):

```bash
git clone https://github.com/wasinc/lx12-zodiac.git ~/.claude/skills/lx12-zodiac   # Claude Code & compatible clients
git clone https://github.com/wasinc/lx12-zodiac.git "$LOCALAPPDATA/hermes/skills/lx12-zodiac"  # Hermes Agent
git clone https://github.com/wasinc/lx12-zodiac.git ~/.codex/skills/lx12-zodiac    # Codex CLI
```

## What you get

1. **Communication fit** — a paste-ready system prompt so your AI stops using the wrong tone.
2. **Life management pack** — work rhythm, three things a day, stress pattern, best recovery, danger signal, happiness formula. Per type. No platitudes.
3. **Decision management** — the rational type must ask *"if the data were identical, what do I actually want?"*; the emotional type must ask *"if this fails in three years, can I carry the cost?"*; the active type must appoint someone to argue the opposite; the steady type must set a hard deadline.
4. **Personality protection** — three straight weeks forced into your blind-spot dimension is an earlier burnout signal than overtime hours. Re-test every 3–6 months: **the change itself is the information**.

## Layout

```
SKILL.md                     # agent skill entry point
web/index.html               # single-file offline web app
scripts/lx12.py              # CLI engine
scripts/lx12_data.py         # data: 12 archetypes, 12 questions, alignment tiers ← edit content here
references/                  # scoring spec, profiles, agent adaptation, life management
templates/integration.yaml   # integration template
tests/                       # 97 engine checks + web/CLI parity check
```

## Development

```bash
python3 tests/test_lx12.py        # engine self-test, no dependencies
python3 tests/test_web_parity.py  # web app and CLI must agree bit-for-bit (2000 random cases)
```

Three scoring pitfalls are documented in [`references/v3-scoring.md`](references/v3-scoring.md):
codes must be compared hyphenated (`A-X-B`, not `AXB`) or the +5 bonus silently vanishes;
percentages must be rounded to 1 decimal before the axis comparison or float accumulation
flips ties; and zodiac tags differ per question — never derive them from the weight table.

## Disclaimer

LX-12 is a self-reflection and collaboration tool — not a diagnosis, not fortune-telling.
Its value is a coordinate system to start a conversation, not a label to pin on anyone.
Traditional zodiac years are approximated from the Gregorian year; births around Lunar New Year
(Jan–Feb) may belong to the previous year.

## About

**LiuShi RenAi (刘师人学)** was founded by Lew. LX-12 is its core model —
Lew (concept and theory) × the LXgames team (design and engineering).

License: [MIT](LICENSE) © 2026 Lew / LXgames · 中文说明见 [`README.md`](README.md)
