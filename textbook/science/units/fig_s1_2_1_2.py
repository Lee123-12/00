"""통합과학1 Ⅱ-1-02 지구와 생명체를 이루는 원소의 형성 그림

그림 약속: 우주 공간은 남색 바탕, 별은 노랑(중심으로 갈수록 무거운 원소 = 진한 색), 양성자 빨강, 중성자 회색.
"""
import math
import random

from draw import *  # noqa: F401,F403
from draw import _gid
from astro import he_nucleus, neutron, proton, scatter
from icons import NAVY, earth, person, ring, stars, sun

CARD_LN = '#c9d2e3'
GOLD = '#e59a1a'
SPACE = '#1b2550'
# 별 내부의 원소 껍질 색 (바깥 → 중심)
SH = {'수소': '#fff0b8', '헬륨': '#ffdf8a', '탄소, 산소': '#fbbf6b', '산소, 네온, 마그네슘': '#f29b57', '규소, 황': '#d9704a', '철': '#8f3d3a'}


def _next(x, y, color=GRAY):
    return poly([(x, y - 6.5), (x + 9.5, y), (x, y + 6.5)], color)


def _burst(cx, cy, r, n=14, c1='#ffe28a', c2='#f08a3c', inner=0.58, core=True):
    """폭발"""
    pts = []
    for k in range(2 * n):
        a = math.pi * k / n
        q = r if k % 2 == 0 else r * 0.52
        pts.append((cx + q * math.cos(a), cy + q * math.sin(a)))
    pts2 = [(cx + (x - cx) * inner, cy + (y - cy) * inner) for x, y in pts]
    return poly(pts, c2, '#c9562a', 1) + poly(pts2, c1, 'none', 0) + (circle(cx, cy, r * 0.2, '#ffffff', 'none', 0) if core else '')


def _nebula(cx, cy, r, seed=1, color='#8f7bd0'):
    """성운: 가스와 먼지 구름"""
    rnd = random.Random(seed)
    b = ''
    for k in range(9):
        a, q = rnd.uniform(0, 6.283), r * 0.5 * math.sqrt(rnd.random())
        b += ellipse(cx + q * math.cos(a), cy + q * 0.75 * math.sin(a), r * rnd.uniform(0.45, 0.7), r * rnd.uniform(0.3, 0.5), color if k % 3 else '#d08fb0', 'none', 0, round(rnd.uniform(0, 90)), extra=' fill-opacity="0.33"')
    for _ in range(int(r * 1.3)):
        a, q = rnd.uniform(0, 6.283), r * 0.95 * math.sqrt(rnd.random())
        b += circle(cx + q * math.cos(a), cy + q * 0.75 * math.sin(a), 1.1, '#ffffff', 'none', 0)
    return b


def fig_open():
    """사람의 몸을 이루는 원소와 만들어진 곳"""
    b = rect(3, 2, 150, 194, '#f5f7fb', CARD_LN, 8, 1.2) + person(78, 168, 148, '#8fa3c7') + T(78, 189, '사람의 몸(질량비)', 11, MUTED, weight=700)
    rows = [('수소 10 %', '우주 초기', '빅뱅 이후 약 38만 년 안에'), ('산소 65 %, 탄소 18 %, 질소 3 %', '별', '중심부의 핵융합으로'), ('철(매우 적음)', '질량이 매우 큰 별', '중심부의 핵융합으로'), ('아이오딘(매우 적음)', '초신성 폭발', '별이 폭발할 때')]
    for i, (e, w, h) in enumerate(rows):
        y = 2 + 49 * i
        c = y + 23.5
        b += rect(196, y, 212, 47, '#fff', CARD_LN, 7, 1.2) + T(302, c + 4.5, e, 12, INK, weight=700)
        px, py = ((86, 36), (84, 72), (84, 98), (90, 132))[i]
        b += line(px, py, 196, c, GRAY, 1.1) + circle(px, py, 2.8, '#ffffff', INK, 1.2)
        b += arrow(462, c, 414, c, BLUE, 2.2, 9)
        b += rect(468, y, 209, 47, '#eef3ff', '#b9cbf3', 7, 1.2)
        if i == 0:
            body = rect(-20, -20, 40, 40, SPACE, 'none', 0, 0) + _burst(0, 0, 15)
        elif i == 1:
            body = rect(-20, -20, 40, 40, SPACE, 'none', 0, 0) + circle(0, 0, 11, '#ffd25e', '#fff0b8', 2)
        elif i == 2:
            body = rect(-20, -20, 40, 40, SPACE, 'none', 0, 0) + ''.join(circle(0, 0, r, c2, 'none', 0) for r, c2 in ((17, '#ffdf8a'), (12.5, '#f29b57'), (8.5, '#d9704a'), (4.5, '#8f3d3a')))
        else:
            body = rect(-20, -20, 40, 40, SPACE, 'none', 0, 0) + _burst(0, 0, 18, 11, '#cfe0ff', '#6f8ee0')
        b += ring(492, c, 18, body, SPACE, '#b9cbf3') + T(518, c - 3, w, 12, BLUE, 'start', 700) + T(518, c + 14, h, 10.5, INK, 'start')
    return svg(680, 198, b)


