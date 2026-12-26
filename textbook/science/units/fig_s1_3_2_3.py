"""통합과학1 Ⅲ-2-03 충돌과 안전: 그림.

화살표 색: 힘 빨강, 속도 파랑. 안전장치의 원리는 두 색으로 나눈다. 관성을 막는 것 = 파랑 이름표, 충돌 시간을 길게 하는 것 = 초록 이름표.
힘-시간 그래프의 두 곡선은 아래 넓이가 같게 그린다.
"""
import math

from draw import BLUE, GRAY, GREEN, INK, MUTED, RED, T, Graph, arrow, circle, ellipse, floor, group, line, path, poly, rect, svg
from geo import clip, grad

MAN = '#2b3a67'
CARD, CARDLN = '#f7f9fd', '#c9d2e3'
SKIN, SKINLN = '#f3cfae', '#9b6b46'
HARD, SOFT = '#c8473d', '#2c8f7b'          # 딱딱한 바닥, 푹신한 방석


def _card(x, w, h, y=2):
    return rect(x, y, w, h, CARD, CARDLN, 8, 1.1)


def _bell(k, c, s, h):
    return h * math.exp(-((k - c) / s) ** 2)


def _curves(g, c1, c2, w=2.6, fill=True, dash=None):
    """넓이가 같은 두 곡선. 1 = 짧고 큰 힘, 2 = 길고 작은 힘"""
    a = [(k / 120, _bell(k / 120, 0.2, 0.062, 0.94)) for k in range(4, 47)]
    b = [(k / 120, _bell(k / 120, 0.46, 0.2, 0.94 * 0.062 / 0.2)) for k in range(4, 111)]
    if fill:
        g.fill(b, '#d5efe8').fill(a, '#f7d9d5')
    return g.plot(b, c2, w, dash).plot(a, c1, w)


# ── 첫머리: 달걀 ──────────────────────────────────────────
def _egg(x, y, s=1.0, rot=0):
    return group(path('M0,-15 C8,-15 12,-3 12,3 C12,11 7,15 0,15 C-7,15 -12,11 -12,3 C-12,-3 -8,-15 0,-15Z', '#fdf1dc', '#a88453', 1.3) + ellipse(-4, -5, 2.6, 5, '#ffffff', 'none', 0, 18), x, y, s, rot)


def _broken(x, y):
    b = path(f'M{x - 40},{y} C{x - 34},{y - 9} {x - 14},{y - 7} {x},{y - 8} C{x + 16},{y - 9} {x + 38},{y - 7} {x + 42},{y}Z', '#fdf6e6', '#c9b48a', 1.1) + ellipse(x + 4, y - 7, 13, 7, '#f6b52e', '#b87a14', 1.1)
    b += path(f'M{x - 34},{y - 4} L{x - 36},{y - 17} L{x - 29},{y - 12} L{x - 25},{y - 19} L{x - 20},{y - 12} L{x - 15},{y - 16} L{x - 16},{y - 3} C{x - 22},{y + 1} {x - 30},{y} {x - 34},{y - 4}Z', '#fdf1dc', '#a88453', 1.2)
    return b + path(f'M{x + 26},{y - 3} L{x + 22},{y - 14} L{x + 29},{y - 11} L{x + 33},{y - 18} L{x + 40},{y - 13} L{x + 38},{y - 2}Z', '#fdf1dc', '#a88453', 1.2)


def _cushion(x, y, w=120, h=30, dent=12, fill='#f0a3b4', ln='#a8566a'):
    a, c = x - w / 2, x + w / 2
    return path(f'M{a},{y - h + 6} Q{a},{y - h - 3} {a + 12},{y - h} C{x - 26},{y - h} {x - 20},{y - h + dent} {x},{y - h + dent} C{x + 20},{y - h + dent} {x + 26},{y - h} {c - 12},{y - h} Q{c},{y - h - 3} {c},{y - h + 6} V{y - 5} Q{c},{y} {c - 8},{y} H{a + 8} Q{a},{y} {a},{y - 5}Z', fill, ln, 1.3)


