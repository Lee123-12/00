"""통합과학2 Ⅱ-3-04 신재생 에너지 그림. 색 약속: 에너지의 종류는 energy.EN의 색, 신에너지 보라, 재생 에너지 초록"""
import math

from draw import BLUE, GRAY, INK, MUTED, T, Graph, arrow, car, chs, circle, group, leaf_icon, line, model, path, poly, rect, svg
from energy import EN, battery, coal, dam, generator, home, panel, steam_turbine, turbine
from geo import clip, waves
from icons import sun
from induct import lamp
from units.fig_s2_2_1_1 import CARD_L, SKY
from units.fig_s2_2_1_2 import rice
from units.fig_s2_2_1_3 import _row, fire
from units.fig_s2_2_2_1 import fat
from units.fig_s2_2_2_2 import _plant
from units.fig_s2_2_3_1 import conv
from units.fig_s2_2_3_3 import _apt

SOL, HOT, KIN, CHE, ELE = (EN[k][0] for k in ('빛에너지', '열에너지', '운동 에너지', '화학 에너지', '전기 에너지'))
NEW, REN = '#7a57b8', '#3b8f4c'
SEA, SEA_D, SAND = '#5fa3dc', '#2f6fb8', '#e6d3ac'
HYD, OXY, ION = '#dbe9fb', '#fbe3df', '#c2392b'


# ── 첫머리 ────────────────────────────────────────────────
def _o_park(cx):
    b = rect(cx - 90, 70, 180, 20, '#c9d0db', 'none', 0, 0) + ''.join(line(cx + u, 30, cx + u, 72, '#6b7488', 3) for u in (-50, 50))
    b += panel(cx - 72, 32, 130, 18, 7, False, 14)
    return b + group(car(0, 0, '#e88a6a'), cx - 46, 53, 0.56) + group(car(0, 0, '#7fc6bb'), cx + 2, 53, 0.56)


def _o_farm(cx):
    b = rect(cx - 90, 62, 180, 28, '#d9c08a', 'none', 0, 0) + ''.join(line(cx + u, 22, cx + u, 70, '#6b7488', 2.4) for u in (-58, 0, 58))
    b += ''.join(panel(cx + u, 24, 34, 12, 3, False, 7) for u in (-72, -20, 32))
    return b + ''.join(rice(cx + u, 78, 0.78) for u in (-66, -44, -22, 14, 36, 66))


def _o_lake(cx):
    b = poly([(cx - 90, 44), (cx - 58, 22), (cx - 30, 36), (cx + 6, 14), (cx + 46, 36), (cx + 70, 24), (cx + 90, 38), (cx + 90, 50), (cx - 90, 50)], '#a9cf93', '#7f9f6a', 1) + rect(cx - 90, 44, 180, 46, SEA, 'none', 0, 0)
    for u, v in ((-62, 60), (-6, 60), (-46, 76), (12, 76)):
        b += rect(cx + u - 2, v, 48, 4, '#f2c531', '#a8801c', 2, 0.8) + panel(cx + u, v, 38, 11, 3, False, 7)
    return b


def _o_wall(cx):
    b = rect(cx - 90, 72, 180, 18, '#c9d0db', 'none', 0, 0) + rect(cx - 34, 8, 62, 65, '#f3e3cc', '#8a6a42', 1, 1.2) + sun(cx - 62, 20, 10)
    for i in range(4):
        for j in range(5):
            b += rect(cx - 30 + 14 * i, 12 + 11 * j, 12.4, 9.6, '#3d63b8' if (i + j) % 4 != 3 else '#cfe6fb', '#24386b', 0, 0.8)
    return b + _apt(cx + 40, 73, 27, 40)


def fig_open():
    it = ((_o_park, SKY, '주차장 지붕', '그늘과 전기를 함께 얻는다'), (_o_farm, SKY, '논과 밭 위', '농사를 지으며 발전한다'), (_o_lake, SKY, '호수 위', '물 위에 태양 전지를 띄운다'), (_o_wall, SKY, '건물의 벽', '벽이 작은 발전소가 된다'))
    return svg(680, 120, _row(it, 0, 82))


# ── 1절 종류와 원리 ───────────────────────────────────────
def _tank(x, y, s=1.0):
    """수소 탱크. (x, y) = 아래 가운데"""
    b = rect(-24, -28, 48, 25, '#eef3fb', '#4d5668', 12, 1.4) + line(-14, -3, -14, 0, '#4d5668', 3) + line(14, -3, 14, 0, '#4d5668', 3) + T(0, -11, chs('H2', 13), 13, SEA_D, weight=700)
    return group(b, x, y, s)


