"""통합과학1 Ⅲ-2-02 운동과 충돌: 그림.

화살표 색: 힘과 충격량 빨강, 속도 파랑, 운동량 주황. 운동량과 충격량 화살표의 길이는 값의 비율대로 그린다.
"""
import math

from draw import BLUE, GRAY, INK, LORANGE, MUTED, ORANGE, RED, T, Graph, arrow, circle, ellipse, floor, group, line, path, poly, rect, stick, svg
from geo import clip, grad

MAN = '#2b3a67'
MAN2 = '#7a4b9c'
CARD, CARDLN = '#f7f9fd', '#c9d2e3'


def _card(x, w, h, y=2):
    return rect(x, y, w, h, CARD, CARDLN, 8, 1.1)


def _bowling(x, y, r=17):
    b = circle(x, y, r, '#3f5f9f', '#22345c', 1.4) + ellipse(x - r * 0.35, y - r * 0.4, r * 0.34, r * 0.22, '#8fa9d8', 'none', 0, -30)
    for dx, dy in ((0.2, -0.45), (0.5, -0.3), (0.28, -0.08)):
        b += circle(x + r * dx, y + r * dy, round(r * 0.11, 1), '#16233f', 'none', 0)
    return b


def _basket(x, y, r=17):
    b = circle(x, y, r, '#ee9142', '#8a4a14', 1.4) + line(x, y - r, x, y + r, '#8a4a14', 1.1) + line(x - r, y, x + r, y, '#8a4a14', 1.1)
    k = r * 0.72
    return b + path(f'M{x - k:.1f},{y - k:.1f} Q{x - r * 0.2:.1f},{y:.1f} {x - k:.1f},{y + k:.1f} M{x + k:.1f},{y - k:.1f} Q{x + r * 0.2:.1f},{y:.1f} {x + k:.1f},{y + k:.1f}', 'none', '#8a4a14', 1.1)


# ── 첫머리: 버스 ──────────────────────────────────────────
def _strap(x, y, lean, h=20, c='#7d6a3a'):
    x2 = x + lean * h * 0.55
    return line(x, y, x2, y + h, c, 1.5) + circle(round(x2 + lean * 2, 1), y + h + 5, 4.6, 'none', c, 1.7)


def _bus(ox, lean):
    b = rect(ox + 22, 26, 236, 106, '#ffd766', '#a8862a', 14, 1.5) + rect(ox + 32, 36, 184, 82, '#fffdf4', '#d9c58c', 6, 1.1)
    b += rect(ox + 222, 42, 28, 42, '#cfe6fb', '#8fa9c4', 5, 1.2) + rect(ox + 246, 104, 12, 8, '#fff3c4', '#a8862a', 3, 1)
    b += line(ox + 38, 42, ox + 210, 42, '#7d6a3a', 1.6)
    for x in (62, 122, 182):
        b += _strap(ox + x, 42, lean)
    for x, c in ((92, MAN), (152, MAN2)):
        b += stick(ox + x, 116, lean, c)
    for x in (72, 204):
        b += circle(ox + x, 133, 14, '#2a3142', 'none', 0) + circle(ox + x, 133, 5.5, '#dfe5ee', 'none', 0)
    return b


def fig_open():
    out = ''
    for k, (lean, t) in enumerate(((-1, '갑자기 출발하면 몸이 뒤로 쏠린다'), (1, '갑자기 멈추면 몸이 앞으로 쏠린다'))):
        ox = 344 * k
        d, f = grad([(0, '#cfe7f8'), (1, '#f4fafd')])
        b = d + rect(ox + 2, 2, 332, 162, f, 'none', 0, 0) + rect(ox + 2, 142, 332, 24, '#c4cad4', 'none', 0, 0) + line(ox + 2, 142, ox + 334, 142, '#8d96a5', 1.3)
        b += _bus(ox, lean)
        if k == 0:
            b += arrow(ox + 268, 84, ox + 326, 84, BLUE, 4.4, 13) + T(ox + 296, 68, '출발', 13, BLUE, weight=700)
        else:
            b += T(ox + 296, 82, '멈춤', 13, RED, weight=700) + line(ox + 266, 70, ox + 266, 98, RED, 3) + line(ox + 28, 147, ox + 62, 147, '#6b7280', 3) + line(ox + 150, 147, ox + 194, 147, '#6b7280', 3)
        out += clip(ox + 2, 2, 332, 162, b) + T(ox + 168, 184, t, 13, INK, weight=700)
    return svg(680, 190, out)


