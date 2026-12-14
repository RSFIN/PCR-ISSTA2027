# REVIEW8 回应

## W1. "不是引擎"与 §5.10 的 "engine coverage" 矛盾 —— 成立，已条件化

改为三层表述，不再说"not the engine"：

- **C2**：frontier 有两个**契约**属性排序（window coverage、licensed-output width），一个**引擎**属性设上限（activation，44–59/96）；"**Among fully activated configurations** the lever is the licence, not the engine"。
- **§5.10**：开头 "Five controlled contrasts point to contract tightness, not the engine" → "**separate the engine ceiling from the contract position**"；"Two quantities explain most of the variance" → "**order the table**"（没有方差分解，不再暗示有）。
- **§5.12**：改为 "**engine coverage sets the activation ceiling; among fully activated configurations, contract tightness sets the work point**"。
- **摘要末句**：改为 "**Among fully activated configurations, contract tightness sets the frontier position; engine coverage sets the activation ceiling**"。

## W2. Fig. 1 的箭头与图内注释仍在说"只变句子" —— 成立，已重画

`build_fig1.py` 可重生成。图内已改：

- 两个 verdict 标签：`VIOLATED pilot 6/6` / `CONTAINED pilot 0/10`
- 底部：`pilot 6/6 → 0/10` + **`the authorised branch changes; the licence is identical`**（原来的 "the only variable is the sentence the engineer reads" 已删）
- 箭头保留但标为 pilot；摘要用 29/30，图注写明 "pilot 6/6 on one model; replication 29/30 → 0/30"。

Fig. 1 已重渲染并替换 `paper/figures/fig1.png`。

## W3. Ê 标注与 pair 顺序 —— 成立，已统一

- §5.3 的 "8 directed traces per program" → **2–8**（与 213 行一致）。
- 摘要、§5.8 的 85.4% 均加 **"under $\hat E$"**。
- pair 顺序统一为 **(recall, FPR)**：§5.9.2 改为 "C7-AI (98.8%, 5.1%), L5-Qwen (100%, 5.5%), C4 (68.3%, 2.9%)…"；C2 与 Table 3 caption 同步注明 "pairs are (recall, FPR)"。

## W4. 19 与 23 两种划分 —— 成立，已统一

§5.6 与 §7.1 改为：**all 23 have a difference run outside the band (19 on the longest run, 4 only on a shorter one)**。§5.4 原本就是 "all 23 — 19 + 4"，三处现在同口径。

## W5. work point 定义、window 动词、case/patch —— 成立，已改

- §1.4：**"We call the (recall, FPR) pair a method occupies under a fixed trace distribution, contract and abstention policy its work point."**
- C2 / §5.10：`windows 15 entries` → `places a window on 15 entries`；`window 31` → `place a window on 31`。
- §5.2：第三单位改为 **case/patch (one program–order pair with one candidate implementation; detected if any trace exposes an unlicensed difference)**，不再混用 case 与 patch。

## 小项

- §1.4 首次出现 Wilson bound 补 `\citep{wilson}`。
- §5.10 "explain most of the variance" → "order the table"（无分解统计，不再暗示）。
- §6.4 是 **retired**（不是 retried）。
- 篇幅：模板注释为 **18 pages incl. appendix**，正文正好 p18、0 Overfull。

## 未改（说明）

- **PDF 文本层的 "105"/"Eˆ"/"UndeteRmined"**：这是 `\textsc` 与小字号的字体映射问题，视觉正常；改它要换字体/编码，风险高于收益，留到 camera-ready。
- **Table 2 role 列过窄、Table 3 表头单位、Fig. 4 y 轴命名、Fig. 5 "deployment prior"**：都是排版级；本轮零页余量，未动。若最终排版有 1–2 行余量，优先补 Table 3 的 "%" 与 Fig. 4 的 y 轴。

## 追加（用户二次核对后）

- **Fig. 1 图内**：去掉 `pilot 6/6 → 0/10` 的箭头式记法，改为并列标签
  `order A (manual): 6/6  ·  order B (automatic): 0/10  ·  licence identical`；
  两个 verdict 仍标 `VIOLATED pilot 6/6` / `CONTAINED pilot 0/10`。重渲染已替换 `figures/fig1.png`。
- **Table 3 表头**：`recall (%) / FPR (%) / acc. (%)`。
- **Table 5 表头**：`mean allowed outputs`、`windowed entries`、`mean window (scans)`、`tol on L (entries)`。
- **Fig. 5**：图内 `deployment prior 4.3%` → `exploratory 4.3%`，与 §5.9.4/§6.1 一致。
- **§5.9.4**：4.3% 双义拆成 $\hat\pi=17/395$（流行率）与 $\bar f_{\max}=4.3\%$（0/86 Wilson 上界）。
- **Fig. 4 图注**：点名 y 轴为 "False alarms per 1,000 changes"。
- Table 3 图注删去 "Section 1.4"（该处只给了一个 17 族值），只指向 artefact。

编译：正文仍止 p18、0 Overfull、0 undefined、38 引用。

## Q3（rebuttal 提前落到正文）

§1.3 改为："A refactoring that rewrites everything and changes nothing **must pass the same licence check**---and for a refactor $R(C)$ requires a **structural change**, not a zero-difference run." 这回答了"licensed 是受检查还是 ∈ L(C)"与"10 条纯重构为何 Contained"：它们过 L(C)（无行为差异），R(C) 由结构改动满足。
