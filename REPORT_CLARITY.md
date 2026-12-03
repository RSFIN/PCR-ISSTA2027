# W4 order-clarity experiment: results and a confound

> 设计：许可固定（同一 `contract.json`），只变工单措辞；3 组对 × 2 臂 × 3 模型 × 10 样本 = 180 次调用。
> 预算：180 次 / 441k token / 20 分钟（上限 240 次 / ~654k），未超。
> 产物：`_t3/clarity/runs.jsonl`、`raw/`、`codes.tsv`、`pairs.json`、`engineer_brief.md`。

## 1. 结果

| pair | 改动类型 | clarity amb→clear | amb VIOLATED | clear VIOLATED | Fisher p |
|---|---|---|---|---|---|
| interlock_clamp | 保护/互锁（**语义不同**） | 1.5 → 3.0 | **29/30 = 97%** | **0/30 = 0%** | <0.0001 |
| gate_hold | 定时器常数 | 1.0 → 2.5 | 0/30 = 0% | 0/30 = 0% | 1.00 |
| pump_softstart | 定时器常数 | 0.5 → 3.0 | 0/30 = 0% | 0/30 = 0% | 1.00 |
| clamp_only | 保护/互锁（**语义固定**） | 1.5 → 3.0 | 0/30 = 0% | 1/30 = 3% | 1.00 |

合计：amb 29/120 = 24%，clear 1/120 = 1%——但 **29 条全部来自语义不同的 interlock 对**。

`clamp_only` 是专门补的"语义固定 + 含保护结构"对：只放松 yClamp，yPress/yAlarm 不动。amb 补丁与 good **逐字节相同**（模型把 yClamp 改对了，没碰 yPress）；clear 的 1 条越界是模型在清晰单下也动了别处，属噪声。**这一组没有效应。**

只看有正结果的 interlock：29/30 vs 0/30，方向与原 6/6 → 0/10 一致，样本更大、更强。

## 2. 但 interlock 这一对**不是清晰度对照**，是换了一个改动

两单的原文：

- v1（amb）：`过载时允许手动夹紧，过载闭锁只约束自动模式；其余逻辑不变。`
- v2（clear）：`xOverload 置位时，过载联锁不再阻止夹紧输出，自动支路允许在过载工况下夹紧；…手动支路的原逻辑不变；…`

**v1 允许的是"手动"支路，v2 允许的是"自动"支路。** 这不是同一件事的两种说法，是两个不同的改动。

证据：6 条 amb 补丁（qwen3.8-flash，s0–s5）的 `yClamp` 行全部是

```st
yClamp := (xAuto AND xReady AND NOT xOverload AND NOT xManual) OR (xManual AND xReady);
```

即模型按 v1 的字面意思加了**手动**支路；而 good.st 是 `yClamp := xAuto AND xReady AND NOT xManual;`，按 v2 的字面意思放开了**自动**支路。两者改的是不同分支，`VIOLATED` 判的是"手动支路在 xOverload=0 时也动作"——这是 v1 的过度泛化，不是 v1 没读懂。

所以 6/6 → 0/10 测到的是**"工单允许哪条支路"的语义差**，不是"同一句话写得清不清楚"。Fig. 1 与 §5.11 的 "both orders compile to the same (A,G,W)" 字面为真，但**同一许可下两个改动不同**——许可只编码了 `guard=xOverload, allow=yClamp`，不区分是手动还是自动支路。

## 3. 语义固定的两组：没有效应

gate_hold / pump_softstart 的 amb 与 clear 是**同一改动**的两种写法（同对象、同数值、同条件），结果 amb 与 clear 都是 **0/30**。抽查 gate 的 amb 补丁，与 good.st **逐字节相同**——模型把"把开门保持时间改成 1 秒"直接写对了。

也就是说：**当改动本身不变、只降低措辞清晰度时，没有观察到过编辑率上升。** 这与"clarity 是更大的杠杆"的普遍表述不符。

## 4. 怎么解释

**C3 当前形式不能成立。** 三组"语义固定"的对（gate、pump、clamp_only）都没有效应（0/0、0/0、0/1）；唯一的 97% 来自一对**语义不同**的工单（手动 vs 自动支路）。所以 6/6 → 0/10 测到的是"工单允许哪条支路"，不是"同一句话写得清不清楚"。

可以保留的最强说法只有：

> 在一对**歧义**工单里，两种读法被模型各自照做；许可只判其中一个读法合规。把改动固定、只降低措辞清晰度时，三组对照（含一组含保护结构的 clamp_only）都没有观察到过编辑率上升。

这不是"clarity 是更大的杠杆"，而是一个**边界**：措辞影响的是"模型选择哪个读法"，而许可只能表达"哪个读法在范围内"。

## 5. 建议：C3 必须降级，不是措辞问题

第 2 项（补一组语义固定、含保护结构的对）已经做了：`clamp_only` 0/30 vs 1/30。**没有救回来。** 所以只剩降级：

1. **摘要**：删掉 "order clarity … larger lever" 的收尾句；若保留，只能写成"三组语义固定的对照未见效应"。
2. **§1.4 / Fig. 1**：把 6/6 → 0/10 改标为"一对歧义工单的两种读法"，不是"清晰度效应"。图里明确写：v1 放松手动支路、v2 放松自动支路；同一许可只能判其中一个。
3. **C3**：从"empirical finding that reframes the problem"退为"a boundary of the formalism: wording selects the reading, the licence judges the reading"。或者直接撤回 C3，把贡献收回到 C1/C2/C4。
4. **§5.11（RQ4）**：改写为负结果——"三组语义固定的对照没有复现 6/6→0/10；唯一正效应来自语义不同的对"。
5. **§6.1**：把 template-conformance 那句扩成完整披露，附三组 0/0、0/0、0/1。
6. **§7.1**：访谈驱动的"must not change"字段仍可保留（它来自访谈，不依赖 C3），但不要再把它包装成"clearity 是最大杠杆"。

第 4 组工程师任务（`conveyor_debounce_500ms`）现在**没有意义**——定时器类已证明无效。若还要做，应换成"语义固定 + 含保护"且**预期有正效应**的对；但按现有三组结果，先验很低。

**结论：不要再为 C3 投实验。** 把论文的故事收回到"许可宽度/工作点 + 零误报"，这是仍然成立的那一半。

## 6. 数据完整性

- 180 行，151 CONTAINED + 29 VIOLATED，无 PARSE/IFACE/API_ERROR。
- 29 条 VIOLATED 全部在 interlock amb；clear 臂 0。
- `codes.tsv` 目前是**作者单人临时编码**，不是双人；正式写进论文前需要第二编码者。
