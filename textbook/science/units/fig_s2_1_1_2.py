"""통합과학2 Ⅰ-1-02 대멸종과 생물다양성: 그림.

해양 동물 과의 수는 Raup과 Sepkoski(1982, Science)의 그래프를 단순하게 옮긴 값이다(대멸종 때 줄어드는 정도와 다시 늘어나는 흐름만 나타낸다).
대멸종의 때: 약 4억 4400만, 3억 7200만, 2억 5200만, 2억 100만, 6600만 년 전.
"""
from draw import BLUE, GRAY, GREEN, INK, MUTED, RED, T, arrow, circle, ellipse, group, line, mix, path, poly, rect, smooth, svg
from fossil import (ERA, ammonite, asteroid, bat, bone, clam, fern, footprint, fusulinid, giant_mammal, horse, nummulite, pterosaur, sauropod, shrew,
                    theropod, tree_fern, trilobite, turtle)
from geo import bird, broadleaf, clip, cloud, conifer, grad, grass, volcano, waves, whale
from icons import sun, thermometer

SEAW = ('#a9d3f2', '#3f7fc0')
LN = '#6b5636'
SHELF = '#bfe3f7'                        # 얕은 바다
LAND = ('#e4d3a8', '#8f7646')
TIMES = (444, 372, 252, 201, 66)         # 대멸종의 때(백만 년 전)
FAM = [(540, 20), (525, 90), (505, 150), (485, 180), (468, 330), (455, 460), (447, 480), (443, 365), (430, 420), (410, 455), (390, 475), (375, 470), (369, 395), (350, 420),
       (320, 425), (290, 440), (258, 430), (250, 200), (238, 235), (220, 295), (204, 310), (199, 245), (180, 300), (160, 370), (140, 420), (120, 480), (100, 555), (80, 620),
       (67.5, 650), (64.5, 560), (50, 645), (30, 730), (12, 790), (0, 810)]


def _g(x, y, w, h, a, b):
    d, f = grad([(0, a), (1, b)])
    return d + rect(x, y, w, h, f, 'none', 0, 0)


def _tag(x, y, s, c, size=12):
    w = 12.2 * len(s) * size / 12 + 14
    return rect(x, y, round(w, 1), 21, c, 'none', 5, 0) + T(round(x + w / 2, 1), y + 15, s, size, '#ffffff', weight=700)


def _num(x, y, k, c='#24386b', r=8.5):
    return circle(x, y, r, c, '#ffffff', 1.4) + T(x, y + 4.3, k, 11.5, '#ffffff', weight=700)


# ── 첫머리: 점토층을 경계로 달라지는 화석 ─────────────────
def fig_open():
    h = 160
    b = _g(2, 2, 316, h, '#f6cf9f', '#fdf3e0') + path('M2,104 C60,92 140,102 200,96 C250,92 290,98 318,94 V162 H2Z', '#b9cf93', '#7f9a58', 1)
    b += tree_fern(286, 116, 74) + conifer(32, 112, 48) + conifer(56, 108, 36) + sauropod(196, 140, 1.0, True) + theropod(76, 150, 0.7) + asteroid(150, 52, 1.05)
    out = clip(2, 2, 316, h, b)
    b = _g(352, 2, 326, h, '#d5e8f6', '#f6fbfe')
    b += rect(352, 22, 206, 60, '#f0e3c4', LN, 0, 1) + rect(352, 90, 206, 74, '#cdb283', LN, 0, 1) + rect(352, 82, 206, 8, '#4c4038', '#2f2720', 0, 0.8)
    b += line(352, 52, 558, 52, '#cdbb92', 1) + line(352, 126, 558, 126, '#a88c5b', 1)
    b += bone(400, 39, 0.66, -14) + bone(478, 38, 0.5, 20) + nummulite(394, 68, 0.8, True) + nummulite(450, 67, 0.62, True) + nummulite(520, 68, 0.72, True)
    b += footprint(396, 109, 0.6, 10, '#a08a62', '#5e4e34') + footprint(430, 107, 0.6, -6, '#a08a62', '#5e4e34') + bone(500, 109, 1.0, 8) + ammonite(392, 145, 0.7, True) + ammonite(456, 146, 0.58, True, left=True) + ammonite(522, 145, 0.68, True)
    b += T(568, 46, '신생대 지층', 12, ERA['신생대'][0], 'start', 700) + T(568, 62, '포유류, 화폐석', 11, INK, 'start')
    b += T(568, 90, '얇은 점토층', 12, INK, 'start', 700)
    b += T(568, 122, '중생대 지층', 12, ERA['중생대'][0], 'start', 700) + T(568, 138, '공룡, 암모나이트', 11, INK, 'start')
    out += clip(352, 2, 326, h, b) + arrow(322, 82, 346, 82, '#7f8da8', 4, 11)
    out += T(160, 180, '약 6600만 년 전: 소행성이 다가온다', 12, INK, weight=700) + T(515, 180, '오늘날의 지층: 점토층 위에는 공룡 화석이 없다', 12, INK, weight=700)
    return svg(680, 186, out)