# ── 1절: 관성 ─────────────────────────────────────────────
def _blanket(cx):
    b = line(cx - 66, 46, cx + 66, 46, '#8a94a6', 2)
    b += path(f'M{cx - 40},46 H{cx + 30} V112 Q{cx + 12},106 {cx - 5},112 T{cx - 40},112Z', '#9cc3ea', '#4f7fb3', 1.3)
    for y in (62, 78, 94):
        b += line(cx - 40, y, cx + 30, y, '#d8e9f8', 4)
    b += line(cx + 72, 116, cx + 50, 88, '#9a7140', 3.4) + ellipse(cx + 43, 78, 9, 13, '#e9cfa0', '#9a7140', 2, -36)
    b += line(cx + 34, 56, cx + 40, 52, MUTED, 1.4) + line(cx + 35, 66, cx + 43, 63, MUTED, 1.4)
    for x, y, r in ((-50, 72, 1.8), (-56, 84, 2.2), (-48, 92, 1.6), (-62, 98, 1.8), (-52, 106, 2.4), (-60, 114, 1.6), (-46, 118, 2)):
        b += circle(cx + x, y, r, '#8b8f9b', 'none', 0)
    return b + arrow(cx - 70, 74, cx - 70, 112, MUTED, 1.6, 7)


def _cloth(cx):
    b = rect(cx - 62, 104, 118, 7, '#c99f68', '#7d5a30', 2, 1.2) + line(cx - 50, 111, cx - 50, 134, '#7d5a30', 4) + line(cx + 44, 111, cx + 44, 134, '#7d5a30', 4)
    b += path(f'M{cx - 8},101 H{cx + 54} Q{cx + 60},101 {cx + 62},108 L{cx + 70},128 L{cx + 60},130 L{cx + 54},106 H{cx - 8}Z', '#f2a3a0', '#b3423d', 1.2)
    b += ellipse(cx - 34, 98, 20, 4.4, '#ffffff', '#6f7c92', 1.3) + ellipse(cx - 34, 96.6, 11, 2.2, '#e6ebf3', 'none', 0)
    b += path(f'M{cx + 2},76 H{cx + 24} L{cx + 21},100 H{cx + 5}Z', '#d9ebfa', '#5b7ea6', 1.3) + path(f'M{cx + 23},81 q9,1 7,8 q-1,5 -8,5', 'none', '#5b7ea6', 1.6)
    return b + arrow(cx + 40, 88, cx + 78, 88, BLUE, 3, 9)


def _trip(cx):
    c = MAN
    b = line(cx - 74, 126, cx + 74, 126, '#8d7b5e', 1.6) + poly([(cx - 8, 126), (cx - 5, 117), (cx + 5, 114), (cx + 12, 120), (cx + 14, 126)], '#aab1bd', '#5f6878', 1.2)
    b += path(f'M{cx - 12},122 L{cx - 2},104 L{cx + 6},90 M{cx - 36},112 L{cx - 18},100 L{cx + 6},90', 'none', c, 3.6)
    b += path(f'M{cx + 6},90 L{cx + 28},70', 'none', c, 4) + circle(cx + 38, 60, 7.5, c, 'none', 0)
    b += path(f'M{cx + 26},73 L{cx + 42},84 L{cx + 54},78 M{cx + 26},73 L{cx + 34},90 L{cx + 48},94', 'none', c, 2.8)
    return b + arrow(cx - 34, 56, cx + 12, 56, BLUE, 3, 9)


def _hammer(cx):
    b = floor(cx - 44, cx + 44, 124) + rect(cx - 5, 50, 10, 73, '#d9a865', '#7d5a30', 2, 1.2)
    b += path(f'M{cx - 28},62 H{cx + 18} L{cx + 30},70 L{cx + 18},84 H{cx - 28}Z', '#8d97a8', '#3f4859', 1.4)
    b += line(cx - 20, 116, cx - 12, 120, MUTED, 1.4) + line(cx + 20, 116, cx + 12, 120, MUTED, 1.4) + line(cx - 18, 108, cx - 11, 114, MUTED, 1.4) + line(cx + 18, 108, cx + 11, 114, MUTED, 1.4)
    return b + arrow(cx + 46, 62, cx + 46, 96, BLUE, 3, 9)