def fig_open():
    out = ''
    for k, s in enumerate(('딱딱한 바닥에 떨어지면 깨진다', '방석에 떨어지면 깨지지 않는다')):
        ox = 344 * k
        d, f = grad([(0, '#eaf3fb'), (1, '#ffffff')])
        b = d + rect(ox + 2, 2, 332, 156, f, 'none', 0, 0) + rect(ox + 2, 138, 332, 22, '#c6ccd6', 'none', 0, 0) + line(ox + 2, 138, ox + 334, 138, '#7d8798', 1.5)
        for x in (ox + 86, ox + 244):
            b += line(x - 40, 138, x + 40, 138, '#7d8798', 1.5)
        b += _egg(ox + 86, 32) + arrow(ox + 86, 54, ox + 86, 92, BLUE, 3.6, 11)
        if k == 0:
            b += _broken(ox + 244, 138)
        else:
            b += _cushion(ox + 86, 138, dent=0) + _cushion(ox + 244, 138, dent=13) + _egg(ox + 244, 107)
        b += arrow(ox + 150, 84, ox + 182, 84, MUTED, 2, 9)
        out += clip(ox + 2, 2, 332, 156, b) + T(ox + 168, 178, s, 13, INK, weight=700)
    return svg(680, 184, out)


# ── 1절: 충돌 시간과 평균 힘 ──────────────────────────────
def fig_ft():
    b = _card(2, 372, 196)
    g = Graph(352, 180, (0, 1.05), (0, 1.12), '시간', '힘', ox=10, oy=10, L=30, R=14, B=22)
    _curves(g, HARD, SOFT)
    b += g.render()
    b += T(118, 50, '딱딱한 바닥', 13, HARD, 'start', 700) + T(118, 67, '짧은 시간, 큰 힘', 12, INK, 'start')
    b += T(222, 108, '방석', 13, SOFT, 'start', 700) + T(222, 125, '긴 시간, 작은 힘', 12, INK, 'start')
    b += _card(386, 292, 196) + T(532, 26, '넓이(충격량)가 12 N·s로 같을 때', 12.5, INK, weight=700)
    x0, y0, u, v = 412, 164, 17, 9.6
    boxes = ((4, 3, '#d5efe8', SOFT), (2, 6, '#fbe3c0', '#b9852a'), (1, 12, '#f7d9d5', HARD))
    for t, F, c, ln in boxes:
        b += rect(x0, y0 - F * v, t * u * 2.6, F * v, c, 'none', 0, 0)
    for t, F, c, ln in boxes:
        b += rect(x0, y0 - F * v, t * u * 2.6, F * v, 'none', ln, 0, 1.8)
    b += arrow(x0 - 3, y0, 664, y0, INK, 1.3, 8) + arrow(x0, y0 + 3, x0, 38, INK, 1.3, 8)
    for t in (1, 2, 4):
        b += T(x0 + t * u * 2.6, y0 + 15, f'{t}초', 11.5, INK)
    b += T(x0 + 8, 44, '힘', 11.5, INK, 'start') + T(666, y0 + 15, '시간', 11.5, INK, 'end')
    b += T(x0 + 52, 58, '12 N × 1초', 12, INK, 'start', 700) + T(x0 + 96, 116, '6 N × 2초', 12, INK, 'start', 700)
    b += T(x0 + 184, 150, '3 N × 4초', 12, INK, 'start', 700)
    return svg(680, 200, b)


# ── 2절: 자동차의 안전장치 ────────────────────────────────
def _note(x, y, w, head, l1, c, l2=None):
    h = 62 if l2 else 45
    b = rect(x, y, w, h, '#ffffff', c, 7, 1.5) + T(x + w / 2, y + 18, head, 12.5, c, weight=700) + T(x + w / 2, y + 36, l1, 11.8, INK)
    return b + (T(x + w / 2, y + 52, l2, 11.8, INK) if l2 else '')


