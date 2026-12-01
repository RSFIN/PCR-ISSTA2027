#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Figure 2：方法流程。792×272，浅色分栏 + 时序波形 + 判定印章。

字号下限 12.2 px → 印出 6.1 pt（版心 395.8 pt，缩放 0.5），与 Figure 1/3–5 一致。
"""

import os

EVAL = os.path.dirname(os.path.abspath(__file__))
FIGDIR = os.path.join(os.path.dirname(EVAL), 'paper', 'figures')
if not os.path.isdir(FIGDIR):
    FIGDIR = EVAL   # 独立使用时退回 eval/

W, H = 792, 268
INK, MUTED = '#16202A', '#6F7B85'
RED, GREEN, BLUE = '#C0392B', '#1E8449', '#2E86C1'
TINT = '#F6F8F9'

s = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="Helvetica, Arial, sans-serif">' % (W, H, W, H)]
s.append('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))


def t(x, y, txt, size=12.4, fill=INK, bold=False, anchor='start', mono=False, italic=False):
    fam = ' font-family="DejaVu Sans Mono, Consolas, monospace"' if mono else ''
    fw = ' font-weight="bold"' if bold else ''
    fs = ' font-style="italic"' if italic else ''
    s.append('<text x="%.1f" y="%.1f" font-size="%.1f" fill="%s"%s%s%s text-anchor="%s">%s</text>'
             % (x, y, size, fill, fw, fam, fs, anchor, txt))


COL = [19, 211, 403, 595]
CW = 178
TOP, BOT = 16, 238

for x in COL:
    s.append('<rect x="%d" y="%d" width="%d" height="%d" rx="7" fill="%s"/>' % (x, TOP, CW, BOT - TOP, TINT))

titles = ['Change order', 'Licence compiler', 'Differential engine', 'Verdict']
for i, (x, title) in enumerate(zip(COL, titles)):
    s.append('<circle cx="%d" cy="%d" r="10" fill="%s"/>' % (x + 22, TOP + 22, INK))
    t(x + 22, TOP + 26, str(i + 1), 11.6, '#ffffff', bold=True, anchor='middle')
    t(x + 38, TOP + 26, title, 12.6, INK, bold=True)

for x in COL[:-1]:
    cx = x + CW + 7
    s.append('<path d="M%d %d L%d %d L%d %d" fill="none" stroke="#C3CBD1" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
             % (cx - 2, 118, cx + 3, 125, cx - 2, 132))

# ---------- 1 工单 ----------
x = COL[0]
s.append('<rect x="%d" y="52" width="%d" height="96" rx="4" fill="#ffffff" stroke="%s" stroke-width="1.1"/>'
         % (x + 12, CW - 24, '#E0B4AE'))
t(x + 21, 74, 'manual clamp allowed', 12.4)
t(x + 21, 91, 'under overload', 12.4)
t(x + 21, 114, 'target: yClamp', 12.2, MUTED)
t(x + 21, 131, 'program P (ST)', 12.2, MUTED)
s.append('<circle cx="%d" cy="174" r="3.5" fill="%s"/>' % (x + 18, RED))
t(x + 27, 178, 'two defensible', 12.2, RED)
t(x + 27, 193, 'readings', 12.2, RED)

# ---------- 2 契约 ----------
x = COL[1]
rows = [('A', 'outputs'), ('G', 'guard'), ('W', 'window')]
for i, (k, v) in enumerate(rows):
    y = 56 + i * 31
    t(x + 16, y + 13, k, 13.0, BLUE, bold=True)
    t(x + 34, y + 13, v, 12.4, INK)
    if i < 3:
        s.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="0.9"/>'
                 % (x + 14, y + 20, x + CW - 14, y + 20, '#E7ECEF'))
t(x + 16, 152, 'band \u2113\u00b1tol \u2192 R(C)', 12.2, MUTED)
t(x + 16, 176, 'rules, not an LLM', 12.2, MUTED)
t(x + 16, 193, '4 typed failure codes', 12.2, MUTED)

# ---------- 3 波形 ----------
x = COL[2]
x0, x1 = x + 32, x + CW - 14
yP, yPp = 92, 132


def wave(y, rises, falls, color):
    pts = ['%d,%d' % (x0, y + 16)]
    cur = y + 16
    for r, f in zip(rises, falls):
        pts.append('%d,%d' % (r, cur)); cur = y
        pts.append('%d,%d' % (r, cur))
        pts.append('%d,%d' % (f, cur)); cur = y + 16
        pts.append('%d,%d' % (f, cur))
    pts.append('%d,%d' % (x1, cur))
    s.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="1.7" stroke-linejoin="round"/>'
             % (' '.join(pts), color))


t(x + 12, yP + 13, 'P', 12.2, INK, italic=True)
t(x + 12, yPp + 13, "P\u2032", 12.2, INK, italic=True)

ta, tb, tc = x0 + 34, x0 + 62, x0 + 84
wave(yP, [ta], [tb], INK)
wave(yPp, [ta], [tc], INK)

s.append('<rect x="%d" y="%d" width="%d" height="%d" fill="%s" opacity="0.13"/>'
         % (tb, yP - 5, tc - tb, (yPp + 16) - (yP - 5), RED))
for xx in (tb, tc):
    s.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="0.9" stroke-dasharray="3,2.5"/>'
             % (xx, yP - 8, xx, yPp + 18, RED))
t((tb + tc) / 2, yP - 12, '\u0394', 12.0, RED, bold=True, anchor='middle')

t(x + 12, 172, 'one output, one trace', 12.2, MUTED)
t(x + 12, 189, '40 random, 8 directed', 12.2, MUTED)
t(x + 12, 208, '2,099 cycles: identical', 12.2, GREEN)
t(x + 12, 225, 'to matiec / OpenPLC', 12.2, GREEN)

# ---------- 4 判定 ----------
x = COL[3]
t(x + 14, 62, 'is each \u0394 inside', 12.2, INK)
t(x + 14, 79, 'A \u2227 G \u2227 W ?', 12.6, INK)

s.append('<rect x="%d" y="92" width="%d" height="32" rx="4" fill="#FBEDEC" stroke="%s" stroke-width="1.2"/>'
         % (x + 14, CW - 28, RED))
t(x + 24, 113, 'no \u2192 VIOLATED', 12.4, RED, bold=True)

s.append('<rect x="%d" y="132" width="%d" height="32" rx="4" fill="#EDF6EF" stroke="%s" stroke-width="1.2"/>'
         % (x + 14, CW - 28, GREEN))
t(x + 24, 153, 'yes \u2192 CONTAINED', 12.4, GREEN, bold=True)

t(x + 14, 188, 'INCOMPLETE', 11.6, MUTED, bold=True)
t(x + 14, 203, 'change did not happen', 12.2, MUTED)
t(x + 14, 221, 'UNDETERMINED', 11.6, MUTED, bold=True)
t(x + 14, 236, 'cannot parse or run', 12.2, MUTED)

s.append('</svg>')
open(os.path.join(FIGDIR, 'fig2_arch.svg'), 'w', encoding='utf-8').write('\n'.join(s))
print('written')