def fig_birth():
    """성운에서 별이 태어나는 과정"""
    b, cw = '', 214
    data = [('성운', '가스와 먼지가 모인 구름'), ('중력으로 수축', '모일수록 중심부가 뜨거워진다'), ('별의 탄생', '중심부가 1000만 K을 넘는다')]
    for i, (n, s) in enumerate(data):
        x = 3 + 230 * i
        c = x + cw / 2
        b += rect(x, 2, cw, 120, SPACE, SPACE, 8, 1) + stars(x + 6, 6, cw - 12, 106, 16, 3 + i)
        if i == 0:
            b += _nebula(c, 60, 56, 4)
        elif i == 1:
            b += _nebula(c, 60, 36, 9) + circle(c, 60, 13, '#f29b57', '#ffd25e', 1.5)
            for a in range(0, 360, 60):
                r = math.radians(a + 20)
                b += arrow(c + 62 * math.cos(r), 60 + 50 * math.sin(r), c + 34 * math.cos(r), 60 + 28 * math.sin(r), '#ffffff', 1.8, 7)
        else:
            b += circle(c, 60, 38, '#ffd25e', 'none', 0, None).replace('/>', ' fill-opacity="0.3"/>') + circle(c, 60, 27, '#ffd25e', '#fff0b8', 2) + circle(c, 60, 10, '#fff7dc', '#f0a92e', 1.2)
            b += line(c + 6, 53, c + 34, 25, '#ffffff', 1) + T(c + 36, 21, '수소 핵융합', 11, '#ffffff', 'start', 700)
        b += T(c, 142, n, 13, INK, weight=700) + T(c, 160, s, 11.5, MUTED)
        if i < 2:
            b += _next(x + cw + 3.5, 62)
    return svg(680, 166, b)


def fig_fusion():
    """수소 핵융합"""
    b = rect(3, 2, 674, 104, '#fbfcfe', CARD_LN, 8, 1.2)
    for dx, dy in ((0, 0), (44, -12), (8, 38), (52, 32)):
        b += proton(66 + dx, 38 + dy, 13)
    b += T(196, 48, '수소 원자핵 4개', 13, '#a83a34', weight=700) + T(196, 67, '가벼운 원자핵', 11.5, MUTED)
    b += arrow(268, 54, 366, 54, GRAY, 2.6, 12) + T(316, 42, '핵융합', 13, INK, weight=700) + T(316, 76, '1000만 K 이상', 11.5, MUTED)
    b += he_nucleus(408, 54, 14) + T(488, 48, '헬륨 원자핵 1개', 13, INK, weight=700) + T(488, 67, '더 무거운 원자핵', 11.5, MUTED)
    b += T(560, 59, '+', 17, INK, weight=700) + _burst(612, 54, 42, 14, '#fff3c4', '#f4a04c', 0.8, False) + T(612, 58.5, '에너지', 12.5, '#7a2f12', weight=700)
    return svg(680, 108, b)


