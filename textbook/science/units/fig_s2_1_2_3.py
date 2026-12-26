"""통합과학2 Ⅰ-2-03 물질 변화에서 에너지 출입 그림. 색 약속: 에너지를 방출 = 주황(HOT), 흡수 = 파랑(COLD)"""
import math
import random

from chem import eq, eq_w, fire
from draw import GRAY, INK, MUTED, RED, T, Graph, arrow, chloro, circle, ellipse, group, leaf_icon, line, mito, path, poly, rect, svg
from geo import clip, cloud, grad, rain, waves
from icons import bolt, candle, person, runner, sun, thermometer, typhoon
from lab import beaker, bubbles, tube

HOT, HOT_F, HOT_L = '#cf5a1e', '#fff3ea', '#efc3a3'
COLD, COLD_F, COLD_L = '#256fb5', '#edf5fd', '#b3cfea'
DIV = '#d5dbe7'


def _steam(x, y, n=3, gap=13, c=HOT, h=20):
    return ''.join(path(f'M{x + gap * (k - (n - 1) / 2):.1f},{y} q-5,{-h / 4} 0,{-h / 2} q5,{-h / 4} 0,{-h / 2}', 'none', c, 2.2) for k in range(n))


def _flake(x, y, r=8, c=COLD):
    """눈 결정"""
    b = ''
    for k in range(6):
        a = math.radians(60 * k + 30)
        X, Y = x + r * math.cos(a), y + r * math.sin(a)
        b += line(x, y, X, Y, c, 1.6)
        for d in (-0.6, 0.6):
            b += line(x + 0.6 * r * math.cos(a), y + 0.6 * r * math.sin(a), x + 0.6 * r * math.cos(a) + 0.32 * r * math.cos(a + d), y + 0.6 * r * math.sin(a) + 0.32 * r * math.sin(a + d), c, 1.2)
    return b


def _smooth(P, n=12):
    """점들을 지나는 매끄러운 곡선(오르내림이 새로 생기지 않는 3차 곡선)"""
    h = [b[0] - a[0] for a, b in zip(P, P[1:])]
    d = [(b[1] - a[1]) / k for a, b, k in zip(P, P[1:], h)]
    m = [d[0]] + [0 if u * v <= 0 else 2 * u * v / (u + v) for u, v in zip(d, d[1:])] + [d[-1]]
    out = []
    for i, k in enumerate(h):
        for j in range(n):
            t = j / n
            out.append((P[i][0] + k * t, P[i][1] * (1 + 2 * t) * (1 - t) ** 2 + m[i] * k * t * (1 - t) ** 2 + P[i + 1][1] * t * t * (3 - 2 * t) + m[i + 1] * k * t * t * (t - 1)))
    return out + [P[-1]]


# ── 첫머리 ────────────────────────────────────────────────
def _lunch(x, y, plain=False):
    """발열 도시락의 단면. (x, y) = 바닥 가운데"""
    ln = INK if plain else '#5b6578'
    b = path('M-92,-66 L-80,0 H80 L92,-66Z', '#ffffff' if plain else '#f6f1e8', ln, 1.7)
    b += path('M-82,-56 L-78,-34 H78 L82,-56Z', '#f1f3f7' if plain else '#ffffff', ln, 1.3)
    if plain:
        b += path('M-80,-46 H80 L78,-34 H-78Z', '#d3d9e4', 'none', 0)
    else:
        rnd = random.Random(3)
        b += path('M-79,-43 q12,-13 26,-8 q14,-8 27,-1 V-35 H-77.6Z', '#fbfaf5', '#c9c2ae', 1) + path('M-24,-35 q3,-15 20,-15 q20,0 24,15Z', '#c0713a', '#7a4320', 1) + path('M26,-35 q2,-14 24,-14 q22,0 27,5 l-1,9Z', '#84b55e', '#4b7a33', 1)
        b += ''.join(circle(-70 + rnd.uniform(0, 40), -42 + rnd.uniform(-3, 5), 0.9, '#d9d2bd', 'none', 0) for _ in range(16))
    b += rect(-68, -25, 136, 17, '#e7ebf2' if plain else '#ffe0c4', ln, 3, 1.3) + T(0, -12.4, '산화 칼슘 + 물', 11, INK if plain else HOT, weight=700)
    b += line(-96, -67, 96, -67, ln, 2.2)
    return group(b, x, y)