def fig_inertia():
    b = ''
    for k, (head, items) in enumerate((('정지해 있던 물체는 계속 정지해 있으려 한다', ((_blanket, '이불을 두드리면', '먼지가 떨어진다'), (_cloth, '식탁보만 재빨리 당기면', '그릇은 제자리에 남는다'))),
                                       ('움직이던 물체는 계속 움직이려 한다', ((_trip, '돌부리에 발이 걸리면', '몸이 앞으로 넘어진다'), (_hammer, '자루를 바닥에 치면', '망치 머리가 박힌다'))))):
        ox = 344 * k
        b += _card(ox + 2, 332, 182) + T(ox + 168, 24, head, 12.5, BLUE, weight=700)
        for j, (f, s1, s2) in enumerate(items):
            cx = ox + 86 + 164 * j
            b += f(cx) + T(cx, 156, s1, 12, INK) + T(cx, 172, s2, 12, INK)
    return svg(680, 188, b)


def _cartload(x, y, n):
    """손수레. (x, y) = 왼쪽 아래 바퀴 바닥. n = 상자 수"""
    b = rect(x, y - 20, 84, 8, '#9aa7c2', '#4c5870', 2, 1.2) + line(x, y - 16, x - 12, y - 50, '#4c5870', 3)
    for dx in (14, 70):
        b += circle(x + dx, y - 6, 6, '#2a3142', 'none', 0)
    pos = [(8, 0), (34, 0), (60, 0), (20, 1), (46, 1)][:n]
    for px, lv in pos:
        b += rect(x + px - 4, y - 44 - 24 * lv, 24, 24, '#e2b878', '#8a6330', 2, 1.2) + line(x + px + 8, y - 44 - 24 * lv, x + px + 8, y - 36 - 24 * lv, '#8a6330', 1.2)
    return b


def fig_mass():
    b = ''
    for k, (n, v, s) in enumerate(((0, 88, '빈 수레: 쉽게 움직이고 쉽게 멈춘다'), (5, 30, '짐이 많은 수레: 움직이기도 멈추기도 어렵다'))):
        ox = 344 * k
        b += _card(ox + 2, 332, 138) + line(ox + 18, 110, ox + 318, 110, INK, 1.4)
        c = MAN
        b += path(f'M{ox + 40},110 L{ox + 52},92 L{ox + 62},76 M{ox + 58},110 L{ox + 64},94 L{ox + 62},76 M{ox + 62},76 L{ox + 74},54 M{ox + 73},58 L{ox + 98},62', 'none', c, 3.6) + circle(ox + 79, 45, 7.5, c, 'none', 0)
        b += _cartload(ox + 112, 110, n)
        b += arrow(ox + 74, 22, ox + 116, 22, RED, 3.4, 10) + T(ox + 68, 26, '미는 힘', 12, RED, 'end', 700)
        b += arrow(ox + 212, 70, ox + 212 + v, 70, BLUE, 3.4, 10) + T(ox + 212, 58, '속도', 12, BLUE, 'start', 700)
        b += T(ox + 168, 131, s, 12.5, INK, weight=700)
    return svg(680, 142, b)


def fig_ex_strap():
    b = T(134, 16, '버스의 운동 방향', 12, INK, weight=700) + arrow(190, 12, 236, 12, INK, 2, 8)
    for k, (lean, s) in enumerate(((-1, '(가)'), (1, '(나)'))):
        ox = 8 + 134 * k
        b += rect(ox, 28, 120, 92, '#f4f6fa', '#6f7a8c', 6, 1.1) + line(ox + 8, 40, ox + 112, 40, INK, 2.2)
        for x in ((44, 94) if lean < 0 else (26, 76)):
            x0 = ox + x
            x2 = x0 + lean * 24
            b += line(x0, 40, x0, 100, GRAY, 1, '4 3') + line(x0, 40, x2, 84, INK, 1.8)
            b += circle(round(x2 + lean * 3.9, 1), 91, 8, '#ffffff', INK, 2)
        b += T(ox + 60, 138, s, 12.5, INK, weight=700)
    return svg(270, 144, b)


