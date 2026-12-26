"""통합과학1 Ⅲ-3-02 물질대사와 효소: 그림.

색: 에너지 = 주황 화살표, 물질 = 파랑 화살표, 효소(단백질) = 보라, 합성 = 초록, 분해 = 빨강. 구슬 = 작은 분자, 이어진 구슬 = 큰 분자.
"""
import random

from draw import BLUE, GRAY, INK, MUTED, ORANGE, RED, T, arrow, circle, ellipse, group, line, path, poly, rect, svg
from geo import clip, grad
from lab import bubbles, tube

CARD, CARDLN = '#f7f9fd', '#c9d2e3'
SYN, SYNF = '#2f8a4c', '#eaf6ed'               # 합성
DEC, DECF = '#c0453b', '#fcece9'               # 분해
ENZ, ENZLN = '#cdb9ec', '#7a5aa8'              # 효소
BEAD = ('#cfe0fb', '#3d6fb0')
P1, P1LN = '#9fd3a8', '#2f7a3d'                # 반응물의 두 조각
P2, P2LN = '#f7c98b', '#a8641a'
SKIN, SKINLN = '#f5d3b4', '#a77650'


def _card(x, w, h, y=2, f=CARD, ln=CARDLN):
    return rect(x, y, w, h, f, ln, 8, 1.1)


# ── 첫머리: 소독약과 상처 ─────────────────────────────────
def _dropper(x, y):
    b = path(f'M{x - 17},{y - 24} H{x + 17} V{y + 2} Q{x + 17},{y + 9} {x + 8},{y + 11} L{x + 4},{y + 24} H{x - 4} L{x - 8},{y + 11} Q{x - 17},{y + 9} {x - 17},{y + 2}Z', '#ffffff', '#5b6578', 1.5)
    b += rect(x - 17, y - 18, 34, 15, '#cfe0fb', '#5b6578', 0, 1)
    return b + path(f'M{x},{y + 31} c4,6 5,8 5,10.5 a5,5 0 0 1 -10,0 c0,-2.5 1,-4.5 5,-10.5Z', '#bfdcf5', '#3f7fb8', 1)


def fig_open():
    out = ''
    for k, s in enumerate(('상처가 없는 피부: 거의 변화가 없다', '상처가 난 곳: 흰 거품이 인다')):
        ox = 344 * k
        d, f = grad([(0, '#e9f1fb'), (1, '#ffffff')])
        b = d + rect(ox + 2, 2, 332, 158, f, 'none', 0, 0)
        b += path(f'M{ox - 8},104 C{ox + 90},90 {ox + 250},90 {ox + 344},106 V150 C{ox + 250},160 {ox + 90},160 {ox - 8},150Z', SKIN, SKINLN, 1.4)
        b += _dropper(ox + 168, 28) + T(ox + 194, 28, '과산화 수소수', 12, INK, 'start', 700)
        if k == 0:
            b += ellipse(ox + 168, 116, 36, 8, '#d5e9f8', '#7fb0da', 1.1) + ellipse(ox + 158, 113.5, 10, 2, '#ffffff', 'none', 0)
        else:
            b += ellipse(ox + 168, 122, 50, 15, '#d9665c', '#8f2f28', 1.3)
            for x, y in ((136, 118), (150, 127), (186, 128), (200, 119)):
                b += line(ox + x, y, ox + x + 13, y + 3, '#8f2f28', 1.6)
            rnd = random.Random(4)
            pts = sorted(((rnd.gauss(0, 17), rnd.uniform(-13, 6)) for _ in range(46)), key=lambda p: p[1])
            for x, y in pts:
                r = rnd.uniform(3, 6.4)
                b += circle(round(ox + 168 + x, 1), round(112 + y - max(0, 7 - abs(x) / 3), 1), round(r, 1), '#ffffff', '#9fb4cc', 0.9)
        out += clip(ox + 2, 2, 332, 158, b) + T(ox + 168, 180, s, 13, INK, weight=700)
    return svg(680, 186, out)