def _half(cx, base, layers):
    """별의 단면(위쪽 반원). layers = [(반지름, 색)] 바깥부터"""
    b = ''
    for r, c in layers:
        b += path(f'M{cx - r},{base} A{r},{r} 0 0 1 {cx + r},{base} Z', c, '#a8622c', 1)
    return b


def fig_shells():
    """질량에 따른 별의 내부 구조"""
    b = rect(3, 2, 300, 216, '#fff', CARD_LN, 8, 1.3) + rect(313, 2, 364, 216, '#fff', CARD_LN, 8, 1.3)
    b += T(153, 22, '질량이 태양과 비슷한 별', 13, INK, weight=700) + T(495, 22, '질량이 태양의 약 10배 이상인 별', 13, INK, weight=700)
    base = 186
    b += _half(120, base, [(92, SH['수소']), (60, SH['헬륨']), (28, SH['탄소, 산소'])])
    for r, n, y in ((80, '수소', 92), (46, '헬륨', 126), (16, '탄소, 산소', 160)):
        a = math.radians(-34 if r > 60 else -30 if r > 20 else -20)
        px, py = 120 + r * math.cos(a), base + r * math.sin(a)
        b += line(px, py, 222, y - 4, GRAY, 1) + circle(px, py, 2.2, INK, 'none', 0) + T(226, y, n, 12, INK, 'start', 700)
    b += T(153, 207, '탄소와 산소까지 만들어진다', 12, BLUE, weight=700)
    b += _half(440, base, [(118, SH['수소']), (96, SH['헬륨']), (76, SH['탄소, 산소']), (57, SH['산소, 네온, 마그네슘']), (38, SH['규소, 황']), (19, SH['철'])])
    for r, n, y in ((107, '수소', 62), (86, '헬륨', 86), (66, '탄소, 산소', 110), (47, '산소, 네온, 마그네슘', 134), (28, '규소, 황', 158), (10, '철', 181)):
        a = math.radians({107: -52, 86: -46, 66: -42, 47: -36, 28: -28, 10: -20}[r])
        px, py = 440 + r * math.cos(a), base + r * math.sin(a)
        b += line(px, py, 566, y - 4, GRAY, 1) + circle(px, py, 2.2, INK if r > 20 else '#fff', 'none', 0) + T(570, y, n, 10.6 if len(n) > 8 else 12, RED if n == '철' else INK, 'start', 700)
    b += T(495, 207, '중심에서 철까지 만들어진다', 12, RED, weight=700)
    return svg(680, 220, b)


def fig_life():
    """별의 일생과 원소의 방출"""
    b = rect(3, 2, 674, 196, SPACE, SPACE, 8, 1)
    for x, y, w, h, n, sd in ((8, 6, 130, 40, 8, 3), (8, 164, 120, 28, 6, 4), (8, 96, 660, 18, 26, 5), (640, 8, 34, 180, 9, 6), (210, 8, 60, 24, 3, 7), (345, 8, 50, 26, 3, 8)):
        b += stars(x, y, w, h, n, sd)
    b += _nebula(62, 100, 46, 4) + T(62, 156, '성운', 12, '#ffffff', weight=700)
    W = '#ffffff'

    def ar(x1, y1, x2, y2):
        return arrow(x1, y1, x2, y2, '#aab8dc', 2, 9)
    # 위: 태양과 비슷한 별
    b += ar(106, 82, 142, 58) + circle(176, 48, 14, '#ffd25e', '#fff0b8', 1.5) + T(176, 88, '태양과 비슷한 별', 11.5, W, weight=700)
    b += ar(214, 48, 268, 48) + circle(306, 46, 25, '#ee7f4c', '#ffc59a', 1.5) + T(306, 88, '크게 부푼 별', 11.5, W, weight=700)
    b += ar(344, 48, 400, 48) + circle(444, 42, 28, 'none', '#8fd0c8', 9, None).replace('stroke-width', 'stroke-opacity="0.55" stroke-width') + circle(444, 42, 18, 'none', '#d08fb0', 6).replace('stroke-width', 'stroke-opacity="0.5" stroke-width') + circle(444, 42, 5, '#ffffff', 'none', 0)
    b += T(444, 90, '가스가 퍼져 나간다', 11.5, W, weight=700)
    b += T(498, 42, '탄소, 산소 등을', 12, '#ffe08a', 'start', 700) + T(498, 59, '우주로 내보낸다', 12, '#ffe08a', 'start', 700)
    # 아래: 질량이 큰 별
    b += ar(106, 118, 138, 138) + circle(176, 142, 22, '#a9c4ff', '#e4ecff', 1.5) + T(176, 184, '질량이 매우 큰 별', 11.5, W, weight=700)
    b += ar(214, 142, 254, 142) + circle(306, 140, 32, '#d8513c', '#ff9d80', 1.5) + ''.join(circle(306, 140, r, c, 'none', 0) for r, c in ((15, '#f29b57'), (9.5, '#d9704a'), (5, '#8f3d3a'))) + T(306, 187, '중심에 철이 생긴다', 11.5, W, weight=700)
    b += ar(350, 142, 392, 142) + _burst(444, 138, 40, 15, '#ffffff', '#6f8ee0') + T(444, 190, '초신성 폭발', 11.5, W, weight=700)
    b += T(498, 130, '철보다 무거운 원소도', 12, '#ffe08a', 'start', 700) + T(498, 147, '만들어져 함께 퍼진다', 12, '#ffe08a', 'start', 700)
    return svg(680, 200, b)