def fig_car():
    d, f = grad([(0, '#e6f1fa'), (1, '#fbfdff')])
    b = d + rect(2, 2, 676, 268, f, 'none', 0, 0) + rect(2, 232, 676, 40, '#c6ccd6', 'none', 0, 0) + line(2, 232, 678, 232, '#7d8798', 1.4)
    # 차체 (오른쪽이 앞)
    b += path('M150,212 L150,168 Q152,150 178,144 L228,136 L276,88 Q286,78 306,78 L396,78 Q414,78 426,90 L464,134 L532,146 Q556,151 556,172 L556,212 Z', '#86b1e6', '#335c94', 2)
    b += path('M242,138 L282,97 Q290,89 304,89 L394,89 Q408,89 418,99 L450,136 L436,204 L262,204 Z', '#fdfdfb', '#335c94', 1.4)
    # 찌그러지는 앞부분
    b += path('M470,137 L532,146 Q556,151 556,172 L556,206 L470,206 Z', '#bfe3d8', '#2c7f6c', 1.4) + path('M484,146 l8,14 l-8,14 l8,14 l-8,14 M504,148 l8,14 l-8,14 l8,14 l-8,12 M524,152 l8,14 l-8,12 l8,14 l-8,10', 'none', '#2c7f6c', 1.6)
    b += rect(550, 186, 14, 22, '#5f6b7e', '#2c3547', 3, 1.2)
    for x in (206, 508):
        b += circle(x, 214, 22, '#2a3142', 'none', 0) + circle(x, 214, 9, '#dfe5ee', 'none', 0)
    # 좌석과 사람
    b += path('M300,198 L290,126 Q289,118 297,118 Q304,118 306,126 L316,176 H358 Q364,177 364,184 V198Z', '#7d8798', '#454f61', 1.3) + rect(286, 92, 15, 24, '#7d8798', '#454f61', 5, 1.3)
    b += path('M318,122 L326,174 L366,172 L386,200', 'none', MAN, 15) + path('M322,130 L346,152 L378,146', 'none', MAN, 8)
    b += circle(320, 104, 13, SKIN, SKINLN, 1.3) + path('M308,104 A13,13 0 0 1 331,97 Q322,97 318,104 Z', '#4a3a30', 'none', 0)
    b += ellipse(366, 122, 24, 29, '#ffffff', '#8a94a6', 1.5) + path('M356,104 Q350,122 358,140', 'none', '#d3d9e4', 1.4)
    b += line(390, 132, 404, 172, '#454f61', 5) + line(384, 112, 396, 148, '#2c3547', 5)
    b += path('M309,117 L340,176', 'none', '#1f59b8', 5) + path('M314,178 L346,176', 'none', '#1f59b8', 5)
    b += arrow(586, 36, 644, 36, BLUE, 3.2, 11) + T(580, 40, '달리던 방향', 12, BLUE, 'end', 700)
    # 설명
    b += line(166, 74, 288, 100, BLUE, 1.2) + _note(12, 26, 154, '머리 받침대', '뒤에서 부딪칠 때 머리가', BLUE, '뒤로 젖혀지지 않게 한다')
    b += line(130, 150, 312, 126, BLUE, 1.2) + _note(12, 118, 134, '안전띠', '몸이 앞으로 튀어', BLUE, '나가지 않게 한다')
    b += line(366, 92, 366, 58, GREEN, 1.2) + _note(286, 12, 160, '에어백', '몸이 멈추는 시간을 길게', GREEN)
    b += line(566, 116, 530, 152, GREEN, 1.2) + _note(560, 72, 112, '범퍼와 앞부분', '찌그러지면서', GREEN, '시간을 길게')
    b += rect(200, 246, 12, 12, '#ffffff', BLUE, 2, 2) + T(218, 257, '관성 때문에 몸이 쏠리는 것을 막는다', 12, INK, 'start') + rect(436, 246, 12, 12, '#ffffff', GREEN, 2, 2) + T(454, 257, '충돌 시간을 길게 한다', 12, INK, 'start')
    return svg(680, 274, clip(2, 2, 676, 268, b))


