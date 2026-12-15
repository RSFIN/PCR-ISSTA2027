# REVIEW10 回应

## W1. 4.3% 的双重含义 —— 成立，已加符号

- §1.4 首次出现：`Wilson bound $\bar f_{\max}=4.3\%$`；同段流行率改为 `exploratory prevalence $\hat\pi=4.3\%$`。
- Table 4 / Fig. 4 图注：`$\hat\pi=4.3\%$` 与 `$\bar f_{\max}=4.3\%$` 分开。
- Fig. 5 图注：`the exploratory rate $\hat\pi=4.3\%$ (17/395)`。
- §5.9.4 原本已用 $\hat\pi$/$\bar f_{\max}$，现在全文一致。

## W2. 51% 的召回口径 —— **成立，是算错，已改**

按论文自己的公式 $\mathrm{prec}=\pi r/(\pi r+(1-\pi)f)$：

| 召回 | 精度 |
|---|---|
| 85.4%（语料） | **47.2%** |
| 100%（8/8 agent sample） | 51.1% |

原文的 51% 用的是 8/8，而不是它所在句子的语料口径。已改为：

> "at the 0/86 Wilson bound $\bar f_{\max}=4.3\%$ our precision at $\hat\pi$ falls to **47.2%** at the corpus recall of 85.4% (51% at the 8/8 agent-sample recall)."

这样两个口径都写明，主句用 85.4%。

## W3. "Two quantities" 与三个量 —— 成立，已改为层级

> "**Three quantities order the table, in a hierarchy.** Activation rate ... Window coverage ... Licensed-output width ..."

并补 C5 反例：

> "C5 also windows 31 entries but stays at 68.3% because activation caps it before coverage can act."

## W4. 11 与 23 的两个分子 —— 成立，已加拆分

> "The 23 split as **11 net detections** (Contained→Violated) and **12 re-attributed rejections** (Incomplete→Violated, already rejected); only the 11 are new."

## W5. C5 的 44/30/14 —— 成立，已降到可复核的 30

- §1.6：`44 serialisation defects, 30 of them...` → `30 guard-quoting ... plus cosmetic defects`。
- §6.2：删掉 `14 more, 44 in total`，只留 `the remaining serialisation defects were cosmetic`。
- 不再出现无法从包里复核的 44/14。

## 小项

- 摘要：`235 ms` → `235 ms p50`；`becomes` → `is replicated as`；`log-pruning` → `log-deletion`（与 §1.1 一致）。
- §1.2：检索协议与新颖性断言拆成两句。
- §1.4：`eight table rows` → `eight main-table configurations`。
- §5.9.2：补 `the only sub-1% points are C5 at 0.7% and C3 at 0.0%`。
- §6.1：`40 patches` → `40 patches (two per control)`，回答 Q3。

## 篇幅

模板注释：**18 pages incl. appendix, excluding Data Availability and references**。
当前正文末尾在 **p18**（用 `sec:endbody` 标签核过）；Data Availability 与参考文献在 p19（官方明确不计入）。0 Overfull、0 undefined、35 引用。

## 未改

- **PDF 文本层伪影**（`UndeteRmined`、`105`、连字符丢失）：`\textsc` 与字体映射问题，视觉正常，camera-ready 再处理。
- **References [2,4,9,29,37] 的 2026 日期**：camera-ready 核。
- **Fig. 4 的 200 轴截断**：保留箭头约定，图注已写明在 ~32× 处出图。
