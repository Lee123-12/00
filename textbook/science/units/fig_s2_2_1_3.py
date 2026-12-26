"""통합과학2 Ⅱ-1-03 환경 변화가 생태계에 미치는 영향 그림. 색 약속: 자연재해 회청(NAT), 인간의 활동 적갈(MAN), 회복과 보전 초록(CARE)"""
import math
import random
import re

from draw import BLUE, GRAY, GREEN, INK, MUTED, ORANGE, RED, T, Graph, arrow, circle, ellipse, group, line, mix, path, poly, rect, svg
from eco import deer, hawk, tall_grass
from geo import bird, broadleaf, clip, cloud, conifer, fish, rain, volcano, waves
from icons import bulb, sun, thermometer
from units.fig_s2_1_2_3 import _smooth
from units.fig_s2_2_1_1 import CARD_L, SKY, SOIL, WATER, heron, reed

NAT, MAN, CARE = '#4a6a94', '#a8452f', '#2f7d3a'
SEA, KELP = '#a9d3ee', '#7c8a2f'


# ── 작은 그림 ─────────────────────────────────────────────
def wolf(x, y, s=1.0, left=False, f='#a3a9b2', d='#474d57'):
    """늑대 (폭 약 64, 높이 약 44). (x, y) = 발밑"""
    b = ''.join(path(q, f, d, 1) for q in ('M-19,-18 L-21,-9 L-18,0 H-13 L-15,-9 L-11,-17Z', 'M9,-17 L9,0 H14 L15,-17Z'))
    b += path('M-20,-27 C-28,-25 -33,-16 -32,-7 C-27,-9 -22,-14 -17,-20Z', mix(f, d, 0.25), d, 1)
    b += path('M-22,-27 C-14,-31 2,-29 10,-32 C13,-36 14,-41 16,-46 L20,-41 L25,-45 L27,-38 L38,-32 C38,-29 35,-28 31,-28 L25,-27 C22,-22 19,-14 12,-13 C2,-12 -8,-14 -15,-14 C-22,-15 -25,-22 -22,-27Z', f, d, 1.1)
    b += path('M27,-28 C22,-24 19,-16 12,-13.6 C4,-12.8 -4,-13.6 -10,-14 C0,-18 12,-18 20,-28Z', '#e4e7ec', 'none', 0) + circle(26.6, -36, 1.2, INK, 'none', 0) + circle(37.4, -31.4, 1.3, INK, 'none', 0)
    b += ''.join(path(q, mix(f, '#ffffff', 0.12), d, 1) for q in ('M-12,-17 L-13,-8 L-10,0 H-5 L-7,-9 L-3,-16Z', 'M15,-18 L16,0 H21 L20,-19Z'))
    return group(f'<g transform="scale(-1 1)">{b}</g>' if left else b, x, y, s)


def elk(x, y, s=1.0, left=False):
    """엘크(큰 사슴): 등에 흰 점이 없다"""
    return re.sub(r'<circle[^>]*#f3e3cc[^>]*/>', '', deer(x, y, s, left, '#b07a4a'))


def beaver(x, y, s=1.0, left=False):
    """비버 (폭 약 48, 높이 약 22)"""
    f, d = '#8a5f3c', '#4a2f1a'
    b = path('M-14,-5 C-22,-10 -32,-9 -34,-4 C-32,1 -22,1 -14,-2Z', '#5b4433', d, 1) + path('M-31,-7 l8,7 M-26,-8 l7,6 M-31,-1 l7,-7 M-25,0 l6,-6', 'none', '#8b7360', 0.7)
    b += path('M-16,0 C-20,-14 -6,-22 6,-19 C10,-23 20,-22 21,-14 C22,-9 17,-7 13,-7 C12,-3 9,0 4,0Z', f, d, 1.1) + circle(9.6, -20, 2.6, f, d, 0.9) + circle(16, -15.4, 1.2, INK, 'none', 0) + ellipse(20.6, -12.6, 1.8, 1.4, INK, 'none', 0) + rect(16.6, -8.4, 3, 3.6, '#fff6dd', d, 0.5, 0.7)
    return group(f'<g transform="scale(-1 1)">{b}</g>' if left else b, x, y, s)


def fire(x, y, h=26):
    """불꽃. y = 아래 끝"""
    w = h * 0.42
    out = ''
    for q, f, d in ((1, '#f08a2c', '#c4521a'), (0.6, '#fbd04a', 'none')):
        a, b = w * q, h * q
        out += path(f'M{x},{y} C{x - a * 1.7:.1f},{y - b * 0.1:.1f} {x - a * 1.1:.1f},{y - b * 0.55:.1f} {x - a * 0.35:.1f},{y - b * 0.7:.1f} C{x - a * 0.3:.1f},{y - b * 0.5:.1f} {x - a * 0.05:.1f},{y - b * 0.55:.1f} {x + a * 0.1:.1f},{y - b:.1f} C{x + a * 1.1:.1f},{y - b * 0.6:.1f} {x + a * 1.7:.1f},{y - b * 0.15:.1f} {x},{y}Z', f, d, 0.9 if d != 'none' else 0)
    return out


def urchin(x, y, s=1.0, c='#4a3a5e'):
    b = ''.join(line(0, 0, 9.4 * math.cos(math.radians(a)), 9.4 * math.sin(math.radians(a)), c, 1.1) for a in range(0, 360, 20))
    return group(b + circle(0, 0, 5.4, mix(c, '#ffffff', 0.15), c, 0.8), x, y, s)


def otter(x, y, s=1.0):
    """물 위에 누워 성게를 먹는 해달 (폭 약 70). (x, y) = 수면"""
    f, d, p = '#8c6446', '#4f3420', '#e2ccb0'
    b = path('M-34,-5 C-40,-12 -36,-16 -30,-9 M-30,-3 C-38,-6 -40,-1 -31,2', f, d, 1) + path('M-32,2 C-30,-9 -10,-12 8,-9 C14,-8 18,-3 16,3 C6,9 -22,9 -32,2Z', f, d, 1.1)
    b += path('M-22,-3 C-10,-8 4,-8 11,-5', 'none', mix(f, '#ffffff', 0.35), 3) + circle(20, -9, 9.6, p, d, 1.1) + circle(13.4, -15.6, 2.4, f, d, 0.8) + circle(27, -15, 2.4, f, d, 0.8)
    b += circle(17, -11, 1.2, INK, 'none', 0) + circle(23.4, -10.6, 1.2, INK, 'none', 0) + ellipse(20.4, -7.6, 2.2, 1.6, INK, 'none', 0) + path('M16,-5 l-7,-1 M16.6,-4 l-6,2 M24.6,-4.6 l7,0 M24.4,-3.4 l6,2.6', 'none', d, 0.6)
    return group(b + urchin(0, -14, 0.72) + path('M-9,-9 C-9,-14 -7,-16 -5,-15 M9,-8 C9,-14 7,-16 5,-15', 'none', d, 3) + path('M-9,-9 C-9,-14 -7,-16 -5,-15 M9,-8 C9,-14 7,-16 5,-15', 'none', f, 1.8), x, y, s)