def _cell_icon(x, y, s=1.0):
    b = rect(-24, -28, 24, 26, HYD, '#4d5668', 3, 1.2) + rect(0, -28, 24, 26, OXY, '#4d5668', 3, 1.2) + rect(-3, -31, 6, 32, '#ffffff', '#4d5668', 1, 1.1)
    return group(b + T(-13, -11, chs('H2', 10.5), 10.5, INK, weight=700) + T(13.5, -11, chs('O2', 10.5), 10.5, INK, weight=700), x, y, s)


def _k_h2(cx):
    return _tank(cx, 45, 1.12)


def _k_cell(cx):
    return _cell_icon(cx, 46, 1.12)


def _k_gas(cx):
    return coal(cx - 17, 42, 0.86) + arrow(cx + 1, 34, cx + 13, 34, INK, 1.8, 6) + fire(cx + 25, 45, 28)


def _k_pv(cx):
    return sun(cx - 26, 13, 7) + panel(cx - 22, 42, 40, 20, 4, False)


def _k_heat(cx):
    b = sun(cx - 28, 12, 6.6) + path(f'M{cx - 14},14 Q{cx + 4},58 {cx + 40},36', 'none', '#2f5c9a', 5) + path(f'M{cx - 14},14 Q{cx + 4},58 {cx + 40},36', 'none', '#cfe6fb', 2.4) + circle(cx + 18, 20, 5, HOT, '#7a2418', 1.1)
    return b + ''.join(line(x1, y1, cx + 18, 20, SOL, 1.4) for x1, y1 in ((cx - 7, 28), (cx + 6, 41), (cx + 23, 44)))


def _k_wind(cx):
    return ''.join(path(f'M{cx - 42},{v} q9,-5 18,0 t18,0', 'none', '#8fb8dc', 1.8) for v in (14, 26)) + turbine(cx + 14, 50, 40, 8)


def _k_hydro(cx):
    return dam(cx - 47, 4, 94, 46)


def _k_sea(cx):
    b = rect(cx - 50, 26, 100, 30, SEA, 'none', 0, 0) + path(f'M{cx - 50},27 q12,-10 24,0 t24,0 t24,0 t24,0 V34 H{cx - 50}Z', SEA, SEA_D, 1.5)
    return b + rect(cx - 9, 14, 18, 9, '#f2c531', '#a8801c', 3, 1.1) + line(cx, 23, cx, 44, '#4d5668', 2) + waves(cx - 44, cx + 44, 42, '#e6f1fa', 1.2, 14, 1.8)


def _k_geo(cx):
    b = rect(cx - 50, 24, 100, 32, '#b98d62', 'none', 0, 0) + rect(cx - 50, 42, 100, 14, '#e2572c', 'none', 0, 0) + line(cx - 50, 24, cx + 50, 24, '#5f8f4c', 2.6) + rect(cx - 13, 11, 26, 13, '#d9dee7', '#5b6578', 1, 1.1)
    return b + line(cx - 6, 24, cx - 6, 46, '#ffffff', 2.6) + line(cx + 6, 24, cx + 6, 46, '#ffffff', 2.6) + ''.join(circle(cx + u, v, r, '#ffffff', '#b7c0ce', 0.7) for u, v, r in ((10, 6, 2.6), (15, 3, 3.2)))


def _k_bio(cx):
    return leaf_icon(cx - 40, 36, 0.4) + arrow(cx + 1, 30, cx + 13, 30, INK, 1.8, 6) + fire(cx + 26, 45, 28)


def _k_waste(cx):
    b = path(f'M{cx - 31},45 C{cx - 37},32 {cx - 29},24 {cx - 21},21 L{cx - 25},14 H{cx - 11} L{cx - 15},21 C{cx - 7},24 {cx + 1},32 {cx - 5},45Z', '#6f7a92', '#3b4356', 1.2) + line(cx - 22, 21, cx - 14, 21, '#e9edf3', 2)
    return b + arrow(cx + 1, 30, cx + 13, 30, INK, 1.8, 6) + fire(cx + 26, 45, 28)