def _disk(cx, cy, r, tilt=0.3):
    b = ''
    for q, c, o in ((1.0, '#8f7bd0', 0.35), (0.78, '#b48bc0', 0.45), (0.55, '#e0a07a', 0.6), (0.34, '#ffc56a', 0.8)):
        b += ellipse(cx, cy, r * q, r * q * tilt, c, 'none', 0, extra=f' fill-opacity="{o}"')
    return b


def fig_solar():
    """태양계의 형성 과정"""
    b, cw = '', 157
    data = [('① 성운의 수축', '회전하며 모인다'), ('② 원반의 형성', '중심에 원시 태양이 생긴다'), ('③ 미행성체의 형성', '먼지가 뭉쳐 덩어리가 된다'), ('④ 행성의 탄생', '미행성체가 충돌하며 커진다')]
    for i, (n, s) in enumerate(data):
        x = 3 + 172 * i
        c = x + cw / 2
        b += rect(x, 2, cw, 104, SPACE, SPACE, 8, 1) + stars(x + 5, 6, cw - 10, 94, 14, 20 + i)
        if i == 0:
            b += _nebula(c, 54, 46, 7) + arc_arrow(c, 54, 36, 200, 320, '#ffffff', 1.8, 8) + arc_arrow(c, 54, 36, 20, 140, '#ffffff', 1.8, 8)
        elif i == 1:
            b += _disk(c, 54, 68) + circle(c, 54, 13, '#ffd25e', '#fff0b8', 1.4)
        elif i == 2:
            b += _disk(c, 54, 68).replace('fill-opacity="0.8"', 'fill-opacity="0.3"').replace('fill-opacity="0.6"', 'fill-opacity="0.25"') + circle(c, 54, 12, '#ffd25e', '#fff0b8', 1.4)
            rnd = random.Random(8)
            for k in range(38):
                a, q, r = rnd.uniform(0, 6.283), rnd.uniform(30, 66), rnd.uniform(1.4, 2.8)
                if math.hypot(q * math.cos(a), q * 0.3 * math.sin(a)) > 17:
                    b += circle(c + q * math.cos(a), 54 + q * 0.3 * math.sin(a), r, '#d9c3a3', '#8a6a4a', 0.5)
        else:
            for q in (22, 32, 42, 52, 66):
                b += ellipse(c, 54, q, q * 0.3, 'none', '#8aa0d8', 0.8)
            b += circle(c, 54, 11, '#ffd25e', '#fff0b8', 1.4)
            for q, a, r, col in ((22, 40, 2.6, '#c9b8a6'), (32, 200, 3.6, '#e8c98a'), (42, 330, 3.8, '#6fa9e6'), (52, 120, 3.2, '#d8704a'), (66, 20, 7.5, '#e0b48a')):
                ar = math.radians(a)
                b += circle(c + q * math.cos(ar), 54 + q * 0.3 * math.sin(ar), r, col, '#ffffff', 0.6)
        b += T(c, 125, n, 12.5, INK, weight=700) + T(c, 142, s, 11, MUTED)
        if i < 3:
            b += _next(x + cw + 2.8, 54)
    return svg(680, 148, b)