def kelp(x, y, h, seed=1, s=1.0):
    """바닥 (x, y)에서 자란 큰 해조류"""
    rnd = random.Random(seed)
    n = max(2, int(h / 12))
    P = [(x + 3.4 * math.sin(k * 0.9 + seed), y - h * k / n) for k in range(n + 1)]
    b = path('M' + ' L'.join(f'{u:.1f},{v:.1f}' for u, v in P), 'none', mix(KELP, '#2a3010', 0.3), 2)
    for k in range(1, n + 1):
        sg = -1 if k % 2 else 1
        u, v = P[k]
        w = (13 + rnd.uniform(-2, 3)) * s
        b += path(f'M{u:.1f},{v:.1f} q{sg * w * 0.5:.1f},{-7 * s:.1f} {sg * w:.1f},{-1 + rnd.uniform(-3, 2):.1f} q{-sg * w * 0.45:.1f},{6 * s:.1f} {-sg * w:.1f},{1:.1f}Z', mix(KELP, '#d8d060', rnd.uniform(0, 0.4)), mix(KELP, '#2a3010', 0.4), 0.7)
    return b


def dead_fish(x, y, s=1.0):
    b = path('M-10,0 C-5,-7 5,-6 9,0 C5,6 -5,7 -10,0Z', '#c3c9d3', '#6d7685', 0.9) + poly([(-9, 0), (-15, -4.5), (-15, 4.5)], '#c3c9d3', '#6d7685', 0.9) + path('M3.4,0 l3.2,3 M6.6,0 l-3.2,3', 'none', INK, 0.9)
    return group(b, x, y, s)


# ── 첫머리 ────────────────────────────────────────────────
def fig_open():
    """늑대가 사라졌을 때와 돌아온 뒤의 강가"""
    def bank(x0, green):
        b = rect(x0, 0, 332, 134, SKY, 'none', 0, 0) + path(f'M{x0},48 Q{x0 + 60},22 {x0 + 130},40 Q{x0 + 210},16 {x0 + 332},44 V80 H{x0}Z', '#c3d6b4', 'none', 0) + rect(x0, 62, 332, 72, '#d9cd9b' if not green else '#bcdca2', 'none', 0, 0)
        return b + path(f'M{x0},112 C{x0 + 90},98 {x0 + 180},126 {x0 + 332},106 V134 H{x0}Z', '#8fc4ec', '#5b98c8', 1)
    a = bank(0, False) + ''.join(elk(u, v, s, l) for u, v, s, l in ((44, 80, 0.62, False), (118, 76, 0.56, True), (178, 86, 0.68, False), (246, 78, 0.6, True), (300, 90, 0.68, True), (96, 100, 0.74, False)))
    a += ''.join(path(f'M{u},{v} v-8 M{u},{v - 5} l-3,-4 M{u},{v - 4} l3,-4', 'none', '#7a5a34', 1.4) for u, v in ((20, 104), (150, 108), (220, 110), (270, 108)))
    b = bank(348, True) + elk(376, 74, 0.52) + elk(660, 78, 0.5, True)
    b += ''.join(broadleaf(u, v, h) for u, v, h in ((420, 96, 40), (446, 102, 46), (604, 104, 48), (634, 100, 42))) + ''.join(tall_grass(u, v, 0.8) for u, v in ((366, 106), (478, 106), (660, 106), (572, 108)))
    b += wolf(528, 92, 0.98) + bird(500, 30, 0.8) + bird(520, 38, 0.7) + group(''.join(line(u, v, u + 20, v + q, '#6b4a2a', 2.6) for u, v, q in ((-20, 0, -5), (-14, -4, 4), (-8, 2, -6), (-18, 4, 1), (-2, -3, 3))), 566, 118, 1) + beaver(610, 124, 0.72, True)
    out = clip(0.6, 0.6, 330.8, 132, a, 8, CARD_L) + clip(348.6, 0.6, 330.8, 132, b, 8, CARD_L)
    return svg(680, 172, out + T(166, 150, '늑대가 사라진 뒤', 12.5, INK, weight=700) + T(166, 167, '엘크(큰 사슴)가 늘고, 강가의 어린나무가 사라졌다', 11.5, MUTED) + T(514, 150, '늑대가 돌아온 뒤', 12.5, INK, weight=700) + T(514, 167, '엘크가 줄고, 강가의 나무가 다시 자라기 시작했다', 11.5, MUTED))


# ── 1절 ───────────────────────────────────────────────────
def _row(items, y, h=66, w=158, gap=16, lines=1):
    """카드 한 줄: (그리는 함수, 바탕색, 제목, 설명 …)"""
    b = ''
    for k, (f, bg, t, *u) in enumerate(items):
        x = k * (w + gap)
        b += clip(x + 0.6, y, w - 1.2, h, group(rect(x, 0, w, h + 2, bg, 'none', 0, 0) + f(x + w / 2), 0, y), 8, CARD_L)
        b += T(x + w / 2, y + h + 17, t, 12.3, INK, weight=700) + ''.join(T(x + w / 2, y + h + 33 + 15 * j, v, 11.3, MUTED) for j, v in enumerate(u))
    return b


def _c_fire(cx):
    b = ''.join(circle(cx + u, v, r, '#b9b3ad', 'none', 0) for u, v, r in ((-34, 16, 11), (-20, 8, 13), (2, 12, 12), (24, 6, 13), (42, 14, 11))) + rect(cx - 80, 56, 160, 12, '#7d6a4c', 'none', 0, 0)
    return b + ''.join(conifer(cx + u, 60, h, '#5b6b4a', '#38452c') for u, h in ((-52, 36), (-18, 42), (18, 38), (52, 40))) + ''.join(fire(cx + u, 62, h) for u, h in ((-62, 20), (-38, 30), (-4, 34), (32, 30), (64, 22)))


def _c_flood(cx):
    b = path(f'M{cx - 80},8 C{cx - 40},10 {cx - 10},40 {cx + 20},52 L{cx + 80},56 V70 H{cx - 80}Z', '#9cc487', '#5f8f4c', 1) + path(f'M{cx - 58},10 C{cx - 30},16 {cx - 2},40 {cx + 40},50 L{cx + 58},64 H{cx + 2} C{cx - 14},52 {cx - 44},30 {cx - 74},14Z', '#a97b4f', '#7a5230', 1)
    b += ''.join(ellipse(cx + u, v, 3.4, 2.4, '#8a6238', '#5e3f22', 0.7) for u, v in ((-34, 24), (-18, 36), (4, 47), (24, 55), (-2, 55))) + group(conifer(0, 0, 24), cx - 12, 44, 1, 38) + rect(cx - 80, 60, 160, 10, '#a88a5c', 'none', 0, 0) + waves(cx - 80, cx + 80, 61, '#7a5a34', 1.3)
    return b + cloud(cx + 40, 15, 48, '#c3cbd8', '#8a94a6') + rain(cx + 40, 25, 34, 5, 16)


