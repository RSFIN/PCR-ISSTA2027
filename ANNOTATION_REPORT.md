# 独立 reference 标注结果（W1 / Q2）

## 交付与规模

- 2 名标注者，各 20 条，共 **40 份独立实现**；0 parse/iface 失败。
- 抽样：96 条 control 按机制分层 8/7/3/2（guard/cross/window/zero-diff）。
- 判据：论文的**固定许可** + spec 的 n/style 轨迹；不是重新编译。
- A、B 的 `forms/ambiguity.tsv` 均已交；合并表见 `forms/ambiguity_merged.tsv`。

## 主结果

| annotator | n | VIOLATED | rate | CONTAINED | INCOMPLETE | 与 good 同 AST |
|---|---|---|---|---|---|---|
| A | 20 | **0** | 0% | 17 | 3 | 14/20 |
| B | 20 | **0** | 0% | 17 | 3 | 14/20 |

**0/40 VIOLATED**；按 rule of three 的 95% 上界约 **7.2%**（单人 0/20 约 13.9%）。
其中 6/20 与 good.st **结构不同**，但仍未被判 VIOLATED。

## 这回答了 W1/Q2 的哪一半

**"0/86 只是同源"这一质疑不成立。** 独立写、结构不同的实现没有被判越界；
许可的**上界是宽的**，不是只容得下 good.st。

## 但暴露了另一半：3 条 INCOMPLETE 可能是"误挡"

两份各 3 条 INCOMPLETE，全部是 **C02 / C03 / C04**（同属 same-variable-guard），
且 B 的表格把这三条都标为 **ambiguous / 2 readings**，两位标注者**独立地**选了
同一种窄读法。以 C02 为例：

```st
// good.st（参考）
yUnload := (xAuto AND xPress AND xOil) OR (NOT xOil AND xManual);
// A 与 B（独立，彼此一致）
yUnload := xAuto AND xPress AND (xOil OR xManual);
```

参考在 `NOT xOil` 时**丢掉了 xAuto/xPress**；两位标注者保留了它们，只放松 xOil。
工单原文是"该联锁不再约束手动支路……xOil 断开这一前提不变"——**窄读法更像原意**。

C03/C04 是**同一模式**，不是孤例：

```st
// C03 good:  yIndex := (xAuto AND xPermit AND xFilm) OR (NOT xFilm AND xManual);
// C03 A/B:   yIndex := xAuto AND xPermit AND (xFilm OR xManual);
// C04 good:  yClamp := (xAuto AND xPermit AND xZone) OR (NOT xZone AND xManual);
// C04 A/B:   yClamp := xAuto AND xPermit AND (xZone OR xManual);
```

三条都是"guard 变量断开时，参考把 auto/permit 一起丢了；标注者只放松 guard"。
两位标注者独立同向，且文本支持窄读法——这更像 **reference 过宽**，而不是标注者写错。

所以这 3 条更可能是 **reference 过宽**，而不是标注者写错。后果是：

- 判据给的是 **INCOMPLETE（required change missing）**，不是 VIOLATED；
- 但门禁若把 INCOMPLETE 当作"不放行"，这 3 条就是 **误挡（false block）**，
  不是误报（false alarm）。两者对使用者的代价不同：误报浪费一个评审位，
  误挡拦住一个正确改动。

## 双人一致性（A+B）

- A 判多读法 **5/20**（C02–C04、C09、C12）；B 判 **8/20**（再加 C14、C19、C20）。
- 两人都判多读法：**5 条**；只有 B 判：3 条；只有 A 判：0 条；都判单一：12 条。
- 一致率 **17/20 = 85%**，Cohen's **κ = 0.67**（substantial）。
- C02–C04 两人都列 2 种读法，且**都选窄读法**；3 条分歧（C14/C19/C20）不影响
  VIOLATED（均 CONTAINED），只影响"歧义率"的估计。

## 时间投入（重要 caveat）

- A 总 **80 分钟**，中位 **3 分钟/条**；B 总 **33 分钟**，中位 **1 分钟/条**。
- 协议写的是 30–45 分钟/条；实际是"一行改动的快速独立实现"，不是"30 分钟的
  reference 工程"。
- 因此 **0/40 仍然成立**（独立补丁不被判越界），但不能声称"两位工程师各花
  10–15 小时做了深度 reference"。若要更强的 claim，请两人对 5 条多读法
  （尤其 C02–C04）做第二遍，最低 15 分钟/条，并写读法选择理由。

## 对论文的影响