# ── 1절: 물질대사 ─────────────────────────────────────────
def _beads(x, y, n, joined, r=7.5, f=BEAD[0], ln=BEAD[1]):
    """구슬 n개의 가운데를 (x, y)에 맞춰 그린다. joined = 이어진 큰 분자"""
    step = 2 * r + (1.5 if joined else 7)
    x0 = x - step * (n - 1) / 2
    b = line(x0, y, x0 + step * (n - 1), y, ln, 3) if joined else ''
    for i in range(n):
        b += circle(round(x0 + i * step, 1), round(y + (0 if joined else (4 if i % 2 else -4)), 1), r, f, ln, 1.3)
    return b


def fig_meta():
    out = ''
    data = (('물질을 합성하는 반응', SYN, SYNF, True, '에너지를 흡수한다', '광합성, 단백질 합성, DNA 합성'),
            ('물질을 분해하는 반응', DEC, DECF, False, '에너지를 방출한다', '세포 호흡, 소화'))
    for k, (t, c, bg, syn, e, ex) in enumerate(data):
        ox = 344 * k
        b = _card(ox + 2, 332, 218, 2, bg) + T(ox + 168, 24, t, 13.5, c, weight=700)
        b += _beads(ox + 76, 51, 4, not syn) + _beads(ox + 260, 51, 4, syn) + arrow(ox + 142, 51, ox + 194, 51, BLUE, 3.2, 10)
        b += T(ox + 76, 76, '작은 분자' if syn else '큰 분자', 12, INK) + T(ox + 260, 76, '큰 분자' if syn else '작은 분자', 12, INK)
        x0, y0, y1 = ox + 42, 91, 185
        b += rect(x0 - 16, y0 - 6, 288, y1 - y0 + 12, '#ffffff', CARDLN, 5, 0.8)
        b += arrow(x0, y1, x0, y0 - 2, INK, 1.3, 7) + arrow(x0, y1, x0 + 262, y1, INK, 1.3, 7) + T(x0 + 7, y0 + 9, '에너지', 11.5, INK, 'start')
        lo, hi = y1 - 18, y0 + 32
        ya, yb = (lo, hi) if syn else (hi, lo)
        b += line(x0 + 24, ya, x0 + 96, ya, INK, 2.6) + line(x0 + 166, yb, x0 + 238, yb, INK, 2.6) + line(x0 + 96, ya, x0 + 166, ya, GRAY, 1, '3 3')
        b += T(x0 + 60, ya - 7, '반응물', 12, INK, weight=700) + T(x0 + 202, yb - 7, '생성물', 12, INK, weight=700)
        b += arrow(x0 + 148, ya, x0 + 148, yb + (2 if syn else -2), ORANGE, 4, 10) + T(x0 + 158, (ya + yb) / 2 + (12 if syn else -4), e, 12, '#b5560f', 'start', 700)
        out += b + T(ox + 168, 210, '예: ' + ex, 12.5, INK)
    return svg(680, 224, out)


def _flame(x, y, s=1.0):
    b = path('M0,0 C-14,-6 -12,-22 -4,-32 C-4,-22 2,-22 4,-30 C14,-18 14,-6 0,0Z', '#ffd27a', '#e0731b', 1.4)
    return group(b + path('M0,-3 C-6,-6 -5,-14 -1,-19 C0,-13 3,-13 4,-17 C8,-10 6,-5 0,-3Z', '#fff1c2', 'none', 0), x, y, s)