def _c_drought(cx):
    b = sun(cx + 48, 18, 10) + rect(cx - 80, 42, 160, 28, '#d8b98a', 'none', 0, 0)
    b += path(f'M{cx - 80},52 l22,4 l14,-14 M{cx - 58},56 l6,14 M{cx - 44},42 l10,14 l26,-4 l10,-10 M{cx - 34},56 l-4,14 M{cx - 8},52 l8,18 M{cx + 2},42 l22,12 l24,-6 l10,-6 M{cx + 24},54 l4,16 M{cx + 48},48 l14,12 l18,-4 M{cx + 62},60 l-2,10', 'none', '#97713f', 1.3)
    return b + path(f'M{cx - 26},44 C{cx - 26},30 {cx - 22},22 {cx - 12},20 M{cx - 25},34 C{cx - 32},28 {cx - 38},28 {cx - 42},33', 'none', '#8a6d2e', 1.8) + path(f'M{cx - 12},20 C{cx - 4},20 {cx - 2},27 {cx - 4},33 C{cx - 9},30 {cx - 13},26 {cx - 12},20Z M{cx - 42},33 C{cx - 47},35 {cx - 47},41 {cx - 44},44 C{cx - 40},41 {cx - 39},36 {cx - 42},33Z', '#c9a24a', '#8a6d2e', 0.9)


def _c_volcano(cx):
    return rect(cx - 80, 58, 160, 12, '#9b8a72', 'none', 0, 0) + volcano(cx, 62, 112, 34) + ''.join(circle(cx + u, v, 1.6, '#8d8f98', 'none', 0) for u, v in ((-40, 20), (-54, 34), (34, 26), (50, 38), (62, 22), (-64, 18), (44, 14)))


def _c_city(cx):
    b = rect(cx - 80, 40, 160, 30, '#a9cf93', 'none', 0, 0) + ''.join(conifer(cx + u, v, 24) for u, v in ((-70, 48), (-56, 44), (-42, 50), (62, 46), (74, 52)))
    b += ''.join(rect(cx + u, 46 - h, 17, h, f, '#5c667a', 1.5, 1) + ''.join(rect(cx + u + 3.4 + 6 * i, 46 - h + 4 + 8 * j, 3.6, 4.4, '#f7e7a6', 'none', 0, 0) for i in range(2) for j in range(int((h - 6) / 8))) for u, h, f in ((-22, 26, '#c9d2e0'), (-3, 38, '#b5c1d3'), (16, 30, '#d5dbe6'), (35, 22, '#c2ccdb')))
    return b + poly([(cx - 80, 70), (cx - 80, 61), (cx + 80, 51), (cx + 80, 61), (cx + 60, 70)], '#7d8593', 'none', 0) + line(cx - 80, 66, cx + 80, 56, '#ffffff', 1.6, '8 6')


def _c_logging(cx):
    b = rect(cx - 80, 34, 160, 36, '#c9b485', 'none', 0, 0) + ''.join(conifer(cx + u, 40, 26) for u in (-72, -60, -48))
    b += ''.join(rect(cx + u - 6, v - 9, 12, 9, '#9a6a3c', '#5e3b1e', 1, 1) + ellipse(cx + u, v - 9, 6, 2.6, '#e6c79a', '#5e3b1e', 0.9) for u, v in ((-26, 48), (-8, 60), (-44, 62), (12, 47)))
    return b + ''.join(rect(cx + 28 + u, v - 4.4, 40, 8.8, '#a87442', '#5e3b1e', 4.4, 1) + ellipse(cx + 28 + u, v, 3, 4.4, '#e6c79a', '#5e3b1e', 0.9) for u, v in ((4, 62), (-2, 53), (10, 53), (4, 44)))


def _c_dam(cx):
    b = rect(cx - 80, 20, 88, 50, '#7db6e4', 'none', 0, 0) + waves(cx - 80, cx + 2, 21, '#3f7fb8', 1.4) + rect(cx + 8, 54, 72, 16, '#9ccaec', 'none', 0, 0) + waves(cx + 22, cx + 80, 54, '#3f7fb8', 1.3)
    b += poly([(cx - 4, 70), (cx, 10), (cx + 12, 10), (cx + 30, 70)], '#c3c9d3', '#6d7685', 1.3) + path(f'M{cx + 13},22 L{cx + 28},66', 'none', '#e9f3fc', 3)
    return b + fish(cx + 62, 62, 0.86, left=True) + arrow(cx + 72, 42, cx + 48, 42, INK, 2, 7) + path(f'M{cx + 33},37 l9,10 M{cx + 42},37 l-9,10', 'none', RED, 2.4)


def _c_pollute(cx):
    b = rect(cx - 80, 46, 90, 24, '#b9b08d', 'none', 0, 0) + poly([(cx + 10, 46), (cx + 24, 70), (cx - 80, 70), (cx - 80, 46)], '#b9b08d', 'none', 0) + path(f'M{cx + 10},52 L{cx + 80},52 V70 H{cx + 20}Z', '#a59a6a', 'none', 0) + waves(cx + 14, cx + 80, 52, '#7a6f40', 1.3)
    b += rect(cx - 66, 26, 46, 22, '#c9cfda', '#5c667a', 1, 1.1) + ''.join(poly([(cx - 66 + 15.3 * k, 26), (cx - 66 + 15.3 * k, 17), (cx - 50.7 + 15.3 * k, 26)], '#b5bdca', '#5c667a', 1) for k in range(3)) + rect(cx - 16, 12, 8, 36, '#a9b1bf', '#5c667a', 1, 1.1)
    b += ''.join(circle(cx + u, v, r, '#9a9da6', 'none', 0) for u, v, r in ((-10, 7, 5), (0, 3, 6.4), (12, 5, 7), (26, 4, 7.6)))
    return b + path(f'M{cx - 20},42 H{cx + 8} v6', 'none', '#7d8593', 5) + path(f'M{cx + 8},47 C{cx + 12},50 {cx + 12},52 {cx + 14},56', 'none', '#7a5f2c', 4.4) + dead_fish(cx + 50, 55, 0.9)