def fig_ex_airbag():
    g = Graph(262, 164, (0, 1.05), (0, 1.12), '시간', '힘', L=24, R=14)
    _curves(g, INK, INK, 2.3, False, '6 4')
    g.note(0.31, 0.84, 'A', 13, INK, weight=700).note(0.66, 0.31, 'B', 13, INK, weight=700)
    return svg(262, 170, g.render())


# ── 3절: 안전모 ───────────────────────────────────────────
def _head(x, y, s=1.0):
    """오른쪽을 보는 머리(목까지). (x, y) = 머리 가운데"""
    b = path('M-20,-4 C-22,-28 18,-32 21,-8 L25,3 L20,5 L20,14 Q19,20 12,20 L6,20 L7,34 H-14 L-14,18 C-19,12 -20,4 -20,-4Z', SKIN, SKINLN, 1.4) + circle(13, -4, 1.9, INK, 'none', 0) + path('M14,12 L20,11', 'none', SKINLN, 1.4)
    return group(b, x, y, s)


def _helmet(x, y, s=1.0, rot=0, strap=True, plain=False):
    c1, c2 = ('#c9d0dc', '#ffffff') if plain else ('#d9493f', '#fff3cf')
    b = path('M-31,0 C-34,-44 28,-50 33,-6 L25,-5 C20,-34 -20,-32 -22,1Z', c2, INK if plain else '#a88a3a', 1.2)
    b += path('M-32,1 C-37,-50 32,-56 37,-7 L32,-6 C27,-44 -29,-41 -27,1Z', c1, INK if plain else '#8c2a22', 1.3)
    if strap:
        b += path('M-14,-6 L4,21 M16,-10 L6,21', 'none', INK if plain else '#1f59b8', 3)
    return group(b, x, y, s, rot)


def fig_helmet():
    b = _card(2, 300, 192) + T(152, 22, '안전모의 구조', 12.5, INK, weight=700)
    b += _head(136, 112, 1.75) + _helmet(136, 112, 1.75)
    b += line(196, 62, 218, 50, '#8c2a22', 1.1) + T(222, 48, '겉껍데기', 12.5, '#a5342b', 'start', 700) + T(222, 63, '단단하다', 11.5, INK, 'start')
    b += line(182, 88, 220, 96, GREEN, 1.1) + T(222, 96, '충격 흡수재', 12.5, GREEN, 'start', 700) + T(222, 111, '잘 찌그러진다', 11.5, INK, 'start')
    b += line(150, 136, 218, 150, BLUE, 1.1) + T(222, 150, '턱끈', 12.5, BLUE, 'start', 700) + T(222, 165, '안전모를 고정', 11.5, INK, 'start')
    for k, (s, on) in enumerate((('턱끈을 매지 않으면', False), ('턱끈을 매면', True))):
        ox = 314 + 188 * k
        b += _card(ox, 176, 192) + T(ox + 88, 22, s, 12.5, INK, weight=700) + line(ox + 10, 160, ox + 166, 160, '#7d8798', 1.4)
        b += rect(ox + 128, 128, 34, 32, '#c6ccd6', '#7d8798', 2, 1.2)
        b += group(_head(0, 0, 1.0) + (_helmet(0, 0, 1.0) if on else ''), ox + 66, 106, 1, 14)
        if not on:
            b += _helmet(ox + 126, 84, 0.94, 26, False) + arrow(ox + 46, 62, ox + 86, 62, BLUE, 3, 10)
        b += T(ox + 88, 180, '벗겨져 앞으로 나간다' if not on else '벗겨지지 않는다', 12, INK, weight=700)
    return svg(680, 196, b)