def _cut(cx, cy, r, layers, a0=-60, a1=60):
    """지구 단면 조각: layers = [(비율, 색)] 바깥부터"""
    b = ''
    for q, c in layers:
        p, s = math.radians(a0), math.radians(a1)
        R = r * q
        b += path(f'M{cx},{cy} L{cx + R * math.cos(p):.1f},{cy + R * math.sin(p):.1f} A{R:.1f},{R:.1f} 0 0 1 {cx + R * math.cos(s):.1f},{cy + R * math.sin(s):.1f}Z', c, 'none', 0)
    return b


def fig_earth():
    """지구의 형성 과정"""
    b, cw = '', 124
    data = [('미행성체 충돌', '지구가 점점 커진다'), ('마그마 바다', '충돌의 열로 녹는다'), ('핵과 맨틀 분리', '무거운 철이 가라앉는다'), ('지각과 바다', '식으며 지각이 생긴다'), ('생명체의 탄생', '바다에서 태어난다')]
    for i, (n, s) in enumerate(data):
        x = 3 + 137.5 * i
        c = x + cw / 2
        b += rect(x, 2, cw, 100, SPACE, SPACE, 8, 1) + stars(x + 4, 6, cw - 8, 92, 9, 40 + i)
        cy, r = 52, 31
        if i == 0:
            b += circle(c, cy, 24, '#a8866a', '#6b4a36', 1.3) + ''.join(circle(c + dx, cy + dy, q, '#8a6a50', 'none', 0) for dx, dy, q in ((-8, -6, 5), (9, 4, 6), (-4, 11, 4)))
            for px, py, tx, ty in ((-48, -34, -27, -20), (46, -36, 25, -20), (-50, 28, -28, 15), (50, 26, 28, 13)):
                b += circle(c + px, cy + py, 5, '#c9ab8a', '#6b4a36', 0.8) + arrow(c + px * 0.86, cy + py * 0.86, c + tx, cy + ty, '#ffffff', 1.4, 6)
        elif i == 1:
            b += circle(c, cy, r, '#e2572c', '#ffb23a', 2) + ''.join(ellipse(c + dx, cy + dy, a, d, '#ffb23a', 'none', 0) for dx, dy, a, d in ((-12, -10, 9, 4), (10, 2, 11, 4), (-8, 15, 9, 3.4), (14, -16, 6, 2.6), (12, 19, 6, 2.4)))
        elif i == 2:
            b += circle(c, cy, r, '#e2572c', '#ffb23a', 1.6) + circle(c, cy, r * 0.5, '#8a8f9c', '#5b6578', 1.2) + T(c, cy + 4, '핵', 11, '#ffffff', weight=700) + T(c, cy - 20, '맨틀', 9.5, '#ffffff', weight=700)
            for a in (0, 90, 180):
                q = math.radians(a)
                b += arrow(c + 28 * math.cos(q), cy + 28 * math.sin(q), c + 17 * math.cos(q), cy + 17 * math.sin(q), '#ffffff', 1.4, 5.5)
        elif i == 3:
            b += circle(c, cy, r, '#6fa9e6', '#8a6a4a', 2.4) + _cut(c, cy, r, [(1.0, '#8a6a4a'), (0.93, '#ee9a5c'), (0.5, '#8a8f9c')], -55, 55) + path(f'M{c - 24},{cy - 8} q8,-12 20,-8 q-2,10 -20,8Z', '#a8866a', 'none', 0)
        else:
            b += earth(c, cy, r)
        b += T(c, 121, n, 12, INK, weight=700) + T(c, 138, s, 10.4, MUTED)
        if i < 4:
            b += _next(x + cw + 2.2, 52)
    return svg(680, 144, b)


