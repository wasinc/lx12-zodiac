# v3 计分规范 · Scoring Specification

> 权威实现：`scripts/lx12.py`（Python，零依赖）。数据：`scripts/lx12_data.py`。
> 网页版 `web/index.html` 与本实现**逐位对齐**，同一组答案两边结果必然相同（见 `tests/test_web_parity.py`）。

## 1. 输入 · Input

每题三选项 + 一个 1–5 的强度（Likert）：

```python
answers = [(题号0基, "A"|"B"|"C", 1..5), ...]
```

字符串写法（CLI 支持两种）：

```
"1=C3 2=A3 3=C2"                       # 带题号，可只答部分题
"C3 A3 C2 B3 B3 B3 B3 A2 C4 C3 A3 B3"  # 位置式，必须 12 个
```

强度语义：`1=完全不像 2=不太像 3=一般 4=比较像 5=非常像`。
缺省强度按 3 处理；越界值收敛到 1–5；重复题号后答覆盖前答。

## 2. 选项权重表 · Option weights

| 选项 | 能量题 Q1–Q4 | 社交题 Q5–Q8 | 决策题 Q9–Q12 |
|---|---|---|---|
| **A** | `{A:5, S:1}` | `{X:5, Y:1}` | `{B:5, C:1}` |
| **B** | `{A:3, S:3}` | `{X:3, Y:3}` | `{B:3, C:3}` |
| **C** | `{A:1, S:5}` | `{X:1, Y:5}` | `{B:1, C:5}` |

每个选项还带 2–6 个**生肖加分项**（`z` 字段）。生肖归属**逐题不同，不可由权重表反推** —— 以 `lx12_data.py` 的 `QUESTIONS` 为唯一权威源。这是历史踩过的坑：手推映射会让结果漂移几个类型。

## 3. 计分五步 · Five steps

```python
# ① 维度分：权重 = 强度/3
w = likert / 3
dimScores[axis] += option.ds[axis] * w

# ② 生肖原始分：直接累加强度原值（不除以 3）
zodiacRaw[z] += likert   # 对 option.z 里的每个生肖

# ③ 维度百分比：保留 1 位小数
pct_hi = round1(dimScores[hi] / (dimScores[hi] + dimScores[lo]) * 100)

# ④ 三字码：逐轴独立判定，并列取 hi 侧（A / X / B）
code = "-".join([
    "A" if pct_energy.A >= pct_energy.S else "S",
    "X" if pct_social.X >= pct_social.Y else "Y",
    "B" if pct_decision.B >= pct_decision.C else "C",
])

# ⑤ 排名：码匹配 +5 分作为加权
total = zodiacRaw[z] + (5 if ZODIAC[z].code == code else 0)
排名第一 = 用户的 LX-12 生肖人格
```

## 4. 三个必须知道的实现细节

### 4.1 三字码必须带横杠比对（历史 bug）
知识库里的生肖码写作 `A-X-B`，但计分时常被拼成 `AXB`。用 `ZODIAC[z].code == code` 判等时两边格式不一致 → **+5 加权静默失效**，不报错，只是结果是裸分排序。拼接时必须 `"-".join([e, s, d])`。该 bug 曾同时存在于桌面版与网页版 HTML。

### 4.2 百分比先四舍五入到 1 位再判轴
维度分是浮点累加（`5/3`、`1/3`），数学上完全并列的两侧会算成 `6.999999999999999` vs `7.0`，导致并列被误判成失衡，三字码翻转一位。网页版用 `toFixed(1)` 规避了这个问题；CLI 用 `_round1()` 对齐，**因此两边逐位一致**。改了计分请跑 `tests/test_web_parity.py`。

### 4.3 生肖归属逐题不同
`Q1-A` 给 tiger/dragon/horse/monkey/rooster 加分，`Q3-A` 给 monkey/horse/tiger/rooster 加分 —— 差异是真的，不是笔误。新增题目必须同时给 `ds` 与 `z`，否则该题不产生生肖分。

## 5. 边界情况 · Edge cases

| 情况 | 行为 |
|---|---|
| 全选 B、强度 3 | `dimScores` 三轴全部并列 → 取 A-X-B；生肖按 `ZODIAC_ORDER` 顺序破并列 |
| 只答 1 题 | 可算，`complete=false`，报告标注"只是趋势" |
| 该轴总分为 0 | 百分比记 50/50，三字码取 hi 侧 |
| 排名并列 | 稳定排序，按 `ZODIAC_ORDER`（鼠→牛→虎…）破并列 |
| 结果码为 `A-Y-C` | 题库中无对应生肖（空位原型），冠军会是得分最高的邻近生肖 |

## 6. 扩展题库 · Extending

1. 在 `scripts/lx12_data.py` 的 `QUESTIONS` 后追加题目（`dim` 指向 `energy`/`social`/`decision`）。
2. 每题三个选项都要给 `ds` 与 `z`。
3. 跑 `python3 tests/test_lx12.py`（数据完整性会校验选项键与生肖 key 合法性）。
4. 若同时改 `web/index.html`，跑 `python3 tests/test_web_parity.py` 确认两边仍一致。

> 题库长度与每轴题数改变会改变权重量级，历史结果不可直接与新结果比较 —— 发布新题库请升 `VERSION`。