def _icepack(x, y):
    """냉찜질 팩의 단면. (x, y) = 가운데"""
    b = rect(-62, -28, 124, 56, '#dcecfb', '#4b7fb5', 12, 1.7)
    rnd = random.Random(8)
    b += ''.join(circle(rnd.uniform(-52, 52), rnd.uniform(9, 22), rnd.uniform(1.6, 2.8), '#ffffff', '#8fa9c6', 0.7) for _ in range(46))
    b += ellipse(0, -5, 38, 13, '#8fc4f2', '#3d74b0', 1.4) + T(0, -1, '물주머니', 10.5, '#1e4f86', weight=700)
    return group(b, x, y)


def fig_open():
    """발열 도시락과 냉찜질 팩"""
    b = clip(0, 0, 332, 118, rect(0, 0, 332, 118, HOT_F, 'none', 0, 0) + _lunch(116, 108) + _steam(116, 36, 3, 32) + thermometer(272, 94, 66, 0.86, RED, 8) + arrow(298, 80, 298, 38, HOT, 3, 11))
    b += clip(348, 0, 332, 118, rect(348, 0, 332, 118, COLD_F, 'none', 0, 0) + _icepack(464, 64) + _flake(392, 26, 9) + _flake(540, 22, 7) + _flake(378, 98, 6) + thermometer(620, 94, 66, 0.3, COLD, 8) + arrow(646, 38, 646, 80, COLD, 3, 11))
    b += T(166, 138, '발열 도시락', 13, INK, weight=700) + T(166, 155, '물을 부으면 저절로 뜨거워진다', 11.5, MUTED) + T(514, 138, '냉찜질 팩', 13, INK, weight=700) + T(514, 155, '꾹 눌러 물주머니를 터뜨리면 차가워진다', 11.5, MUTED)
    return svg(680, 160, b)


# ── 1절 ───────────────────────────────────────────────────
def fig_in_out():
    """에너지를 방출하는 변화와 흡수하는 변화"""
    b = ''
    for x, c, bg, ln, t, u, out, s in ((0, HOT, HOT_F, HOT_L, '에너지를 방출하는 변화', '주변의 온도가 높아진다', True, ('반응 전 물질', '반응 후 물질')), (348, COLD, COLD_F, COLD_L, '에너지를 흡수하는 변화', '주변의 온도가 낮아진다', False, ('반응 전 물질', '반응 후 물질'))):
        b += rect(x + 0.7, 0.7, 330.6, 138, bg, ln, 8, 1.3) + T(x + 16, 23, t, 13, c, 'start', 700)
        cx, cy = x + 104, 84
        b += circle(cx, cy, 31, '#ffffff', c, 1.8) + T(cx, cy - 2, '변하는', 12, INK, weight=700) + T(cx, cy + 14, '물질', 12, INK, weight=700)
        for a in (0, 55, 125, 180, 235, 305):
            p, q = (36, 58) if out else (58, 36)
            r = math.radians(a)
            sy = 0.86
            b += arrow(cx + p * math.cos(r) * 1.12, cy + p * math.sin(r) * sy, cx + q * math.cos(r) * 1.12, cy + q * math.sin(r) * sy, c, 2.8, 10)
        b += thermometer(x + 222, 106, 62, 0.86 if out else 0.3, RED if out else COLD, 8) + arrow(x + 246, *((96, x + 246, 52) if out else (52, x + 246, 96)), c, 3, 11)
        b += T(x + 262, 62, '주변의', 12, INK, 'start', 700) + T(x + 262, 80, '온도가', 12, INK, 'start', 700) + T(x + 262, 98, '높아진다' if out else '낮아진다', 12, c, 'start', 700)
    return svg(680, 140, b)


def _box(x, y, kind, s=62):
    """상태별 입자 모형"""
    b = rect(x - s / 2, y - s / 2, s, s, '#ffffff', '#8a94a6', 4, 1.3)
    c, ln = '#9cc3ea', '#3f74ae'
    if kind == 's':
        P = [(x - 21 + 14 * i, y + 21 - 14 * j) for i in range(4) for j in range(3)]
    elif kind == 'l':
        P = [(-22, 22), (-8, 23), (6, 21), (21, 23), (-15, 9), (0, 10), (15, 8), (-24, -3), (-6, -4), (9, -5), (23, -4), (-15, 34 - 50)]
        P = [(x + u, y + v) for u, v in P[:11]]
    else:
        P = [(x + u, y + v) for u, v in ((-20, 18), (14, 20), (-4, 0), (20, -9), (-19, -17), (6, -21))]
    b += ''.join(circle(u, v, 5.8, c, ln, 1) for u, v in P)
    if kind == 'g':
        b += ''.join(line(x + u, y + v, x + u + du, y + v + dv, '#8a94a6', 1.1) for u, v, du, dv in ((-13, 15, 6, -4), (20, 14, 4, -5), (-11, 0, -7, 1), (13, -9, -7, 1), (-13, -20, 5, -3), (0, -19, -5, 3)))
    return b