def fig_burn():
    out = ''
    for k, (t, s) in enumerate((('연소(포도당을 태울 때)', '높은 온도에서 에너지를 한꺼번에 방출한다'), ('세포 호흡', '체온에서 여러 단계로 에너지를 조금씩 방출한다'))):
        ox = 344 * k
        b = _card(ox + 2, 332, 180) + T(ox + 168, 23, t, 13.5, INK, weight=700)
        x0, y0, y1 = ox + 30, 38, 152
        b += arrow(x0, y1, x0, y0 - 4, INK, 1.3, 7) + arrow(x0, y1, x0 + 286, y1, INK, 1.3, 7) + T(x0 + 7, y0 + 7, '에너지', 11.5, INK, 'start')
        top, bot = y0 + 34, y1 - 28
        b += T(x0 + 12, top - 8, '포도당, 산소', 12, INK, 'start', 700) + T(x0 + 276, bot + 17, '이산화 탄소, 물', 12, INK, 'end', 700)
        if k == 0:
            b += path(f'M{x0 + 10},{top} H{x0 + 98} V{bot} H{x0 + 278}', 'none', INK, 2.6)
            b += arrow(x0 + 106, top + 14, x0 + 176, top - 8, ORANGE, 9, 20) + _flame(x0 + 200, top + 18, 1.25) + T(x0 + 222, top - 2, '빛과 열', 12.5, '#b5560f', 'start', 700)
        else:
            n = 5
            sx, sy = 30, (bot - top) / n
            d = f'M{x0 + 10},{top} H{x0 + 98}'
            for i in range(n):
                x, y = x0 + 98 + sx * i, top + sy * i
                d += f' V{y + sy:.1f} H{x + sx if i < n - 1 else x0 + 278}'
                b += arrow(x + 6, y + sy / 2 + 1, x + 24, y - 7, ORANGE, 2.6, 8)
            b += path(d, 'none', INK, 2.6) + T(x0 + 186, top - 14, '단계마다 효소가 관여한다', 12, ENZLN, 'middle', 700)
        out += b + T(ox + 168, 172, s, 12, INK)
    return svg(680, 186, out)


# ── 2절: 효소와 활성화 에너지 ─────────────────────────────
def _hill(x0, xa, xb, xc, xd, ya, yp, yb):
    """반응물(ya) → 꼭대기(yp) → 생성물(yb) 곡선. xa~xb에서 오르고 xb~xc에서 내린다."""
    m1, m2 = (xa + xb) / 2, (xb + xc) / 2
    return f'M{x0},{ya} H{xa} C{m1:.1f},{ya} {m1:.1f},{yp} {xb},{yp} C{m2:.1f},{yp} {m2:.1f},{yb} {xc},{yb} H{xd}'


def fig_act():
    ax = 214
    b = arrow(34, ax, 34, 10, INK, 1.4, 8) + arrow(34, ax, 440, ax, INK, 1.4, 8) + T(42, 20, '에너지', 12, INK, 'start') + T(438, ax + 17, '반응의 진행', 12, INK, 'end')
    ya, yb, h1, h2 = 142, 182, 36, 98
    b += line(110, ya, 398, ya, GRAY, 1, '4 3') + line(142, h1, 230, h1, GRAY, 1, '4 3')
    b += path(_hill(44, 108, 232, 344, 420, ya, h1, yb), 'none', '#5b6578', 2.6, '7 4') + path(_hill(44, 130, 232, 330, 420, ya, h2, yb), 'none', ENZLN, 3)
    b += T(72, ya + 17, '반응물', 12.5, INK, weight=700) + T(388, yb + 17, '생성물', 12.5, INK, weight=700)
    b += arrow(150, ya, 150, h1 + 1, '#5b6578', 2.4, 9) + arrow(232, ya, 232, h2 + 1, ENZLN, 2.8, 9)
    b += T(142, 74, '활성화 에너지', 12, '#46505f', 'end', 700) + T(142, 90, '(효소가 없을 때)', 12, '#46505f', 'end')
    b += T(304, 66, '활성화 에너지', 12, ENZLN, 'start', 700) + T(304, 82, '(효소가 있을 때)', 12, ENZLN, 'start') + line(300, 76, 236, 118, ENZLN, 1)
    b += arrow(364, ya, 364, yb - 2, ORANGE, 3, 9) + T(372, 166, '방출되는 에너지', 12, '#b5560f', 'start', 700)
    x = 478
    b += _card(x, 200, 230) + T(x + 100, 25, '효소가 바꾸는 것', 12.5, ENZLN, weight=700)
    for y, s in ((50, '활성화 에너지가 작아진다'), (72, '반응이 빨라진다')):
        b += circle(x + 14, y - 4, 2.4, ENZLN, 'none', 0) + T(x + 22, y, s, 12.5, INK, 'start')
    b += line(x + 12, 92, x + 188, 92, CARDLN, 1) + T(x + 100, 116, '효소가 바꾸지 않는 것', 12.5, '#46505f', weight=700)
    for y, s in ((141, '반응물과 생성물의 종류'), (163, '만들어지는 생성물의 양'), (185, '흡수하거나 방출하는'), (202, '에너지의 양')):
        b += (circle(x + 14, y - 4, 2.4, '#46505f', 'none', 0) if y != 202 else '') + T(x + 22, y, s, 12.5, INK, 'start')
    return svg(680, 236, b)


