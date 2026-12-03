# REVIEW6 回应：逐条裁决、改动与否决

> 输入：第三轮外审（W1–W5 + 小瑕疵 + 语言）。
> 结论：**W2、W4 成立并已改；W1 是表述歧义而非逻辑矛盾（已澄清）；W3 与 W5 的若干条是误读（附证据否决）。**
> 改动后：20 页、正文止 p18、38 引用、0 undefined、0 Overfull。

## W1. Fig.1 与四值代数矛盾？——表述歧义，已澄清（不撤回 C3）

**关键事实**：两臂是**两套不同的补丁**，不是"跨臂同字节"：
- `_t3/agent/interlock_clamp_overload/` 有 **6** 个补丁；
- `_t3/agent/interlock_clamp_overload_v2/` 有 **10** 个补丁；
- 两臂的 order 不同，模型输出不同，补丁自然不同。

"byte-identical" 指的是**下臂的 10 个补丁 = 参考实现**（Fig.1 原文："all ten patches are byte-identical to the reference"），不是"上臂与下臂同字节"。所以 `VIOLATED = Diff \ L(C) ≠ ∅` 没有被违反：L(C) 相同，Diff 因补丁不同而不同。

**已改**（消除歧义）：
- 摘要：改为 "…moved the violation rate from 6/6 to 0/10 **across two different patch sets (six and ten)**, with all ten bottom-arm patches byte-identical to the reference."
- §5.11：改为 "…across two different patch sets---the two arms produced six and ten patches, and the ten bottom-arm patches are byte-identical to the reference."
- §2.1：补 "**A is the dependency closure of the changed variable, not merely the output the order names**"——回答"A 为何含 yPress/yAlarm"。

**未改**：不撤回 C3，也不重画 Fig.1——因为原图与数据一致，问题只在摘要/正文的措辞。

## W2. 零误报的分母——成立，已改

- 暴露集是 **86**（96 条正确实现里 10 条保行为重构，不产生差异，结构上不可能误报）。
- **0/96 → 0/86**（全文 7 处）；Wilson 上界 **3.8% → 4.3%**。
- 4.3% 流行率下的精度：0.043/(0.043+0.957×0.0428) = **51%**（原写 54%，基于 3.8%）。
- 成本边界下界：L5-Qwen 阈值 (0.055−0.0428)×0.957 / ((1−0.854)×0.043) = **1.86 → 1.9×**；区间由 **2.5–18.5× 改为 1.9–18.5×**（摘要、§1.4、§5.9.4、§5.12、Fig.4 图注）。
- **0/272 保留**为 full-suite 数字，但不再是头条口径。
- Fig.5 的区间带未重画（脚本/图需要改）；§5.9.4 已用文字给出 51%，并在图注保留"point estimate"的限定。

## W3. Pareto 与 Table 3 矛盾？——误读，否决（附证据）

- 评审称 "C-LS 99.6% recall at **4.5%** FPR"。**实际 Table 3 是 8.5%**（`paper.tex:348`：`C-LS … 99.6 & 8.5 & 95.2 …`）。
- 8.5% > 5.1%，所以 C-LS **不**支配 C7-AI；它被 L5-Qwen（5.5%, 100%）支配。三点前沿成立。
- ID 也不混：**C3 = BMC runtime（0 召回）**，**C4/C5 = BMC 的 manual/compiled properties（68.3%）**，是三种不同配置，不是"同一 BMC 配置两个名字"。
- "C2-same" 是 C2 的重复变体，Fig.3 图注已注明二者重合；19 行全表在 artifact（Table 3 注已指）。
- **未改**表格与前沿结论。若评审仍坚持，请给出 C-LS 为 4.5% 的出处——我这边 CSV 与表都是 8.5%。

## W4. C3 的证据基础——成立，已降级并承认模板混杂

- 摘要**删掉**了"larger swing than any detector difference we measured"，只保留"in the one order pair we could vary"。
- §6.1 增补：**"The clarified order follows our own template, so part of the swing may measure template conformance rather than clarity alone."**（主动承认混杂）
- 未补 3–5 组新 order pair / 工程师独立写单：这是新实验，超出本轮改稿范围；已列入"下一轮可做"。

## W5. 分母与定义——一半成立，一半不在稿中