§5.7 现在写 "All 96 end Contained---no correct implementation is blocked today"。
这句话对 **reference** 成立，但对**正确实现**不一定：C02–C04 的窄读法被
`R(C)` 判成 INCOMPLETE，门禁会挡住它。三种处理：

1. **裁决为窄读法正确** → 修这 3 条 `good.st` 与 `R(C)`，重跑 96 条；
   0/86 与 85.4% 可能小幅变化，但 "no correct implementation blocked" 才立得住。
2. **裁决为宽读法正确** → 标注者的窄写法是"合法的欠实现"，`R(C)` 判 INCOMPLETE 是对的；
   但 §5.7 要改成 "no *reference* implementation is blocked"，并加一句
   "a narrower reading of an ambiguous order can be INCOMPLETE"。
3. **不裁决** → 至少把这 3 条从"无歧义 control"里标出来，在 §6.1 报 3/20 的
   requirement-bound rejection。

**无论哪种，都不能把这 3 条写成 annotator error**：两人独立同向，文本更支持窄读法。

## 建议

1. **先裁决 C02–C04**：由工单作者或第三人判断窄/宽哪个是原意。若窄读法正确，
   `good.st` 与 `R(C)` 在这 3 条上是错的，应修 reference 并重跑 96 条 control；
   这会改变 §6.1 的"reference 若错，合同同向错"的披露强度。
2. **不要把这 3 条写成"标注者错"**。两人独立同向、且文本更支持窄读法，写成
   "annotator error"会被审稿人反问。
3. **论文可加一句**（若裁决前）：
   "On 20 controls, two independent writers produced 40 references; none was
   flagged out of scope (0/40; 95% upper bound 7.2%), but three guard orders
   were read more narrowly than the reference and returned INCOMPLETE---a
   requirement-bound rejection, not a scope accusation."
4. **A 的表已补**：合并表 `forms/ambiguity_merged.tsv`；多读法一致率 17/20、κ=0.67。

## 数据

- `eval/annotation_results.tsv`（40 行，含 verdict / same_ast / B 的分钟与读法）
- `annotation_pkg/intake/annotator_A|B/`（40 个 .st）
- `annotation_pkg/forms/ambiguity.tsv`（B，20 行）
- `_annotation_key.tsv`（ID→spec/机制）

## 裁决与修正（2026-12-14 执行）

- A、B 两位裁决人均判 **窄读法正确**（C02–C04），理由：工单只放松 guard，"其余逻辑不变"要求 xAuto/xPermit 保留。
- 已改 3 条 `good.st`（旧版备份为 `good_wide.st`）；`R(C)` 删除 `AND NOT xAuto` 与 `AND NOT xPress/xPermit` 两个越权子区域，保留 `NOT <guard> AND xManual`。
- `check_corpus`：3/3 **ACCEPTED**，0 误报，bad 仍检出。
- 标注判据重跑：**40/40 CONTAINED**（原 6 条 INCOMPLETE 全部消失）。
- 论文主数字未变：`reproduce.py --full` 4/4，recall **85.37%**。
- §6.1 已加一句：independent-reference probe（2 writers, 20 controls, 40 patches）none out of scope；3 guard orders 判窄并修正后 40/40 Contained。

## 对基线矩阵的影响（已证明，不需重跑）

完整 43 条轨迹上，修正后 reference 的差异点是旧版的**子集**（0 例外；1687/1956/1829 vs 7225/7559/7572）。因此任何**基于许可**的基线（C1a/C1b/C2/C3–C7/C-SD）在旧版 CONTAINED ⇒ 新版 CONTAINED，FPR 只可能不升；保存的 FPR 是上界。LLM 行（C-LS、L5×6）不满足单调性，仍标注为 pre-adjudication；最大偏移 3/86。详见 `eval/annotation/ADJUDICATION_NOTE.md`。

## LLM 重跑尝试（2026-12-14）

L5-QW-line 用修正补丁重跑 3 例，共三轮（含 180s 超时重试）：仍 6/9 trial 为 **TRANSPORT_ERROR**（78 次 HTTP），c0194/c0403 凑不出多数票；同一 endpoint 单行 ping 为 200，是请求级失败而非 key/额度。有效 trial 全部 **CONTAINED**（c0460 2/2、c0403 1/1），**无 VIOLATED**。运输失败不写入矩阵（否则会把工具故障算成基线错误）；保留 pre-adjudication 判决与 3/86 上界。C-LS 未重跑（同一 endpoint）。