def fig_state(plain=False):
    """상태 변화와 에너지 출입"""
    b, y = '', 92
    for x, k, t in ((72, 's', '고체'), (340, 'l', '액체'), (608, 'g', '기체')):
        b += _box(x, y, k) + T(x, y + 49, t, 12.5, INK, weight=700)
    for x1, x2, up, dn in ((112, 300, '융해(녹음)', '응고(얼음)'), (380, 568, '기화(증발, 끓음)', '액화(응결)')):
        m = (x1 + x2) / 2
        b += arrow(x1, y - 13, x2, y - 13, COLD, 2.8, 11) + T(m, y - 21, up, 12, COLD, weight=700)
        b += arrow(x2, y + 13, x1, y + 13, HOT, 2.8, 11) + T(m, y + 30, dn, 12, HOT, weight=700)
    b += path(f'M72,{y - 36} V26 H608 V{y - 42}', 'none', COLD, 2.4) + path(f'M602,{y - 46} L608,{y - 36} L614,{y - 46}Z', COLD, COLD, 0.6)
    b += T(340, 19, '승화(고체 → 기체)', 12, COLD, weight=700)
    b += path(f'M608,{y + 57} V{y + 72} H72 V{y + 63}', 'none', HOT, 2.4) + path(f'M66,{y + 67} L72,{y + 57} L78,{y + 67}Z', HOT, HOT, 0.6)
    b += T(340, y + 66, '승화(기체 → 고체)', 12, HOT, weight=700)
    b += arrow(156, y + 88, 182, y + 88, COLD, 2.8, 10) + T(190, y + 92, '에너지를 흡수한다', 12, COLD, 'start', 700) + arrow(388, y + 88, 414, y + 88, HOT, 2.8, 10) + T(422, y + 92, '에너지를 방출한다', 12, HOT, 'start', 700)
    return svg(680, 188, b)


def _bread(x, y):
    b = path('M-36,18 C-46,4 -40,-8 -30,-10 C-28,-24 28,-24 30,-10 C40,-8 46,4 36,18Z', '#e2ab66', '#94602a', 1.6)
    b += ''.join(ellipse(u, v, r, r * 0.8, '#f6dfb4', '#c08a4a', 0.8) for u, v, r in ((-18, 2, 4), (-4, -6, 3), (8, 6, 5), (22, 0, 3.4), (-8, 10, 3), (-26, 10, 2.6), (24, 11, 3), (12, -9, 2.4)))
    return group(b, x, y)


def _electrolysis(x, y):
    g, ly = beaker(x, y - 24, 86, 52, 0.62, '#dcecfb')
    b = g
    for u, lv, t in ((-17, 0.56, 'H'), (17, 0.28, 'O')):
        b += path(f'M{x + u - 8},{y + 18} V{y - 26} a8,8 0 0 1 16,0 V{y + 18}', '#ffffff', '#5b6578', 1.4) + rect(x + u - 7.2, y - 26 + 42 * lv, 14.4, 44 - 42 * lv, '#bcd9f6', 'none', 0, 0) + line(x + u, y + 18, x + u, y + 4, '#55607a', 2.6)
        b += ''.join(circle(x + u + (k % 3 - 1) * 3.4, y + 1 - 6 * k, 1.4, '#ffffff', '#6f9fcf', 0.7) for k in range(5) if y + 1 - 6 * k > y - 24 + 42 * lv)
    return b