def fig_causes():
    """생태계 평형을 깨뜨리는 환경 변화"""
    b = ''
    for y, t, c, it in ((0, '자연재해', NAT, ((_c_fire, '#fdeede', '산불', '숲과 서식지가 타 버린다'), (_c_flood, SKY, '홍수와 산사태', '흙과 생물이 쓸려 간다'), (_c_drought, '#fdf6e3', '가뭄', '물이 모자라 식물이 마른다'), (_c_volcano, '#ecebee', '화산 폭발', '용암과 화산재가 뒤덮는다'))),
                        (134, '인간의 활동', MAN, ((_c_city, SKY, '도시와 도로 건설', '서식지가 줄고 나뉜다'), (_c_logging, SKY, '벌채와 농지 확대', '숲이 사라지고 흙이 깎인다'), (_c_dam, SKY, '댐 건설', '물의 흐름과 이동이 막힌다'), (_c_pollute, '#eceef2', '오염 물질 배출', '물과 공기, 흙이 더러워진다')))):
        b += rect(0, y, 12 + 12.6 * len(t), 19, c, 'none', 9.5, 0) + T(6 + 6.3 * len(t), y + 14, t, 12, '#ffffff', weight=700) + line(20 + 12.6 * len(t), y + 9.5, 680, y + 9.5, c, 1.1) + _row(it, y + 26)
    return svg(680, 262, b)


def fig_bowl():
    """그릇 속의 구슬: 생태계 평형의 회복과 한계"""
    b = ''
    deep, low = 'M-58,-56 C-54,-14 -30,0 0,0 C30,0 54,-14 58,-56', 'M-58,-17 C-48,-3 -24,0 0,0 C24,0 48,-3 58,-17'
    for k, (q, t, u) in enumerate(((deep, '조금 밀면', '제자리로 돌아온다'), (deep, '세게 밀면', '그릇을 벗어난다'), (low, '그릇이 얕으면', '조금만 밀어도 벗어난다'))):
        cx, y = 106 + 212 * k, 78
        g = path(q, 'none', '#8a6a42', 4.4) + line(-66, 3, 66, 3, '#c9b48a', 1.4)
        if k == 0:
            g += circle(0, -11, 9, 'none', '#9aa3b2', 1.2, 'stroke-dasharray="3 2.4"') + circle(-31, -21, 9, CARE, '#1c4f24', 1.1) + path('M-18,-24 Q-10,-21 -5,-23', 'none', BLUE, 2.2) + path('M-8,-27.6 l7.6,3.4 l-6.6,4.6Z', BLUE, 'none', 0) + arrow(-66, -44, -42, -30, ORANGE, 2.6, 8)
        elif k == 1:
            g += circle(0, -11, 9, 'none', '#9aa3b2', 1.2, 'stroke-dasharray="3 2.4"') + circle(80, -8, 9, CARE, '#1c4f24', 1.1) + path('M10,-16 C30,-24 44,-44 52,-62 C62,-76 78,-60 80,-24', 'none', '#9aa3b2', 1.6, '4 3') + arrow(-52, -11, -14, -11, ORANGE, 6, 14)
        else:
            g += circle(0, -11, 9, 'none', '#9aa3b2', 1.2, 'stroke-dasharray="3 2.4"') + circle(80, -8, 9, CARE, '#1c4f24', 1.1) + path('M11,-15 C30,-16 48,-22 58,-30 C68,-36 78,-32 80,-20', 'none', '#9aa3b2', 1.6, '4 3') + arrow(-40, -11, -14, -11, ORANGE, 2.6, 8)
        b += group(g, cx - (10 if k else 0), y, 1) + T(cx, y + 24, t, 12, INK, weight=700) + T(cx, y + 40, u, 11.8, INK)
    return svg(636, 122, b)


def _ant(x, y, s=1.0):
    d = '#5a3420'
    b = ''.join(path(f'M{u},0 l{q},7', 'none', d, 1.1) for u, q in ((-3, -5), (0, 0), (3, 5))) + ellipse(-9, -1, 6, 4.2, '#8a4f30', d, 0.9) + ellipse(0, -1, 4, 3, '#8a4f30', d, 0.9) + circle(8, -2, 3.8, '#8a4f30', d, 0.9)
    return group(b + path('M10,-5 l4,-5 M11,-4 l6,-3', 'none', d, 0.9), x, y, s)


def _nymph(x, y, s=1.0):
    """물속에 사는 곤충 애벌레"""
    d = '#4f5b2c'
    b = ''.join(path(f'M{u},{sg * 2} l{q},{sg * 7}', 'none', d, 1.1) for sg in (-1, 1) for u, q in ((2, 3), (-2, -1), (6, 6))) + path('M-12,0 l-10,-4 M-12,0 l-11,0 M-12,0 l-10,4', 'none', d, 1) + ellipse(-3, 0, 10, 3.6, '#a3ad63', d, 0.9) + circle(8.6, 0, 3.8, '#8b9650', d, 0.9)
    return group(b, x, y, s)


def fig_recovery():
    """산불이 난 뒤 회복되는 데 걸린 시간"""
    X = lambda v: 176 + 4.5 * v
    b = ''.join(line(X(v), 6, X(v), 174, '#dfe4ec', 1) + T(X(v), 190, v, 11, INK) for v in (0, 20, 40, 60, 80, 100))
    for k, (n, v, c, f) in enumerate((('물고기', 3, '#6ea6d8', lambda y: fish(30, y, 0.95)), ('물속의 작은 동물', 9, '#6ea6d8', lambda y: _nymph(32, y, 0.86)), ('개미', 13, '#a9b85a', lambda y: _ant(28, y, 0.92)), ('새', 19, '#a9b85a', lambda y: hawk(28, y, 0.44)), ('야생동물', 35, '#a9b85a', lambda y: deer(24, y + 12, 0.36, antler=False)), ('흙', 100, '#b98f62', lambda y: path(f'M12,{y + 7} q18,-20 36,0Z', '#b98f62', '#7a5426', 1)))):
        y = 20 + 28 * k
        b += f(y) + T(166, y + 4.5, n, 12, INK, 'end', 700) + rect(X(0), y - 9, 4.5 * v, 18, c, mix(c, '#102030', 0.45), 2, 1)
        b += T(X(v) + 7, y + 4.5, f'{v}년', 12, INK, 'start', 700, halo=True) if v < 100 else path(f'M{X(100) - 1:.1f},{y - 9} l12,9 l-12,9Z', c, 'none', 0) + T(X(96), y + 4.5, '100년이 넘게 걸린다', 12, '#ffffff', 'end', 700)
    return svg(680, 210, b + line(X(0), 174, X(104), 174, INK, 1.2) + line(X(0), 6, X(0), 174, INK, 1.2) + T(X(100), 206, '회복에 걸린 시간(년)', 11.5, INK, 'end'))


