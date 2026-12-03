# REVIEW5 回应：逐条裁决与改动

> 评审输入：外部专家 8 问题 + 8 数据项 + 7 表达项；结论"无致命项，3 条真软肋"。
> 改动后：20 页、正文仍止 p18、38 引用、0 undefined、0 Overfull。

## 一、三个真软肋

### 1. 同源逻辑（0/96 是构造相容，不是测出来的）——成立，已改
- §6.1 原句只说"if the reference is wrong, the contract is wrong in the same direction"，未回应"同一句话编译出的 licence 不可能比实现窄"。
- 现在写明：**0/96 bounds narrowness, not width**；宽度由 recall 测；并复用 §5.4 的 24/31 作为"不同源会打架"的证据。
- 同时**删掉**了原句尾"with the contract-to-implementation gap reported"——全文无此数字，属于承诺未报。

### 2. 6/6→0/10 在摘要里的越界表述——成立，已降级
- 摘要由 "making order clarity a larger lever than any detector we compared" 改为 **"in the one order pair we could vary … a larger swing than any detector difference we measured"**。
- §5.11 补一句：**the 0/10 arm is a null condition, ten patches byte-identical to the reference**。

### 3. restriction 散文与四值代数不符——成立，已重写
- 原 §4.4 说 "structurally blind: can verify some restriction was implemented, but not the right one"——四值里没有这个中间态。
- 改为与代数一致：**G = xEn，正确实现的差异恰落在 ¬G，因此被 containment 判 Violated，这类工单落在可表达片段之外（out of scope）**。
- §1.5 的 C4 同步由 "structurally blind" 改为 "the correct implementation is itself flagged, so such orders fall outside the fragment"。
- **没有**写"语料里没有这类工单"：实际有 2 条含"禁止"字样的工单（`pump_fault_jog`、`pump_manual_interlock`），但它们是"在禁止条件下仍允许"的许可式改写，不是 TOGGLE 那种纯 restriction；所以只对纯 restriction 下结论。

## 二、其余五个问题

| # | 裁决 | 动作 |
|---|---|---|
| 4 外部效度 9/96 | 成立（已接近可接受） | §5.13 补**分块分母**（SEL2 10 / INTERLOCK 3 / DRIVER 1 / B_TRIG 2）；§1.4 补 "under the fixed trace set $\hat E$" |
| 5 零误报是否对照太软 | 成立（可正面回击） | §5.7 补：**same 96, six other configurations raise false alarms (0.7%–31.6%)**，对照不是白送 |
| 6 T3 8/8 | 成立（统计分量弱） | §6.1 补 **two each** 与 **8/8 Wilson lower bound 68%**；4.3% 仍标 exploratory |
| 7 85.4% 够不够 | 部分成立 | 未加 recall@FPR 新表（会顶页）；§5.2 已有"1% FPR 时次优 C7 68.7%"，并在 §7.1 补 band 的 11 检出/24 误报代价 |
| 8 划界 | 部分成立 | §8.1 删掉非技术性的 "unit" 差异，改为 **"NL work order as the unit of licensing, which is what makes G compilable"**；补 **C7-AI 是 [11]-shaped 实例，代价 5.1% FA**。C-SD 的 fidelity 说明 Table 1 已有，未重复 |

## 三、数据项（8 条）

| # | 处理 |
|---|---|
| 1 "precision … 50%" | **改为 54%**（复核：0.043/(0.043+0.957×0.038)=54.2%；要 50% 需 FPR=4.49%） |
| 2 "gap reported" 承诺未报 | **删除该半句**（并入 §6.1 同源段） |
| 3 "34 timed orders" vs 31 | **删掉 34**，改为 "for every timed order"（34 的出处无法从现有脚本复现，不写未核实的"34 over 31"） |
| 4 §7.1 "24 of 31 blocked" 与 §5.4 对撞 | 改为 **"24 of the 31 …, were the band on the licence"** |
| 5 §7.1 缺分母 | 补 **"25% of the 96 controls"**（24/96） |
| 6 §8.4 90.5% 低于本文 | 补 **"(per judge in the artefact)"** |
| 7 κ 的 Wilson 口径 | 改为 **"$\kappa=1.0$; Wilson lower bound on agreement 0.94"** |
| 8 Table 3 注只有 8 族 | 补 **"the 17-family values are in Section 1.4 and the artefact"** |