# ── 4절: 스포츠 ───────────────────────────────────────────
def _catch(cx):
    c = MAN
    b = line(cx - 66, 142, cx + 66, 142, '#8d7b5e', 1.5)
    b += path(f'M{cx + 50},142 L{cx + 26},126 L{cx + 42},108 M{cx + 58},142 L{cx + 54},122 L{cx + 42},108', 'none', c, 4.4) + path(f'M{cx + 42},108 L{cx + 34},80', 'none', c, 5.4) + circle(cx + 32, 66, 8, c, 'none', 0)
    b += path(f'M{cx + 35},84 L{cx + 14},92 L{cx + 2},86', 'none', c, 3.6)
    b += path(f'M{cx - 3},76 C{cx - 16},72 {cx - 16},98 {cx - 2},98 C{cx + 6},98 {cx + 7},76 {cx - 3},76Z', '#b9743a', '#6f4116', 1.3) + circle(cx - 12, 87, 5.6, '#ffffff', '#b3423d', 1.3)
    b += line(cx - 58, 82, cx - 36, 84, GRAY, 1.4) + line(cx - 60, 92, cx - 38, 91, GRAY, 1.4)
    return b + arrow(cx - 6, 112, cx + 18, 116, BLUE, 2.6, 8)


def _highjump(cx):
    b = rect(cx - 38, 108, 104, 34, '#6fa3e0', '#335c94', 5, 1.3) + line(cx - 38, 124, cx + 66, 124, '#9cc3ef', 1.4)
    b += line(cx - 58, 142, cx - 58, 60, '#7d8798', 2.6) + line(cx - 62, 66, cx - 40, 66, '#d9493f', 3) + line(cx - 66, 142, cx + 70, 142, '#8d7b5e', 1.5)
    c = MAN
    b += path(f'M{cx + 34},92 L{cx + 8},98', 'none', c, 5.4) + circle(cx + 44, 88, 8, c, 'none', 0) + path(f'M{cx + 8},98 L{cx - 8},82 L{cx - 20},92 M{cx + 8},98 L{cx - 4},76 L{cx - 18},78 M{cx + 30},92 L{cx + 40},76 L{cx + 54},74', 'none', c, 3.6)
    return b + arrow(cx + 14, 52, cx + 14, 76, BLUE, 2.8, 8)


def _land(cx):
    c = MAN
    b = line(cx - 66, 142, cx + 66, 142, '#8d7b5e', 1.5) + rect(cx - 64, 100, 34, 42, '#d9c29a', '#7d5a30', 2, 1.2)
    b += path(f'M{cx + 8},142 L{cx + 28},122 L{cx + 4},112 M{cx + 20},142 L{cx + 38},124 L{cx + 4},112', 'none', c, 4.4) + path(f'M{cx + 4},112 L{cx + 18},86', 'none', c, 5.4) + circle(cx + 23, 73, 8, c, 'none', 0)
    b += path(f'M{cx + 17},90 L{cx + 36},98 L{cx + 48},90', 'none', c, 3.6) + path(f'M{cx - 38},92 Q{cx - 22},58 {cx - 2},72', 'none', GRAY, 1.5, '4 4')
    return b


def _nail(cx):
    b = rect(cx - 56, 112, 112, 30, '#d9b27c', '#7d5a30', 2, 1.3) + path(f'M{cx - 50},122 Q{cx - 10},118 {cx + 50},124 M{cx - 50},132 Q{cx + 6},128 {cx + 50},134', 'none', '#b98a52', 1.1)
    b += rect(cx - 9, 94, 14, 3.4, '#8d97a8', '#3f4859', 1, 1) + path(f'M{cx - 4},97 V126 L{cx - 2},131 L{cx},126 V97Z', '#aab1bd', '#3f4859', 1)
    b += rect(cx - 13, 66, 22, 26, '#8d97a8', '#3f4859', 3, 1.3) + path(f'M{cx + 9},74 L{cx + 62},66 L{cx + 63},74 L{cx + 9},83Z', '#d9a865', '#7d5a30', 1.2)
    for dx, dy in ((-24, 92), (-22, 100), (18, 92), (17, 100)):
        b += line(cx + dx, dy, cx + dx * 1.5, dy + (dy - 96) * 0.8, RED, 1.8)
    return b + arrow(cx - 36, 52, cx - 36, 80, BLUE, 2.8, 8)