# ── 2절 ───────────────────────────────────────────────────
def _under(x0, w, h, top=30):
    """바닷속 바탕"""
    return rect(x0, 0, w, top, SKY, 'none', 0, 0) + rect(x0, top, w, h - top, SEA, 'none', 0, 0) + waves(x0, x0 + w, top, '#3f7fb8', 1.5) + path(f'M{x0},{h - 16} q40,-10 90,-2 t100,-2 t90,3 t70,-3 V{h + 4} H{x0}Z', '#c9b48a', '#9a8455', 1)


def fig_otter():
    """해달이 있을 때와 사라진 뒤의 바다 숲"""
    h = 158
    a = _under(0, 332, h) + ''.join(kelp(u, h - 14, q, i + 1) for i, (u, q) in enumerate(((26, 98), (52, 106), (84, 102), (112, 108), (222, 106), (250, 100), (280, 108), (308, 98)))) + otter(168, 32, 1.1)
    a += ''.join(fish(u, v, s, f, d, l) for u, v, s, f, d, l in ((70, 74, 1.1, '#f2a65a', '#a8601c', False), (150, 84, 1.2, '#7fb0e0', '#3a5f8a', True), (188, 108, 1.1, '#f2a65a', '#a8601c', False), (264, 72, 1.1, '#7fb0e0', '#3a5f8a', True), (130, 118, 0.95, '#f2a65a', '#a8601c', True))) + urchin(168, h - 18, 0.9) + urchin(204, h - 16, 0.8)
    b = _under(348, 332, h) + ''.join(kelp(348 + u, h - 14, q, i + 3, 0.8) for i, (u, q) in enumerate(((40, 26), (150, 18), (296, 30)))) + fish(566, 82, 1.05, '#7fb0e0', '#3a5f8a', True)
    b += ''.join(urchin(348 + u, h - v, s) for u, v, s in ((18, 18, 0.95), (54, 14, 1), (76, 24, 0.9), (96, 13, 1), (118, 22, 0.95), (138, 12, 0.9), (170, 17, 1), (192, 25, 0.9), (210, 13, 1), (232, 21, 0.95), (254, 12, 1), (276, 23, 0.9), (312, 15, 1)))
    out = clip(0.6, 0.6, 330.8, h, a, 8, CARD_L) + clip(348.6, 0.6, 330.8, h, b, 8, CARD_L) + T(166, h + 20, '해달이 있을 때', 12.5, INK, weight=700) + T(514, h + 20, '해달이 사라진 뒤', 12.5, INK, weight=700)
    y = h + 44
    for k, (n, up) in enumerate((('해달', 0), ('성게', 1), ('해조류', 0), ('물고기와 조개', 0))):
        x, w = (92, 252, 412, 590)[k], (86, 86, 96, 142)[k]
        b1 = path(f'M{x + w / 2 - 20},{y + 5} h11 l-5.5,-10Z', GREEN, 'none', 0) if up else path(f'M{x + w / 2 - 20},{y - 5} h11 l-5.5,10Z', RED, 'none', 0)
        out += rect(x - w / 2, y - 13, w, 26, '#ffffff', '#b8c2d4', 13, 1.2) + T(x - 8, y + 4.4, n, 12, INK, weight=700) + b1
        if k:
            px, pw = (92, 252, 412, 590)[k - 1], (86, 86, 96, 142)[k - 1]
            out += arrow(px + pw / 2 + 6, y, x - w / 2 - 5, y, INK, 2, 8)
    return svg(680, h + 60, out)


def fig_sihwa():
    """시화호의 방조제와 수질 변화"""
    a = rect(0, 0, 236, 176, '#a9d3ee', 'none', 0, 0) + path('M96,0 C104,22 112,30 104,44 L112,52 C140,52 160,60 176,72 L236,60 V0Z', '#cfe3bd', '#7a9a5a', 1.1) + path('M88,176 C96,160 90,146 100,134 L110,130 C136,140 158,130 178,112 L236,120 V176Z', '#cfe3bd', '#7a9a5a', 1.1)
    a += path('M108,50 C140,50 160,60 176,72 L236,60 V120 L178,112 C158,130 136,140 106,132Z', '#b7c99a', 'none', 0) + line(108, 46, 106, 134, '#6d7685', 5.4) + line(108, 46, 106, 134, '#e3e7ee', 2.4)
    a += rect(99, 82, 16, 18, '#ffffff', INK, 2, 1.2) + path('M107,91 C103,84 108,83 107,91 C114,87 115,92 107,91 C111,98 106,99 107,91 C100,95 99,90 107,91Z', '#7fb0e0', BLUE, 0.9) + arrow(66, 84, 94, 84, BLUE, 3, 9) + arrow(94, 98, 66, 98, BLUE, 3, 9)
    a += T(36, 60, '서해', 12.5, '#2b5f93', weight=700) + T(150, 96, '시화호', 12.5, INK, weight=700) + T(98, 26, '방조제', 11.3, INK, 'end', 700) + line(96, 30, 106, 50, INK, 0.9) + T(107, 115, '조력 발전소', 11, INK, weight=700, halo=True) + T(44, 122, '바닷물이', 11, BLUE) + T(44, 136, '드나든다', 11, BLUE)
    a += arrow(226, 82, 196, 86, '#8a6a2c', 3, 9) + T(206, 36, '폐수와', 11, '#7a5a1c') + T(206, 50, '하수', 11, '#7a5a1c')
    b = clip(0.6, 0.6, 234.8, 174, a, 8, CARD_L)
    x0, y0, u = 300, 146, 6.4
    b += ''.join(line(x0 - 4, y0 - u * v, 668, y0 - u * v, '#e1e6ee', 1) + T(x0 - 8, y0 - u * v + 4, v, 11, INK, 'end') for v in (5, 10, 15)) + T(x0 - 8, y0 + 4, 0, 11, INK, 'end') + T(x0 - 26, 14, '오염 정도(COD, mg/L)', 11.5, INK, 'start')
    for x, t, v, c in ((334, '1993년', 2.6, '#7fb0e0'), (438, '1996년', 14.2, '#b98f62'), (504, '1997년', 17.4, '#a8752f'), (622, '2009년', 4.1, '#7fb0e0')):
        b += rect(x - 18, y0 - u * v, 36, u * v, c, mix(c, '#102030', 0.45), 2, 1.1) + T(x, y0 - u * v - 6, v, 12, INK, weight=700) + T(x, y0 + 16, t, 11.5, INK)
    b += line(x0 - 4, y0, 668, y0, INK, 1.2) + line(x0, 20, x0, y0, INK, 1.2)
    for x, t, w in ((386, '1994년', '방조제 완성'), (563, '1997년부터', '바닷물 유통')):
        b += path(f'M{x},{y0 + 3} l5,9 h-10Z', RED, 'none', 0) + T(x, y0 + 32, w, 11.3, RED, weight=700) + (T(x, y0 + 46, t, 11, RED))
    return svg(680, 196, b)