# ── 2절: 운동량 ───────────────────────────────────────────
def fig_momentum():
    b = _card(2, 676, 190)
    for x, s, c in ((76, '물체', MUTED), (228, '속도', BLUE), (400, '질량 × 속도', MUTED), (578, '운동량', ORANGE)):
        b += T(x, 24, s, 12, c, weight=700)
    b += line(16, 34, 664, 34, CARDLN, 1.1)
    rows = [(_bowling, '볼링공', '5 kg', 5, 2, '10'), (_bowling, '볼링공', '5 kg', 5, 4, '20'), (_basket, '농구공', '0.6 kg', 0.6, 4, '2.4')]
    for k, (f, name, ms, m, v, p) in enumerate(rows):
        y = 60 + 50 * k
        b += f(38, y) + T(64, y - 2, name, 12.5, INK, 'start', 700) + T(64, y + 14, ms, 12, INK, 'start')
        b += arrow(170, y, 170 + 21 * v, y, BLUE, 3.4, 10) + T(176 + 21 * v, y + 4, f'{v} m/s', 12, BLUE, 'start', 700)
        b += T(400, y + 4, f'{ms} × {v} m/s = <tspan font-weight="700">{p} kg·m/s</tspan>', 12.5, INK)
        b += arrow(516, y, round(516 + 7 * m * v, 1), y, ORANGE, 4.4, 12)
        if k < 2:
            b += line(16, y + 25, 664, y + 25, '#e3e8f2', 1)
    return svg(680, 194, b)


# ── 3절: 충격량 ───────────────────────────────────────────
def fig_impulse():
    g = Graph(330, 184, (0, 4.1), (0, 28), '시간(초)', '힘(N)', L=44)
    g.fill([(0, 0), (0, 20), (3, 20), (3, 0)], LORANGE).plot([(0, 20), (3, 20), (3, 0)], RED).ytick(20)
    for t in (1, 2, 3):
        g.xtick(t)
    g.note(1.5, 11.5, '넓이 = 20 N × 3초', 12.5, INK, weight=700).note(1.5, 6.2, '= 60 N·s', 12.5, INK, weight=700)
    h = Graph(330, 184, (0, 1.32), (0, 1.32), '시간', '힘', ox=350, L=44)
    h.xdrop = 18
    c = [(k / 60, math.sin(math.pi * k / 60)) for k in range(61)]
    a = 2 / math.pi
    h.fill(c, LORANGE).plot(c, RED).plot([(0, a), (1, a), (1, 0)], MUTED, 1.7, '5 4').note(1.03, a - 0.02, '평균 힘', 12, MUTED, 'start', 700)
    h.note(0.5, 0.3, '넓이 = 충격량', 12.5, INK, weight=700).xtick(1, '힘이 작용한 시간')
    h.front[-1] = T(h.X(0.5), h.Y(0) + 15, '힘이 작용한 시간', 11.5, INK)
    b = g.render() + h.render()
    return svg(680, 206, b + T(178, 202, '힘이 일정할 때', 13, INK, weight=700) + T(526, 202, '힘이 변할 때(공을 찰 때)', 13, INK, weight=700))


def fig_ex_ft():
    g = Graph(262, 164, (0, 0.27), (0, 128), '시간(초)', '힘(N)', L=42, R=20)
    g.xdrop = 32
    g.fill([(0, 0), (0.1, 100), (0.2, 0)], '#e9edf4').plot([(0, 0), (0.1, 100), (0.2, 0)], INK, 2.2).guide(0.1, 100).xtick(0.1, '0.1').xtick(0.2, '0.2').ytick(100)
    return svg(262, 176, g.render())


# ── 4절: 충격량과 운동량의 변화량 ─────────────────────────
def _skater(x, y, c, push=False, helmet='#e0523f'):
    """허리를 숙이고 오른쪽으로 미끄러지는 선수. (x, y) = 스케이트 날이 닿는 얼음"""
    b = path(f'M{x - 26},{y - 6} L{x - 12},{y - 20} L{x - 8},{y - 38} M{x + 6},{y - 4} L{x + 12},{y - 22} L{x - 8},{y - 38}', 'none', c, 4.2)
    b += path(f'M{x - 8},{y - 38} L{x + 20},{y - 54}', 'none', c, 5.6) + circle(x + 30, y - 60, 7.5, helmet, 'none', 0)
    b += line(x - 34, y - 2, x - 18, y - 5, '#8a94a6', 2.4) + line(x - 4, y, x + 16, y, '#8a94a6', 2.4)
    if push:
        b += path(f'M{x + 18},{y - 51} L{x + 48},{y - 42} M{x + 18},{y - 51} L{x + 46},{y - 36}', 'none', c, 3.2)
    else:
        b += path(f'M{x + 18},{y - 52} L{x + 14},{y - 36} L{x + 26},{y - 30}', 'none', c, 3.2)
    return b


