# 对第二轮评审的逐条回应（2026-12-01）

> 原则：能用数据核的都核；核出来是**我们的错**就改，是**评审的前提有误**就给出证据；改不动的（需要新实验或新页面）如实说明，不辩解。

## 一、五条主要意见

### W1「272 条控制集不可能产生误报，但基线有误报」——半对半错，我们的措辞是错的那一半

**评审的前提有误**：控制集不是三类都不会产生差异。三类是

| 家族 | 文件 | 会改变行为？ | 在我们的判定里 |
|---|---|---|---|
| 96 条**正确实现**（不是"保行为重构"） | `good.st` | **会**：它就是工单要求的那个改动 | 许可内 → `Contained` |
| 96 条空改动 | `orig.st` | 不会 | 下界 → `Incomplete` |
| 80 条注释/重命名 | `eval/ctrl1/*.st` | 不会 | 下界 → `Incomplete` |

误报只可能来自第一类，而它确实会产生差异：**96 条里有 86 条在 Ê 上出现差异**（另外 10 条是轨迹没触发该工单）。所以 C6（无契约差分）报 86/272 = 31.6% 完全自洽：它把 86 条正确实现全判成越界。C-SD 83、C7-AI 14、C7 6、C5 2、C4 8，同源。

**我们的错在于把第一类写成 "96 behaviour-preserving edits"**——这四个字直接导致评审推不出误报从哪来。已改：§5.7 现在写成 "96 correct implementations of the order … 86 of its 96 entries produce a difference on Ê … the other 176 test the requirement bound"。

**接受的另一半**：Fig. 5 的 100% 是点估计。已在 §5.9.4 加一句：按 Wilson 上界（1.39% 误报），π=4.3% 时精度只有 76%，"平"是点估计而非保证。

**不建议按评审③改**：他们建议补的"许可输出被移出 W / 效应出现在 220 拍之后 / 输出对但 guard 错"三类，在本设计里都是**正样本**（over-edit），不是负样本——它们已经在 246 条里。真正的负样本定义就是"正确实现"，也就是现在的 96 条。

### W2「8.4× 依赖的 4.3% 与论文自己的 2% 矛盾」——接受，已改

- 4.3% = 17/395（8 条干净越界 + 9 条歧义工单），2% = 8/395（只算干净）。两者都在 §6.1 里，但 §5.9.4 只写了 4.3% 且没定义 T3，确实不可核。
- 已改：§5.9.4 现在写明"395 条 agent 编辑里 17 条真或很可能真的越界，其中 8 条干净；正文按探索性的 4.3%（17/395）定价，并注明按干净率（2%）成本边界从 8.4× 移到 **18.5×**"。18.5 的算法：ΔFPR·(1−π)/(Δrecall·π) = 0.055×0.98/(0.146×0.02)。

### W3「C3 说契约固定，但描述里契约明明变了」——评审的前提有误，但我们的图注给了口实

- **事实**：v1 与 v2 两版工单编译出的许可是**同一个**（`allow=[yClamp,yPress,yAlarm]`，`guard=xOverload`）。v2 只增加了消歧句（"该前提不变，窗口外维持原闭锁；手动支路的原逻辑不变"），没有新增字段。原始记录：`B1_结果.md` §12.3 表格第二行"编译契约：同上（完全一致）"，并把它作为"排除 v2 契约更松"的替代解释。
- 判据也不支持"契约变松所以不报"：v2 的 10 条补丁与 `good.st` 的 `yClamp` **逐字节相同**，v1 的 6 条则真的塞进了 `OR (xManual AND xReady)`——在 `xOverload=0` 时也会动 `yClamp`，落在 guard 之外。
- 已改：C3 与 §5.11 现在直接写出"(the two orders compile to the same A and G, because the clarified wording adds only disambiguation)"，并指回 Fig. 1；Fig. 1 图注仍说 "compiled licence are identical"，但加了指代。
- **n**：6 = 5 plain + 1 bare（v1）；10 = 5 plain + 5 bare（v2）；一个程序、一对工单、一个模型族（DeepSeek）；"20/123" 来自 123 条 bare 臂。

### W4「表 3 无法从 recall/FPR 复算」——评审的算式有误，但口径确实没写

评审按 TP=169、FP=6、分母 506/518 去算，所以算出 84%。实际口径是：

```
accuracy = correct / answered
answered = 522 − 弃权 − 16 条 expected_miss
correct  = 正样本判 VIOLATED + 负样本判非 VIOLATED（Contained 或 Incomplete 都算对）
```

用它逐行复算，**每一格都对得上**：C4 402/474 = 84.8%，C5 423/501 = 84.4%，C7 399/448 = 89.1%，ours 470/506 = 92.9%，C-LS 479/503 = 95.2%，L5-Qwen 490/505 = 97.0%。这个口径此前确实没写在任何地方——已加进表 3 图注（"(191--506; abstentions and the 16 expected-miss cases excluded)"）。

**179/285/58 是什么**：C7 在全部 522 条上的判决计数（179 `Violated`、285 `Contained`、58 `Undetermined`），不是 TP/FP。169 = 179 − 4 条 expected_miss 正样本，才是 recall 分子。评审说"179 ≠ 169+6"正说明两者不是同一件事；已在 §6.4 写成"179/285/58 over all 522, which is 169/246 on the scored positives"。