# ── 1절: 해양 동물 과의 수와 다섯 번의 대멸종 ─────────────
def _curve(x0, y0, W, H, color, w, top=900):
    X = lambda t: round(x0 + W * (540 - t) / 540, 1)
    Y = lambda n: round(y0 - H * n / top, 1)
    return smooth([(X(t), Y(n)) for t, n in FAM], 'none', color, w, closed=False), X, Y


def _before(t):
    """대멸종 직전의 과의 수"""
    return max(n for q, n in FAM if t < q < t + 12)


def fig_families():
    x0, y0, W, H = 62, 206, 596, 196
    c, X, Y = _curve(x0, y0, W, H, '#24386b', 2.8)
    b = ''
    for e, a, z in (('고생대', 540, 252), ('중생대', 252, 66), ('신생대', 66, 0)):
        b += rect(X(a), y0 - H, round(X(z) - X(a), 1), H, ERA[e][1], '#ffffff', 0, 1.2)
    for n in (200, 400, 600, 800):
        b += line(x0, Y(n), x0 + W, Y(n), '#ffffff', 1.1) + T(x0 - 7, Y(n) + 4, n, 11, INK, 'end')
    for e, x in (('고생대', 396), ('중생대', 159), ('신생대', 33)):
        b += _tag(round(X(x) - 25 + (4 if e == '신생대' else 0), 1), y0 - H + 5, e, ERA[e][0], 11.5)
    b += c
    for k, t in enumerate(TIMES):
        n = _before(t)
        b += arrow(X(t) + 1, Y(n) - 21, X(t) + 1, Y(n) - 5, RED, 2.4, 8) + _num(X(t) + 1, Y(n) - 30, k + 1, RED)
    b += arrow(x0, y0, x0, y0 - H - 4, INK, 1.4, 7) + arrow(x0, y0, x0 + W + 14, y0, INK, 1.4, 7)
    b += ''.join(T(18, y0 - H / 2 - 38 + 16 * i, s, 11.5, INK, weight=700) for i, s in enumerate(('해양', '동물', '과의', '수')))
    for t, s in ((540, '5.39'), (252, '2.52'), (66, '0.66'), (0, '0(현재)')):
        b += line(X(t), y0, X(t), y0 + 4, INK, 1.2) + T(X(t), y0 + 17, s, 11, INK)
    b += T(X(160), y0 + 17, '시간(억 년 전)', 11, INK)
    return svg(680, 230, b)


# ── 2절: 네 장면 ──────────────────────────────────────────
def _four(scenes, cap, h=112):
    out, w = '', 160
    for k, body in enumerate(scenes):
        x = 4 + 171 * k
        out += clip(x, 2, w, h, group(body, x, 2))
        if k < 3:
            out += poly([(x + w + 2, 52), (x + w + 9, 58), (x + w + 2, 64)], '#7f8da8')
        out += circle(x + 12, h + 16, 8, '#24386b', 'none', 0) + T(x + 12, h + 20.2, k + 1, 11, '#ffffff', weight=700)
        out += T(x + 26, h + 20.5, cap[k][0], 11.5, INK, 'start', 700) + T(x + 26, h + 36.5, cap[k][1], 11.5, INK, 'start', 700)
    return svg(680, h + 42, out)