def fig_sports():
    b = _card(2, 502, 196) + T(253, 24, '충돌 시간을 길게 하여 힘을 작게 한다', 12.5, GREEN, weight=700)
    b += _card(514, 164, 196) + T(596, 24, '짧은 시간에 큰 힘을 준다', 12.5, RED, weight=700)
    for f, cx, s1, s2 in ((_catch, 86, '공을 받을 때', '손을 뒤로 뺀다'), (_highjump, 250, '높이뛰기를 할 때', '두꺼운 매트를 깐다'), (_land, 416, '뛰어내릴 때', '무릎을 굽힌다'), (_nail, 596, '못을 박을 때', '단단한 망치를 쓴다')):
        b += f(cx) + T(cx, 166, s1, 12, INK) + T(cx, 183, s2, 12, INK)
    return svg(680, 200, b)


def _playground(cx):
    b = rect(cx - 68, 122, 136, 18, '#e58f73', '#a4553c', 2, 1.2)
    for k in range(1, 6):
        b += line(cx - 68 + 22.7 * k, 122, cx - 68 + 22.7 * k, 140, '#c26b50', 1)
    b += line(cx - 46, 122, cx - 34, 58, '#7d8798', 2.6) + line(cx - 30, 122, cx - 24, 58, '#7d8798', 2.6)
    for k in range(5):
        b += line(cx - 43.5 + 2.3 * k, 110 - 12 * k, cx - 29.5 + 1.1 * k, 110 - 12 * k, '#7d8798', 2)
    b += path(f'M{cx - 36},56 H{cx - 20} C{cx + 2},64 {cx + 14},112 {cx + 44},114', 'none', '#3f7fd0', 5)
    c = MAN
    return b + circle(cx + 6, 66, 6.5, c, 'none', 0) + path(f'M{cx + 4},73 L{cx - 1},86 L{cx + 14},98 L{cx + 26},106 M{cx + 4},76 L{cx + 18},80', 'none', c, 3.6)


def _barrels(cx):
    b = rect(cx - 70, 128, 140, 12, '#c6ccd6', 'none', 0, 0) + line(cx - 70, 128, cx + 70, 128, '#7d8798', 1.4)
    b += rect(cx + 34, 80, 34, 48, '#aab1bd', '#5f6878', 2, 1.3)
    for x in (cx - 26, cx - 6, cx + 14):
        b += rect(x, 90, 18, 38, '#f6c945', '#8f6d12', 2, 1.2) + rect(x, 98, 18, 6, '#2c3547', 'none', 0, 0) + rect(x, 112, 18, 6, '#2c3547', 'none', 0, 0) + ellipse(x + 9, 90, 9, 2.8, '#fbdc7a', '#8f6d12', 1.1)
    return b + arrow(cx - 68, 108, cx - 34, 108, BLUE, 3, 9)


def _pier(cx):
    b = rect(cx - 70, 116, 140, 26, '#a9d3ef', 'none', 0, 0) + path(f'M{cx - 70},116 q9,-5 18,0 t18,0 t18,0 t18,0 t18,0', 'none', '#4f8fc2', 1.4)
    b += rect(cx + 34, 84, 36, 58, '#b98a52', '#6f4b2c', 1, 1.3) + line(cx + 34, 98, cx + 70, 98, '#6f4b2c', 1) + line(cx + 34, 114, cx + 70, 114, '#6f4b2c', 1)
    for y in (98, 118):
        b += circle(cx + 26, y, 8.4, '#2c3547', 'none', 0) + circle(cx + 26, y, 3.4, '#c9d2e3', 'none', 0)
    b += path(f'M{cx - 64},92 H{cx + 14} L{cx + 4},122 H{cx - 52}Z', '#ffffff', '#335c94', 1.5) + path(f'M{cx - 61},101 H{cx + 11}', 'none', '#d9493f', 3)
    b += rect(cx - 44, 76, 34, 16, '#cfe6fb', '#335c94', 2, 1.3)
    return b + arrow(cx - 40, 62, cx - 6, 62, BLUE, 3, 9)