COL = {'수소': '#dbe6fb', '헬륨': '#fde3c8', '산소': '#f7cdc6', '탄소': '#c9ced8', '질소': '#cfe0c4', '철': '#d9b99b', '규소': '#efe0a8', '마그네슘': '#d9cdec', '나머지': '#eef0f4'}
BARS = [('우주', [('수소', 74), ('헬륨', 24), ('나머지', 2)]), ('지구', [('철', 32), ('산소', 30), ('규소', 15), ('마그네슘', 14), ('나머지', 9)]), ('사람', [('산소', 65), ('탄소', 18), ('수소', 10), ('질소', 3), ('나머지', 4)])]


def fig_bars():
    """우주, 지구, 사람을 이루는 원소의 질량비"""
    x0, W = 66, 604
    b = ''
    for i, (n, parts) in enumerate(BARS):
        y = 4 + 50 * i
        b += T(34, y + 25, n, 13.5, INK, weight=700)
        x = x0
        for e, v in parts:
            w = W * v / 100
            b += rect(f'{x:.1f}', y, f'{w:.1f}', 40, COL[e], '#6b7385', 0, 1)
            if w > 70:
                b += T(x + w / 2, y + 25, f'{e} {v} %', 12.5, INK, weight=700)
            elif w > 40:
                b += T(x + w / 2, y + 18, e, 11, INK, weight=700) + T(x + w / 2, y + 33, f'{v} %', 11, INK)
            elif e == '질소':
                b += T(x + w / 2, y + 18, '질', 9.5, INK, weight=700) + T(x + w / 2, y + 30, '소', 9.5, INK, weight=700)
            x += w
    return svg(680, 148, b)


# ── 예제와 문제 ───────────────────────────────────────────
def fig_ex_star():
    """예제 2: 질량이 다른 두 별의 내부 구조"""
    b = ''
    base = 112
    g = ['#ffffff', '#e6e9ef', '#ccd2dc', '#aeb6c4', '#8a94a6', '#4b5568']
    b += _half(58, base, [(54, g[0]), (37, g[1]), (18, g[3])]).replace('#a8622c', INK) + T(58, 134, '별 (가)', 12, INK, weight=700)
    b += T(58, 71, '수소', 10) + T(58, 89, '헬륨', 10) + T(58, 107, 'A', 12, INK, weight=700)
    b += _half(198, base, [(81, g[0]), (66, g[1]), (52, g[2]), (39, g[3]), (27, g[4]), (15, g[5])]).replace('#a8622c', INK) + T(198, 134, '별 (나)', 12, INK, weight=700)
    b += T(198, 42, '수소', 9.5) + T(198, 57, '헬륨', 9.5) + T(198, 108, 'B', 11, '#ffffff', weight=700)
    return svg(282, 142, b)


def fig_q_star():
    """마무리 1: 별의 내부 구조 (중심부의 핵융합이 끝난 별)"""
    base, cx = 122, 112
    g = ['#ffffff', '#e6e9ef', '#ccd2dc', '#aeb6c4', '#8a94a6', '#4b5568']
    b = _half(cx, base, [(106, g[0]), (87, g[1]), (69, g[2]), (52, g[3]), (35, g[4]), (18, g[5])]).replace('#a8622c', INK)
    for r, n, y in ((97, '수소', 26), (78, '헬륨', 46), (60, '탄소, 산소', 66), (43, '산소, 네온 등', 86), (26, 'X, 황', 106), (9, 'Y', 125)):
        a = math.radians({97: -46, 78: -42, 60: -38, 43: -34, 26: -26, 9: -14}[r])
        px, py = cx + r * math.cos(a), base + r * math.sin(a)
        b += line(px, py, 224, y - 4, GRAY, 1) + circle(px, py, 1.9, INK if r > 20 else '#fff', 'none', 0) + T(228, y, n, 11, INK, 'start', 700 if n[0] in 'XY' else 400)
    return svg(302, 134, b)