def fig_react():
    """화학 반응에서의 에너지 출입"""
    b, w, gap = '', 158, 16
    for k, (hot, t, u, v) in enumerate(((True, '연소', '양초나 가스가 타면서', '열과 빛을 낸다'), (True, '중화 반응', '산과 염기를 섞으면', '용액이 따뜻해진다'), (False, '탄산수소 나트륨의 분해', '열을 흡수해 분해되면서', '빵을 부풀린다'), (False, '물의 전기 분해', '전기 에너지를 흡수해', '수소와 산소로 나뉜다'))):
        x = k * (w + gap)
        cx = x + w / 2
        c, bg, ln = (HOT, HOT_F, HOT_L) if hot else (COLD, COLD_F, COLD_L)
        b += rect(x + 0.6, 0.6, w - 1.2, 92, bg, ln, 8, 1.2) + rect(x + 8, 8, 34, 18, c, 'none', 4, 0) + T(x + 25, 21, '방출' if hot else '흡수', 11, '#ffffff', weight=700)
        if k == 0:
            b += candle(cx - 12, 84, 34) + candle(cx + 16, 84, 24)
        elif k == 1:
            g, ly = beaker(cx + 6, 38, 66, 48, 0.7, '#d9efd3')
            b += g + thermometer(cx + 6, 76, 50, 0.7, RED, 6) + _steam(cx + 28, 34, 2, 10, HOT, 16)
        elif k == 2:
            b += _bread(cx + 6, 62) + bubbles(cx - 16, 24, 44, 12, 7, 6)
        else:
            b += _electrolysis(cx + 8, 58) + bolt(x + 26, 62, 0.9)
        b += T(cx, 111, t, 12.5, INK, weight=700) + T(cx, 128, u, 11.5, MUTED) + T(cx, 143, v, 11.5, MUTED)
    return svg(680, 148, b)


def fig_energy():
    """물질이 가진 에너지의 비교"""
    b = ''
    for x, c, bg, ln, h1, h2, t, u in ((0, HOT, HOT_F, HOT_L, 84, 40, '방출하는 반응', '차이만큼 내보낸다'), (348, COLD, COLD_F, COLD_L, 40, 84, '흡수하는 반응', '차이만큼 받아들인다')):
        b += rect(x + 0.7, 0.7, 330.6, 136, bg, ln, 8, 1.3) + T(x + 16, 22, t, 13, c, 'start', 700)
        base = 114
        for cx, h, n in ((x + 72, h1, '반응 전 물질'), (x + 196, h2, '반응 후 물질')):
            b += rect(cx - 34, base - h, 68, h, '#ffffff', c, 2, 1.6) + rect(cx - 33, base - h + 1, 66, h - 2, c, 'none', 1, 0, 'opacity="0.22"') + T(cx, 129, n, 11.5, INK, weight=700)
        b += line(x + 24, base, x + 244, base, INK, 1.3)
        top, low = base - 84, base - 40
        b += line(x + 106 if h1 > h2 else x + 230, top, x + 246, top, c, 1.1, '4 3') + line(x + 230 if h1 > h2 else x + 106, low, x + 246, low, c, 1.1, '4 3')
        b += arrow(x + 240, *((top + 2, x + 240, low - 2) if h1 > h2 else (low - 2, x + 240, top + 2)), c, 2.8, 10)
        b += T(x + 252, 50, '에너지', 12, c, 'start', 700) + T(x + 252, 66, '방출' if h1 > h2 else '흡수', 12, c, 'start', 700)
    return svg(680, 138, b)


def _dissolve(cx, top, level, c, grains):
    """온도계를 꽂은 비커. grains = 바닥에 남은 알갱이 수"""
    g, ly = beaker(cx, top, 76, 62, 0.72, '#dcecfb')
    rnd = random.Random(4)
    b = g + ''.join(circle(cx + rnd.uniform(-29, 29), top + 57 - rnd.uniform(0, 5), rnd.uniform(1.8, 3), '#ffffff', '#7f93b5', 0.8) for _ in range(grains))
    return b + thermometer(cx, top + 46, 62, level, c, 7)


def fig_dissolve():
    """물에 녹을 때의 에너지 출입"""
    b = ''
    for x, c, bg, ln, t, u, lv, tc in ((0, HOT, HOT_F, HOT_L, '염화 칼슘이 녹을 때', '에너지를 방출한다', 0.84, RED), (348, COLD, COLD_F, COLD_L, '질산 암모늄이 녹을 때', '에너지를 흡수한다', 0.26, COLD)):
        b += rect(x + 0.7, 0.7, 330.6, 134, bg, ln, 8, 1.3) + T(x + 16, 23, t, 13, INK, 'start', 700) + T(x + 316, 23, u, 13, c, 'end', 700)
        b += _dissolve(x + 72, 54, 0.5, GRAY, 26) + _dissolve(x + 206, 54, lv, tc, 0)
        b += arrow(x + 122, 88, x + 156, 88, INK, 2, 9) + T(x + 139, 78, '녹는다', 11.5, INK)
        b += arrow(x + 262, *((104, x + 262, 60) if lv > 0.5 else (60, x + 262, 104)), c, 3, 11) + T(x + 274, 78, '온도가', 12, INK, 'start', 700) + T(x + 274, 96, '높아진다' if lv > 0.5 else '낮아진다', 12, c, 'start', 700)
    return svg(680, 136, b)