def fig_skate():
    d, f = grad([(0, '#e9f3fb'), (1, '#ffffff')])
    b = d + rect(2, 2, 262, 176, f, 'none', 0, 0) + rect(2, 132, 262, 48, '#d3e8f7', 'none', 0, 0) + line(2, 132, 264, 132, '#8fb3d1', 1.4)
    b += _skater(72, 136, MAN, True, '#3f7fd0') + _skater(146, 136, MAN2, False)
    b += arrow(150, 92, 190, 92, RED, 3.6, 10) + T(196, 96, '미는 힘', 12, RED, 'start', 700)
    b += T(86, 60, '뒤 선수', 12.5, MAN, weight=700) + T(182, 60, '앞 선수', 12.5, MAN2, weight=700)
    b += arrow(96, 24, 172, 24, BLUE, 3.2, 10) + T(88, 28, '운동 방향', 12, BLUE, 'end', 700) + T(133, 162, '이어달리기에서 앞 선수를 민다', 12.5, INK, weight=700)
    out = clip(2, 2, 262, 176, b) + _card(276, 402, 176)
    for x, s, c in ((352, '처음 운동량', ORANGE), (462, '충격량', RED), (590, '나중 운동량', ORANGE)):
        out += T(x, 22, s, 12, c, weight=700)
    out += line(288, 32, 666, 32, CARDLN, 1.1)
    for y, name, dp, s in ((66, '앞 선수', 26, '운동 방향으로 밀려 운동량이 커진다'), (130, '뒤 선수', -26, '운동 반대 방향으로 힘을 받아 운동량이 작아진다')):
        out += arrow(306, y, 410, y, ORANGE, 4.6, 12) + T(432, y + 5, '+', 15, INK, weight=700)
        out += arrow(462 - dp / 2, y, 462 + dp / 2, y, RED, 4.6, 12) + T(494, y + 5, '=', 15, INK, weight=700)
        out += arrow(520, y, 624 + dp, y, ORANGE, 4.6, 12)
        out += T(288, y + 28, f'<tspan font-weight="700">{name}</tspan>  {s}', 12, INK, 'start')
    return svg(680, 180, out)


def _wall(x, y1, y2, w=14):
    b = rect(x, y1, w, y2 - y1, '#dfe4ec', '#5b6577', 0, 1.2)
    y = y1 + 4
    while y < y2 - 10:
        b += line(x, y + 9, x + w, y, '#9aa3b5', 1)
        y += 12
    return b


def fig_bounce():
    b = ''
    for k, (s, after) in enumerate((('찰흙 공: 벽에 붙어 멈춘다', 0), ('고무공: 반대 방향으로 튀어나온다', -1))):
        ox = 344 * k
        b += _card(ox + 2, 332, 182) + T(ox + 168, 22, s, 12.5, INK, weight=700) + _wall(ox + 244, 34, 126)
        col, ln = ('#b98a62', '#6f4b2c') if after == 0 else ('#e98a86', '#9c3430')
        b += T(ox + 14, 60, '처음', 12, MUTED, 'start', 700) + T(ox + 14, 108, '나중', 12, MUTED, 'start', 700)
        b += circle(ox + 62, 56, 10, col, ln, 1.3) + arrow(ox + 76, 56, ox + 156, 56, ORANGE, 4.4, 12) + T(ox + 164, 60, '+2 kg·m/s', 12, ORANGE, 'start', 700)
        if after == 0:
            b += ellipse(ox + 237, 104, 7, 13, col, ln, 1.3) + T(ox + 164, 108, '0', 12, ORANGE, 'start', 700)
        else:
            b += circle(ox + 170, 104, 10, col, ln, 1.3) + arrow(ox + 156, 104, ox + 116, 104, ORANGE, 4.4, 12) + T(ox + 108, 96, '', 12, ORANGE)
            b += T(ox + 108, 108, '−1', 12, ORANGE, 'end', 700)
        p = 2 - after
        b += T(ox + 14, 150, '충격량', 12, RED, 'start', 700) + arrow(ox + 62 + 40 * p, 146, ox + 62, 146, RED, 4.4, 12)
        b += T(ox + 72 + 40 * p, 150, f'−{p} N·s', 12, RED, 'start', 700)
        b += T(ox + 168, 174, '0 − (+2) = −2' if after == 0 else '(−1) − (+2) = −3', 12.5, INK, weight=700)
        b += T(ox + 296, 60, '(+)', 12, MUTED, weight=700) + arrow(ox + 272, 72, ox + 320, 72, MUTED, 1.6, 7)
    return svg(680, 188, b)


