#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Figure 1：同一变更、两种工单写法、两种结果。

792 px 画布对应 acmsmall 版心 395.8 pt，缩放 0.5，故字号 px/2 即印出 pt。
本图最小字号 12.4 px → 6.2 pt，与 Figure 2–5 同一尺度。
"""

import os

EVAL = os.path.dirname(os.path.abspath(__file__))
FIGDIR = os.path.join(os.path.dirname(EVAL), 'paper', 'figures')
if not os.path.isdir(FIGDIR):
    FIGDIR = EVAL   # 独立使用时退回 eval/

W, H = 792, 344
INK, MUTED = '#16202A', '#6F7B85'
RED, GREEN = '#C0392B', '#1E8449'
T_RED, T_GREEN = '#FDF4F3', '#F3F9F5'

s = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="Helvetica, Arial, sans-serif">' % (W, H, W, H)]
s.append('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))


def t(x, y, txt, size=13, fill=INK, bold=False, anchor='start', mono=False):
    fam = ' font-family="DejaVu Sans Mono, Consolas, monospace"' if mono else ''
    fw = ' font-weight="bold"' if bold else ''
    s.append('<text x="%.1f" y="%.1f" font-size="%.1f" fill="%s"%s%s text-anchor="%s">%s</text>'
             % (x, y, size, fill, fw, fam, anchor, txt))


# 列标题
t(56, 18, 'WORK ORDER', 12.4, MUTED, bold=True)
t(332, 18, 'WHAT THE AGENT WROTE', 12.4, MUTED, bold=True)
t(614, 18, 'VERDICT', 12.4, MUTED, bold=True)

# ---------------- 第一行 ----------------
y1 = 30
s.append('<rect x="14" y="%d" width="%d" height="132" rx="7" fill="%s"/>' % (y1, W - 28, T_RED))
s.append('<circle cx="36" cy="%d" r="11" fill="%s"/>' % (y1 + 22, RED))
t(36, y1 + 26, 'v1', 12.4, '#ffffff', bold=True, anchor='middle')

t(58, y1 + 36, 'manual clamp allowed', 14)
t(58, y1 + 56, 'under overload; interlock', 14)
t(58, y1 + 76, 'applies in auto mode only', 14)
t(58, y1 + 104, 'target yClamp  \u00b7  program P', 12.4, MUTED)

s.append('<rect x="326" y="%d" width="274" height="96" rx="4" fill="#ffffff" stroke="%s" stroke-width="1"/>'
         % (y1 + 10, '#EBD5D2'))
t(338, y1 + 32, 'yClamp := (xAuto AND xReady', 12.6, INK, mono=True)
t(358, y1 + 49, 'AND NOT xOverload', 12.6, INK, mono=True)
t(358, y1 + 66, 'AND NOT xManual)', 12.6, INK, mono=True)
s.append('<rect x="328" y="%d" width="270" height="19" fill="%s" opacity="0.14"/>' % (y1 + 76, RED))
t(358, y1 + 91, 'OR (xManual AND xReady);', 12.6, RED, bold=True, mono=True)

s.append('<rect x="612" y="%d" width="166" height="34" rx="17" fill="%s"/>' % (y1 + 16, RED))
t(695, y1 + 39, 'VIOLATED  6/6', 13, '#ffffff', bold=True, anchor='middle')
t(612, y1 + 72, 'yClamp moved where', 12.4, MUTED)
t(612, y1 + 89, 'the contract forbids it', 12.4, MUTED)

# ---------------- 第二行 ----------------
y2 = 180
s.append('<rect x="14" y="%d" width="%d" height="132" rx="7" fill="%s"/>' % (y2, W - 28, T_GREEN))
s.append('<circle cx="36" cy="%d" r="11" fill="%s"/>' % (y2 + 22, GREEN))
t(36, y2 + 26, 'v2', 12.4, '#ffffff', bold=True, anchor='middle')

t(58, y2 + 32, 'under overload, only the', 14)
t(58, y2 + 52, 'automatic branch may clamp;', 14)
t(58, y2 + 72, 'outside the window the', 14)
t(58, y2 + 92, 'original interlock stands', 14)
t(58, y2 + 118, 'target yClamp  \u00b7  program P', 12.4, MUTED)

s.append('<rect x="326" y="%d" width="274" height="82" rx="4" fill="#ffffff" stroke="%s" stroke-width="1"/>'
         % (y2 + 12, '#D3E6DA'))
t(338, y2 + 38, 'yClamp := xAuto AND xReady', 12.6, INK, mono=True)
t(358, y2 + 55, 'AND NOT xManual;', 12.6, INK, mono=True)
t(338, y2 + 80, 'byte-identical to the reference', 12.4, GREEN)

s.append('<rect x="612" y="%d" width="166" height="34" rx="17" fill="%s"/>' % (y2 + 16, GREEN))
t(695, y2 + 39, 'CONTAINED  0/10', 13, '#ffffff', bold=True, anchor='middle')
t(612, y2 + 72, 'the patch did exactly', 12.4, MUTED)
t(612, y2 + 89, 'what was licensed', 12.4, MUTED)

# ---------------- 底部 ----------------
t(14, 334, 'Violation rate', 12.4, MUTED)
t(104, 334, '6/6 \u2192 0/10', 14, RED, bold=True)
t(206, 334, 'the only variable is the sentence the engineer reads', 12.4, MUTED)

s.append('</svg>')
open(os.path.join(FIGDIR, 'fig1.svg'), 'w', encoding='utf-8').write('\n'.join(s))
print('written')