def _egraph(w, h, lv, names=('A', 'B'), ticks=True, c=(INK, INK)):
    """문제용 에너지 그래프. lv = (반응물, 높은 꼭대기, 낮은 꼭대기, 생성물) 값(0~110)"""
    X0, Y0, Y1 = 40 if ticks else 22, h - 24, 12

    def Y(v):
        return round(Y0 - (Y0 - Y1 - 12) * v / 110, 1)
    a, p, q, z = lv
    xe = w - 8
    b = arrow(X0, Y0, X0, 6, INK, 1.3, 7) + arrow(X0, Y0, xe, Y0, INK, 1.3, 7) + T(X0 + 7, 14, '에너지', 11.5, INK, 'start') + T(xe, h - 8, '반응의 진행', 11.5, INK, 'end')
    xm = X0 + (xe - X0) * 0.47
    if ticks:
        for v, xx in ((a, X0 + 30), (p, xm), (q, xm), (z, xe - 30)):
            b += line(X0, Y(v), xx, Y(v), GRAY, 0.9, '3 3') + T(X0 - 6, Y(v) + 4, str(v), 11.5, INK, 'end')
    b += path(_hill(X0 + 6, X0 + 36, xm, xe - 48, xe - 10, Y(a), Y(p), Y(z)), 'none', c[0], 2.2) + path(_hill(X0 + 6, X0 + 48, xm, xe - 56, xe - 10, Y(a), Y(q), Y(z)), 'none', c[1], 2.2, '6 4')
    return b, Y, X0, xm, xe


def fig_ex_act():
    b, Y, X0, xm, xe = _egraph(262, 176, (40, 100, 60, 10))
    b += T(xm + 40, Y(88), 'A', 13, INK, weight=700) + T(xm - 1, Y(60) + 17, 'B', 13, INK, weight=700)
    b += T(X0 + 21, Y(40) + 15, '반응물', 11.5, INK) + T(xe - 26, Y(10) - 7, '생성물', 11.5, INK)
    return svg(262, 178, b)


# ── 3절: 효소의 특성 ──────────────────────────────────────
def _enz(x, y, f=ENZ, ln=ENZLN, s=1.0):
    """효소. (x, y) = 홈의 윗변 가운데"""
    d = 'M-24,0 H-38 Q-54,2 -52,22 Q-50,46 -20,46 Q0,42 20,47 Q52,46 52,22 Q54,2 38,0 H24 V14 H0 V2 L-12,18Z'
    return group(path(d, f, ln, 1.6), x, y, s)


def _left(x, y, f=P1, ln=P1LN, s=1.0):
    return group(path('M-24,-18 H0 V2 L-12,18 L-24,0Z', f, ln, 1.5), x, y, s)


def _right(x, y, f=P2, ln=P2LN, s=1.0):
    return group(path('M0,-18 H24 V14 H0Z', f, ln, 1.5), x, y, s)


def fig_lock():
    b = _card(2, 482, 176) + _card(494, 184, 176, 2, '#fbf6f4', '#e0cfc9')
    xs, y = (84, 243, 402), 98
    b += _enz(xs[0], y) + _left(xs[0], y - 34) + _right(xs[0], y - 34) + arrow(xs[0] + 44, y - 42, xs[0] + 44, y - 12, BLUE, 2.6, 9)
    b += _enz(xs[1], y) + _left(xs[1], y) + _right(xs[1], y)
    b += _enz(xs[2], y) + _left(xs[2] - 22, y - 34) + _right(xs[2] + 18, y - 34)
    b += T(xs[0], y + 35, '효소', 12.5, ENZLN, weight=700) + T(xs[1], y + 35, '효소', 12.5, ENZLN, weight=700) + T(xs[2], y + 35, '효소', 12.5, ENZLN, weight=700)
    b += T(xs[0], y - 60, '반응물', 12, INK, weight=700) + T(xs[2] - 2, y - 60, '생성물', 12, INK, weight=700)
    for a, c in ((xs[0] + 66, xs[1] - 62), (xs[1] + 60, xs[2] - 64)):
        b += arrow(a, y + 18, c, y + 18, MUTED, 2.6, 9)
    for x, s in zip(xs, ('① 반응물이 결합한다', '② 반응이 일어난다', '③ 효소는 그대로 남는다')):
        b += T(x, y + 68, s, 12, INK)
    b += _enz(586, y, s=0.94) + group(path('M-26,-16 Q-26,16 0,16 Q26,16 26,-16Z', '#c3cad6', '#5b6578', 1.5), 586, y - 30)
    b += line(622, y - 48, 638, y - 32, RED, 3.4) + line(638, y - 48, 622, y - 32, RED, 3.4) + T(586, y + 33, '효소', 12.5, ENZLN, weight=700)
    b += T(586, y + 68, '모양이 다르면 결합하지 못한다', 12, INK)
    return svg(680, 182, b)