def _shoe(cx):
    b = line(cx - 66, 134, cx + 66, 134, '#8d7b5e', 1.5)
    b += path(f'M{cx - 46},112 L{cx - 44},78 Q{cx - 32},84 {cx - 18},76 L{cx + 2},92 Q{cx + 14},100 {cx + 40},102 Q{cx + 54},105 {cx + 52},114Z', '#6fa3e0', '#335c94', 1.5)
    for k in range(3):
        b += line(cx - 12 + 8 * k, 84 + 6 * k, cx - 18 + 8 * k, 92 + 6 * k, '#ffffff', 2)
    b += path(f'M{cx - 50},112 H{cx + 54} Q{cx + 58},126 {cx + 46},133 H{cx - 44} Q{cx - 54},128 {cx - 50},112Z', '#ffffff', '#5b6577', 1.4)
    for x in (-36, -20, -4, 12, 28, 42):
        b += circle(cx + x, 123, 5.4, '#d5efe8', SOFT, 1.2)
    return b + arrow(cx - 30, 48, cx - 30, 72, BLUE, 3, 9)


def fig_life():
    b = ''
    for k, (f, s1, s2) in enumerate(((_playground, '놀이터의', '고무 바닥'), (_barrels, '도로 분리대 앞의', '충격 흡수 시설'), (_pier, '배를 대는 부두에', '매단 타이어'), (_shoe, '운동화의', '푹신한 밑창'))):
        x = 2 + 172 * k
        cx = x + 80
        b += _card(x, 160, 154) + group(f(cx), 0, -31) + T(cx, 130, s1, 12, INK) + T(cx, 146, s2, 12, INK)
    return svg(680, 158, b)


def _catcher(ox, back):
    """공을 받는 사람(문제용 흑백). back = 손을 뒤로 빼는 모습"""
    c = INK
    b = line(ox + 4, 124, ox + 126, 124, INK, 1.3)
    b += path(f'M{ox + 84},124 L{ox + 92},98 L{ox + 96},76 M{ox + 110},124 L{ox + 104},100 L{ox + 96},76 M{ox + 96},76 L{ox + 96},46', 'none', c, 3.4) + circle(ox + 96, 34, 8, '#ffffff', INK, 2)
    gx = ox + (72 if back else 50)
    b += path(f'M{ox + 96},52 L{ox + (88 if back else 74)},{66 if back else 62} L{gx + 6},58', 'none', c, 2.8)
    if back:
        b += ellipse(ox + 50, 57, 8, 12, 'none', GRAY, 1.3, 0, '3 3') + arrow(ox + 40, 82, ox + 74, 82, INK, 1.8, 7)
    b += ellipse(gx, 57, 8, 12, '#cfd5e0', INK, 1.5) + circle(gx - 7, 57, 5, '#ffffff', INK, 1.4)
    return b + line(ox + 12, 52, ox + 34, 53, GRAY, 1.2) + line(ox + 12, 62, ox + 34, 61, GRAY, 1.2)


def fig_ex_catch():
    b = _catcher(2, False) + _catcher(136, True)
    return svg(268, 148, b + T(66, 142, '(가) 손을 고정한다', 12, INK, weight=700) + T(202, 142, '(나) 손을 뒤로 뺀다', 12, INK, weight=700))