def fig_volcano():
    w, h = 160, 112
    a = _g(0, 0, w, h, '#e9c3a5', '#f8e9da') + volcano(54, 92, 92, 52) + volcano(122, 96, 66, 36) + rect(0, 90, w, 24, '#8a7460', 'none', 0, 0)
    a += path('M40,96 C56,91 70,98 88,95 C108,92 128,98 154,96 C150,104 122,107 98,105 C74,108 50,106 40,96Z', '#e2572c', '#a83a18', 0.8)
    b = _g(0, 0, w, h, '#f7d9b0', '#fdf1dd') + sun(26, 24, 11) + path(f'M0,88 C40,82 110,90 {w},84 V{h} H0Z', '#c9bd8a', '#9a8d5e', 1)
    for x, y in ((62, 26), (100, 18), (84, 52), (44, 60), (118, 48)):
        b += rect(x - 15, y - 9, 30, 17, '#ffffff', '#8a93a3', 8, 1, 'opacity="0.92"') + T(x, y + 4, 'CO₂', 10, INK, weight=700)
    b += thermometer(146, 88, 62, 0.86, RED, 8)
    c = _g(0, 0, w, h, '#a9c9d8', '#5b7f8f') + rect(0, 0, w, 14, '#f7e3c4', 'none', 0, 0) + waves(0, w, 14, '#ffffff', 1.4) + path(f'M0,94 C40,88 110,98 {w},92 V{h} H0Z', '#8f8468', LN, 0.9)
    c += T(44, 52, 'O₂', 17, '#ffffff', weight=700) + arrow(68, 38, 68, 62, '#ffffff', 3, 9) + T(112, 46, '산성', 13, '#ffffff', weight=700) + arrow(140, 62, 140, 36, '#ffd25e', 3, 9)
    c += T(44, 72, '산소', 11, '#ffffff') + T(112, 62, '정도', 11, '#ffffff')
    d = _g(0, 0, w, h, '#8fa9b5', '#54707d') + waves(0, w, 14, '#e6eef2', 1.2) + path(f'M0,70 C40,62 110,76 {w},68 V{h} H0Z', '#a89a78', LN, 0.9)
    d += trilobite(38, 88, 0.72, 70, True) + trilobite(92, 92, 0.62, -60, True) + fusulinid(126, 84, 0.8, 20, True) + fusulinid(66, 100, 0.6, -20, True) + clam(144, 100, 0.55, True)
    return _four((a, b, c, d), (('대규모 화산 활동이', '오래 이어진다'), ('이산화 탄소가 늘어', '기온이 오른다'), ('바닷물의 산소가 줄고', '산성으로 변한다'), ('삼엽충 등 해양 생물이', '대부분 사라진다')))