def _potato(x, y, boiled=False, s=1.0):
    b = poly([(-11, -5), (9, -8), (13, 3), (-6, 8)], '#fbf1c6' if not boiled else '#efe0a0', '#a8842f', 1.3)
    b += path('M-11,-5 L-15,3 L-6,8', '#e9d79a' if not boiled else '#dcc67a', '#a8842f', 1.2)
    return group(b, x, y, s)


def _foam(cx, top, bot, w, seed=3):
    """시험관 속 거품: top~bot 사이를 채운다"""
    rnd, b = random.Random(seed), ''
    for _ in range(150):
        b += circle(round(cx + rnd.uniform(-w / 2, w / 2), 1), round(rnd.uniform(top, bot), 1), round(rnd.uniform(1.8, 4), 1), '#ffffff', '#9fb4cc', 0.8)
    return b


def fig_potato():
    b = ''
    labs = (('A', '과산화 수소수', '거품이 거의 없다'), ('B', '과산화 수소수 + 생감자', '거품이 많이 난다'), ('C', '과산화 수소수 + 삶은 감자', '거품이 거의 없다'))
    for k, (n, s, r) in enumerate(labs):
        x = 2 + 156 * k
        cx = x + 74
        b += _card(x, 148, 200, 2, '#ffffff' if k != 1 else '#fdf6ee', CARDLN if k != 1 else '#e6c9a5')
        b += T(x + 16, 24, n, 14, BLUE, weight=700)
        g = tube(cx, 22, 38, 122, 0.5, '#d8ebfb')
        if k == 1:
            g += clip(cx - 18, 24, 36, 118, _foam(cx, 32, 86, 34) + bubbles(cx - 14, 88, 28, 34, 16, 5), 14, 'none', 0)
        if k:
            g += _potato(cx, 131, k == 2)
        if k == 2:
            g += circle(cx - 6, 112, 1.8, '#fff', '#7da6cf', 0.8) + circle(cx + 8, 104, 1.6, '#fff', '#7da6cf', 0.8)
        b += g + T(cx, 166, s, 11.5, INK) + T(cx, 187, r, 12.5, RED if k == 1 else MUTED, weight=700)
    x = 470
    b += _card(x, 208, 200) + T(x + 104, 24, 'B의 거품에 불씨를 대면', 12.5, INK, weight=700)
    b += tube(x + 78, 84, 38, 74, 0.55, '#d8ebfb') + clip(x + 60, 86, 36, 70, _foam(x + 78, 92, 126, 34, 8), 14, 'none', 0)
    b += line(x + 90, 82, x + 178, 44, '#b98a4a', 5) + _flame(x + 88, 88, 1.15)
    b += T(x + 104, 176, '불씨가 다시 타오른다', 12, INK) + T(x + 104, 193, '거품은 산소이다', 12.5, RED, weight=700)
    return svg(680, 206, b)


def _model(plain2, k=0.64):
    """효소 모형 세 단계(문제용). 가운데 x = 38, 134, 230"""
    kw1, kw2, en = dict(f='#ffffff', ln=INK), dict(f=plain2, ln=INK), dict(f='#b9c1ce', ln=INK)
    b = _left(38, 40, s=k, **kw1) + _right(38, 40, s=k, **kw2) + _enz(38, 74, s=k, **en) + arrow(76, 86, 97, 86, INK, 1.6, 7)
    b += _enz(134, 74, s=k, **en) + _left(134, 74, s=k, **kw1) + _right(134, 74, s=k, **kw2) + arrow(172, 86, 193, 86, INK, 1.6, 7)
    return b + _enz(230, 74, s=k, **en) + _left(218, 40, s=k, **kw1) + _right(240, 40, s=k, **kw2)