def _lake(cx, col, h=92):
    return rect(cx - 80, 0, 160, 26, SKY, 'none', 0, 0) + rect(cx - 80, 26, 160, h, col, 'none', 0, 0) + path(f'M{cx - 80},{h - 12} q40,-8 80,-2 t80,-2 V{h + 4} H{cx - 80}Z', '#a88a5c', '#7a5f38', 1)


def _dots(cx, y0, y1, n, seed, c='#4f9a3a', r=2.2):
    rnd = random.Random(seed)
    return ''.join(circle(round(cx + rnd.uniform(-74, 74), 1), round(rnd.uniform(y0, y1), 1), r, c, 'none', 0) for _ in range(n))


def fig_algae():
    """영양분이 많아진 호수에서 일어나는 일"""
    def a(cx):
        return _lake(cx, '#a9d3ee') + waves(cx - 80, cx + 80, 26, '#3f7fb8', 1.3) + rect(cx - 82, 12, 36, 9, '#9aa3b2', '#5c667a', 1.5, 1) + path(f'M{cx - 46},16 C{cx - 38},18 {cx - 36},26 {cx - 36},34 C{cx - 30},50 {cx - 14},52 {cx + 6},58', 'none', '#b59a4a', 7) + fish(cx + 30, 52, 1.05) + fish(cx + 52, 68, 0.95, left=True) + _dots(cx, 36, 76, 8, 3)

    def b(cx):
        return _lake(cx, '#a8d49a') + rect(cx - 80, 24, 160, 11, '#5fa84a', 'none', 0, 0) + _dots(cx, 26, 40, 60, 5, '#2f7d2a') + _dots(cx, 40, 78, 34, 6) + fish(cx - 28, 60, 1.05) + fish(cx + 38, 66, 0.95, left=True)

    def c(cx):
        g = _lake(cx, '#b3bd8c') + rect(cx - 80, 24, 160, 8, '#7d9a4a', 'none', 0, 0) + _dots(cx, 30, 78, 26, 8, '#8a7a3a') + _dots(cx, 72, 82, 40, 9, '#6b5426', 2)
        rnd = random.Random(4)
        g += ''.join(group(rect(-4, -1.8, 8, 3.6, '#8f6bb0', '#4f3568', 1.8, 0.7), cx + rnd.uniform(-66, 66), rnd.uniform(68, 80), 1, rnd.uniform(0, 180)) for _ in range(12))
        return g + fish(cx - 30, 46, 1.0) + rect(cx + 8, 40, 60, 19, '#ffffff', CARD_L, 9.5, 1) + T(cx + 38, 53.6, '산소 감소', 11, BLUE, weight=700)

    def d(cx):
        return _lake(cx, '#a7a878') + waves(cx - 80, cx + 80, 26, '#6f6a3a', 1.3) + ''.join(dead_fish(cx + u, v, s) for u, v, s in ((-50, 28, 1.1), (-6, 30, 1.2), (40, 28, 1.05), (62, 34, 0.9), (-28, 36, 0.9))) + _dots(cx, 40, 80, 14, 12, '#7a6f3a')
    out = _row(((a, SKY, '영양분 증가', '비료와 생활 하수가', '호수로 흘러든다'), (b, SKY, '식물 플랑크톤 증가', '영양분이 많아 빠르게 늘고', '물이 초록색으로 변한다'), (c, SKY, '산소 부족', '죽은 플랑크톤을 세균이', '분해하며 산소를 쓴다'), (d, SKY, '물고기의 죽음', '물속에 산소가 부족해', '물고기가 죽는다')), 1, 92)
    return svg(680, 144, out + ''.join(path(f'M{166 + 174 * k - 6.5},42 l12,8 l-12,8Z', INK, 'none', 0) for k in range(3)))


def fig_ex_conc():
    """먹이 사슬을 따라 쌓이는 오염 물질의 농도 (ppm). 점이 많을수록 농도가 높다"""
    b, rnd = T(238, 14, '농도(ppm)', 11.5, INK), random.Random(7)
    for k, (n, v, m) in enumerate((('물고기를 먹는 새', '25', 34), ('큰 물고기', '2', 18), ('작은 물고기', '0.5', 10), ('동물 플랑크톤', '0.04', 5), ('물', '0.000003', 1))):
        y, w = 22 + 29 * k, 38 + 15 * k
        b += rect(150 - w / 2, y, w, 26, '#ffffff', INK, 3, 1.2) + T(96, y + 17.4, n, 11.5, INK, 'end', 700) + T(238, y + 17.4, v, 12, INK, weight=700)
        P = []
        for _ in range(4000):
            q = (rnd.uniform(-w / 2 + 3, w / 2 - 3), rnd.uniform(3, 23))
            if len(P) < m and all((q[0] - u) ** 2 + (q[1] - t) ** 2 > 12 for u, t in P):
                P.append(q)
        b += ''.join(circle(round(150 + u, 1), round(y + t, 1), 1.4, INK, 'none', 0) for u, t in P)
    return svg(278, 172, b)


# ── 3절 ───────────────────────────────────────────────────
def _e_roof(cx):
    b = rect(cx - 80, 78, 160, 20, '#a9cf93', 'none', 0, 0) + sun(cx + 62, 18, 9)
    b += rect(cx - 56, 42, 66, 40, '#d5dbe6', '#5c667a', 1.5, 1.1) + ''.join(rect(cx - 50 + 15 * i, 50 + 14 * j, 9, 8, '#f7e7a6', '#8a94a6', 0.5, 0.7) for i in range(4) for j in range(2)) + rect(cx - 58, 37, 70, 6, '#8a5f38', '#5e3b1e', 1, 0.9)
    return b + ''.join(tall_grass(cx + u, 38, 0.62) for u in (-50, -10, 6)) + broadleaf(cx - 32, 38, 26) + broadleaf(cx + 32, 84, 40) + broadleaf(cx + 58, 86, 34) + bird(cx - 2, 18, 0.7)


def _e_river(cx):
    b = rect(cx - 80, 40, 160, 60, '#bcdca2', 'none', 0, 0) + path(f'M{cx - 22},40 C{cx + 26},50 {cx - 46},66 {cx - 10},100 H{cx + 50} C{cx + 14},74 {cx + 60},52 {cx + 6},40Z', '#8fc4ec', '#5b98c8', 1)
    b += ''.join(ellipse(cx + u, v, 5, 3, '#b9bec9', '#7d8593', 0.8) for u, v in ((-28, 72), (-20, 86), (38, 78), (46, 92), (24, 54)))
    return b + reed(cx - 48, 88, 0.74) + reed(cx + 64, 84, 0.68) + broadleaf(cx - 62, 52, 28) + broadleaf(cx + 50, 48, 24) + heron(cx - 2, 80, 0.62) + fish(cx + 16, 90, 0.7)