def fig_impact():
    w, h = 160, 112
    a = _g(0, 0, w, h, '#f1b27a', '#fbe6c8') + path(f'M0,84 C40,78 110,86 {w},80 V{h} H0Z', '#b9a578', '#8f7646', 1)
    a += poly([(66, 84), (52, 58), (70, 66), (74, 42), (88, 62), (104, 40), (106, 64), (126, 56), (114, 84)], '#ffd25e', '#e07b1f', 1.4) + poly([(76, 84), (72, 68), (86, 74), (92, 60), (98, 74), (108, 70), (104, 84)], '#fff4cf', 'none', 0)
    a += asteroid(84, 62, 1.0)
    b = _g(0, 0, w, h, '#4f4a4d', '#9a8f86') + circle(120, 30, 12, '#d8b98a', 'none', 0) + path(f'M0,88 C40,82 110,90 {w},84 V{h} H0Z', '#6b6350', '#4b4536', 1)
    for cx, cy, q in ((36, 24, 70), (92, 18, 84), (130, 40, 62), (60, 44, 58)):
        b += cloud(cx, cy, q, '#5e5759', '#4a4446', 0.8)
    b += ''.join(circle((q * 37) % w, 56 + (q * 23) % 30, 1.2, '#d9cfc4', 'none', 0) for q in range(16)) + broadleaf(34, 94, 34, '#5f7a55', '#3f5338') + broadleaf(120, 96, 30, '#5f7a55', '#3f5338')
    c = _g(0, 0, w, h, '#8f979f', '#c9ced3') + path(f'M0,86 C40,80 110,88 {w},82 V{h} H0Z', '#9d9488', '#6e665b', 1)
    for x, y, u in ((32, 92, 1.0), (72, 88, 0.8), (108, 94, 0.95)):
        c += group(path('M0,0 V-38 M0,-18 L-12,-32 M0,-22 L12,-38 M0,-30 L-7,-44 M-7,-26 L-14,-26 M7,-31 L15,-30', 'none', '#5b4a3c', 2.6), x, y, u)
    c += ''.join(circle(8 + (q * 29) % (w - 16), 8 + (q * 41) % 62, 1.6, '#ffffff', 'none', 0) for q in range(14)) + thermometer(146, 88, 62, 0.2, BLUE, 8)
    d = _g(0, 0, w, h, '#b9b3ab', '#e3ddd2') + path(f'M0,66 C40,58 110,70 {w},62 V{h} H0Z', '#a8977a', '#7a6a4e', 1)
    rib = ''.join(path(f'M{x},-14 q{4 + 0.1 * x:.1f},9 -1,17', 'none', '#efe8d8', 2.6) for x in (-20, -11, -2, 7, 16))
    d += group(path('M-52,2 C-40,-8 -28,-15 -10,-16 C8,-17 22,-14 34,-20 C40,-23 44,-24 48,-24', 'none', '#efe8d8', 4) + rib + path('M44,-29 h14 l7,6 -4,5 h-15 q-6,-6 -2,-11Z', '#efe8d8', '#8a7c62', 1) + circle(53, -24.5, 1.8, '#8a7c62', 'none', 0), 76, 88, 1.05)
    return _four((a, b, c, d), (('소행성이', '지구에 충돌한다'), ('먼지와 그을음이', '햇빛을 가린다'), ('기온이 내려가고', '광합성이 줄어든다'), ('먹이가 사라져', '공룡이 멸종한다')))


# ── 2절: 판게아와 해안선 ──────────────────────────────────
def _land(x, y, w, h, band=9):
    return (rect(x - band, y - band, w + 2 * band, h + 2 * band, SHELF, 'none', band, 0), rect(x, y, w, h, LAND[0], LAND[1], 0, 2.6))


def fig_coast():
    b = ''
    u = 46
    for k, (x0, cells, t, s) in enumerate(((2, ((44, 14), (128, 14), (44, 84), (128, 84)), '흩어져 있던 대륙 네 조각', '해안선의 길이: 4 × 4 = 16'),
                                           (372, ((108, 30), (108 + u, 30), (108, 30 + u), (108 + u, 30 + u)), '하나로 모인 대륙(판게아)', '해안선의 길이: 2 × 4 = 8'))):
        g = _g(x0, 2, 306, 146, '#6fa9dc', '#4a86c4')
        dx = 44 if k == 0 else 0
        if k == 0:
            L = [_land(x0 + dx + x, y, u, u) for x, y in cells]
            g += ''.join(a for a, _ in L) + ''.join(c for _, c in L)
        else:
            a, c = _land(x0 + 108, 30, 2 * u, 2 * u)
            g += a + c + line(x0 + 108 + u, 30, x0 + 108 + u, 30 + 2 * u, LAND[1], 1, '4 3') + line(x0 + 108, 30 + u, x0 + 108 + 2 * u, 30 + u, LAND[1], 1, '4 3')
        b += clip(x0, 2, 306, 146, g) + T(x0 + 153, 168, t, 12.2, INK, weight=700) + T(x0 + 153, 185, s, 12, INK)
    b += arrow(316, 75, 362, 75, '#7f8da8', 4, 11)
    for x, y in ((90, 14), (480, 30)):          # 한 변의 길이
        b += T(x + 23, y + 15, '1', 12, LAND[1], weight=700) + T(x + 9, y + 28, '1', 12, LAND[1], weight=700)
    b += line(26, 122, 82, 112, '#1f4f8a', 1) + circle(82, 112, 1.8, '#1f4f8a', 'none', 0) + T(8, 136, '얕은 바다', 11.5, '#ffffff', 'start', 700)
    b += line(452, 122, 474, 112, '#1f4f8a', 1) + circle(474, 112, 1.8, '#1f4f8a', 'none', 0) + T(384, 136, '얕은 바다', 11.5, '#ffffff', 'start', 700)
    return svg(680, 190, b)


