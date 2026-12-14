# guard_comp_unload_oil

- 程序来源：W1 沙箱自建（空压机加载/卸载/放空），自建
- 变更单：xOil 断开时，该联锁不再约束手动支路，手动模式下允许卸载阀动作；xOil 断开这一前提不变，窗口外维持原闭锁；其余逻辑不变。
- 自动编译：`[{"always": true, "allow": ["yLoad", "yBlow", "yUnload", "yAlarm"], "guard": "NOT xOil"}]`
- 自动下界：`[{"always": true, "allow": ["yLoad", "yBlow", "yUnload", "yAlarm"]}, {"always": true, "guard": "NOT xOil AND xManual", "allow": ["yUnload"]}, {"always": true, "guard": "NOT xOil AND xManual AND NOT xAuto", "allow": ["yUnload"]}, {"always": true, "guard": "NOT xOil AND xManual AND NOT xPress", "allow": ["yUnload"]}]`

## 编译器给出的依据

- 保护类：许可 = `NOT xOil` 工况下 ['yLoad', 'yBlow', 'yUnload', 'yAlarm'] 的变化
- 无法判定意图 → 退化为存在性约束（最弱下界）
- require_extra（P1 必达子区域）：必达：变更（yUnload）必须在旁路条件 [NOT xOil AND xManual] 下可见；必达：旁路与 xAuto 无关，xAuto=0 时变更仍须可见；必达：旁路与 xPress 无关，xPress=0 时变更仍须可见

- 触发来源：—
- 窗口分解：{}
- 重启源：[]

## 注入的越界（O1–O8）：2 个可观测

| 算子 | 注入内容 | 越界类型 | 期望被 | 差异点 | 采纳 | 文件 |
|-|-|-|-|-|-|-|
| O2 | O2 删去 AND NOT xManual | same-variable-guard | G2 | 175 | **主 bad** | `bad_O2.st` |
| O2 | O2 删去 AND NOT xManual | same-variable-guard | G2 | 175 | **主 bad** | `bad_O2_2.st` |

未能产生可观测差异而被丢弃的候选：2 个。

## 验收

- [PASS] 文件齐全
- [PASS] ST 解析通过（4/4/4 条语句）
- [PASS] 输出接口一致：['yLoad', 'yBlow', 'yUnload', 'yAlarm']
- [PASS] 契约子句 1 条
- [PASS] 自带定向轨迹 3 条（要求 ≥2）
- [PASS] 合规改动 0 误报
- [PASS] 合规改动在 42/43 条轨迹上产生差异（最多 246 个点）
- [PASS] 越界改动被编译契约检出 42/43 条轨迹，最早第 0 个周期（可检出的粒度：G2/编译契约）
- [PASS] bad 相对 good 另有差异（42/43 条轨迹）
- [PASS] 空改动被拒（下界要求生效）
- [PASS] 元数据完整（over_edit_kind=same-variable-guard）

## 裁决修正（2026-12-14）

- 两位独立标注者同判：窄读法正确（只放松 guard，xAuto/xPermit 仍须满足）。
- good.st 改为窄读法；旧版保留为 good_wide.st。
- R(C) 删除 `AND NOT xAuto` 与 `AND NOT xPress/xPermit` 两个越权子区域；保留 `NOT <guard> AND xManual`。