def _e_way(cx):
    b = rect(cx - 80, 28, 74, 70, '#7db6e4', 'none', 0, 0) + waves(cx - 80, cx - 10, 29, '#3f7fb8', 1.3) + poly([(cx - 12, 98), (cx - 12, 18), (cx, 18), (cx, 98)], '#c3c9d3', '#6d7685', 1.2)
    b += ''.join(rect(cx + 15 * k, 34 + 12 * k, 16, 66 - 12 * k, '#dfe3ea', '#6d7685', 0.5, 1) + rect(cx + 1 + 15 * k, 28 + 12 * k, 14, 8, '#9ccaec', 'none', 0, 0) for k in range(5)) + rect(cx + 76, 84, 8, 14, '#9ccaec', 'none', 0, 0)
    for u, v in ((60, 66), (36, 44), (10, 20)):
        b += group(fish(0, 0, 0.8, left=True), cx + u, v, 1, 24)
    return b + path(f'M{cx + 76},70 Q{cx + 64},44 {cx + 50},50 M{cx + 50},52 Q{cx + 40},28 {cx + 24},34', 'none', BLUE, 1.6, '3 3')


def _e_sea(cx):
    b = _under(cx - 80, 160, 98, 14) + rect(cx - 46, 66, 34, 18, '#b9bec9', '#6d7685', 2, 1.1) + rect(cx + 12, 68, 34, 16, '#b9bec9', '#6d7685', 2, 1.1) + ''.join(circle(cx + u, v, 3.4, '#8a94a6', '#5c667a', 0.8) for u, v in ((-38, 76), (-20, 76), (20, 77), (38, 77)))
    return b + ''.join(kelp(cx + u, v, h, i + 2, 0.72) for i, (u, v, h) in enumerate(((-40, 66, 40), (-28, 66, 46), (-18, 66, 38), (18, 68, 44), (30, 68, 48), (42, 68, 38), (-64, 84, 30), (64, 86, 34)))) + fish(cx - 2, 44, 0.85) + fish(cx + 58, 36, 0.75, '#7fb0e0', '#3a5f8a', True) + fish(cx - 58, 34, 0.7, '#7fb0e0', '#3a5f8a')


def fig_effort():
    """생태계를 지키고 되살리는 방법"""
    return svg(680, 146, _row(((_e_roof, SKY, '도시 숲과 옥상 정원', '도시의 기온을 낮추고', '생물이 살 곳을 만든다'), (_e_river, SKY, '하천 복원', '콘크리트 둑을 걷어 내고', '물가의 풀과 나무를 살린다'), (_e_way, SKY, '물고기길', '댐과 보 옆에 길을 내어', '물고기가 오가게 한다'), (_e_sea, SKY, '바다 숲', '성게를 걷어 내고', '해조류를 심는다')), 1, 94))


def _d_flood(cx):
    b = rect(cx - 54, 38, 108, 24, '#bcdca2', 'none', 0, 0) + cloud(cx - 20, 11, 40, '#c3cbd8', '#8a94a6') + rain(cx - 20, 19, 28, 4, 13)
    return b + rect(cx + 8, 28, 26, 18, '#f3e3c3', '#6b5b3a', 1, 1) + poly([(cx + 4, 29), (cx + 21, 16), (cx + 38, 29)], '#c2603c', '#7a3318', 1) + rect(cx + 17, 35, 8, 11, '#8a5f38', 'none', 0.5, 0) + path(f'M{cx - 54},54 h108 v8 h-108Z', '#7db6e4', 'none', 0) + waves(cx - 54, cx + 54, 54, '#3f7fb8', 1.2)


def _d_water(cx):
    b = rect(cx - 54, 34, 108, 28, '#c9b485', 'none', 0, 0) + ''.join(tall_grass(cx - 40 + 16 * k, 58, 0.62, '#6a9e3a') for k in range(4))
    return b + path(f'M{cx + 14},16 h18 q8,0 8,8 v5 h-9 v-3 q0,-2 -2,-2 h-15Z', '#a9b1bf', '#5c667a', 1.1) + rect(cx + 19, 9, 10, 4, '#a9b1bf', '#5c667a', 1, 1) + line(cx + 24, 13, cx + 24, 16, '#5c667a', 2) + ''.join(path(f'M{cx + 35.5},{v} c3,4 4,5 4,7 a4,4 0 0 1 -8,0 c0,-2 1,-3 4,-7Z', '#5ea6e0', '#2f6fb8', 0.8) for v in (32, 46))


def _d_power(cx):
    b = rect(cx - 54, 46, 108, 16, '#9ccaec', 'none', 0, 0) + waves(cx - 54, cx + 54, 46, '#3f7fb8', 1.2)
    b += ''.join(group(path('M0,0 C-5,-8 4,-15 5,-15 C8,-9 5,-3 0,0Z', '#c9d2e0', '#5c667a', 1), cx - 24, 30, 1.1, a) for a in range(0, 360, 60)) + circle(cx - 24, 30, 4, '#8a94a6', '#5c667a', 1)
    return b + bulb(cx + 28, 24, 10) + path(f'M{cx - 4},30 h14', 'none', ORANGE, 2.2) + path(f'M{cx + 9},25 l8,5 l-8,5Z', ORANGE, 'none', 0)


def _d_sunk(cx):
    b = ''.join(conifer(cx + u, 62, h) for u, h in ((-38, 44), (-14, 50), (12, 46), (38, 42)))
    return b + path(f'M{cx - 54},34 h108 v28 h-108Z', '#7db6e4', 'none', 0, None, 'fill-opacity="0.72"') + waves(cx - 54, cx + 54, 34, '#3f7fb8', 1.3)


def _d_block(cx):
    b = rect(cx - 54, 14, 58, 48, '#7db6e4', 'none', 0, 0) + rect(cx + 6, 46, 48, 16, '#9ccaec', 'none', 0, 0) + waves(cx + 14, cx + 54, 46, '#3f7fb8', 1.2) + poly([(cx - 4, 62), (cx - 1, 7), (cx + 8, 7), (cx + 20, 62)], '#c3c9d3', '#6d7685', 1.2)
    return b + fish(cx + 41, 54, 0.8, left=True) + arrow(cx + 50, 34, cx + 34, 34, INK, 1.8, 6) + path(f'M{cx + 20},30 l8,8 M{cx + 28},30 l-8,8', 'none', RED, 2.2)