def fig_q_fusion():
    """마무리 2: 별의 중심부에서 일어나는 반응"""
    b = ''
    for dx, dy in ((0, 0), (34, -8), (6, 32), (40, 26)):
        b += proton(26 + dx, 34 + dy, 11, True, True)
    b += arrow(92, 46, 148, 46, INK, 1.6, 8) + he_nucleus(184, 46, 12, True, True) + T(221, 51, '+', 14, INK, weight=700) + rect(236, 32, 54, 28, '#fff', INK, 3, 1.1) + T(263, 51, '(가)', 12, INK, weight=700)
    b += T(46, 92, '수소 원자핵', 11, INK) + T(184, 92, 'X 원자핵', 11, INK)
    return svg(296, 100, b)


def fig_q_solar():
    """마무리 6: 태양계가 만들어지는 과정 (순서 없이)"""
    b, cw = '', 206
    for i, t in enumerate(('(가)', '(나)', '(다)')):
        x = 12 + 224 * i
        c = x + cw / 2
        b += rect(x, 2, cw, 72, '#ffffff', INK, 3, 1.2) + T(c, 91, t, 12, INK, weight=700)
        if i == 0:
            b += ellipse(c, 38, 82, 23, '#eef0f4', '#6b7385', 1) + ellipse(c, 38, 50, 13, '#dfe2e8', 'none', 0) + circle(c, 38, 11, '#ffffff', INK, 1.3)
            for (px, py) in scatter(26, c - 78, 18, 156, 40, 9, 5, [(c, 38, 18)]):
                if ((px - c) / 80) ** 2 + ((py - 38) / 21) ** 2 < 1:
                    b += circle(px, py, 2.2, '#5b6578', 'none', 0)
        elif i == 1:
            rnd = random.Random(6)
            for _ in range(90):
                a, q = rnd.uniform(0, 6.283), math.sqrt(rnd.random())
                b += circle(c + 74 * q * math.cos(a), 38 + 30 * q * math.sin(a), 1.3, '#5b6578', 'none', 0)
            b += arc_arrow(c, 38, 24, 200, 330, INK, 1.4, 7) + arc_arrow(c, 38, 24, 20, 150, INK, 1.4, 7)
        else:
            for q in (26, 42, 58, 84):
                b += ellipse(c, 38, q, q * 0.34, 'none', '#6b7385', 0.9)
            b += circle(c, 38, 10, '#ffffff', INK, 1.3)
            for q, a, r in ((26, 30, 3), (42, 200, 4), (58, 330, 4), (84, 160, 8)):
                b += circle(c + q * math.cos(math.radians(a)), 38 + q * 0.34 * math.sin(math.radians(a)), r, '#aeb6c4', INK, 1)
    return svg(680, 96, b)


def fig_q_bars():
    """마무리 5: 지구와 사람의 원소 질량비 (이름을 가림)"""
    x0, W = 30, 236
    b = ''
    g = {'A': '#ffffff', 'B': '#d5dae3', 'C': '#eef0f4', '규소': '#ffffff', '마그네슘': '#eef0f4', '수소': '#ffffff'}
    for i, (n, parts) in enumerate((('(가)', [('A', 32), ('B', 30), ('규소', 15), ('마그네슘', 14), ('기타', 9)]), ('(나)', [('B', 65), ('C', 18), ('수소', 10), ('기타', 7)]))):
        y = 6 + 62 * i
        b += T(14, y + 26, n, 12, INK, weight=700)
        x = x0
        for e, v in parts:
            w = W * v / 100
            b += rect(f'{x:.1f}', y, f'{w:.1f}', 42, g.get(e, '#ffffff'), INK, 0, 1)
            if e in 'ABC':
                b += T(x + w / 2, y + 19, e, 13, INK, weight=700) + T(x + w / 2, y + 35, f'{v} %', 11)
            elif e == '마그네슘':
                b += T(x + w / 2, y + 15, '마그', 9.5) + T(x + w / 2, y + 26, '네슘', 9.5) + T(x + w / 2, y + 38, f'{v}', 10)
            else:
                b += T(x + w / 2, y + 19, e, 10 if w > 22 else 8.2) + T(x + w / 2, y + 35, f'{v}', 10)
            x += w
    return svg(268, 114, b)