def fig_ex_model():
    """예제: 효소 모형. A(반응물)와 B(효소), C(생성물)"""
    b = _model('#d9dde6') + T(64, 40, 'A', 13, INK, weight=700) + T(38, 122, 'B', 13, INK, weight=700) + T(230, 122, 'B', 13, INK, weight=700) + T(229, 20, 'C', 13, INK, weight=700)
    return svg(268, 128, b)


# ── 4절: 이용 ─────────────────────────────────────────────
def _pot(x, y, s=1.0):
    b = path('M-20,-30 C-34,-22 -34,8 -20,18 H20 C34,8 34,-22 20,-30Z', '#8a5a3c', '#5a3822', 1.5) + ellipse(0, -31, 22, 5.5, '#a06a48', '#5a3822', 1.4)
    return group(b + path('M-24,-12 Q0,-5 24,-12', 'none', '#6d4429', 1.4) + ellipse(0, -33, 9, 2.6, '#7a4c30', '#5a3822', 1), x, y, s)


def _cheese(x, y, s=1.0):
    b = poly([(-24, 4), (22, -14), (26, 4)], '#ffe089', '#b98a1a', 1.4) + poly([(-24, 4), (26, 4), (26, 20), (-24, 20)], '#f7cd5c', '#b98a1a', 1.4)
    for cx, cy, r in ((-10, 12, 3.4), (6, 10, 2.6), (17, 14, 3.2)):
        b += circle(cx, cy, r, '#dfae35', '#b98a1a', 0.9)
    return group(b, x, y, s)


def _shirt(x, y, s=1.0):
    b = path('M-12,-22 Q0,-14 12,-22 L30,-12 L22,4 L15,0 V26 H-15 V0 L-22,4 L-30,-12Z', '#ffffff', '#5b6578', 1.6)
    return group(b + ellipse(5, 8, 6, 4.5, '#d8c08a', '#a8874a', 0.9), x, y, s)


def _box(x, y, s=1.0):
    b = rect(-15, -24, 30, 44, '#7fb3e6', '#2f5f96', 3, 1.5) + rect(-15, -10, 30, 15, '#ffffff', '#2f5f96', 0, 1)
    return group(b + T(0, 1.5, '세제', 10, INK, weight=700), x, y, s)


def _pill(x, y, s=1.0):
    b = rect(-14, -14, 28, 34, '#ffffff', '#5b6578', 4, 1.5) + rect(-11, -23, 22, 9, '#e79a4c', '#5b6578', 2, 1.3) + rect(-14, -4, 28, 13, '#fbe3c9', '#5b6578', 0, 1)
    return group(b + T(0, 6, '소화제', 8.5, INK, weight=700), x, y, s)


def _strip(x, y, s=1.0):
    b = rect(-5, -26, 10, 50, '#ffffff', '#5b6578', 1.5, 1.3)
    for i, c in enumerate(('#f4d35e', '#8fc98f', '#7fb3e6')):
        b += rect(-3.6, -23 + i * 9, 7.2, 6.6, c, '#5b6578', 0, 0.8)
    return group(b, x, y, s)


def _water(x, y, s=1.0):
    b = rect(-34, -26, 24, 13, '#aab1bd', '#5b6578', 2, 1.4) + path('M-10,-23 Q8,-22 10,2 H-2 Q-3,-12 -10,-15Z', '#a9cdea', '#4f86b5', 1.2)
    b += path('M-34,6 Q-24,1 -14,6 T6,6 T26,6 T36,6 V22 H-34Z', '#8cc0ec', '#4f86b5', 1.3)
    for cx, cy, a in ((-20, 15, 20), (4, 14, -25), (22, 16, 10)):
        b += ellipse(cx, cy, 5.4, 2.6, '#b7e0a8', '#3f7a35', 1, a)
    return group(b, x, y, s)