def fig_kinds():
    """신에너지와 재생 에너지의 종류"""
    b = rect(0.7, 0.7, 252, 192, '#f8f4fd', NEW, 10, 1.4) + rect(263, 0.7, 416.3, 192, '#f2f9f1', REN, 10, 1.4)
    b += T(126, 22, '신에너지', 14, NEW, weight=700) + T(471, 22, '재생 에너지', 14, REN, weight=700)

    def card(x, y, w, f, *name):
        c = clip(x, y, w, 50, group(rect(x, 0, w, 52, SKY, 'none', 0, 0) + f(x + w / 2), 0, y), 6, CARD_L)
        return c + ''.join(T(x + w / 2, y + 66 + 15 * k, v, 12, INK, weight=700) for k, v in enumerate(name))
    for k, (f, *n) in enumerate(((_k_h2, '수소'), (_k_cell, '연료 전지'), (_k_gas, '석탄의', '액화, 가스화'))):
        b += card(9.7 + 79 * k, 34, 76, f, *n)
    b += T(126, 146, '화석 연료를 다른 연료로 바꾸거나', 12, INK) + T(126, 163, '수소와 산소의 반응을 이용하는', 12, INK) + T(126, 180, '새로운 에너지', 12, INK)
    for k, (f, n) in enumerate(((_k_pv, '태양광'), (_k_heat, '태양열'), (_k_wind, '풍력'), (_k_hydro, '수력'), (_k_sea, '해양 에너지'), (_k_geo, '지열'), (_k_bio, '바이오'), (_k_waste, '폐기물'))):
        b += card(271 + 101 * (k % 4), 32 + 78 * (k // 4), 97, f, n)
    return svg(680, 194, b)


def _scene(ox, title, body, *names, h=98):
    """발전 방식 한 칸: 제목, 그림, 에너지 전환"""
    return T(ox + 108, 15, title, 13, INK, weight=700) + clip(ox + 0.7, 24, 214.6, h, group(rect(0, 0, 216, h + 2, SKY, 'none', 0, 0) + body, ox, 24), 8, CARD_L) + conv(ox + 108, 24 + h + 20, *names, bg=False)


def _mirror(x, y, a):
    return line(x, y, x, y - 9, '#6b7488', 2) + f'<g transform="translate({x},{y - 11}) rotate({a})">{rect(-10, -2, 20, 4, "#cfe6fb", "#2f5c9a", 1, 1.1)}</g>'


def fig_sunwind():
    """태양광, 태양열, 풍력 발전"""
    a = rect(0, 76, 216, 24, '#bcdca2', 'none', 0, 0) + sun(26, 22, 11) + arrow(42, 32, 62, 46, SOL, 2.4, 8) + arrow(48, 22, 92, 44, SOL, 2.4, 8) + panel(40, 78, 42, 24, 4) + panel(92, 78, 42, 24, 4)
    a += path('M140,86 C152,92 158,90 168,84', 'none', INK, 1.6) + home(184, 86, 0.96)
    b = rect(0, 76, 216, 24, SAND, 'none', 0, 0) + sun(24, 18, 10)
    for x, t in ((16, 34), (38, 27), (60, 18)):
        b += line(24 + 6, 18 + 8, x, 71, '#f2cf62', 1.3) + line(x, 71, 84, 25, SOL, 1.5) + _mirror(x, 84, t)
    b += poly([(79, 84), (81, 30), (87, 30), (89, 84)], '#c3c9d3', '#6d7685', 1.2) + circle(84, 25, 6.4, '#fff1b8', HOT, 2) + path('M89,72 H138', 'none', '#e58a78', 5) + steam_turbine(148, 70, 0.72) + generator(186, 70, 0.8) + T(116, 63, '증기', 11.4, '#a5341f', weight=700)
    c = rect(0, 82, 216, 18, '#bcdca2', 'none', 0, 0) + ''.join(path(f'M8,{v} q10,-6 20,0 t20,0', 'none', '#6fa3d6', 2.2) + poly([(47, v - 4), (56, v + 1), (47, v + 5)], '#6fa3d6') for v in (24, 42, 60)) + turbine(92, 92, 66, 10)
    c += line(96, 26, 142, 30, GRAY, 1.1) + generator(172, 34, 0.86) + T(168, 66, '날개에 이어진', 11.4, INK) + T(168, 81, '발전기가 돈다', 11.4, INK)
    return svg(680, 154, _scene(0, '태양광 발전', a, '빛', '전기') + _scene(232, '태양열 발전', b, '빛', '열', '운동', '전기') + _scene(464, '풍력 발전', c, '운동', '전기'))


def _prop(x, y, s=1.0):
    """물속 터빈의 날개"""
    return group(path('M0,0 C-9,-6 -9,-15 0,-17 C6,-12 5,-5 0,0Z M0,0 C9,6 9,15 0,17 C-6,12 -5,5 0,0Z', '#f2c531', '#7a5a10', 1.1) + circle(0, 0, 3.4, '#4d5668', 'none', 0), x, y, s)


def fig_sea():
    """조력, 파력, 지열 발전"""
    a = rect(0, 30, 100, 70, SEA, 'none', 0, 0) + rect(116, 56, 100, 44, SEA, 'none', 0, 0) + poly([(94, 100), (97, 16), (119, 16), (122, 100)], '#c3c9d3', '#6d7685', 1.3) + rect(92, 68, 32, 20, SEA, '#6d7685', 0, 1) + rect(93.4, 69, 29.4, 18, SEA, 'none', 0, 0)
    a += waves(0, 94, 31, '#e6f1fa', 1.4) + waves(121, 216, 57, '#e6f1fa', 1.4) + fat(58, 78, 88, 78, 8, '#ffffff') + _prop(108, 78, 0.6) + fat(128, 78, 160, 78, 8, '#ffffff') + T(38, 54, '바다', 12, '#ffffff', weight=700) + T(188, 82, '호수', 12, '#ffffff', weight=700)
    a += line(126, 31, 196, 31, GRAY, 1.1, '4 3') + arrow(146, 33, 146, 54, INK, 1.4, 6) + arrow(146, 54, 146, 33, INK, 1.4, 6) + T(153, 47, '높이 차이', 11.4, INK, 'start')
    b = rect(0, 46, 130, 54, SEA, 'none', 0, 0) + path('M0,48 q14,-16 28,0 t28,0 t28,0 t28,0 V56 H0Z', SEA, SEA_D, 1.6) + path('M96,64 V22 H150 V6 H168 V22 H190 V100 H128 V64Z', '#c3c9d3', '#6d7685', 1.3) + path('M104,66 V30 H156 V12 H162 V30 H180 V92 H136 V66Z', '#eef6fd', 'none', 0) + rect(104, 56, 32, 12, SEA, 'none', 0, 0) + path('M136,92 V58 H180 V92Z', SEA, 'none', 0) + path('M104,58 H180', 'none', SEA_D, 1.5)
    b += arrow(120, 80, 120, 62, '#ffffff', 2.4, 8) + arrow(126, 50, 126, 36, '#8a94a6', 2, 7) + path('M132,38 H159 V24', 'none', '#8a94a6', 2) + poly([(155, 26), (159, 18), (163, 26)], '#8a94a6') + _prop(159, 12, 0.42) + T(46, 82, '파도', 12, '#ffffff', weight=700) + T(143, 50, '공기', 11.4, INK)
    c = rect(0, 34, 216, 66, '#b98d62', 'none', 0, 0) + rect(0, 74, 216, 26, '#e2572c', 'none', 0, 0) + line(0, 34, 216, 34, '#5f8f4c', 3.4)
    c += rect(70, 34, 7, 45, '#fbdcd3', '#7a4a34', 0, 1) + rect(134, 34, 7, 45, '#cfe6fb', '#7a4a34', 0, 1) + arrow(73.5, 74, 73.5, 42, HOT, 2.4, 8) + arrow(137.5, 42, 137.5, 74, KIN, 2.4, 8) + path('M73.5,34 V20 H84', 'none', '#e58a78', 5) + steam_turbine(96, 20, 0.62) + generator(131, 20, 0.7)
    c += T(62, 58, '증기', 11.8, '#ffffff', 'end', 700) + T(150, 58, '식은 물', 11.8, '#ffffff', 'start', 700) + T(107, 93, '뜨거운 암석', 11.8, '#ffffff', weight=700)
    return svg(680, 154, _scene(0, '조력 발전', a, '위치', '운동', '전기') + _scene(232, '파력 발전', b, '운동', '전기') + _scene(464, '지열 발전', c, '열', '운동', '전기'))


def _cell(ox, oy, plain=False):
    """연료 전지의 구조. 폭 약 390"""
    X, Y = ox, oy
    f1, f2, el = ('#ffffff', '#ffffff', '#aeb4c0') if plain else (HYD, OXY, '#8a94a6')
    b = rect(X + 104, Y + 44, 64, 96, f1, INK, 0, 1.4) + rect(X + 226, Y + 44, 64, 96, f2, INK, 0, 1.4) + rect(X + 168, Y + 44, 14, 96, el, INK, 0, 1.2) + rect(X + 212, Y + 44, 14, 96, el, INK, 0, 1.2) + rect(X + 182, Y + 44, 30, 96, '#f6f1fb' if not plain else '#ffffff', INK, 0, 1.2)
    b += path(f'M{X + 175},{Y + 44} V{Y + 14} H{X + 185} M{X + 209},{Y + 14} H{X + 219} V{Y + 44}', 'none', INK, 1.6)
    return b


def fig_cell():
    """연료 전지의 구조와 에너지 전환"""
    b = _cell(0, 11) + lamp(197, 25, 10, 0.4)
    b += arrow(160, 48, 160, 27, BLUE, 1.8, 7) + arrow(234, 27, 234, 48, BLUE, 1.8, 7) + T(152, 40, '전자', 12, BLUE, 'end', 700)
    b += fat(66, 76, 112, 76, 9, SEA_D) + model('H2', 134, 68, 15, label=False) + model('H2', 146, 90, 15, label=False) + T(4, 72, '수소', 13, INK, 'start', 700) + T(4, 89, chs('H2', 12.5), 12.5, INK, 'start')
    b += fat(330, 76, 284, 76, 9, '#c2504a') + model('O2', 258, 70, 17, label=False) + T(338, 72, '산소(공기)', 13, INK, 'start', 700) + T(338, 89, chs('O2', 12.5), 12.5, INK, 'start')
    b += fat(276, 124, 330, 124, 9, '#5b9bd5') + model('H2O', 252, 122, 17, label=False) + T(338, 121, '물', 13, INK, 'start', 700) + T(338, 138, chs('H2O', 12.5), 12.5, INK, 'start')
    b += arrow(180, 96, 216, 96, ION, 2, 8) + T(197, 86, chs('H+', 12), 12, ION, weight=700) + T(175, 168, '(−)극', 11.8, INK) + T(219, 168, '(+)극', 11.8, INK)
    x = 426
    b += rect(x, 12, 253.4, 62, '#ffffff', '#c9d2e3', 8, 1.1) + T(x + 127, 32, '화력 발전', 12.6, INK, weight=700) + conv(x + 127, 53, '화학', '열', '운동', '전기', bg=False)
    b += rect(x, 86, 253.4, 62, '#f2faf8', ELE, 8, 1.4) + T(x + 127, 106, '연료 전지', 12.6, INK, weight=700) + conv(x + 127, 127, '화학', '전기', bg=False)
    return svg(680, 172, b)


# ── 2절 장점과 한계 ───────────────────────────────────────
USED = ((0, 56), (2, 50), (4, 48), (6, 54), (8, 66), (10, 74), (12, 74), (14, 76), (16, 78), (18, 84), (20, 86), (22, 74), (24, 58))


def _bell(peak, a=6, b=18.6, p=1.25, n=40):
    return [(a + (b - a) * k / n, peak * math.sin(math.pi * k / n) ** p) for k in range(n + 1)]


def _use(t):
    for (a, u), (b, v) in zip(USED, USED[1:]):
        if a <= t <= b:
            return u + (v - u) * (t - a) / (b - a)
    return USED[-1][1]


def fig_day():
    """하루 동안의 태양광 발전량과 전기 사용량"""
    g = Graph(452, 206, (0, 25), (0, 132), '시각(시)', '전기의 양', 0, 0, 20, 12, 22, 34)
    g.xdrop = 31
    s = _bell(118)
    over = [(t, v) for t, v in s if v > _use(t)]
    g.fill([*over, *[(t, _use(t)) for t, _ in reversed(over)]], '#fbe7a6')
    late = [(t / 4, _use(t / 4)) for t in range(int(over[-1][0] * 4) + 1, 97)]
    low = [(t, v) for t, v in s if t >= over[-1][0]]
    g.fill([*late, (24, 0), *reversed(low)], '#fbdcd3')
    early = [(t / 4, _use(t / 4)) for t in range(0, int(over[0][0] * 4) + 1)]
    g.fill([(0, 0), *early, *reversed([(t, v) for t, v in s if t <= over[0][0]])], '#fbdcd3')
    g.plot(s, SOL, 3).plot(_bell(34), '#8a94a6', 2.2, '5 4').plot(USED, INK, 2.4)
    for t in (6, 12, 18, 24):
        g.xtick(t)
    b = g.render() + T(g.X(12.3), g.Y(92), '남는 전기', 12.4, '#8f5d00', weight=700) + T(g.X(21), g.Y(32), '모자라는 전기', 12.4, '#a5341f', weight=700)
    for y, c, d, t in ((44, INK, None, '전기 사용량'), (72, SOL, None, '맑은 날의 태양광 발전량'), (100, '#8a94a6', '5 4', '흐린 날의 태양광 발전량')):
        b += line(470, y, 498, y, c, 3, d) + T(506, y + 4.4, t, 12.3, INK, 'start')
    return svg(680, 208, b + T(470, 142, '한낮에는 전기가 남고,', 12.3, INK, 'start') + T(470, 161, '저녁과 밤에는 모자란다.', 12.3, INK, 'start'))


def _box(x, y, w, h, body, *names):
    n = len(names)
    return clip(x, y, w, h, group(rect(0, 0, w, h + 2, SKY, 'none', 0, 0) + body, x, y), 7, CARD_L) + ''.join(T(x + w / 2, y + h + 16 + 15 * k, v, 12.2 if k == 0 else 11.4, INK if k == 0 else MUTED, weight=700 if k == 0 else 400) for k, v in enumerate(names[:n]))


def fig_store():
    """남는 전기를 저장했다가 쓰는 방법"""
    a = rect(0, 54, 124, 20, '#bcdca2', 'none', 0, 0) + sun(20, 15, 8.4) + turbine(92, 64, 46, 12) + panel(16, 60, 40, 19, 4)
    d = rect(0, 54, 124, 20, '#c9d0db', 'none', 0, 0) + home(32, 60, 0.94) + _apt(60, 60, 24, 42) + _plant(104, 60, 0.66)
    b = _box(0.7, 32, 124, 68, a, '태양광, 풍력 발전') + _box(555.3, 32, 124, 68, d, '집, 학교, 공장')
    b += fat(132, 52, 190, 34, 12, ELE) + fat(132, 84, 172, 98, 12, ELE) + T(190, 18, '남을 때', 12.4, INK, 'end', 700)
    b += rect(200, 1, 280, 56, '#eef7ee', CHE, 9, 1.4) + battery(242, 29, 1.5, 0.8) + T(284, 25, '에너지 저장 장치', 12.8, INK, 'start', 700) + T(284, 43, '커다란 배터리에 저장한다', 11.8, INK, 'start')
    b += rect(180, 68, 320, 68, '#f8f4fd', NEW, 9, 1.4) + model('H2O', 210, 95, 16, label=False) + T(210, 126, '물을 분해', 11.8, INK, weight=700) + arrow(242, 98, 270, 98, INK, 2, 8) + _tank(304, 111, 1.05) + T(304, 127, '수소', 11.8, INK, weight=700) + arrow(338, 98, 366, 98, INK, 2, 8) + _cell_icon(402, 111, 1.05) + T(402, 127, '연료 전지', 11.8, INK, weight=700)
    b += T(462, 92, '물로', 11.6, MUTED) + T(462, 107, '되돌아간다', 11.6, MUTED)
    return svg(680, 138, b + fat(488, 34, 547, 52, 12, ELE) + fat(508, 98, 547, 84, 12, ELE) + T(490, 18, '모자랄 때', 12.4, INK, 'start', 700))


# ── 3절 지속가능한 발전 ───────────────────────────────────
def fig_trend():
    """세계의 태양광 발전량과 우리나라의 신재생 에너지 비중"""
    b, base = '', 130
    b += T(0, 13, '세계의 태양광 발전량 (TWh)', 12.6, INK, 'start', 700) + line(0, base, 318, base, INK, 1.3)
    for k, (y, v) in enumerate(((2015, 256), (2022, 1333), (2024, 2142), (2025, 2778))):
        x, h = 22 + 76 * k, 92 * v / 2778
        b += rect(x, round(base - h, 1), 46, round(h, 1), SOL, 'none', 0, 0) + T(x + 23, round(base - h - 6, 1), str(v), 12.2, INK, weight=700) + T(x + 23, base + 17, f'{y}년', 12, INK)
    b += T(362, 13, '우리나라 발전량 중 신재생 에너지 등의 비중 (%)', 12.6, INK, 'start', 700) + line(362, base, 680, base, INK, 1.3)
    for k, (y, v) in enumerate((('2020년', 8.6), ('2025년', 12.7), ('2030년(예상)', 23.1))):
        x, h = 392 + 98 * k, 92 * v / 23.1
        last = k == 2
        b += rect(x, round(base - h, 1), 50, round(h, 1), '#d5ead6' if last else REN, REN, 0, 1.4, ' stroke-dasharray="5 3"' if last else '') + T(x + 25, round(base - h - 6, 1), str(v), 12.2, INK, weight=700) + T(x + 25, base + 17, y, 12, INK)
    return svg(680, 150, b)


def fig_school():
    """학교에서 신재생 에너지를 활용하는 방법"""
    g = 132
    b = rect(0, 26, 680, g - 26, SKY, 'none', 0, 0) + rect(0, g, 680, 62, '#b98d62', 'none', 0, 0) + rect(0, g, 680, 6, '#8fbf6d', 'none', 0, 0) + sun(28, 50, 11)
    b += rect(66, 66, 212, 67, '#f6ead4', '#8a6a42', 1, 1.3) + ''.join(rect(78 + 25 * i, 74 + 20 * j, 15, 12, '#cfe6fb', '#5b7fa8', 1, 0.9) for i in range(8) for j in range(2)) + rect(161, 114, 22, 19, '#a8794a', '#6b4a30', 0, 1.1)
    b += ''.join(panel(74 + 50 * k, 63, 36, 13, 3, False, 9) for k in range(4))
    b += path(f'M316,{g} V92 Q366,62 416,92 V{g}Z', '#dfe6f0', '#5b6578', 1.3) + rect(330, 100, 72, 12, '#cfe6fb', '#5b7fa8', 1, 0.9) + T(366, 126, '체육관', 11.6, INK, weight=700)
    for k in range(3):
        x = 330 + 28 * k
        b += path(f'M{x},{g} V{g + 42} Q{x + 8},{g + 52} {x + 16},{g + 42} V{g}', 'none', '#ffffff', 5) + path(f'M{x},{g} V{g + 42} Q{x + 8},{g + 52} {x + 16},{g + 42} V{g}', 'none', HOT, 2.6)
    b += ''.join(line(u, 96, u, g, '#6b7488', 3) for u in (470, 566)) + panel(452, 98, 124, 17, 7, False, 13) + group(car(0, 0, '#e88a6a'), 474, 116, 0.5) + group(car(0, 0, '#7fc6bb'), 520, 116, 0.5)
    b += rect(616, 98, 40, 34, '#eef7ee', CHE, 3, 1.4) + battery(636, 115, 0.72, 0.8)
    b = clip(0.7, 26, 678.6, 168, b, 8, CARD_L)
    for x, y, lx, ly, t in ((172, 14, 172, 47, '옥상의 태양 전지로 전기를 만든다'), (514, 14, 514, 79, '주차장에 태양 전지 지붕을 단다'),):
        b += T(x, y, t, 12.3, INK, weight=700) + line(x, y + 5, lx, ly, GRAY, 1.1)
    b += T(636, 73, '남는 전기를', 12, INK, weight=700) + T(636, 88, '저장한다', 12, INK, weight=700)
    b += T(312, 160, '여름에는 건물의 열을', 12.2, '#ffffff', 'end', 700) + T(312, 177, '땅속으로 내보낸다', 12.2, '#ffffff', 'end', 700)
    return svg(680, 196, b + T(422, 160, '겨울에는 땅속의 열을', 12.2, '#ffffff', 'start', 700) + T(422, 177, '건물로 끌어온다', 12.2, '#ffffff', 'start', 700))


def fig_ex_region():
    b = ''
    w1 = rect(0, 0, 78, 60, SKY, 'none', 0, 0) + poly([(0, 58), (22, 30), (40, 40), (60, 24), (78, 44), (78, 60), (0, 60)], '#a9cf93', '#7f9f6a', 1) + ''.join(path(f'M{x},{y} q7,-4 14,0 t14,0', 'none', '#6fa3d6', 1.8) for x, y in ((6, 12), (30, 8), (44, 16)))
    w2 = rect(0, 0, 78, 60, SKY, 'none', 0, 0) + sun(20, 18, 9) + rect(0, 42, 78, 20, '#d9c08a', 'none', 0, 0) + line(0, 42, 78, 42, '#a8874e', 1.2)
    w3 = rect(0, 0, 78, 60, SKY, 'none', 0, 0) + rect(0, 26, 78, 36, SEA, 'none', 0, 0) + poly([(54, 60), (62, 18), (78, 14), (78, 60)], '#a98a6a', '#6b4a30', 1) + waves(0, 60, 27, '#e6f1fa', 1.3) + line(0, 46, 57, 46, '#ffffff', 1.3, '4 3') + arrow(28, 30, 28, 45, INK, 1.4, 5) + arrow(28, 45, 28, 30, INK, 1.4, 5)
    for k, (s, n, t, u) in enumerate(((w1, 'A', '산등성이', '일 년 내내 바람이 세다'), (w2, 'B', '넓은 평지', '맑은 날이 많다'), (w3, 'C', '바닷가', '밀물과 썰물 때 바닷물의'))):
        y = 64 * k
        b += clip(0.7, y + 0.7, 78, 56, group(s, 0.7, y), 6, CARD_L) + T(90, y + 20, n, 13.4, INK, 'start', 700) + T(107, y + 20, t, 12.4, INK, 'start', 700) + T(90, y + 38, u, 11.8, INK, 'start')
        b += T(90, y + 54, '높이 차이가 크다', 11.8, INK, 'start') if k == 2 else ''
    return svg(278, 186, b)


def fig_ex_kind():
    """태양광, 풍력, 지열 발전의 비교 (예제 1)"""
    b = ''
    for k, (f, n, t) in enumerate(((_k_pv, '(가)', '태양광 발전'), (_k_wind, '(나)', '풍력 발전'), (_k_geo, '(다)', '지열 발전'))):
        y = 58 * k
        b += clip(0.7, y + 0.7, 104, 50, group(rect(0, 0, 106, 54, SKY, 'none', 0, 0) + f(52), 0.7, y + 0.7), 6, CARD_L) + T(118, y + 31, n, 12.6, INK, 'start', 700) + T(146, y + 31, t, 12.6, INK, 'start')
    return svg(278, 168, b)


# ── 마무리 문제 ───────────────────────────────────────────
def fig_q_two():
    def node(x, y, w, s, h=26):
        return rect(x, y, w, h, '#ffffff', INK, 5, 1.2) + T(x + w / 2, y + h / 2 + 4.2, s, 12, INK)
    b = T(0, 13, '(가) 태양광 발전', 12.4, INK, 'start', 700) + node(0.7, 22, 52, '햇빛') + arrow(56, 35, 76, 35, INK, 1.6, 7) + node(80, 22, 84, '태양 전지') + arrow(168, 35, 188, 35, INK, 1.6, 7) + node(192, 22, 85, '전기 에너지')
    b += T(0, 78, '(나) 태양열 발전', 12.4, INK, 'start', 700) + node(0.7, 87, 52, '햇빛') + arrow(56, 100, 76, 100, INK, 1.6, 7) + node(80, 87, 197, '거울로 모아 물을 끓인다') + arrow(178, 116, 178, 132, INK, 1.6, 7)
    return svg(278, 162, b + node(80, 135, 84, '㉠을 돌린다') + arrow(168, 148, 188, 148, INK, 1.6, 7) + node(192, 135, 85, '전기 에너지'))


def fig_q_cell():
    b = _cell(-58, 10, True) + lamp(139, 24, 9, 0.35, True)
    b += arrow(6, 82, 42, 82, INK, 1.8, 8) + T(22, 72, '수소', 12.4, INK, weight=700) + arrow(272, 82, 236, 82, INK, 1.8, 8) + T(255, 72, '산소', 12.4, INK, weight=700) + arrow(236, 130, 272, 130, INK, 1.8, 8) + T(255, 120, '㉠', 13, INK, weight=700)
    return svg(278, 152, b)


Q_WIND = ((0, 38), (2, 46), (4, 40), (6, 30), (8, 22), (10, 18), (12, 24), (14, 20), (16, 30), (18, 40), (20, 34), (22, 44), (24, 38))


def fig_q_day():
    g = Graph(278, 186, (0, 25.5), (0, 100), '시각(시)', '전기의 양', 0, 0, 14, 8, 20, 34)
    g.xdrop = 31
    g.plot(_bell(66), INK, 2.4).plot(Q_WIND, INK, 2, '5 4').plot([(t, u * 0.98) for t, u in USED], '#8a94a6', 2.6)
    for t in (6, 12, 18, 24):
        g.xtick(t)
    return svg(278, 188, g.render() + T(g.X(3.4), g.Y(63), '전기 사용량', 11.8, '#5b6578', weight=700) + T(g.X(12.3), g.Y(44), '태양광', 11.8, INK, weight=700) + T(g.X(2.6), g.Y(24), '풍력', 11.8, INK, weight=700))


def fig_q_tide():
    b = rect(1, 42, 122, 86, '#dfe5ee', 'none', 0, 0) + rect(155, 76, 122, 52, '#dfe5ee', 'none', 0, 0) + line(1, 42, 123, 42, INK, 1.4) + line(155, 76, 277, 76, INK, 1.4) + poly([(122, 128), (126, 26), (152, 26), (156, 128)], '#aeb4c0', INK, 1.3) + rect(121, 94, 36, 20, '#ffffff', INK, 0, 1.2) + line(1, 128, 277, 128, INK, 1.4)
    b += _prop(139, 104, 0.58) + arrow(74, 104, 112, 104, INK, 2.2, 9) + arrow(166, 104, 204, 104, INK, 2.2, 9) + T(50, 68, '바다', 12.6, INK, weight=700) + T(238, 98, '호수', 12.6, INK, weight=700) + T(139, 17, '방조제', 12, INK)
    b += line(156, 42, 236, 42, GRAY, 1.1, '4 3') + arrow(206, 44, 206, 74, INK, 1.4, 6) + arrow(206, 74, 206, 44, INK, 1.4, 6) + T(213, 63, '높이 차이', 11.6, INK, 'start')
    return svg(278, 132, b)