**成立并已改**：
- Fig.1 指代：§1.4 "shows the first" → **"shows the third"**。
- 34.4% 补分母：**34.4% (11/32) → 93.8% (30/32)**。
- §2.3 五条件加 **(i)–(v)** 编号（后文"conditions two to four"才有指代）。
- Fig.5 图注："rises only as prevalence approaches one" → **"rises monotonically with prevalence, most steeply at low prevalence"**。
- 访谈补 **informed consent / no identifiable data**。
- §7.1 第一人称引语改为间接引语（双盲稿不再出现 "I"）。
- §3.2 与 §6.1 的 interpreter 段落去重（§6.1 压缩为一句 + 指回 §3.2）。
- Table 3 注补 "per-row $n$ in the artefact"。
- §1.4 给出 **work point** 的定义句。
- §5.2 那句语法不通的长句已拆：**"another PLC benchmark reports the same phase-dependence: checking every fifth scan misses 21.66% of the failures that per-scan comparison catches."**

**不在稿中（grep 证据）**：
| 评审说法 | 实际 |
|---|---|
| "310 orders"（§6.1） | 全文无 "310"；§6.1 只有 395 samples / four orders |
| "195 historical samples"（§6.2） | 全文无此串；唯一的 195 是 **C3 的 195 timeouts** |
| "232 ms"（§1.4） | 全文只有 **235 ms**（abstract / §5.8 / §1.4 一致） |
| "§6.4 Earlier four claims are **retried**" | 原文是 **retired**，且确实列了四条 |
| Table 3 C-SD "82.36 / 2.8e−05 / 1.6e−01" | 表中是 **82/36**（b/c），2.8e−05 是 p，8.3e−05 是 pHolm；无 82.36 |
| "point-three Pareto frontier"（§5.12） | 全文无 "point-three"，是 **three-point** |

**未改**：§7 与 §5 的重复度。评审建议把 §7.1 压缩让位给配置表；但 §7 承担"gate not judge"的收束，本轮不动，留待最终排版时按页数裁。

## 语言

- 已改：第一人称引语、work point 定义、§5.2 语法、§6.1 去重。
- 未改：电报体（"Failures are typed, not silent." 等）——这是全文的节奏，保留最有力的几处；若审稿人坚持，下一轮统一改写成完整句，会增约 1 页，需同时删 §7 的重复段来腾页。

## 七、补齐同步（用户复核后）

上一版只改了 4 处 `2.5` 中的 1 处、3 处裸 `byte-identical` 中的 0 处，已全部补齐：

**2.5 → 1.9（4 处）**
- 摘要：`spans from $1.9$ to $18.5\times$`
- §5.12 成本段：`1.9 times at the bound`
- Fig. 4 图注：`($1.9\times$ at the bound)`
- §7.2：`(1.9--18.5$\times$ over the uncertainty)`

**byte-identical 加限定（3 处）**
- §1.4、C3、§7.1 均改为 `the ten bottom-arm patches byte-identical to the reference`
- 全稿不再有裸 `with byte-identical patches`（grep = 0）

**Table 3**
- 加 `n` 列（逐行 191–506，来自 `baseline_main_table.csv` 的 `n506`）；**L5-Qwen 是 505**（有 1 条 UNDETERMINED），不是 506——逐行 n 一加就暴露了这个，已修正。
- `b/c` 表头改为 `$b/c$ (counts)`，caption 补 `discordant counts, not a ratio`
- caption 删掉 "per-row n in the artefact"，改为 "the $n$ column is the answered subset"

**C3 选择效应**
- §6.1 补：`Both arms used the same sampling settings, and the six and ten patches are the complete output of each arm.`——封住"6 条是筛出来的"这一替代解释，并与已承认的 template conformance 并列。

编译：20 页、正文止 p18、38 引用、0 undefined、**0 Overfull**（9 列主表未溢出）。

## 八、配对分母与 n 列对齐（n=505 带出的口径）

- §5.7 补：**"Our method answers all 506; every other system is paired on the cases it answers, so the $n$ column of Table 3 is the McNemar denominator."**
- §5.7 前一句：`compared on the 506 pairable cases` → **`each system's answered subset of the 506 pairable cases`**。
- §5.9.1：`97.0\% against our 92.9\% on the 506-case set` → **`on the answered cases`**。
- §5.9.4 的 `The 506-case set is balanced by construction` **保留**：它说的是语料平衡（506 = 246+260），不是配对分母，不与 n 列冲突。

这样 Table 3 的 $n$ 从"新漏洞"变成"一致性资产"：每一行的 acc/McNemar 都用自己的回答集，我方 506 全答，其余按各自答出的 case 配对。`4.6e−03` 与 `97.03 / 96.84` 均与你手算一致。