def fig_ex_ba():
    """수산화 바륨과 염화 암모늄의 반응"""
    b = path('M118,18 V40 L74,98 q-6,12 8,12 H198 q14,0 8,-12 L162,40 V18', '#f8fbfe', '#5b6578', 1.8) + line(110, 18, 170, 18, '#5b6578', 2.4)
    b += path('M82,92 H198 l5,8 q3,9 -6,9 H83 q-9,0 -6,-9Z', '#ffffff', '#9fb0cc', 1.1)
    rnd = random.Random(5)
    b += ''.join(circle(rnd.uniform(84, 196), rnd.uniform(95, 106), rnd.uniform(1.2, 2), '#e9eef5', '#9fb0cc', 0.6) for _ in range(40))
    b += line(140, 6, 140, 100, '#8a94a6', 3) + rect(76, 111, 128, 5, '#bfe0f8', '#5b9bd0', 2, 1) + rect(24, 116, 232, 15, '#d9b07a', '#8a5f30', 2, 1.4) + path('M40,121 q30,4 60,0 t60,0 t60,0', 'none', '#b98a52', 1)
    b += T(188, 40, '수산화 바륨', 11.5, INK, 'start') + T(188, 56, '+ 염화 암모늄', 11.5, INK, 'start') + line(204, 61, 176, 96, GRAY, 1)
    b += T(24, 92, '물이 얼어', 11.5, COLD, 'start', 700) + T(24, 107, '붙었다', 11.5, COLD, 'start', 700) + T(140, 146, '나무판', 11.5, INK)
    return svg(278, 150, b)


# ── 2절 생명과 지구 ───────────────────────────────────────
def fig_bio():
    """광합성과 세포 호흡"""
    b = ''
    for x, c, bg, ln, t, e in ((0, COLD, COLD_F, COLD_L, '광합성: 빛에너지를 흡수한다', '6CO2 + 6H2O -> C6H12O6 + 6O2'), (348, HOT, HOT_F, HOT_L, '세포 호흡: 에너지를 방출한다', 'C6H12O6 + 6O2 -> 6CO2 + 6H2O')):
        b += rect(x + 0.7, 0.7, 330.6, 128, bg, ln, 8, 1.3) + T(x + 16, 23, t, 13, c, 'start', 700) + eq(x + 166 - eq_w(e, 14, 32) / 2, 116, e, 14, arrow_w=32)[0]
    b += sun(66, 62, 13) + ''.join(arrow(88, 58 + 13 * k, 138, 62 + 11 * k, '#e59a1a', 2.4, 9) for k in range(2)) + leaf_icon(150, 78, 0.95) + chloro(272, 62, 56, 30) + T(272, 90, '엽록체', 11, '#2f6b35', weight=700)
    b += mito(418, 58, 74, 38) + T(418, 91, '미토콘드리아', 11, '#8a4a1c', weight=700) + arrow(462, 58, 500, 58, HOT, 3, 11) + runner(534, 88, 56, '#55607a') + T(570, 54, '체온 유지,', 11.5, INK, 'start') + T(570, 71, '운동, 성장', 11.5, INK, 'start')
    return svg(680, 130, b)


def fig_cycle():
    """물의 순환과 에너지"""
    w, h = 680, 176
    d, g = grad([(0, '#cfe6fa'), (0.7, '#f3f9fe')])
    b = d + rect(0, 0, w, h, g, 'none', 0, 0) + sun(44, 34, 14)
    b += rect(0, 132, w, 44, '#6fb0e6', 'none', 0, 0) + ''.join(waves(x1, x2, y, '#3f83c4', 1.3) for x1, x2, y in ((20, 120, 146), (180, 300, 158), (360, 470, 147), (540, 660, 160)))
    b += ''.join(path(f'M{u},126 q-7,-9 0,-18 q7,-9 0,-18 q-6,-8 0,-15', 'none', COLD, 2.4) + path(f'M{u - 5},78 L{u + 1},69 L{u + 6},79Z', COLD, COLD, 0.6) for u in (150, 186, 222))
    b += T(186, 60, '증발: 에너지를 흡수한다', 12.5, COLD, weight=700)
    b += arrow(284, 78, 344, 62, MUTED, 2.2, 9) + T(300, 58, '수증기 상승', 11.5, MUTED)
    b += cloud(424, 58, 112, '#ffffff', '#8fa3bf') + cloud(468, 68, 80, '#eef2f7', '#8fa3bf') + rain(438, 86, 68, 8, 36)
    b += ''.join(arrow(424 + r * math.cos(math.radians(a)), 56 + r * 0.6 * math.sin(math.radians(a)), 424 + (r + 24) * math.cos(math.radians(a)), 56 + (r + 24) * 0.62 * math.sin(math.radians(a)), HOT, 2.4, 9) for a, r in ((-150, 58), (-90, 46), (-35, 62)))
    b += T(520, 34, '응결: 에너지를 방출한다', 12.5, HOT, 'start', 700)
    b += circle(596, 78, 32, '#a9cfee', 'none', 0) + typhoon(596, 78, 27) + T(596, 126, '방출한 열이 태풍을 키운다', 11.5, INK, weight=700)
    return svg(w, h, clip(0, 0, w, h, b, 8, '#b7c4d8'))