# ── 3절: 대멸종 전과 후 ───────────────────────────────────
def fig_recover():
    w, h = 218, 146
    a = _g(0, 0, w, h, '#c4e6ef', '#f4fbf4') + path(f'M0,72 C60,60 130,74 {w},66 V{h} H0Z', '#b4cf8c', '#8fae6a', 1)
    a += conifer(20, 88, 52) + conifer(200, 88, 56) + conifer(178, 82, 40) + pterosaur(66, 28, 0.62) + sauropod(110, 104, 0.92) + theropod(150, 136, 0.72, True) + shrew(44, 134, 0.5)
    c = _g(0, 0, w, h, '#c9ccd0', '#eceae4') + path(f'M0,72 C60,62 130,76 {w},68 V{h} H0Z', '#b5a98e', '#8a7d62', 1)
    for x, y, u in ((26, 92, 0.9), (190, 90, 1.0)):
        c += group(path('M0,0 V-38 M0,-18 L-12,-32 M0,-22 L12,-38 M0,-30 L-7,-44', 'none', '#6b5a4a', 2.6), x, y, u)
    c += fern(70, 96, 0.42) + fern(138, 92, 0.36) + fern(108, 112, 0.42) + shrew(72, 132, 0.7) + turtle(152, 132, 0.72) + bird(112, 34, 1.1)
    d = _g(0, 0, w, h, '#bfe0f3', '#f6fbfe') + path(f'M0,66 C60,56 130,70 {w},62 V{h} H0Z', '#bcd894', '#8fae6a', 1)
    d += _g(142, 112, 80, 40, '#9fcbea', '#3f7fc0') + path(f'M0,90 H{w} V112 H160 C146,118 138,130 134,{h} H0Z', '#aecb84', 'none', 0) + waves(158, w, 112, '#ffffff', 1.3)
    d += broadleaf(18, 86, 46) + broadleaf(202, 86, 42) + giant_mammal(94, 100, 0.78) + horse(50, 134, 0.62) + bat(162, 28, 0.62) + bat(188, 42, 0.44) + whale(190, 132, 0.62) + shrew(108, 138, 0.42)
    out = ''
    cap = (('대멸종 전', '공룡이 번성하고, 포유류는 작았다', ERA['중생대'][0]), ('대멸종 직후', '많은 종이 사라져 빈자리가 생겼다', '#5b6578'), ('오랜 시간이 지난 뒤', '포유류가 빈자리에 적응해 다양해졌다', ERA['신생대'][0]))
    for k, g in enumerate((a, c, d)):
        x = 2 + 229 * k
        out += clip(x, 2, w, h, group(g, x, 2)) + T(x + w / 2, h + 20, cap[k][0], 12.5, cap[k][2], weight=700) + T(x + w / 2, h + 37, cap[k][1], 11.5, INK)
        if k < 2:
            out += poly([(x + w + 2, 68), (x + w + 9, 75), (x + w + 2, 82)], '#7f8da8')
    return svg(680, h + 44, out)