def fig_uses():
    b = ''
    items = (('식품', '된장, 치즈, 식혜', '미생물과 엿기름의 효소가', '단백질과 녹말을 분해한다'), ('생활용품', '효소 세제', '단백질이나 지방 성분의', '때를 분해한다'),
             ('의약품', '소화제, 소변 검사지', '음식물을 분해하고, 소변의', '포도당을 확인한다'), ('환경', '하수 처리', '미생물의 효소가 오염', '물질을 분해한다'))
    for k, (t, e, s1, s2) in enumerate(items):
        x = 2 + 171 * k
        cx = x + 81.5
        b += _card(x, 163, 158) + T(cx, 21, t, 13.5, BLUE, weight=700)
        b += (_pot(cx - 34, 70, 0.95) + _cheese(cx + 34, 70, 0.95), _box(cx - 34, 66) + _shirt(cx + 26, 64), _pill(cx - 26, 66, 1.05) + _strip(cx + 28, 66), _water(cx, 66, 1.15))[k]
        b += T(cx, 113, e, 12.5, INK, weight=700) + T(cx, 131, s1, 11.5, INK) + T(cx, 147, s2, 11.5, INK)
    return svg(680, 164, b)


# ── 마무리 문제 ───────────────────────────────────────────
def fig_q_meta():
    kw = dict(f='#ffffff', ln=INK, r=6.4)
    b = T(14, 30, '(가)', 12.5, INK, weight=700) + _beads(78, 26, 4, False, **kw) + arrow(132, 26, 162, 26, INK, 1.8, 8) + _beads(210, 26, 4, True, **kw)
    b += T(14, 84, '(나)', 12.5, INK, weight=700) + _beads(78, 80, 4, True, **kw) + arrow(132, 80, 162, 80, INK, 1.8, 8) + _beads(212, 80, 4, False, **kw)
    return svg(258, 102, b)


def fig_q_act():
    b, Y, X0, xm, xe = _egraph(262, 170, (42, 100, 66, 14), ticks=False)
    b += line(X0 + 36, Y(42), xe - 6, Y(42), GRAY, 0.9, '3 3') + line(xm - 40, Y(100), xm, Y(100), GRAY, 0.9, '3 3')
    b += arrow(xm - 30, Y(42), xm - 30, Y(100) + 1, INK, 1.5, 7) + T(xm - 36, Y(80), '㉠', 13, INK, 'end', 700)
    b += arrow(xm, Y(42), xm, Y(66) + 1, INK, 1.5, 7) + T(xm - 5, Y(51), '㉡', 13, INK, 'end', 700)
    b += arrow(xe - 22, Y(42), xe - 22, Y(14) - 1, INK, 1.5, 7) + T(xe - 16, Y(26), '㉢', 13, INK, 'start', 700)
    b += T(xm + 36, Y(90), 'A', 13, INK, weight=700) + T(xm + 14, Y(47), 'B', 13, INK, weight=700)
    return svg(268, 172, b)


def fig_q_rate():
    X0, Y0, w = 26, 126, 226
    b = arrow(X0, Y0, X0, 6, INK, 1.3, 7) + arrow(X0, Y0, X0 + w, Y0, INK, 1.3, 7) + T(X0 + 7, 14, '생성물의 양', 11.5, INK, 'start') + T(X0 + w, Y0 + 16, '시간', 11.5, INK, 'end') + T(X0 - 5, Y0 + 14, '0', 11.5, INK, 'end')
    top = 34
    pa = [(X0 + t, Y0 - (Y0 - top) * min(1, 1 - (1 - min(t, 60) / 60) ** 2)) for t in range(0, 201, 5)]
    pb = [(X0 + t, Y0 - (Y0 - top) * min(1, 1 - (1 - min(t, 160) / 160) ** 2)) for t in range(0, 201, 5)]
    for p, dash in ((pa, None), (pb, '6 4')):
        b += path('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in p), 'none', INK, 2.2, dash)
    b += T(X0 + 28, 50, 'A', 13, INK, weight=700) + T(X0 + 84, 72, 'B', 13, INK, weight=700)
    return svg(262, 146, b)


def fig_q_model():
    return svg(268, 126, _model('#ffffff') + T(64, 40, 'A', 13, INK, weight=700) + T(38, 122, 'B', 13, INK, weight=700))