def fig_ex_wall():
    b = _wall(214, 8, 128) + line(8, 128, 214, 128, INK, 1.4)
    b += T(10, 44, '충돌 전', 12, INK, 'start', 700) + circle(76, 40, 10, '#e9edf4', INK, 1.4) + arrow(90, 40, 146, 40, INK, 2.2, 9) + T(152, 44, '10 m/s', 12, INK, 'start')
    b += T(10, 96, '충돌 후', 12, INK, 'start', 700) + circle(192, 92, 10, '#e9edf4', INK, 1.4) + arrow(178, 92, 133, 92, INK, 2.2, 9) + T(127, 96, '8 m/s', 12, INK, 'end')
    return svg(236, 136, b)


def _blower(x, y, L, v):
    """빨대를 부는 사람의 옆얼굴과 면봉"""
    b = path(f'M{x + 2},{y - 20} C{x - 22},{y - 24} {x - 30},{y - 2} {x - 22},{y + 14} H{x - 2} C{x + 4},{y + 13} {x + 4},{y + 7} {x + 2},{y + 4} L{x + 5},{y} L{x + 2},{y - 3} L{x + 8},{y - 6} L{x + 3},{y - 12}Z', '#f3cfae', '#9b6b46', 1.3)
    b += path(f'M{x + 3},{y - 19} C{x - 24},{y - 28} {x - 34},{y - 2} {x - 24},{y + 6} C{x - 22},{y - 8} {x - 12},{y - 12} {x + 3},{y - 15}Z', '#4a3a30', 'none', 0) + circle(x - 3, y - 8, 1.6, INK, 'none', 0)
    b += rect(x + 4, y - 4, L, 8, '#dcefff', '#5b8fc4', 2, 1.2)
    e = x + 4 + L
    b += line(e + 8, y, e + 30, y, '#c9b48a', 2.4) + ellipse(e + 8, y, 4.5, 3.2, '#ffffff', '#8a94a6', 1) + ellipse(e + 30, y, 4.5, 3.2, '#ffffff', '#8a94a6', 1)
    return b + arrow(e + 38, y, e + 38 + v, y, BLUE, 3.4, 10)


def fig_straw():
    b = _card(2, 262, 172)
    b += T(133, 24, '빨대가 길수록 면봉이 빠르다', 12.5, INK, weight=700) + _blower(46, 66, 38, 26) + _blower(46, 126, 96, 58)
    # 대포
    b += _card(276, 192, 172) + T(372, 24, '포신이 길수록 멀리 간다', 12.5, INK, weight=700) + line(288, 146, 456, 146, INK, 1.4)
    b += group(path('M-20,-13 L84,-8 V8 L-20,13 C-30,8 -30,-8 -20,-13Z', '#6f7b90', '#333d50', 1.4) + rect(80, -10, 6, 20, '#566176', '#333d50', 2, 1.2), 326, 122, 1, -28)
    b += path('M306,144 L324,116 L350,144Z', '#b98a52', '#6f4b2c', 1.3) + circle(330, 132, 14, '#e2c08c', '#6f4b2c', 2) + line(330, 118, 330, 146, '#6f4b2c', 1.6) + line(316, 132, 344, 132, '#6f4b2c', 1.6)
    b += circle(420, 68, 7, '#3f4859', 'none', 0) + arrow(427, 62, 450, 46, BLUE, 3.4, 10)
    # 배트
    b += _card(480, 198, 172) + T(579, 24, '배트를 끝까지 휘두른다', 12.5, INK, weight=700) + line(492, 146, 666, 146, INK, 1.4)
    c = MAN
    b += path('M538,146 L546,122 L552,102 M572,146 L564,124 L552,102', 'none', c, 4) + path('M552,102 L556,74', 'none', c, 5) + circle(558, 62, 8, c, 'none', 0) + path('M550,58 A9,9 0 0 1 567,58 L573,60 H550Z', '#3f7fd0', 'none', 0)
    b += path('M556,78 L578,88 M556,80 L576,92', 'none', c, 3.4)
    b += group(path('M0,-2.4 L16,-2.6 L48,-5 A5,5 0 0 1 48,5 L16,2.6 L0,2.4Z', '#e0b26c', '#7d5a30', 1.2), 576, 90, 1, -14)
    b += path('M524,112 A56,56 0 0 0 584,122', 'none', GRAY, 1.6, '4 4') + path('M584,122 A60,60 0 0 0 618,98', 'none', GRAY, 1.6, '4 4')
    b += circle(636, 74, 6, '#ffffff', '#b3423d', 1.4) + arrow(642, 69, 664, 51, BLUE, 3.4, 10)
    return svg(680, 178, b)