## 四、表达项

- 摘要 **"on log-pruning tasks"** 已补（原 11–20% 来自 387 个日志删除任务）。
- 摘要 "larger lever" 已降级（见软肋 2）。
- §4.4 "structurally blind" 已重写（见软肋 3）。
- §5.4 补 **universal in L / existential in R** 的括注，解释"band 误杀 24 条"与"31 条全 Contained"为何能同时成立。
- §5.9.4 改为 **"17/395 across the three agent arms, 8 of them clean"**。
- §6.2 C5 补 **"(44 in total)"**。
- **[11][20] 的 "?." 未改**：`ACM-Reference-Format.bst` 的 `add.period$` 只认 "."，改 .bib 等于篡改标题，改 .bbl 会被 bibtex 覆盖；沿用前几轮的处理，camera-ready 可随包发 patch 过的 bst。
- §5.8 "headline" 与 Table 2 "the number we claim" 未统一：不顶页但属同义重复，留到下一轮措辞扫尾。

## 五、数字复核（评审给的计算全部复现）

- 54.18%、8/8 Wilson 67.56%、24/96=25.0%、86/272=31.6%、43/(43+38)=53.1% —— 均一致。
- 210+260=470/506=92.9%；65+31=96、168+78=246 两层恰为划分（评审建议在 Table 2 注加"partition"，**未加**，因注已接近满行，留待下一轮）。

## 六、第二轮（同日，A–G）

### A. "by construction" 已删——成立
改为："the licence and the reference implementations are both read off the same sentence, so agreement is expected---what 0/96 shows is that the compiler did not under-read the order, not that the licence is precise."
这样 0/96 从"恒真"变回"可测、但预期之内"，不再与 "bounds narrowness" 打架。

### B. "several independent correct implementations" 已改——成立
§5.7 确认是 **1:1**（96 程序 / 96 正确实现）。mitigation 改为：
"the reference implementation is hand-written from the order rather than produced by the compiler, and ten behaviour-preserving rewrites exercise the same check from a different direction."
不再描述一个不存在的语料。

### C. "six other configurations" 已改——评审计数偏小
从 `baseline_main_table.csv` 复核：19 行中除 OURS 外，**16 of 18** 行 FPR > 0（仅 C3、C1a 为 0）。评审说的"8"只覆盖主表 10 行。
改为 **"all but two of the other 18 rows raise false alarms (0.7\% to 31.6\%)"**，避开行/配置的歧义。

### D. "flagged" vs "outside the fragment" 已区分——成立
改为：编译器接受该单，正确实现被报 **Violated（误报，不是弃权）**；该形状从适用域中排除，是**范围划定**而非运行时行为。并补 **"No order in the corpus is of this pure form"**（已核：2 条含"禁止"的是许可式改写，不是纯 restriction）。

### E. §6.3 的悬空引用已修
V5 那句改为指向 **§2.1**（licence 过宽，不是 restriction）；同段末尾 TOGGLE 的 "(Section 4.4)" 保留。

### F. "four of five" 已删
该句实际在 **§4.4**（不在 §6.3），已随 D 一并删除。§6.3 的分块分母（SEL2 10 / INTERLOCK 3 / DRIVER 1 / B_TRIG 2）已足以让读者看出 B_TRIG 是 0/2。

### G. C5 总数已改
改为 **"the remaining defects (14 more, 44 in total) were cosmetic"**，不再读成 30+44。