# ── 3절 이용 ──────────────────────────────────────────────
def _pack(x, y):
    b = rect(-27, -20, 54, 40, '#fdf3e7', '#a8743a', 7, 1.4) + rect(-21, -14, 42, 28, 'none', '#dcbf9a', 4, 1, 'stroke-dasharray="3 2"')
    rnd = random.Random(5)
    b += ''.join(circle(rnd.uniform(-15, 15), rnd.uniform(-9, 10), rnd.uniform(1.2, 2.3), '#5a5f6b', 'none', 0) for _ in range(34))
    return group(b + _steam(0, -24, 3, 13, HOT, 16), x, y + 10)


def _igloo(x, y):
    b = path('M-44,26 A44,44 0 0 1 44,26Z', '#f4f9fe', '#6f93ba', 1.6) + ''.join(path(d, 'none', '#a9c3de', 1.2) for d in ('M-41,10 H41', 'M-31,-5 H31', 'M-18,10 V26', 'M-24,-5 V10', 'M0,-18 V-5', 'M24,-5 V10', 'M30,10 V26', 'M4,-5 V10'))
    b += path('M-14,26 V14 a14,14 0 0 1 28,0 V26Z', '#ffd9a8', '#6f93ba', 1.5) + line(-60, 26, 60, 26, '#a9c3de', 1.6)
    return group(b, x, y + 4)


def _salt(x, y):
    b = path('M-66,30 L-30,-20 H30 L66,30Z', '#6b7385', '#4a5162', 1.2) + ''.join(line(0, v1, 0, v2, '#ffffff', w) for v1, v2, w in ((-16, -8, 1.8), (-2, 8, 2.4), (15, 28, 3)))
    b += path('M-66,30 L-30,-20 H-14 q-8,14 -20,20 q-2,16 -14,30Z', '#f2f7fc', '#c3d3e4', 1)
    rnd = random.Random(6)
    b += ''.join(rect(rnd.uniform(-34, -4), rnd.uniform(-14, 24), 3, 3, '#ffffff', '#8a94a6', 0.5, 0.7) for _ in range(22)) + path('M10,-28 h34 l5,14 h-44Z', '#e7833f', '#8a4316', 1.3) + T(27, -17, '염화 칼슘', 7.5, '#ffffff', weight=700)
    return group(b, x, y)


def _delivery(x, y):
    b = poly([(-40, -8), (0, -18), (40, -8), (0, 4)], '#ffffff', '#6b7385', 1.3) + poly([(-40, -8), (0, 4), (0, 34), (-40, 20)], '#eaf1f8', '#6b7385', 1.3) + poly([(40, -8), (0, 4), (0, 34), (40, 20)], '#d9e4ef', '#6b7385', 1.3)
    b += poly([(-18, -22), (-2, -26), (12, -21), (-4, -16)], '#f6fafe', '#7a94b8', 1.1) + poly([(-18, -22), (-4, -16), (-4, -6), (-18, -11)], '#e3edf7', '#7a94b8', 1.1) + poly([(12, -21), (-4, -16), (-4, -6), (12, -11)], '#cfdeed', '#7a94b8', 1.1)
    b += ''.join(path(f'M{u},{v} q-6,-6 1,-11 q7,-5 1,-10', 'none', '#a9c3de', 2.4) for u, v in ((-24, -16), (18, -18), (0, -26)))
    return group(b, x, y)


def _aircon(x, y):
    b = rect(-46, -22, 92, 28, '#ffffff', '#5b6578', 5, 1.5) + line(-38, -2, 38, -2, '#8a94a6', 1.6) + rect(24, -15, 12, 5, '#9fe0b4', '#5b6578', 1, 0.8)
    b += ''.join(path(f'M{u},12 q-5,6 0,11 q5,6 0,11', 'none', COLD, 2.3) for u in (-24, 0, 24)) + _flake(0, -13, 5.5)
    return group(b, x, y)