def fig_ex_two():
    g = Graph(262, 160, (0, 5.2), (0, 52), '시간(초)', '힘(N)', L=36, R=14)
    g.xdrop = 32
    g.plot([(0, 40), (1, 40), (1, 0)], INK, 2.4).plot([(0, 10), (4, 10), (4, 0)], INK, 2.4, '6 4').ytick(40).ytick(10).xtick(1).xtick(4)
    g.note(1.28, 34, 'A', 13, INK, weight=700).note(3.4, 14, 'B', 13, INK, weight=700)
    return svg(262, 172, g.render())


# ── 마무리 문제 ───────────────────────────────────────────
def fig_q_coin():
    b = ''
    for k, s in enumerate(('튕기기 전', '튕긴 직후')):
        ox = 134 * k
        b += path(f'M{ox + 34},62 H{ox + 94} L{ox + 86},130 H{ox + 42}Z', '#f4f6fa', INK, 1.5)
        if k == 0:
            b += rect(ox + 22, 56, 84, 5, '#ffffff', INK, 1, 1.4) + ellipse(ox + 64, 52, 13, 4, '#cfd5e0', INK, 1.3)
        else:
            b += rect(ox + 78, 44, 50, 5, '#ffffff', INK, 1, 1.4) + arrow(ox + 88, 32, ox + 124, 32, INK, 2, 8)
            b += ellipse(ox + 64, 68, 13, 4, '#cfd5e0', INK, 1.3) + arrow(ox + 64, 76, ox + 64, 104, INK, 2, 8)
        b += T(ox + 64, 150, s, 12, INK, weight=700)
    b += T(64, 40, '동전', 11.5, INK) + T(16, 74, '종이', 11.5, INK, 'middle')
    return svg(270, 156, b)


def fig_q_ft():
    g = Graph(262, 164, (0, 5.2), (0, 13.5), '시간(초)', '힘(N)', L=36, R=14)
    g.xdrop = 32
    g.plot([(0, 10), (2, 10), (2, 5), (4, 5), (4, 0)], INK, 2.4).guide(2, 5, True, True).ytick(10).ytick(5)
    for t in (1, 2, 3, 4):
        g.xtick(t)
    return svg(262, 176, g.render())


def _racket(x, y):
    b = ellipse(x, y, 9, 26, '#ffffff', INK, 2)
    for k in range(-3, 4):
        b += line(x - 8, y + 6 * k, x + 8, y + 6 * k, GRAY, 0.8)
    return b + line(x, y - 25, x, y + 25, GRAY, 0.8) + line(x, y + 26, x, y + 46, INK, 4)


def fig_q_racket():
    b = ''
    for k, s in enumerate(('맞기 전', '맞은 뒤')):
        y = 38 + 78 * k
        b += T(8, y + 4, s, 12, INK, 'start', 700) + group(_racket(0, 0), 236, y, 0.72) + (circle(82, y, 7.5, '#e9edf4', INK, 1.4) if k == 0 else circle(208, y, 7.5, '#e9edf4', INK, 1.4))
        if k == 0:
            b += arrow(94, y, 142, y, INK, 2.2, 9) + T(148, y + 4, '20 m/s', 12, INK, 'start')
        else:
            b += arrow(196, y, 124, y, INK, 2.2, 9) + T(118, y + 4, '30 m/s', 12, INK, 'end')
    b += line(8, 76, 256, 76, GRAY, 1, '4 3')
    return svg(262, 152, b)
