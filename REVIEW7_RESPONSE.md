# REVIEW7 回应

## W1. 三个零对照是地板效应 —— 部分成立；但"缺失的那一格"其实已经跑了

评审要的格子是"授权不变、只降措辞、作用在会出错的变更上"。

**这一格是 `clamp_only`**：同一个 interlock 程序，澄清单授权 yClamp 的自动支路，模糊单也按同一支路实现（30/30 补丁与 good 逐字相同），yPress/yAlarm 保持不动。结果 **0/30 vs 1/30**。原稿把它写成 "a protection relaxation with the sibling outputs held"，评审没认出来，已改为：

> "a same-branch variant of the interlock change: the clarified order authorises the automatic branch, the sibling outputs are held, and all 30 degraded-arm patches read it the same way."

同时承认地板：

> "These are low-baseline pairs by design---their correct patch is nearly forced---so 0/30 bounds the effect at ≈11\% rather than proving a zero."

**没有**再跑 60 次新实验：同授权 + 近乎唯一的正确补丁，baseline 必然是 0；29/30 之所以出现，正是因为两单授权了不同支路。再跑一格只会得到另一个 0/30。

## W2. §8.3 与 C-LS 矛盾 —— 成立，但不是"读许可的静态"

C-LS 的真实实现是 **两阶段 LLM 静态审查**（stage 1 从工单抽规则，stage 2 审补丁），不是读许可的静态。§8.3 把它和 C1a/C2 归成一类，才产生矛盾。已改为：

> "rule-inference statics cannot see timing- or window-shaped over-edits… C1a and C2 measure that family. C-LS is different: a two-stage LLM static review reads the order text, so it can see the move, but without a compiled licence it reports any write to a mentioned output---99.6\% recall at 8.5\% false alarms. The 14-point gap to our engine is the guard/window semantics, and it is what buys the zero-false-alarm point."

## W3. "two baselines are better" 漏了 C-LS —— 成立，已改

§1.4 补："a third, C-LS, is nominally higher (95.2\%, $n=503$) but not significant (McNemar $p=0.16$)." §5.12 同步补 C-LS。

## W4. 摘要/Fig.1 仍用 6/6 —— 成立，已改

摘要改为："the pilot's 6/6 → 0/10 becomes 29/30 → 0/30 in replication"；Fig.1 图注标明 "the pilot count was 6/6 → 0/10 on one model"。

## 语言与结构

- 摘要最后一句改为 work-point（contract tightness 决定 frontier），boundary 放在倒数第二句。
- §5.2 的长句已在上一轮拆过；本轮未再动。
- §3.2 删掉 "100%"，改为 "agree on every output and every timer Q; TON.ET diverges after Q is set" 的并列。
- §5.7 "all but two of the other 18 rows" → "configurations (C3 and C1a)"。
- §5.12 "three semantically fixed pairs" → "three pairs in which the change is held fixed"。
- Fig.3 注补 "C2 and C2-same (a duplicate run)"。
- Table 4 注补换算："extra FP per 1,000 = FPR × (1−π) × 1000"。
- "the fault we study" → "the over-edit fault we study"。
- 未改：§6.4 的 "retired"（原文就是 retired，不是 retried）；IRB 批号（只有知情同意，无批号，不编）。

## 篇幅

评审说"按 12 页限制超 6 页"。但本稿的模板注释写明 **ISSTA 2027 Research Papers: 18 pages incl. appendix**，当前正文正好止 **p18**，0 Overfull。若 CFP 实际是 12 页，那是另一个格式，需要整篇重排；按现有 `acmart` 模板，18 页是合规的。建议评审核对 CFP，而不是按 12 页计。