def _yard(x, y):
    b = rect(-79, 14, 158, 40, '#e6d3b3', 'none', 0, 0) + ellipse(4, 26, 40, 8, '#bcdcf5', '#7fb2e0', 1)
    b += person(-44, 26, 48, '#55607a') + path('M-36,0 l12,-4 l5,10 l-10,4Z', '#e7833f', '#8a4316', 1.1) + path('M-22,2 q22,-10 30,22 M-21,5 q18,-6 22,20', 'none', '#5b9bd0', 1.7)
    b += ''.join(path(f'M{u},16 q-5,-6 0,-12 q5,-6 0,-12', 'none', COLD, 2) for u in (30, 44)) + sun(58, -28, 9)
    return group(b, x, y)


def fig_use():
    """에너지 출입을 이용하는 예"""
    rows = ((True, '방출 이용', ((_pack, '손난로', '철 가루가 산화되면서', '열을 방출한다'), (lambda x, y: group(_lunch(0, 0), x, y + 30, 0.7) + _steam(x, y - 26, 3, 22, HOT, 14), '발열 도시락', '산화 칼슘이 물과 반응하며', '열을 방출한다'), (_igloo, '이글루', '안쪽 벽에 뿌린 물이 얼면서', '열을 방출한다'), (_salt, '제설제', '염화 칼슘이 물에 녹으면서', '열을 방출한다'))),
            (False, '흡수 이용', ((lambda x, y: group(_icepack(0, 0), x, y, 0.9), '냉찜질 팩', '질산 암모늄이 물에 녹으면서', '열을 흡수한다'), (_delivery, '신선 식품 배송', '드라이아이스가 승화하면서', '열을 흡수한다'), (_aircon, '에어컨', '액체 냉매가 기화하면서', '열을 흡수한다'), (_yard, '마당에 물 뿌리기', '뿌린 물이 증발하면서', '열을 흡수한다'))))
    b, w, gap = '', 158, 16
    for r, (hot, tag, items) in enumerate(rows):
        y0 = 150 * r
        c, bg, ln = (HOT, HOT_F, HOT_L) if hot else (COLD, COLD_F, COLD_L)
        for k, (f, t, u, v) in enumerate(items):
            x = k * (w + gap)
            b += clip(x + 0.6, y0 + 0.6, w - 1.2, 88, rect(x, y0, w, 90, bg, 'none', 0, 0) + f(x + w / 2, y0 + 46), 8, ln)
            b += T(x + w / 2, y0 + 105, t, 12.5, c, weight=700) + T(x + w / 2, y0 + 121, u, 11.5, INK) + T(x + w / 2, y0 + 136, v, 11.5, INK)
    return svg(680, 290, b)


def fig_aircon():
    """에어컨에서 냉매의 상태 변화"""
    b = rect(0.7, 0.7, 268, 138, COLD_F, COLD_L, 8, 1.3) + rect(411, 0.7, 268, 138, HOT_F, HOT_L, 8, 1.3)
    b += T(16, 23, '실내기: 냉매가 기화한다', 13, COLD, 'start', 700) + T(664, 23, '실외기: 냉매가 액화한다', 13, HOT, 'end', 700)
    b += rect(150, 50, 90, 60, '#ffffff', '#5b6578', 6, 1.5) + path('M240,64 H168 q-6,0 -6,6 q0,6 6,6 H222 q6,0 6,7 q0,7 -6,7 H168 M168,90 q-6,0 -6,5 q0,5 6,5 H240', 'none', COLD, 4)
    b += rect(440, 50, 90, 60, '#ffffff', '#5b6578', 6, 1.5) + path('M440,64 H512 q6,0 6,6 q0,6 -6,6 H458 q-6,0 -6,7 q0,7 6,7 H512 q6,0 6,5 q0,5 -6,5 H440', 'none', HOT, 4)
    b += line(240, 64, 440, 64, '#8a94a6', 4) + line(240, 100, 440, 100, '#8a94a6', 4) + arrow(300, 64, 384, 64, INK, 2, 9) + arrow(384, 100, 300, 100, INK, 2, 9) + T(340, 54, '기체 냉매', 12, INK, weight=700) + T(340, 119, '액체 냉매', 12, INK, weight=700)
    b += ''.join(arrow(100, v, 142, v, COLD, 2.8, 10) for v in (68, 92)) + T(52, 68, '방의 열을', 12, INK, weight=700) + T(52, 85, '흡수해', 12, COLD, weight=700) + T(52, 102, '시원해진다', 12, INK, weight=700)
    b += ''.join(arrow(538, v, 580, v, HOT, 2.8, 10) for v in (68, 92)) + T(630, 68, '바깥으로', 12, INK, weight=700) + T(630, 85, '열을 방출해', 12, HOT, weight=700) + T(630, 102, '뜨거워진다', 12, INK, weight=700)
    return svg(680, 140, b)