def fig_reading():
    """세 번째 대멸종 둘레를 크게 그려 읽는 차례 ①~④를 표시한다."""
    x0, y0, W, H = 96, 112, 540, 104
    X = lambda t: round(x0 + W * (300 - t) / 200, 1)
    Y = lambda n: round(y0 - H * n / 560, 1)
    b = rect(X(300), y0 - H, round(X(252) - X(300), 1), H, ERA['고생대'][1], 'none', 0, 0) + rect(X(252), y0 - H, round(X(100) - X(252), 1), H, ERA['중생대'][1], 'none', 0, 0)
    b += line(X(272), Y(430), X(100), Y(430), GRAY, 1.2, '5 4') + line(X(272), Y(200), X(249), Y(200), GRAY, 1.2, '5 4')
    b += smooth([(X(t), Y(n)) for t, n in [(300, 435), (290, 440), (275, 438)] + [q for q in FAM if 100 <= q[0] <= 262]], 'none', '#24386b', 2.8, closed=False)
    b += _num(X(252), Y(430) - 14, 1, RED) + arrow(X(267), Y(430) + 2, X(267), Y(200) - 1, RED, 2.2, 7) + _num(X(267) - 13, Y(315), 2, RED) + T(X(267) - 26, Y(315) - 2, '약 430에서', 11, INK, 'end', 700) + T(X(267) - 26, Y(315) + 12, '약 200으로', 11, INK, 'end', 700)
    b += circle(X(138), Y(430), 4, RED, '#ffffff', 1.2) + _num(X(138), Y(430) - 14, 3, RED) + T(X(138) - 13, Y(430) - 9.5, '대멸종 전의 수로 돌아온 때', 11.5, INK, 'end', 700)
    b += line(X(138), Y(430) + 5, X(138), y0, GRAY, 1, '3 3') + arrow(X(200), y0 - 14, X(140), y0 - 14, INK, 1.6, 7) + arrow(X(192), y0 - 14, X(250), y0 - 14, INK, 1.6, 7)
    b += rect(X(195) - 62, y0 - 25, 124, 20, ERA['중생대'][1], 'none', 0, 0) + _num(X(195) - 50, y0 - 14.5, 4, RED) + T(X(195) - 38, y0 - 10, '약 1억 1000만 년', 11.5, INK, 'start', 700)
    b += arrow(x0, y0, x0, y0 - H - 4, INK, 1.4, 7) + arrow(x0, y0, x0 + W + 12, y0, INK, 1.4, 7)
    for n in (200, 400):
        b += line(x0 - 4, Y(n), x0, Y(n), INK, 1.2) + T(x0 - 8, Y(n) + 4, n, 11, INK, 'end')
    b += T(30, y0 - H / 2 - 4, '해양 동물', 11, INK, weight=700) + T(30, y0 - H / 2 + 11, '과의 수', 11, INK, weight=700)
    for t, q in ((300, '3.0'), (252, '2.52'), (200, '2.0'), (140, '1.4'), (100, '1.0')):
        b += line(X(t), y0, X(t), y0 + 4, INK, 1.2) + T(X(t), y0 + 16, q, 11, INK)
    b += T(X(170), y0 + 16, '시간(억 년 전)', 11, INK)
    return svg(680, 134, b)


# ── 예제와 문제 그림 ──────────────────────────────────────
def fig_ex_rate():
    """예제 1: 대멸종 직전과 직후의 과의 수"""
    x0, y0, H = 44, 140, 112
    b = ''
    for n in (200, 400, 600):
        y = y0 - H * n / 650
        b += line(x0, y, 268, y, '#d9dee8', 1) + T(x0 - 6, y + 4, n, 11, INK, 'end')
    for k, (s, p, q) in enumerate((('A', 300, 225), ('B', 400, 180), ('C', 640, 560))):
        x = x0 + 14 + 74 * k
        for j, n in enumerate((p, q)):
            hh = H * n / 650
            b += rect(x + 27 * j, round(y0 - hh, 1), 25, round(hh, 1), ('#aab6d2', '#4a5f96')[j], INK, 0, 1) + T(x + 27 * j + 12.5, round(y0 - hh - 4, 1), n, 10.5, INK, weight=700)
        b += T(x + 26, y0 + 16, s, 13, INK, weight=700)
    b += arrow(x0, y0, x0, y0 - H - 16, INK, 1.4, 7) + line(x0, y0, 270, y0, INK, 1.4)
    b += T(4, 12, '과의 수', 11, INK, 'start') + rect(148, 3, 12, 11, '#aab6d2', INK, 0, 1) + T(164, 12.5, '직전', 11, INK, 'start') + rect(204, 3, 12, 11, '#4a5f96', INK, 0, 1) + T(220, 12.5, '직후', 11, INK, 'start')
    return svg(274, 162, b)