def fig_ex_parcel():
    b = rect(8, 22, 164, 112, '#f4f6fa', INK, 2, 2.6)
    for k in range(50):                      # 구긴 종이: 상자 안을 고르게 채운다
        x, y = 19 + (k % 10) * 15 + (7 if (k // 10) % 2 else 0), 33 + (k // 10) * 22.4
        a = 37 * k % 90
        b += group(path('M-6,-3 L-1,-6 L6,-2 L4,5 L-3,6 L-7,2Z M-6,-3 L0,0 L6,-2 M0,0 L-3,6', '#ffffff', GRAY, 1), round(x, 1), round(y, 1), 1, a)
    b += rect(54, 38, 72, 82, '#ffffff', INK, 12, 1.5)
    for k in range(5):
        b += circle(62 + 14 * k, 46, 4.6, '#dfe5ee', INK, 1) + circle(62 + 14 * k, 112, 4.6, '#dfe5ee', INK, 1)
    for k in range(4):
        b += circle(62, 59.2 + 13.2 * k, 4.6, '#dfe5ee', INK, 1) + circle(118, 59.2 + 13.2 * k, 4.6, '#dfe5ee', INK, 1)
    b += path('M72,58 H102 L99,102 H75Z', '#ffffff', INK, 1.7) + path('M102,66 q11,2 9,13 q-2,9 -11,8', 'none', INK, 1.7)
    b += line(152, 50, 190, 42, INK, 1.1) + T(196, 46, '㉠ 구긴 종이', 12, INK, 'start', 700) + line(122, 98, 190, 104, INK, 1.1) + T(196, 102, '㉡ 공기 주머니', 12, INK, 'start', 700) + T(210, 118, '포장재', 12, INK, 'start', 700)
    return svg(280, 144, b)


# ── 마무리 문제 ───────────────────────────────────────────
def fig_q_egg():
    b = ''
    for k, (s, soft) in enumerate((('(가) 단단한 바닥', False), ('(나) 방석', True))):
        ox = 134 * k
        x = ox + 74
        b += line(ox + 14, 126, ox + 126, 126, INK, 1.6) + _qegg(x, 26)
        if soft:
            b += rect(x - 34, 110, 68, 16, '#e4e9f1', INK, 7, 1.4)
        y = 110 if soft else 126
        b += line(x, 48, x, y - 4, INK, 1.2, '4 3') + arrow(x, y - 18, x, y - 3, INK, 1.8, 7)
        b += line(ox + 28, 26, ox + 28, y, MUTED, 1) + line(ox + 24, 26, ox + 32, 26, MUTED, 1) + line(ox + 24, y, ox + 32, y, MUTED, 1) + T(ox + 20, (26 + y) / 2 + 4, '<tspan font-style="italic">h</tspan>', 13, INK)
        b += T(x, 146, s, 12, INK, weight=700)
    return svg(270, 152, b)


def _qegg(x, y):
    return group(path('M0,-14 C7,-14 11,-3 11,3 C11,10 6,14 0,14 C-6,14 -11,10 -11,3 C-11,-3 -7,-14 0,-14Z', '#ffffff', INK, 1.5), x, y)


def fig_q_ft():
    g = Graph(262, 164, (0, 0.78), (0, 78), '시간(초)', '힘(N)', L=36, R=14)
    g.xdrop = 32
    g.plot([(0, 0), (0.1, 60), (0.2, 0)], INK, 2.3).plot([(0, 0), (0.3, 20), (0.6, 0)], INK, 2.3, '6 4').guide(0.1, 60, False).guide(0.3, 20, False)
    g.ytick(60).ytick(20).xtick(0.2, '0.2').xtick(0.6, '0.6').note(0.17, 48, 'A', 13, INK, weight=700).note(0.44, 17, 'B', 13, INK, weight=700)
    return svg(262, 176, g.render())


def fig_q_helmet():
    b = group(path('M-20,-4 C-22,-28 18,-32 21,-8 L25,3 L20,5 L20,14 Q19,20 12,20 L6,20 L7,34 H-14 L-14,18 C-19,12 -20,4 -20,-4Z', '#ffffff', INK, 1.2) + circle(13, -4, 1.9, INK, 'none', 0), 100, 96, 1.6)
    b += _helmet(100, 96, 1.6, 0, True, True)
    b += line(146, 74, 196, 58, INK, 1.1) + T(202, 62, 'B', 13, INK, 'start', 700) + line(112, 116, 196, 128, INK, 1.1) + T(202, 132, 'A', 13, INK, 'start', 700)
    return svg(236, 156, b)