def fig_ex_warmer():
    """손난로의 온도 변화"""
    g = Graph(278, 172, (0, 13), (0, 72), '시간(시간)', '온도(°C)', L=34, R=16, Tm=22, B=38)
    g.xdrop = 31
    g.plot(_smooth([(0, 18), (0.5, 40), (1.2, 54), (2.2, 58), (5, 56), (8, 50), (9.6, 41), (11, 26), (12.4, 19.5)]), HOT, 2.6)
    for x in (3, 6, 9, 12):
        g.xtick(x)
    for y in (20, 40, 60):
        g.ytick(y)
    b = g.render() + line(g.X(0), g.Y(18), g.X(12.6), g.Y(18), GRAY, 1, '4 3') + T(g.X(5.4), g.Y(18) + 13, '방의 온도', 10.5, MUTED)
    return svg(278, 172, b)


# ── 마무리 문제 ───────────────────────────────────────────
def fig_q_state():
    """물의 상태 변화"""
    b = ''
    for x, k, t in ((36, 's', '얼음'), (139, 'l', '물'), (242, 'g', '수증기')):
        b += group(_box(0, 0, k), x, 52, 0.88) + T(x, 96, t, 12, INK, weight=700)
    for x1, x2, a, c in ((67, 108, 'A', 'D'), (170, 211, 'B', 'C')):
        m = (x1 + x2) / 2
        b += arrow(x1, 42, x2, 42, INK, 1.8, 8) + T(m, 34, a, 12.5, INK, weight=700) + arrow(x2, 62, x1, 62, INK, 1.8, 8) + T(m, 80, c, 12.5, INK, weight=700)
    return svg(278, 102, b)


def fig_q_lunch():
    """발열 도시락의 구조"""
    b = group(_lunch(0, 0, True), 139, 100, 1.18)
    b += T(139, 12, '음식물', 11.5, INK) + line(139, 17, 139, 44, GRAY, 1) + T(139, 118, '아래쪽 칸에 물을 부으면 반응이 일어난다.', 11, MUTED)
    return svg(278, 124, b)


def fig_q_temp():
    """물에 녹일 때의 온도 변화"""
    g = Graph(278, 160, (0, 5.4), (0, 50), '시간(분)', '온도(°C)', L=34, R=16, Tm=22, B=36)
    g.xdrop = 30
    g.plot(_smooth([(0, 20), (0.5, 33), (1.5, 41), (3, 38.5), (5, 34)]), INK, 2.4).plot(_smooth([(0, 20), (0.5, 11), (1.5, 5), (3, 6.8), (5, 10)]), INK, 2.2, '6 4')
    for x in (1, 2, 3, 4, 5):
        g.xtick(x)
    for y in (10, 20, 30, 40):
        g.ytick(y)
    return svg(278, 160, g.render() + T(g.X(3.6), g.Y(37) - 9, 'A', 13, INK, weight=700) + T(g.X(3.6), g.Y(8) - 9, 'B', 13, INK, weight=700))


def fig_q_bio():
    """생명체에서 일어나는 두 반응"""
    b = rect(0.7, 34, 92, 50, '#ffffff', '#8a94a6', 6, 1.4) + T(47, 55, '이산화 탄소', 12, INK, weight=700) + T(47, 73, '+ 물', 12, INK, weight=700)
    b += rect(185, 34, 92, 50, '#ffffff', '#8a94a6', 6, 1.4) + T(231, 55, '포도당', 12, INK, weight=700) + T(231, 73, '+ 산소', 12, INK, weight=700)
    b += arrow(99, 48, 179, 48, INK, 2, 9) + T(139, 39, '(가)', 12.5, INK, weight=700) + arrow(179, 70, 99, 70, INK, 2, 9) + T(139, 90, '(나)', 12.5, INK, weight=700)
    b += T(139, 14, '엽록체', 11.5, MUTED) + T(139, 112, '미토콘드리아', 11.5, MUTED)
    return svg(278, 118, b)