def fig_ex_layer():
    """예제 3: 점토층과 이리듐의 양"""
    b = rect(30, 8, 100, 62, '#f3f5f9', INK, 0, 1.1) + rect(30, 80, 100, 72, '#dfe3ec', INK, 0, 1.1) + rect(30, 70, 100, 10, '#5b6578', INK, 0, 1.1)
    b += nummulite(80, 39, 1.15, True) + ammonite(80, 116, 0.86, True) + T(80, 168, '지층', 11, INK)
    for s, y in (('C층', 43), ('B층', 79), ('A층', 120)):
        b += T(24, y, s, 12, INK, 'end', 700)
    x0, y0 = 154, 152
    b += line(130, 70, 266, 70, GRAY, 0.9, '4 3') + line(130, 80, 266, 80, GRAY, 0.9, '4 3')
    b += smooth([(160, 150), (161, 130), (160, 108), (162, 92), (170, 82), (246, 75), (170, 68), (162, 58), (160, 40), (161, 12)], 'none', INK, 2.2, closed=False)
    b += arrow(x0, y0, x0, 2, INK, 1.4, 7) + arrow(x0, y0, 270, y0, INK, 1.4, 7) + T(212, 168, '이리듐의 양', 11, INK)
    return svg(274, 174, b)


def fig_q_curve():
    """마무리 1: 해양 동물 과의 수와 대멸종 A~E"""
    x0, y0, W, H = 40, 146, 226, 122
    c, X, Y = _curve(x0, y0, W, H, INK, 2.2)
    b = c
    for s, t in zip('ABCDE', TIMES):
        y = Y(_before(t))
        b += arrow(X(t), y - 16, X(t), y - 3, INK, 1.4, 6) + T(X(t), y - 20, s, 13, INK, weight=700)
    b += arrow(x0, y0, x0, y0 - H - 12, INK, 1.4, 7) + arrow(x0, y0, x0 + W + 6, y0, INK, 1.4, 7) + T(4, 10, '해양 동물 과의 수', 11, INK, 'start')
    for n in (400, 800):
        b += line(x0, Y(n), x0 + 4, Y(n), INK, 1.1) + T(x0 - 6, Y(n) + 4, n, 11, INK, 'end')
    for t, s in ((540, '5.4'), (252, '2.5'), (66, '0.7'), (0, '0')):
        b += line(X(t), y0, X(t), y0 + 3, INK, 1.1) + T(X(t), y0 + 15, s, 11, INK)
    b += T(x0 + W / 2, y0 + 30, '시간(억 년 전)', 11, INK)
    return svg(276, 180, b)


def fig_q_span():
    """마무리 3: 생물 무리 A~D의 생존 기간과 대멸종 1~5"""
    x0, y0, W = 26, 146, 238
    X = lambda t: round(x0 + W * (540 - t) / 540, 1)
    b = ''
    for k, t in enumerate(TIMES):
        b += line(X(t), 30, X(t), y0, GRAY, 1, '4 3') + T(X(t), 26, k + 1, 11.5, INK, weight=700)
    for k, (s, a, z) in enumerate((('A', 520, 252), ('B', 400, 66), ('C', 235, 66), ('D', 225, 0))):
        y = 40 + 26 * k
        b += rect(X(a), y, round(X(z) - X(a), 1), 14, '#aab6d2', INK, 0, 1.1) + T(x0 - 9, y + 12, s, 13, INK, weight=700)
    b += arrow(x0, y0, x0 + W + 9, y0, INK, 1.4, 7) + line(x0, 32, x0, y0, INK, 1.2) + T(x0 + W / 2, 10, '대멸종(첫 번째~다섯 번째)', 11, INK)
    for t, s in ((540, '5.4'), (252, '2.5'), (66, '0.7'), (0, '0')):
        b += T(X(t), y0 + 15, s, 11, INK)
    b += T(x0 + W / 2, y0 + 30, '시간(억 년 전)', 11, INK)
    return svg(276, 180, b)