def _d_green(cx):
    return rect(cx - 54, 24, 108, 38, '#a8d49a', 'none', 0, 0) + rect(cx - 54, 22, 108, 9, '#5fa84a', 'none', 0, 0) + ''.join(circle(round(cx + u * 0.68, 1), v, 1.9, '#2f7d2a', 'none', 0) for u, v in ((-70, 26), (-58, 30), (-44, 25), (-30, 29), (-16, 26), (-2, 30), (12, 25), (26, 29), (40, 26), (54, 30), (68, 26), (-50, 42), (-20, 50), (8, 40), (36, 52), (60, 44))) + dead_fish(cx + 4, 23, 0.95)


def fig_dam():
    """댐이 주는 도움과 피해"""
    b = ''
    for g, (t, c, it) in enumerate((('댐이 주는 도움', NAT, ((_d_flood, SKY, '홍수를 줄인다'), (_d_water, SKY, '물을 공급한다'), (_d_power, SKY, '전기를 만든다'))), ('생태계가 입는 피해', MAN, ((_d_sunk, SKY, '숲이 잠긴다'), (_d_block, SKY, '이동이 막힌다'), (_d_green, SKY, '녹조가 생긴다'))))):
        x0, w = 352 * g, 16 + 12 * len(t)
        b += rect(x0, 0, w, 19, c, 'none', 9.5, 0) + T(x0 + w / 2, 14, t, 12, '#ffffff', weight=700) + line(x0 + w + 8, 9.5, x0 + 328, 9.5, c, 1.1)
        for k, (f, bg, n) in enumerate(it):
            x = x0 + 112 * k
            b += clip(x + 0.6, 27, 102.8, 62, group(rect(x, 0, 104, 64, bg, 'none', 0, 0) + f(x + 52), 0, 27), 7, CARD_L) + T(x + 52, 106, n, 12, INK, weight=700)
    return svg(680, 112, b)


def fig_ex_roof():
    """여름 오후의 두 옥상"""
    b = ''
    for k, (t, v, lv) in enumerate((('콘크리트 옥상', '48 °C', 0.86), ('옥상 정원', '33 °C', 0.52))):
        x = 4 + 142 * k
        b += rect(x, 96, 128, 40, '#dfe3ea', INK, 1, 1.2) + ''.join(rect(x + 12 + 28 * i, 108, 16, 16, '#ffffff', INK, 0.5, 0.9) for i in range(4))
        if k:
            b += rect(x, 87, 128, 9, '#c9cfda', INK, 1, 1) + ''.join(tall_grass(x + u, 88, 0.86, '#7d8593') for u in (16, 40, 58)) + broadleaf(x + 80, 88, 30, '#dfe3ea', INK)
        y = 80 if k else 89
        b += thermometer(x + (112 if k else 64), y, 50, lv, '#8a94a6', 7) + T(x + (86 if k else 38), y - 42, v, 13, INK, weight=700) + T(x + 64, 153, t, 12, INK, weight=700)
    return svg(278, 160, b)


# ── 마무리 문제 ───────────────────────────────────────────
def fig_q_sort():
    """환경 변화의 두 무리"""
    b = ''
    for k, (t, it) in enumerate((('(가)', ('산사태', '가뭄', '화산 폭발')), ('(나)', ('댐 건설', '농약 사용', '벌채')))):
        cx = 70 + 138 * k
        b += ellipse(cx, 78, 62, 56, '#ffffff', INK, 1.4) + T(cx, 16, t, 13, INK, weight=700) + ''.join(T(cx, 58 + 24 * j, s, 12.3, INK) for j, s in enumerate(it))
    return svg(278, 140, b)


def fig_q_deer():
    """천적을 사냥한 고원의 사슴 수와 풀의 양"""
    g = Graph(278, 164, (0, 10.8), (0, 11.4), '시간', '상댓값', L=22, R=14, Tm=22, B=22)
    g.plot(_smooth(((0, 2.4), (2, 2.4), (3, 3.4), (4, 5.8), (5, 8.6), (5.7, 9.3), (6.4, 8.0), (7.2, 4.8), (8.2, 2.3), (9.2, 1.5), (10.2, 1.3)), 8), INK, 2.3)
    g.plot(_smooth(((0, 8.0), (2.2, 8.0), (3.4, 7.6), (4.6, 6.0), (5.8, 3.6), (6.8, 2.0), (8, 1.0), (9.2, 0.7), (10.2, 0.7)), 8), INK, 2, '6 3')
    x = g.X(2)
    b = line(x, g.Y(0), x, g.Y(10.2), GRAY, 1.2, '4 3') + T(x + 4, g.Y(10.2) + 6, '천적 사냥 시작', 11, INK, 'start')
    return svg(278, 166, g.render() + b + T(g.X(0.9), g.Y(8.6), '풀', 12, INK, weight=700) + T(g.X(0.95), g.Y(3.0), '사슴', 12, INK, weight=700))


def fig_q_island():
    """해달이 사는 섬과 살지 않는 섬"""
    b = line(30, 120, 270, 120, INK, 1.3) + arrow(30, 122, 30, 12, INK, 1.2, 8) + T(38, 18, '양(상댓값)', 11.5, INK, 'start')
    for k, (t, p, q) in enumerate((('섬 A(해달 있음)', 10, 80), ('섬 B(해달 없음)', 76, 6))):
        x = 92 + 118 * k
        b += rect(x - 30, 120 - p, 26, p, '#8a94a6', INK, 1, 1.1) + rect(x + 4, 120 - q, 26, q, '#ffffff', INK, 1, 1.1) + T(x - 17, 114 - p, '성게', 11.3, INK) + T(x + 17, 114 - q, '해조류', 11.3, INK) + T(x, 138, t, 11.5, INK, weight=700)
    return svg(278, 146, b)


def fig_q_lake():
    """하수가 흘러든 호수의 식물 플랑크톤과 산소"""
    g = Graph(278, 164, (0, 10.8), (0, 11.4), '시간', '상댓값', L=22, R=14, Tm=22, B=22)
    g.plot(_smooth(((0, 1.6), (2, 1.6), (3, 3.2), (4, 6.8), (5, 9.0), (5.8, 8.6), (7, 5.4), (8.2, 3.0), (9.2, 2.2), (10.2, 2.0)), 8), INK, 2.3)
    g.plot(_smooth(((0, 7.0), (3, 7.1), (4.4, 6.9), (5.6, 5.6), (6.8, 2.8), (7.8, 1.2), (8.8, 0.8), (10.2, 0.8)), 8), INK, 2, '6 3')
    x = g.X(2)
    b = line(x, g.Y(0), x, g.Y(10.2), GRAY, 1.2, '4 3') + T(x + 4, g.Y(10.2) + 6, '하수가 흘러듦', 11, INK, 'start')
    return svg(278, 166, g.render() + b + T(g.X(7.7), g.Y(5.2), '식물 플랑크톤', 11.5, INK, 'start', 700) + T(g.X(1.0), g.Y(7.8), '산소', 11.5, INK, 'middle', 700))