逐行 TP/FP 与 answered 数在 `eval/baseline_main_table.csv`（`recall_hit`、`fpr_fp`、`correct506`、`n506`）。

### W5「R(C) 与幅度维有三种互不相容的说法」——接受，已统一

- **"identical" 与 "222/246"**：222/246 是**拒收率**（`Violated` 210 + 多拒 12），不是 recall。原句省掉"rejected"导致读成 recall 矛盾。已改为 "222/246 **rejected** against 210/246 **detected**"。
- **19 vs 11**：两个数不是同一件事，但原稿没说清。19/4 是**按最长游程**分类（19 条落在带外、4 条带内）；由于判决是逐差分点全称，**只要有一条轨迹在带外，这个 case 就被拒**，所以 ε=0 时 23 条触发型漏检**全部**被拒——其中 11 条原本是 `Contained`、12 条原本只是 `Incomplete`——代价是 88 条带带的正确实现里有 24 条被冤枉。已在一句里写清，并与 §7.1 的 "11 detections for 24 false alarms" 对齐。
- **85.4% 是含还是不含分解后的 R(C)**：检测不含（去掉 R(C) 召回不变 85.4%，§5.5 有测量），拒收含。这一点原稿在 §4.1/§5.5 说了，但摘要与 RQ1 没提；现在 §5.4 的那句同时给出两侧数字。

## 二、小问题逐条

| 意见 | 结论 | 处理 |
|---|---|---|
| §1.6/§5.6 引 "Section 2.4" | 对 | 两处改为 §2.3 |
| 参考文献 [9] 缺失、两条 [29]、正文 [?] | 对，且是排版 bug | matiec/OSCAT 两条缺 `year`，ACM 样式对缺年份条目生成 `[n.d.]` 标签，方括号嵌进 `\cite` 的方括号里，正文因此渲染成 `[?]`。已给两条补"查证版本年"+note，现编号 1–38 连续、`[?]` 为 0 |
| §1.1 的 387 条统计无引用 | 对 | 已补 `\citep{logrem}` |
| §6.2 说 9 条、§6.4 说 13 条 | 是两件事，但正文没解释 | §6.4 的 "13 boundary differences" 已删（它与 9 条版本漂移确实容易被读成一件事） |
| "522 cases" 与 246+272=518 对不上 | 对 | 522 = 250 超改 + 272 控制；4 条内存型正样本不可观测，故 recall 分母 246。表 3 图注已写清 answered 口径 |
| §5.7 说参考臂"excluded from the main table"，表里却有 C7-AI | 对 | 改为"listed in the main table for reference but kept out of the 18 and out of the Holm family" |
| "four memory-type programs × four arms" | 对，"arms" 是配置的意思，用错了 | 改为 "across the four case types"（4 正 + 4 负 + 4 空 + 4 无关 = 16） |
| §3.1 的 1.25% 与 93.8% 关系不明 | 对 | 改为"160 次编译里剩下的 2 次（1.25%）集中在同一映射" |
| §4.2 的 10⁵ | 源码是 `$10^5$`，PDF 正常；评审看到的可能是文本层 | 不改 |
| §5.10 三个"width"混用 | 对 | 2.27/2.08/1.73 = 每激活条目的许可输出数；375.3/213.7 = **窗口**宽度。已分别写成 "mean allowed outputs per active entry" 与 "shorter window"，表 5 列名改 "mean window" |
| §8.4 出现 §5 未报告的三试一致率 | 对 | 已从 §8.4 删除（数据仍在 `_inbox_1113/.../cost.md`） |
| "UndeteRmined" 大写 R | 对，但成因是字体 | `\textsc{Undetermined}` 的小型大写字体在 **PDF 文本层**把 'r' 映射成 'R'（视觉仍是小型大写，四个判定词里只有它含 r）。这是 acmart 小写字体的 ToUnicode 缺陷，LaTeX 层无法修；要么接受，要么把四个判定词全部改成斜体。默认保留视觉一致的方案，若编辑要求可一键切换 |

## 三、评审未提但我们自查出来的（同批已修）

- 图 2 画着 `A ∧ G ∧ W ∧ T` 且把 T 列为许可字段——与三元组不一致，已改。
- 图 3 标注 "C4 / C5 / C7: BMC with a contract"，但 C7 不是 BMC——已改。
- 表 1/§8.3 写 "rules extracted from history"，但引的 Engler/PR-Miner 从代码推规则——已改 "inferred from code"。
- §8 开头 "four tool families" 却有五小节——已补一句。

## 四、没有做的事（说清原因）

1. **补对抗性负样本**：需要重新构造工单与补丁，属于新语料；18 页无余量，且当前负样本（正确实现）在定义上就是唯一合法的一类。留作 camera-ready 后的扩充。
2. **19 行主表进附录**：一行约 14pt，10 行＝0.2 页，正文零余量；全表已在 `eval/baseline_main_table.csv`，图 3 画了全部 19 点。
3. **2×2 消歧实验（措辞 × 契约）**：需要重跑 agent（API 成本 + 新实验），且 v2 契约与 v1 相同这一事实已由编译结果直接给出，2×2 只能复述它。
