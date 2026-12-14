"""Ⅱ-2 저항의 연결과 소비 전력: 그림

색 약속: 전류 = 주황 화살표, 전자 = 연한 파랑 원, 물의 흐름(비유) = 하늘색
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u1_4 import vdim
from units.fig_u1_5 import waves
from units.fig_u2_1 import NEG_FILL, panel

CUR, CUR_TEXT = ORANGE, '#a35a12'
PIPE, PIPE_LINE = '#cfe0f7', '#6f93c9'
GLOW = '#ffe38a'


# ── 회로 도구 ─────────────────────────────────────────────
def wire(*pts, w=1.6, color=INK):
    p = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"/>'


def node(x, y):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.8" fill="{INK}"/>'


def resistor(x1, x2, y, label='', above=True, size=11.5, zig=36):
    """가로 방향 저항(지그재그). 양 끝은 도선으로 이어진다."""
    mid = (x1 + x2) / 2
    a, b = mid - zig / 2, mid + zig / 2
    pts = [(x1, y), (a, y)]
    n = 6
    for k in range(n):
        pts.append((a + (k + 0.5) * zig / n, y + (-6 if k % 2 == 0 else 6)))
    pts += [(b, y), (x2, y)]
    out = wire(*pts, w=1.6)
    if label:
        out += T(mid, y - 12 if above else y + 22, label, size, INK, weight=700)
    return out


def resistor_v(x, y1, y2, label='', side='right', size=11.5, zig=36):
    """세로 방향 저항"""
    mid = (y1 + y2) / 2
    a, b = mid - zig / 2, mid + zig / 2
    pts = [(x, y1), (x, a)]
    n = 6
    for k in range(n):
        pts.append((x + (-6 if k % 2 == 0 else 6), a + (k + 0.5) * zig / n))
    pts += [(x, b), (x, y2)]
    out = wire(*pts, w=1.6)
    if label:
        out += T(x + 12 if side == 'right' else x - 12, mid + 4, label, size, INK, 'start' if side == 'right' else 'end', 700)
    return out


def battery_h(cx, y, plus_left=True, label='', size=11.5, below=True):
    """가로 도선 위의 전지. 긴 선이 (+)극."""
    xl, xr = cx - 4, cx + 4
    long_x, short_x = (xl, xr) if plus_left else (xr, xl)
    ty = y + 30 if below else y - 20
    return (line(long_x, y - 13, long_x, y + 13, INK, 1.6) + line(short_x, y - 7, short_x, y + 7, INK, 3.6)
            + (T(cx, ty, label, size, INK, weight=700) if label else ''))


def battery_v(x, cy, plus_top=True, label='', size=11.5, side='left'):
    """세로 도선 위의 전지"""
    yt, yb = cy - 4, cy + 4
    long_y, short_y = (yt, yb) if plus_top else (yb, yt)
    out = line(x - 13, long_y, x + 13, long_y, INK, 1.6) + line(x - 7, short_y, x + 7, short_y, INK, 3.6)
    if label:
        out += T(x - 20 if side == 'left' else x + 20, cy + 4, label, size, INK, 'end' if side == 'left' else 'start', 700)
    return out


def bulb(x, y, r=11, glow=0.0):
    """전구 기호(원 안의 X). glow는 밝기(0~1)."""
    out = ''
    if glow > 0:
        gr = r + 4 + 16 * glow
        out += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{gr:.1f}" fill="{GLOW}" opacity="0.75"/>'
        for k in range(8):
            a = math.radians(22.5 + 45 * k)
            r1, r2 = gr + 2, gr + 4 + 8 * glow
            out += line(x + r1 * math.cos(a), y + r1 * math.sin(a), x + r2 * math.cos(a), y + r2 * math.sin(a), '#e0a800', 1.8)
    d = r * 0.7
    out += circle(x, y, r, '#fff', INK, 1.5) + line(x - d, y - d, x + d, y + d, INK, 1.3) + line(x - d, y + d, x + d, y - d, INK, 1.3)
    return out


def cur(x1, y1, x2, y2, label='', side=1, size=11.5):
    """전류 화살표(주황). side=1이면 진행 방향의 왼쪽, -1이면 오른쪽에 글자."""
    out = arrow(x1, y1, x2, y2, CUR, 2.4, 10)
    if label:
        L = math.hypot(x2 - x1, y2 - y1) or 1
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        ox, oy = uy * 13 * side, -ux * 13 * side
        mx, my = (x1 + x2) / 2 + ox, (y1 + y2) / 2 + oy
        anchor = 'middle' if abs(ux) > 0.5 else ('start' if ox > 0 else 'end')
        out += T(mx, my + 4, label, size, CUR_TEXT, anchor, 700)
    return out


def sub(base, s):
    return f'{I(base)}<tspan dy="3" font-size="0.75em">{s}</tspan><tspan dy="-3">​</tspan>'


# ── 개념 지도 ─────────────────────────────────────────────
def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 14, 140, 58, '#fff', color, 9, 2)
                + T(x + 70, 39, title, 12.5, color, weight=700) + T(x + 70, 59, subt, 10.5, MUTED))
    b = node_(4, '① 전류·전압·저항', '옴의 법칙 ' + I('V') + ' = ' + I('IR'), CUR)
    b += node_(170, '② 저항의 연결', '직렬연결, 병렬연결', BLUE)
    b += node_(336, '③ 소비 전력', I('P') + ' = ' + I('VI'), RED)
    b += node_(502, '④ 가정의 전기와 안전', '병렬연결, 차단기', INK)
    for x in (144, 310, 476):
        b += arrow(x + 1, 43, x + 25, 43, MUTED, 1.8, 9)
    return svg(646, 86, b)


# ── 1. 전류, 전압, 저항 ───────────────────────────────────
def fig_water():
    b = panel(6, 6, 300, 214) + panel(334, 6, 300, 214)
    # (가) 물의 흐름
    x1, x2, y1, y2 = 52, 204, 44, 164
    for (ax, ay, bx, by) in ((x1, y1, x2, y1), (x2, y1, x2, y2), (x2, y2, x1, y2), (x1, y2, x1, y1)):
        b += line(ax, ay, bx, by, PIPE_LINE, 13) + line(ax, ay, bx, by, PIPE, 9)
    for (ax, ay) in ((x1, y1), (x2, y1), (x2, y2), (x1, y2)):
        b += circle(ax, ay, 6.5, PIPE, PIPE_LINE, 0)
    # 펌프
    b += circle(x1, 104, 17, '#e9edf3', INK, 1.5) + arc_arrow(x1, 104, 10, 200, 520, INK, 1.6, 6)
    b += T(x1 + 24, 108, '펌프', 11.5, INK, 'start', 700)
    # 물레방아
    b += circle(x2, 104, 18, '#fff', '#8a6d4b', 2)
    for k in range(6):
        a = math.radians(k * 60)
        b += line(x2, 104, x2 + 18 * math.cos(a), 104 + 18 * math.sin(a), '#8a6d4b', 2)
    b += T(x2 - 24, 108, '물레방아', 11.5, INK, 'end', 700)
    for (ax, ay, bx, by) in ((98, y1, 158, y1), (158, y2, 98, y2)):
        b += arrow(ax, ay, bx, by, BLUE, 2.2, 9)
    b += T(128, y1 - 12, '물의 흐름', 11, BLUE, weight=700)
    b += vdim(256, y1, y2, '높이 차', MUTED, 'right', 11)
    b += T(156, 208, '(가) 물의 흐름', 11.5, INK, weight=700)
    # (나) 전기 회로
    x1, x2 = 380, 530
    b += wire((x1, 96), (x1, y1), (x2, y1), (x2, 90))
    b += wire((x2, 118), (x2, y2), (x1, y2), (x1, 112))
    b += battery_v(x1, 104, True)
    b += T(x1 + 20, 108, '전지', 11.5, INK, 'start', 700)
    b += wire((x2, 90), (x2, 93)) + bulb(x2, 104, 11, 0.5) + wire((x2, 115), (x2, 118))
    b += T(x2 - 32, 108, '전구', 11.5, INK, 'end', 700)
    b += cur(425, y1, 485, y1) + cur(485, y2, 425, y2)
    b += T(455, y1 - 12, '전류', 11, CUR_TEXT, weight=700)
    b += vdim(586, y1, y2, '전압', MUTED, 'right', 11)
    b += T(484, 208, '(나) 전기 회로', 11.5, INK, weight=700)
    return svg(640, 226, b)


def fig_current():
    b = rect(40, 44, 560, 48, '#e9edf3', INK, 24, 1.4)
    b += f'<ellipse cx="320" cy="68" rx="10" ry="24" fill="{LORANGE}" opacity="0.8" stroke="{CUR}" stroke-width="1.4" stroke-dasharray="4 3"/>'
    b += T(320, 108, '단면', 11, CUR_TEXT, weight=700)
    pts = [(78, 58), (120, 78), (160, 60), (205, 80), (248, 56), (290, 74), (352, 60), (396, 80), (436, 58),
           (478, 76), (520, 60), (560, 78)]
    for k, (x, y) in enumerate(pts):
        b += circle(x, y, 5.5, NEG_FILL, BLUE, 1.2) + line(x - 2.8, y, x + 2.8, y, BLUE, 1.4)
        if k % 3 == 1:
            b += arrow(x - 8, y, x - 26, y, BLUE, 1.6, 7)
    b += arrow(230, 24, 410, 24, CUR, 3, 12) + T(420, 29, '전류 ' + I('I'), 12.5, CUR_TEXT, 'start', 700)
    b += arrow(410, 116, 230, 116, BLUE, 2, 9) + T(220, 120, '전자의 이동 방향', 11.5, BLUE, 'end', 700)
    b += T(40, 29, '(+)극 쪽', 11, MUTED, 'start') + T(600, 29, '(−)극 쪽', 11, MUTED, 'end')
    return svg(640, 130, b)


def _cyl(x, y, L, h, fill='#d8c3a5'):
    """가로로 누운 원기둥 도선. (x, y)는 왼쪽 위."""
    rx = h * 0.22
    return (rect(x, y, L, h, fill, 'none', 0, 0)
            + line(x, y, x + L, y, INK, 1.3) + line(x, y + h, x + L, y + h, INK, 1.3)
            + f'<ellipse cx="{x:.1f}" cy="{y + h / 2:.1f}" rx="{rx:.1f}" ry="{h / 2:.1f}" fill="{fill}" stroke="{INK}" stroke-width="1.3"/>'
            + f'<ellipse cx="{x + L:.1f}" cy="{y + h / 2:.1f}" rx="{rx:.1f}" ry="{h / 2:.1f}" fill="#ead9c0" stroke="{INK}" stroke-width="1.3"/>')


def fig_wire_r():
    """같은 물질로 만든 세 도선을 가로로 나란히 놓고 비교한다."""
    b = ''
    cols = [('(가)', 48, 90, 22, '길이 ' + I('l') + ', 단면적 ' + I('S'), '저항 ' + I('R')),
            ('(나)', 238, 180, 22, '길이 2' + I('l'), '저항 2' + I('R') + ' (길이에 비례)'),
            ('(다)', 502, 90, 31, '단면적 2' + I('S'), '저항 ' + I('R') + '/2 (단면적에 반비례)')]
    for tag, x, L, h, desc, res in cols:
        cx = x + L / 2
        b += T(x - 12, 34, tag, 12, INK, 'end', weight=700)
        b += _cyl(x, 30 - h / 2, L, h)
        b += T(cx, 74, desc, 11, MUTED)
        b += T(cx, 92, res, 11.5, INK, weight=700)
    return svg(640, 104, b)


def iv_graph(ox, oy, w, h, lines, vmax, imax, vticks, iticks, vlab='전압(V)', ilab='전류(A)'):
    """전류-전압 그래프. lines = [(이름, 저항, 색)]"""
    b = arrow(ox, oy, ox + w + 12, oy, INK, 1.2, 7) + arrow(ox, oy, ox, oy - h - 12, INK, 1.2, 7)
    # 눈금 숫자가 있으면 가로축 이름을 그 아래 줄에 써서 마지막 눈금 숫자를 가리지 않게 한다.
    b += T(ox + w + 14, oy + (31 if vticks else 16), vlab, 10.5, INK, 'end') + T(ox + 6, oy - h - 8, ilab, 10.5, INK, 'start')
    sx, sy = w / vmax, h / imax
    for v in vticks:
        b += line(ox + v * sx, oy - 3, ox + v * sx, oy + 3, INK, 1) + T(ox + v * sx, oy + 15, str(v), 10, MUTED)
    for i in iticks:
        b += line(ox - 3, oy - i * sy, ox + 3, oy - i * sy, INK, 1) + T(ox - 7, oy - i * sy + 4, str(i), 10, MUTED, 'end')
    b += T(ox - 7, oy + 15, '0', 10, MUTED, 'end')
    for name, R, color in lines:
        vend = min(vmax, imax * R)
        x2, y2 = ox + vend * sx, oy - vend / R * sy
        b += line(ox, oy, x2, y2, color, 2.4) + T(x2 + 6, y2 + 4, name, 12, color, 'start', 700)
    return b


def fig_ohm():
    oy, gh = 146, 118
    b = iv_graph(60, oy, 220, gh, [('A', 2, BLUE), ('B', 6, RED)], 6, 3, [], [], '전압', '전류')
    # 같은 전압에서 비교
    vx = 60 + 4 * 220 / 6
    b += line(vx, oy, vx, oy - 2 * gh / 3, MUTED, 1, '4 3')
    b += circle(vx, oy - 2 * gh / 3, 3.2, BLUE, BLUE) + circle(vx, oy - (4 / 6) * gh / 3, 3.2, RED, RED)
    b += T(vx, oy + 16, '같은 전압', 10.5, MUTED)
    tx = 340
    for i, (t, c) in enumerate([('같은 전압을 걸 때', INK), ('A에 더 큰 전류가 흐른다.', BLUE),
                                ('→ A의 저항이 B보다 작다.', INK), ('', INK),
                                ('그래프의 기울기 = ' + I('I') + '/' + I('V') + ' = 1/' + I('R'), INK),
                                ('기울기가 클수록 저항이 작다.', MUTED)]):
        b += T(tx, 44 + i * 19, t, 11.5, c, 'start', 700 if i in (1, 2, 4) else 400)
    return svg(600, 170, b)


# ── 2. 저항의 연결 ────────────────────────────────────────
def fig_series():
    b = panel(4, 4, 404, 212) + panel(422, 4, 214, 212)
    x1, x2, yt, yb = 50, 370, 56, 150
    b += wire((x1, yb), (x1, yt), (110, yt)) + resistor(110, 200, yt, sub('R', '1') + ' = 2 Ω')
    b += wire((200, yt), (240, yt)) + resistor(240, 330, yt, sub('R', '2') + ' = 4 Ω')
    b += wire((330, yt), (x2, yt), (x2, yb), (214, yb))
    b += wire((206, yb), (x1, yb)) + battery_h(210, yb, True, '12 V', below=False)
    b += cur(x1 + 14, 122, x1 + 14, 86, I('I') + ' = 2 A', -1) + cur(x2 - 14, 86, x2 - 14, 122)
    # 각 저항의 전압
    for (a, c, v) in ((122, 188, '4 V'), (252, 318, '8 V')):
        b += line(a, yt + 16, a, yt + 24, MUTED, 1) + line(c, yt + 16, c, yt + 24, MUTED, 1) + line(a, yt + 20, c, yt + 20, MUTED, 1)
        b += T((a + c) / 2, yt + 38, v, 12, BLUE, weight=700)
    b += T(206, 202, '(가) 직렬연결: 전류는 같고, 전압은 나누어 걸린다.', 11, INK, weight=700)
    # 합성 저항
    ex1, ex2 = 470, 600
    b += wire((ex1, yb), (ex1, yt), (500, yt)) + resistor(500, 570, yt, I('R') + ' = 6 Ω')
    b += wire((570, yt), (ex2, yt), (ex2, yb), (539, yb)) + wire((531, yb), (ex1, yb)) + battery_h(535, yb, True, '12 V', below=False)
    b += cur(ex1 + 14, 122, ex1 + 14, 86, I('I') + ' = 2 A', -1)
    b += T(529, 202, '(나) 합성 저항', 11, INK, weight=700)
    return svg(640, 220, b)


def fig_parallel():
    b = panel(4, 4, 404, 230) + panel(422, 4, 214, 230)
    xb, yt, yb = 56, 50, 190
    b += wire((xb, 116), (xb, yt), (330, yt)) + wire((xb, 124), (xb, yb), (330, yb))
    b += battery_v(xb, 120, True, '12 V')
    b += node(200, yt) + node(200, yb)
    b += resistor_v(200, yt, yb, sub('R', '1') + ' = 3 Ω', 'right') + resistor_v(330, yt, yb, sub('R', '2') + ' = 6 Ω', 'right')
    b += cur(84, yt, 140, yt, I('I') + ' = 6 A')
    b += cur(184, 72, 184, 100, sub('I', '1') + ' = 4 A', -1)
    b += cur(314, 72, 314, 100, sub('I', '2') + ' = 2 A', -1)
    b += T(206, 226, '(가) 병렬연결: 전압은 같고, 전류는 나누어 흐른다.', 11, INK, weight=700)
    ex1, ex2 = 470, 590
    b += wire((ex1, 116), (ex1, yt), (ex2, yt), (ex2, yt + 30)) + battery_v(ex1, 120, True, '')
    b += T(ex1 + 18, 124, '12 V', 11.5, INK, 'start', 700)
    b += resistor_v(ex2, yt + 30, yb - 30, '', 'left') + wire((ex2, yb - 30), (ex2, yb), (ex1, yb), (ex1, 124))
    b += T(ex2 - 12, 124, I('R') + ' = 2 Ω', 11.5, INK, 'end', 700)
    b += cur(500, yt, 556, yt, I('I') + ' = 6 A')
    b += T(529, 226, '(나) 합성 저항', 11, INK, weight=700)
    return svg(640, 238, b)


# ── 3. 소비 전력 ──────────────────────────────────────────
def _bulb_series(ox, ga, gb):
    yt, yb = 56, 150
    b = wire((ox + 40, yb), (ox + 40, yt), (ox + 99, yt)) + bulb(ox + 110, yt, 11, ga)
    b += wire((ox + 121, yt), (ox + 179, yt)) + bulb(ox + 190, yt, 11, gb)
    b += wire((ox + 201, yt), (ox + 260, yt), (ox + 260, yb), (ox + 154, yb)) + wire((ox + 146, yb), (ox + 40, yb))
    b += battery_h(ox + 150, yb, True, I('V'))
    return b


def fig_bulbs():
    b = panel(4, 4, 306, 214) + panel(330, 4, 306, 214)
    # (가) 직렬: 저항이 큰 B가 더 밝다
    b += _bulb_series(12, 0.35, 0.8)
    b += T(122, 98, 'A (' + I('R') + ')', 11.5, INK, weight=700) + T(202, 98, 'B (2' + I('R') + ')', 11.5, INK, weight=700)
    b += T(202, 114, '더 밝다', 11, RED, weight=700)
    b += T(157, 206, '(가) 직렬연결: ' + I('P') + ' = ' + I('I') + '²' + I('R') + ' → B가 더 밝다', 11, INK, weight=700)
    # (나) 병렬: 저항이 작은 A가 더 밝다
    ox = 330
    xb, yt, yb, xr = ox + 40, 40, 170, ox + 232
    b += wire((xb, 101), (xb, yt), (xr, yt)) + wire((xb, 109), (xb, yb), (xr, yb))
    b += battery_v(xb, 105, True, I('V'))
    for x, g in ((ox + 140, 0.8), (xr, 0.35)):
        b += wire((x, yt), (x, 94)) + bulb(x, 105, 11, g) + wire((x, 116), (x, yb))
    b += node(ox + 140, yt) + node(ox + 140, yb)
    b += T(ox + 96, 101, 'A (' + I('R') + ')', 11.5, INK, 'end', 700) + T(ox + 96, 119, '더 밝다', 11, RED, 'end', 700)
    b += T(xr + 30, 109, 'B (2' + I('R') + ')', 11.5, INK, 'start', 700)
    b += T(483, 206, '(나) 병렬연결: ' + I('P') + ' = ' + I('V') + '²/' + I('R') + ' → A가 더 밝다', 11, INK, weight=700)
    return svg(640, 222, b)


def fig_rating():
    # 전기 주전자
    b = poly([(70, 60), (150, 60), (160, 150), (60, 150)], '#dfe3ea', INK, 1.5)
    b += rect(52, 150, 116, 12, '#9aa7c2', INK, 3, 1.3)
    b += f'<path d="M150,72 C190,72 190,130 156,132" fill="none" stroke="{INK}" stroke-width="5"/>'
    b += poly([(70, 72), (40, 58), (44, 52), (72, 62)], '#dfe3ea', INK, 1.3)
    b += rect(82, 48, 56, 12, '#9aa7c2', INK, 3, 1.2)
    b += f'<path d="M110,162 C110,180 140,182 170,182" fill="none" stroke="{INK}" stroke-width="2"/>'
    # 명판
    b += rect(220, 40, 250, 132, '#fbfcfe', INK, 6, 1.4)
    b += T(345, 64, '전기 주전자', 13, INK, weight=700) + line(232, 74, 458, 74, '#c5ccd8', 1)
    for i, (k, v) in enumerate((('정격 전압', '220 V~'), ('정격 소비 전력', '1100 W'), ('정격 주파수', '60 Hz'))):
        y = 98 + i * 26
        b += T(236, y, k, 12, MUTED, 'start') + T(456, y, v, 12.5, INK, 'end', 700)
    b += T(495, 98, '220 V에 연결하면', 11, MUTED, 'start') + T(495, 116, '1100 W로 작동한다.', 11, MUTED, 'start')
    return svg(640, 192, b)


def ac_source(x, cy, r=13, label=''):
    """교류 전원(가정용 콘센트) 기호: 원 안의 물결"""
    out = circle(x, cy, r, '#fff', INK, 1.5)
    out += f'<path d="M{x - 7:.1f},{cy:.1f} c 2.3,-7 4.7,-7 7,0 s 4.7,7 7,0" fill="none" stroke="{INK}" stroke-width="1.5"/>'
    if label:
        out += T(x + r + 7, cy + 4, label, 11.5, INK, 'start', 700)
    return out


def _heat(x, y, w, h, level):
    """열선이 뜨거운 정도를 주황색 번짐으로 나타낸다."""
    return rect(x - w / 2, y - h / 2, w, h, '#ff9a5a', 'none', 7, 0, f' opacity="{level}"')


def fig_heater():
    b = panel(4, 4, 306, 210) + panel(330, 4, 306, 210)
    yt, yb, cy = 50, 150, 100
    # (가) 약: 열선 2개를 직렬로
    xs, xr = 44, 280
    b += T(157, 28, '(가) ‘약’: 열선을 직렬연결', 12, INK, weight=700)
    b += _heat(128, yt, 50, 26, 0.28) + _heat(220, yt, 50, 26, 0.28)
    b += wire((xs, cy - 13), (xs, yt), (90, yt)) + resistor(90, 166, yt, '110 Ω', above=False)
    b += wire((166, yt), (182, yt)) + resistor(182, 258, yt, '110 Ω', above=False)
    b += wire((258, yt), (xr, yt), (xr, yb), (xs, yb), (xs, cy + 13)) + ac_source(xs, cy, label='220 V')
    b += T(157, 180, '합성 저항 220 Ω, 전류 1 A', 11.5, INK, weight=700)
    b += T(157, 200, '소비 전력 220 W', 12, RED, weight=700)
    # (나) 강: 열선 2개를 병렬로
    xs = 370
    b += T(483, 28, '(나) ‘강’: 열선을 병렬연결', 12, INK, weight=700)
    b += wire((xs, cy - 13), (xs, yt), (570, yt)) + wire((xs, cy + 13), (xs, yb), (570, yb)) + ac_source(xs, cy, label='220 V')
    for x in (470, 570):
        b += _heat(x, cy, 26, 50, 0.75) + resistor_v(x, yt, yb) + T(x + 19, cy + 4, '110 Ω', 11.5, INK, 'start', 700)
    b += node(470, yt) + node(470, yb)
    b += T(483, 180, '합성 저항 55 Ω, 전류 4 A', 11.5, INK, weight=700)
    b += T(483, 200, '소비 전력 880 W', 12, RED, weight=700)
    return svg(640, 218, b)


# ── 4. 가정의 전기 ───────────────────────────────────────
def _appliance(x, name, watt, yt, yb, w=70):
    b = node(x, yt) + node(x, yb) + wire((x, yt), (x, 92)) + wire((x, 136), (x, yb))
    b += rect(x - w / 2, 92, w, 44, '#fff', INK, 6, 1.4) + T(x, 112, name, 11.5, INK, weight=700)
    b += T(x, 128, watt, 10.5, MUTED)
    return b


def fig_house():
    yt, yb = 56, 176
    b = rect(14, 34, 96, 164, '#eef1f6', INK, 6, 1.4) + T(62, 54, '분전반', 12, INK, weight=700)
    b += rect(26, 70, 72, 34, '#fff', INK, 3, 1.1) + T(62, 85, '누전', 10, INK, weight=700) + T(62, 98, '차단기', 10, INK, weight=700)
    b += rect(26, 116, 72, 34, '#fff', INK, 3, 1.1) + T(62, 131, '배선용', 10, INK, weight=700) + T(62, 144, '차단기', 10, INK, weight=700)
    b += wire((110, yt), (628, yt)) + wire((110, yb), (628, yb))
    b += vdim(136, yt, yb, '220 V', BLUE, 'right', 11.5)
    for x, n, w in ((236, '전등', '44 W'), (334, 'TV', '176 W'), (432, '냉장고', '220 W'), (548, '전자레인지', '1100 W')):
        b += _appliance(x, n, w, yt, yb, 76 if len(n) > 3 else 64)
    b += cur(150, 40, 200, 40) + T(210, 44, '전체 전류 = 각 기구에 흐르는 전류의 합', 11.5, CUR_TEXT, 'start', 700)
    return svg(640, 206, b)


def fig_multitap():
    # 벽 콘센트
    b = rect(14, 96, 44, 60, '#eef1f6', INK, 6, 1.4) + circle(28, 126, 4, INK, INK) + circle(44, 126, 4, INK, INK)
    b += T(36, 172, '콘센트', 11, INK, weight=700)
    # 전선(뜨거워짐)
    b += f'<path d="M58,126 C110,126 100,172 160,172" fill="none" stroke="{RED}" stroke-width="4.5"/>'
    b += waves(98, 136, 3, 10, '#e0603a', 1.1)
    b += T(118, 202, '전선이 뜨거워진다', 11, RED, 'middle', 700)
    # 멀티탭
    b += rect(160, 160, 280, 26, '#f3f5f8', INK, 6, 1.4)
    names = [('전기난로', 210), ('헤어드라이어', 290), ('전기 주전자', 370)]
    for n, x in names:
        b += rect(x - 10, 164, 20, 18, '#fff', INK, 3, 1) + circle(x - 4, 173, 2, INK, INK) + circle(x + 4, 173, 2, INK, INK)
        b += f'<path d="M{x},164 C{x},130 {x},120 {x},104" fill="none" stroke="{INK}" stroke-width="2"/>'
        b += rect(x - 38, 64, 76, 40, '#fff', INK, 6, 1.4) + T(x, 89, n, 11, INK, weight=700)
    b += rect(410, 164, 20, 18, '#fff', INK, 3, 1) + circle(416, 173, 2, INK, INK) + circle(424, 173, 2, INK, INK)
    for k, (n, x) in enumerate(names):
        b += cur(x + 10, 140, x + 10, 160)
    b += T(470, 120, '꽂은 기구가 많을수록', 11.5, INK, 'start', 700)
    b += T(470, 138, '멀티탭과 전선에 흐르는', 11.5, INK, 'start', 700)
    b += T(470, 156, '전체 전류가 커진다.', 11.5, INK, 'start', 700)
    b += T(470, 180, '전선의 발열 ' + I('P') + ' = ' + I('I') + '²' + I('R'), 11.5, RED, 'start', 700)
    return svg(640, 164, f'<g transform="translate(0,-50)">{b}</g>')


# ── 예제와 문제 그림 ──────────────────────────────────────
def fig_ex_iv():
    # 모눈을 먼저 그리고 그 위에 그래프를 그린다.
    b = ''.join(line(46 + v * 200 / 6, 150, 46 + v * 200 / 6, 30, '#e3e7ee', 1) for v in (2, 4, 6))
    b += ''.join(line(46, 150 - i * 40, 246, 150 - i * 40, '#e3e7ee', 1) for i in (1, 2, 3))
    b += iv_graph(46, 150, 200, 120, [('A', 2, BLUE), ('B', 6, RED)], 6, 3, [2, 4, 6], [1, 2, 3])
    return svg(300, 188, b)


def mixed(r1, r2, r3, volt, w=300):
    """R1이 (R2 ∥ R3)와 직렬로 연결된 회로"""
    yt, yb = 40, 150
    b = wire((30, 91), (30, yt), (70, yt)) + resistor(70, 140, yt, sub('R', '1') + ' = ' + r1)
    b += wire((140, yt), (240, yt)) + wire((30, 99), (30, yb), (240, yb))
    b += battery_v(30, 95, True, '')
    b += T(48, 99, volt, 11.5, INK, 'start', 700)
    b += node(170, yt) + node(170, yb)
    b += resistor_v(170, yt, yb, sub('R', '2') + ' = ' + r2, 'right') + resistor_v(240, yt, yb, sub('R', '3') + ' = ' + r3, 'right')
    return svg(w, 168, b)


def fig_ex_mixed():
    return mixed('2 Ω', '3 Ω', '6 Ω', '12 V')


def fig_q_mixed():
    return mixed('4 Ω', '6 Ω', '3 Ω', '18 V')


def fig_q_iv():
    b = iv_graph(46, 150, 200, 120, [('A', 2, BLUE), ('B', 4, RED)], 4, 2, [1, 2, 3, 4], [0.5, 1, 1.5, 2])
    return svg(300, 188, b)


def fig_q_bulbs3():
    yt, yb = 40, 160
    b = wire((40, 96), (40, yt), (94, yt)) + bulb(105, yt, 11) + wire((116, yt), (300, yt))
    b += wire((40, 104), (40, yb), (300, yb)) + battery_v(40, 100, True, I('V'))
    b += T(105, yt - 18, 'A', 12, INK, weight=700)
    for x, n in ((200, 'B'), (300, 'C')):
        if x == 200:
            b += node(x, yt) + node(x, yb)
        b += wire((x, yt), (x, 89)) + bulb(x, 100, 11) + wire((x, 111), (x, yb))
        b += T(x - 18, 104, n, 12, INK, 'end', 700)
    return svg(340, 176, b)