def fig_q_groups():
    """마무리 5: 공룡(새는 제외)과 포유류의 과의 수"""
    x0, y0, W, H = 40, 140, 222, 112
    X = lambda t: round(x0 + W * (100 - t) / 60, 1)
    Y = lambda n: round(y0 - H * n / 60, 1)
    b = line(X(66), y0, X(66), y0 - H - 2, GRAY, 1.1, '4 3') + T(X(66), y0 - H - 8, '대멸종', 11.5, INK, weight=700)
    b += smooth([(X(t), Y(n)) for t, n in ((100, 22), (90, 26), (80, 30), (72, 29), (67, 27))], 'none', INK, 2.2, closed=False) + line(X(67), Y(27), X(65.8), Y(0), INK, 2.2)
    b += smooth([(X(t), Y(n)) for t, n in ((100, 8), (85, 11), (72, 14), (67, 14), (65, 8), (62, 18), (57, 34), (50, 46), (40, 54))], 'none', INK, 2.2, closed=False, dash='6 4')
    b += T(X(88), Y(30) - 6, '공룡', 11.5, INK, weight=700) + T(X(50) - 26, Y(46) - 4, '포유류', 11.5, INK, weight=700)
    b += arrow(x0, y0, x0, y0 - H - 12, INK, 1.4, 7) + arrow(x0, y0, x0 + W + 8, y0, INK, 1.4, 7) + T(4, 12, '과의 수', 11, INK, 'start')
    for t, s in ((100, '1.0'), (66, '0.66'), (40, '0.4')):
        b += line(X(t), y0, X(t), y0 + 3, INK, 1.1) + T(X(t), y0 + 15, s, 11, INK)
    b += T(x0 + W / 2, y0 + 30, '시간(억 년 전)', 11, INK)
    return svg(276, 174, b)


_LANDS = ([(0, -20), (16, -14), (22, 4), (12, 20), (-8, 18), (-18, 2), (-14, -14)], [(-4, -18), (16, -16), (20, 2), (10, 18), (-12, 16), (-18, -2)],
          [(-10, -16), (12, -18), (20, -2), (14, 16), (-6, 20), (-20, 6)], [(-6, -18), (14, -12), (18, 6), (4, 18), (-14, 14), (-18, -4)])


def fig_q_coast():
    """마무리 6: 흩어진 대륙과 모인 대륙"""
    b = ''
    for k, (cx, at, s) in enumerate(((68, ((-36, -30), (35, -31), (-34, 31), (36, 31)), '(가)'), (208, ((-14, -14), (16, -13), (-13, 15), (17, 15)), '(나)'))):
        b += rect(cx - 65, 4, 130, 118, '#ffffff', INK, 8, 1.4)
        P = [[(cx + dx + x, 63 + dy + y) for x, y in q] for q, (dx, dy) in zip(_LANDS, at)]
        if k == 0:
            b += ''.join(smooth(q, '#c9ced8', INK, 1.4) for q in P)
        else:
            b += ''.join(smooth(q, '#c9ced8', INK, 2.8) for q in P) + ''.join(smooth(q, '#c9ced8', 'none', 0) for q in P) + rect(cx - 8, 55, 18, 18, '#c9ced8', 'none', 0, 0)
        b += T(cx, 140, s, 12, INK, weight=700)
    return svg(276, 146, b)
