"""통합과학2 Ⅱ-2-01 온실 효과와 지구 온난화 그림. 색 약속: 태양 복사 노랑(SOL), 지구 복사(적외선) 빨강(IR), 대류·전도와 물의 증발 파랑(AIR)"""
import math

from draw import BLUE, GRAY, GREEN, INK, MUTED, ORANGE, RED, T, Graph, arrow, ball, circle, ellipse, group, line, mix, model, path, poly, rect, svg
from astro import ray, wl_color
from geo import broadleaf, clip, cloud, conifer, fish, grad, rain, starfield, waves
from icons import person, sun, thermometer
from lab import beaker
from units.fig_s2_1_2_3 import _smooth
from units.fig_s2_2_1_1 import CARD_L, SKY
from units.fig_s2_2_1_3 import SEA, _row

SOL, SOL_D, IR, IR_D, AIR, AIR_D = '#f0b429', '#8f5d00', '#d1483f', '#a5302a', '#5b9bd8', '#2b5f93'
GRASS, GRASS_D = '#a9cf93', '#5f8f4c'
COLD = '#3a6fd8'

# 자료: 이산화 탄소 농도(ppm) = 1955년까지 남극 로돔 얼음 속 공기, 1960년부터 하와이 마우나로아 관측값
CO2 = ((1850, 284.7), (1860, 286.2), (1870, 287.5), (1880, 290.7), (1890, 294.2), (1900, 295.8), (1910, 299.7), (1920, 303.0), (1930, 307.2), (1940, 310.4), (1950, 310.7), (1955, 313.0),
       (1960, 316.9), (1965, 320.0), (1970, 325.7), (1975, 331.1), (1980, 338.8), (1985, 346.4), (1990, 354.5), (1995, 361.0), (2000, 369.7), (2005, 380.0), (2010, 390.1), (2015, 401.0), (2020, 414.2), (2023, 421.1), (2025, 427))
# 지구 평균 기온 변화(0.01 °C): 1850~1900년 평균과의 차이, 1850~2025년 (영국 기상청 HadCRUT5)
TEMP = (-7, 10, 14, 10, 6, 7, 3, -12, -5, 6, -5, -11, -20, -3, -14, -4, -4, -4, 0, 4, 3, -2, 5, 4, -1, -1, -5, 28, 37, 7, 5, 15, 9, 3, -12, -10, -5, -13, -2, 11, -14, -4, -15, -14, -12, -8, 8, 10, -11, 2,
        13, 7, -8, -18, -24, -5, 4, -14, -15, -17, -16, -18, -12, -11, 10, 17, -6, -19, -7, 2, 5, 12, 2, 4, 5, 8, 24, 13, 15, -3, 19, 26, 21, 8, 23, 20, 24, 39, 39, 38, 51, 39, 33, 33, 46, 36, 22, 25, 22, 19,
        10, 27, 36, 42, 23, 14, 8, 30, 32, 29, 23, 33, 29, 32, 5, 15, 21, 24, 19, 33, 27, 15, 27, 41, 19, 25, 15, 47, 37, 45, 56, 61, 39, 58, 41, 41, 46, 60, 64, 54, 72, 70, 49, 53, 60, 74, 64, 78, 94, 69,
        70, 85, 91, 91, 83, 97, 94, 96, 83, 96, 104, 90, 94, 99, 104, 119, 130, 121, 112, 126, 129, 114, 117, 148, 155, 143)
YEARS = tuple(range(1850, 2026))


def _mean(k=5):
    """앞뒤 k년을 함께 평균한 값 (2k+1년 평균)"""
    return [(y, sum(TEMP[i - k:i + k + 1]) / (2 * k + 1) / 100) for i, y in enumerate(YEARS) if k <= i < len(YEARS) - k]


# ── 화살표 ────────────────────────────────────────────────
def fat(x1, y1, x2, y2, w, c, op=1):
    """굵기 w인 곧은 화살표 (굵기가 에너지의 양을 나타낸다)"""
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    hl, hw = max(7, w * 0.55 + 5), w / 2 + max(3.4, w * 0.24)
    bx, by, px, py = x2 - ux * hl, y2 - uy * hl, -uy, ux
    P = [(x1 + px * w / 2, y1 + py * w / 2), (bx + px * w / 2, by + py * w / 2), (bx + px * hw, by + py * hw), (x2, y2), (bx - px * hw, by - py * hw), (bx - px * w / 2, by - py * w / 2), (x1 - px * w / 2, y1 - py * w / 2)]
    return f'<g opacity="{op}">{poly(P, c)}</g>'


def _band(d, w, c):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'


def n2o(cx, cy, s):
    """산화 이질소 분자 (N-N-O)"""
    return ball(cx - s, cy, round(0.58 * s, 1), 'N') + ball(cx + s, cy, round(0.57 * s, 1), 'O') + ball(cx, cy, round(0.58 * s, 1), 'N')


def _gas(cx, cy, k, s=9):
    """온실 기체 분자 (작게, 글자 없이)"""
    return model(('CO2', 'H2O')[k], cx, cy, s, label=False)


# ── 첫머리 ────────────────────────────────────────────────
def fig_open():
    """온실 효과가 없을 때와 있을 때의 지구"""
    d, f = grad([(0, '#aebfd6'), (1, '#e9eff7')])
    a = d + rect(0, 0, 332, 134, f, 'none', 0, 0) + poly([(0, 84), (38, 46), (62, 66), (104, 26), (146, 68), (172, 50), (214, 84)], '#dfe8f4', '#9db2cc', 1.1) + poly([(104, 26), (90, 40), (99, 44), (106, 39), (114, 45), (120, 41)], '#ffffff', 'none', 0)
    a += rect(0, 82, 332, 54, '#f2f6fb', 'none', 0, 0) + path('M120,134 C132,112 160,98 332,92 V134Z', '#cfe2f3', '#9db8d6', 1) + path('M176,112 l20,8 l14,-10 M196,120 l-6,14 M232,102 l10,12 l26,-4 M242,114 l4,20 M282,104 l12,10 l22,-8 M294,114 l-4,20', 'none', '#8fb0d2', 1.1)
    a += ''.join(path(f'M{u},{v} v-17 M{u},{v - 8} l-6,-6 M{u},{v - 11} l6,-6', 'none', '#7d8593', 1.6) for u, v in ((26, 106), (62, 112), (92, 102)))
    b = rect(348, 0, 332, 134, SKY, 'none', 0, 0) + cloud(444, 24, 58) + cloud(560, 34, 46) + poly([(348, 84), (386, 46), (410, 66), (452, 30), (494, 68), (520, 50), (562, 84)], '#b9d3a4', '#7f9f6a', 1.1)
    b += rect(348, 82, 332, 54, '#bcdca2', 'none', 0, 0) + path('M468,134 C480,112 508,98 680,92 V134Z', '#8fc4ec', '#5b98c8', 1) + waves(580, 676, 100, '#4a86c0', 1.3) + waves(576, 676, 111, '#4a86c0', 1.3)
    b += ''.join(broadleaf(u, v, h) for u, v, h in ((372, 104, 32), (410, 112, 35), (440, 100, 28))) + fish(560, 109, 0.8) + person(470, 106, 25)
    out = ''
    for x, body, t, lv, c, u, s in ((0, a, '−18 °C', 0.22, COLD, '온실 효과가 없다고 할 때', '바다와 땅이 모두 얼어붙는다'), (348, b, '15 °C', 0.6, RED, '실제 지구', '물이 액체로 있어 생물이 살 수 있다')):
        body += rect(x + 238, 10, 84, 64, '#ffffff', '#b8c2d4', 7, 1.1) + thermometer(x + 256, 63, 44, lv, c) + T(x + 292, 35, '약', 11, INK) + T(x + 292, 53, t, 13.5, c, weight=700)
        out += clip(x + 0.6, 0.6, 330.8, 117, body, 8, CARD_L) + T(x + 166, 135, u, 12.5, INK, weight=700) + T(x + 166, 152, s, 11.5, MUTED)
    return svg(680, 156, out)


# ── 1절 ───────────────────────────────────────────────────
def _LX(v):
    return 50 + 200 * (math.log10(v) + 1)


def _planck(temp, top, h):
    """파장 눈금이 로그일 때의 복사 세기(가장 센 곳 = 높이 h)"""
    P = []
    for k in range(0, 241):
        lam = 10 ** (-1 + 3 * k / 240)
        x = 14388 / (lam * temp)
        P.append((_LX(lam), 0 if x > 500 else lam ** -4 / (math.exp(x) - 1)))
    m = max(v for _, v in P)
    return [(x, top + h - h * v / m) for x, v in P]


def fig_spec():
    """태양 복사와 지구 복사의 파장"""
    y0, h = 136, 94
    b = rect(_LX(0.1), 24, _LX(0.38) - _LX(0.1), y0 - 24, '#f3effa', 'none', 0, 0) + rect(f'{_LX(0.76):.1f}', 24, f'{_LX(100) - _LX(0.76):.1f}', y0 - 24, '#fcf1ee', 'none', 0, 0)
    n = 40
    for k in range(n):
        u, v = 0.38 * 2 ** (k / n), 0.38 * 2 ** ((k + 1) / n)
        b += rect(f'{_LX(u):.2f}', 24, f'{_LX(v) - _LX(u) + 0.4:.2f}', y0 - 24, mix(wl_color(1000 * (u + v) / 2), '#ffffff', 0.62), 'none', 0, 0)
    for t, c, d in ((5800, SOL, SOL_D), (255, IR, IR_D)):
        P = [(x, y) for x, y in _planck(t, y0 - h, h) if y < y0 - 0.15]
        b += f'<g opacity="0.55">{poly([(P[0][0], y0)] + P + [(P[-1][0], y0)], c)}</g>' + path('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in P), 'none', d, 2)
    for u, v, t in ((0.1, 0.38, '자외선'), (0.38, 0.76, '가시광선'), (0.76, 100, '적외선')):
        b += T((_LX(u) + _LX(v)) / 2, 17, t, 12, INK, weight=700)
    b += T(_LX(1.9), 66, '태양 복사', 13, SOL_D, 'start', 700) + T(_LX(1.9), 83, '표면 온도 약 5800 K', 11, INK, 'start') + T(_LX(36), 58, '지구 복사', 13, IR_D, 'start', 700) + T(_LX(40), 75, '약 255 K', 11, INK, 'start') + T(_LX(40), 90, '(−18 °C)', 11, INK, 'start')
    b += line(_LX(0.1), y0, _LX(100) + 8, y0, INK, 1.2) + line(_LX(0.1), 24, _LX(0.1), y0, INK, 1.2) + ''.join(line(_LX(v), y0, _LX(v), y0 + 4, INK, 1.2) + T(_LX(v), y0 + 18, t, 11, INK) for v, t in ((0.1, '0.1'), (1, '1'), (10, '10'), (100, '100')))
    b += T(_LX(100), y0 + 35, '파장(μm)', 11.5, INK, 'end') + T(38, 78, '에', 11.5, INK) + T(38, 92, '너', 11.5, INK) + T(38, 106, '지', 11.5, INK)
    b += arrow(_LX(1.1), y0 + 31, _LX(0.4), y0 + 31, MUTED, 1.4, 7) + T(_LX(1.25), y0 + 35, '파장이 짧다', 11, MUTED, 'start') + T(_LX(9), y0 + 35, '파장이 길다', 11, MUTED, 'end') + arrow(_LX(10), y0 + 31, _LX(26), y0 + 31, MUTED, 1.4, 7)
    return svg(680, 176, b)


def _layers(w, y1, y2, h):
    """우주, 대기, 지표의 띠"""
    d, f = grad([(0, '#9cc8ec'), (1, '#e6f3fb')])
    return rect(0, 0, w, y1, '#1b2550', 'none', 0, 0) + starfield(4, 3, 82, y1 - 8, 5, 7) + starfield(200, 3, 180, y1 - 8, 12, 9) + d + rect(0, y1, w, y2 - y1, f, 'none', 0, 0) + rect(0, y2, w, h - y2, GRASS, 'none', 0, 0) + path(f'M0,{y2} H{w}', 'none', GRASS_D, 1.4)


def fig_budget():
    """지구의 에너지 출입. 화살표의 굵기 = 에너지의 양"""
    y1, y2, h, q = 44, 196, 236, 0.24
    b = _layers(680, y1, y2, h)
    # 태양 복사: 들어오는 100이 반사 30, 지표 45, 대기 25로 나뉜다
    x = 108
    b += rect(x, 0, 24, 70, SOL, 'none', 0, 0) + _band(f'M{x + 3.6},69 V86 A19,19 0 0 1 {x - 34.4},86 V26', 7.2, SOL) + poly([(x - 43.4, 27), (x - 34.4, 12), (x - 25.4, 27)], SOL)
    b += fat(x + 12.6, 69, x + 12.6, y2, 10.8, SOL) + _band(f'M{x + 21},69 V88 Q{x + 21},104 {x + 38},104', 6, SOL) + poly([(x + 37, 96), (x + 50, 104), (x + 37, 112)], SOL)
    b += T(x + 32, 18, '태양 복사', 12, '#ffffff', 'start', 700) + T(x + 32, 35, '100', 13.5, '#ffd25e', 'start', 700)
    b += T(x - 58, 74, '반사', 11.5, INK) + T(x - 58, 91, '30', 13.5, SOL_D, weight=700) + T(x + 56, 102, '대기가 흡수', 11.5, INK, 'start') + T(x + 56, 119, '25', 13.5, SOL_D, 'start', 700) + T(x - 2, 164, '지표가 흡수', 11.5, INK, 'end') + T(x - 2, 181, '45', 13.5, SOL_D, 'end', 700)
    # 대류·전도, 물의 증발
    b += fat(268, y2, 268, 128, 7, AIR) + T(282, 158, '대류와 전도,', 11.5, INK, 'start') + T(282, 173, '물의 증발', 11.5, INK, 'start') + T(282, 190, '29', 13.5, AIR_D, 'start', 700)
    # 지표가 내보내는 적외선 104 = 대기가 흡수 100 + 우주로 4
    b += fat(402, y2, 402, 104, 24, IR) + _band(f'M426,{y2} V24', 2, IR) + poly([(420.5, 25), (426, 12), (431.5, 25)], IR) + T(434, 64, '4', 13.5, IR_D, 'start', 700) + T(380, 138, '대기가 흡수', 11.5, INK, 'end') + T(380, 155, '100', 13.5, IR_D, 'end', 700)
    # 대기가 내보내는 적외선
    b += fat(486, 96, 486, 12, 16, IR) + T(500, 74, '66', 13.5, IR_D, 'start', 700) + fat(566, 104, 566, y2, 21, IR) + T(582, 150, '88', 13.5, IR_D, 'start', 700) + T(582, 133, '대기에서', 11.5, INK, 'start') + T(582, 167, '지표로', 11.5, INK, 'start')
    b += T(520, 19, '우주로 나가는 지구 복사', 11.5, '#ffffff', 'start') + T(520, 36, '4 + 66 = 70', 13, '#ffb3a8', 'start', 700)
    b += T(10, 20, '우주', 12, '#ffffff', 'start', 700) + T(10, 62, '대기', 12, AIR_D, 'start', 700) + T(10, 222, '지표', 12, '#2f5c22', 'start', 700)
    b += T(410, 215, '지표가 내보내는 적외선', 11.5, INK) + T(410, 231, '104', 13.5, IR_D, weight=700)
    out = clip(0.6, 0.6, 678.8, h - 1.2, b, 8, CARD_L)
    for k, (c, t) in enumerate(((SOL, '태양 복사'), (IR, '지구 복사(적외선)'), (AIR, '복사가 아닌 방법으로 옮겨 가는 에너지'))):
        u = (120, 220, 370)[k]
        out += rect(u, h + 10, 20, 9, c, 'none', 1, 0) + T(u + 26, h + 19, t, 11.3, INK, 'start')
    return svg(680, h + 24, out)


# ── 2절 ───────────────────────────────────────────────────
def _scene(x0, w, h, gas=(), g=24):
    """하늘과 땅, 온실 기체 분자"""
    d, f = grad([(0, '#8fbfe8'), (1, '#e6f3fb')])
    return d + rect(x0, 0, w, h, f, 'none', 0, 0) + rect(x0, h - g, w, g + 4, GRASS, 'none', 0, 0) + line(x0, h - g, x0 + w, h - g, GRASS_D, 1.4) + ''.join(_gas(x0 + u, v, k) for u, v, k in gas)


def fig_green():
    """온실 효과가 일어나는 과정"""
    w, h, gas = 216, 142, ((30, 60, 0), (88, 80, 1), (104, 50, 0), (158, 78, 0), (199, 46, 1))
    out = ''
    for k, (t, u) in enumerate((('태양 복사가 대기를 지나', '지표를 데운다'), ('데워진 지표가', '적외선을 내보낸다'), ('온실 기체가 적외선을 흡수했다가', '다시 내보내 일부가 지표로 돌아온다'))):
        x = 232 * k
        s = _scene(x, w, h, gas)
        if k == 0:
            s += sun(x + 14, 12, 15) + ''.join(ray(x + u, 12, x + u + 24, h - 25, SOL, 2.6, 7, 2.6) for u in (50, 120, 172))
        elif k == 1:
            s += ''.join(ray(x + u, h - 26, x + u2, v, IR, 2.4, n, 3.4) for u, u2, v, n in ((30, 30, 74, 3), (104, 104, 64, 4), (158, 158, 92, 2), (64, 60, 10, 8)))
        else:
            s += ''.join(ray(x + u, v, x + u2, v2, IR, 2.4, n, 3.4) for u, u2, v, v2, n in ((30, 24, 74, h - 26, 3), (104, 112, 64, h - 26, 4), (158, 164, 92, h - 26, 2), (30, 26, 47, 8, 3), (104, 110, 38, 8, 2), (158, 162, 65, 8, 4)))
        out += clip(x + 0.6, 0.6, w - 1.2, h, s, 8, CARD_L) + circle(x + 15, h + 17, 8.6, INK, 'none', 0) + T(x + 15, h + 21.3, k + 1, 11.5, '#ffffff', weight=700)
        out += T(x + 30, h + 21, t, 11.6, INK, 'start') + T(x + 30, h + 37, u, 11.6, INK, 'start')
        if k < 2:
            out += poly([(x + w + 3, h / 2 - 7), (x + w + 13, h / 2), (x + w + 3, h / 2 + 7)], GRAY)
    return svg(680, h + 44, out)


def fig_gases():
    """온실 기체"""
    m = lambda k: (lambda cx: model(k, cx, 32, 21, start=270 if k == 'CH4' else None))
    it = ((m('H2O'), '#eaf3fc', '수증기', '물이 증발해 생기고,', '온실 효과를 가장 많이 낸다'), (m('CO2'), '#f1f1f4', '이산화 탄소', '화석 연료를 태우고', '숲을 없앨 때 늘어난다'),
          (m('CH4'), '#f6f3ea', '메테인', '소의 트림, 논, 쓰레기', '매립지에서 나온다'), (lambda cx: n2o(cx, 32, 17), '#eef3ff', '산화 이질소', '질소 비료를 준 땅에서', '많이 나온다'))
    return svg(680, 118, _row(it, 0, 62))


def fig_ex_jar():
    """이산화 탄소를 넣은 병과 공기만 든 병의 온도 변화"""
    b = ''
    for x, t, k in ((66, 'A', 1), (212, 'B', 0)):
        b += path(f'M{x - 26},82 V34 Q{x - 26},22 {x - 9},18 V10 H{x + 9} V18 Q{x + 26},22 {x + 26},34 V82Z', '#eef6fd', '#5b7fae', 1.5) + rect(x - 8, 4, 16, 9, '#8a94a6', '#5b6578', 1.5, 1) + thermometer(x, 70, 40, 0.62 if k else 0.5, RED, 6)
        if k:
            b += ''.join(model('CO2', x + u, v, 6, label=False) for u, v in ((-16, 36), (17, 46), (-16, 56), (17, 66), (-16, 74)))
        b += T(x + (-36 if k else 36), 52, t, 13, INK, weight=700)
    b += circle(139, 34, 13, '#ffe9a8', '#c98a2e', 1.4) + rect(133, 45, 12, 9, '#a9b1bf', '#5b6578', 1.5, 1) + ''.join(arrow(139 + s * 17, 34 + 0.4 * d, 139 + s * 38, 34 + d, SOL, 2, 7) for s in (-1, 1) for d in (-8, 8)) + T(139, 70, '전등', 11, INK)
    g = Graph(278, 142, (0, 13.2), (20, 45), '시간(분)', '온도(°C)', oy=86, L=34, R=22, Tm=22, B=34)
    g.xdrop = 30
    g.plot(_smooth([(0, 23), (2, 29), (4, 33.6), (6, 37), (8, 39.4), (10, 41), (12, 42)]), RED, 2.4).plot(_smooth([(0, 23), (2, 28.2), (4, 32), (6, 34.8), (8, 36.7), (10, 38), (12, 38.8)]), BLUE, 2.4)
    for x in (4, 8, 12):
        g.xtick(x)
    for y in (20, 30, 40):
        g.ytick(y)
    return svg(278, 226, b + g.render() + T(g.X(12) + 7, g.Y(42) + 3, 'A', 12.5, RED, 'start', 700) + T(g.X(12) + 7, g.Y(38.8) + 8, 'B', 12.5, BLUE, 'start', 700))


# ── 3절 ───────────────────────────────────────────────────
def fig_boost():
    """온실 기체가 늘어나기 전과 늘어난 뒤의 에너지 흐름"""
    w, h, out = 332, 142, ''
    few = ((84, 66, 1), (172, 64, 0), (246, 70, 1), (298, 62, 0))
    many = ((18, 60, 0), (80, 58, 1), (84, 78, 0), (126, 66, 0), (166, 58, 1), (172, 78, 0), (212, 68, 0), (252, 58, 0), (258, 78, 1), (300, 60, 0))
    for k, (gas, up, down, lv, t, u) in enumerate(((few, 20, 9, 0.42, '온실 기체가 늘어나기 전', '들어온 만큼 나가 온도가 일정하다'), (many, 26, 16, 0.74, '온실 기체가 늘어난 뒤', '더 높은 온도에서 다시 들어온 만큼 나간다'))):
        x = 348 * k
        s = _scene(x, w, h, gas, 28)
        s += fat(x + 46, 4, x + 46, h - 28, 14, SOL) + fat(x + 126, h - 28, x + 126, 88, up, IR) + fat(x + 212, 88, x + 212, h - 28, down, IR) + fat(x + 126, 50, x + 126, 4, 14, IR)
        s += T(x + 46, h - 9, '태양 복사', 11.3, INK) + T(x + 126, h - 9, '지표의 방출', 11.3, INK) + T(x + 214, h - 9, '대기의 재복사', 11.3, INK) + thermometer(x + 304, h - 12, 46, lv, RED)
        if k:
            s += T(x + 62, 24, '그대로', 11.5, INK, 'start', 700) + T(x + 142, 34, '그대로', 11.5, INK, 'start', 700)
            s += T(x + 148, 106, '늘어남', 11.5, IR_D, 'start', 700) + T(x + 230, 106, '늘어남', 11.5, IR_D, 'start', 700)
        out += clip(x + 0.6, 0.6, w - 1.2, h, s, 8, CARD_L) + T(x + w / 2, h + 18, t, 12.5, INK, weight=700) + T(x + w / 2, h + 35, u, 11.5, MUTED)
    return svg(680, h + 40, out)


def fig_tank():
    """구멍이 난 물통: 들어온 만큼 나가는 물"""
    b = ''
    for k, (lv, hole, jet, t, u) in enumerate(((40, 9, 9, '들어온 만큼 나간다', '수면의 높이가 일정하다'), (52, 5, 5.4, '구멍을 조금 막으면', '나가는 물이 줄어 차오른다'), (68, 5, 9, '수면이 높아지면', '다시 들어온 만큼 나간다'))):
        x, y = 58 + 212 * k, 100
        g = rect(x, y - lv, 96, lv, '#9ccaec', 'none', 0, 0) + line(x, y - lv, x + 96, y - lv, '#3f7fb8', 1.4) + path(f'M{x},{y - 84} V{y} H{x + 96} V{y - 84}', 'none', '#5b6578', 3)
        g += rect(x + 93, y - 6 - hole, 7, hole, '#9ccaec', 'none', 0, 0) + path(f'M{x + 98},{y - 6 - hole / 2} q{14 + k * 5},1 {20 + k * 8},{22}', 'none', '#6db0e4', jet)
        g += path(f'M{x - 14},{y - 92} H{x + 22} q8,0 8,8', 'none', '#8a94a6', 9) + rect(x + 26.5, y - 85, 8, 85 - lv, '#6db0e4', 'none', 0, 0)
        if k:
            g += rect(x + 92, y - 16, 9, 5, '#7b4fb3', '#4c2f78', 1, 0.8)
        if k == 1:
            g += arrow(x + 66, y - lv + 14, x + 66, y - lv - 16, RED, 3, 9)
        if k == 2:
            g += line(x + 4, y - 40, x + 92, y - 40, '#ffffff', 1.4, '4 3')
        if not k:
            g += T(x + 44, y - 72, '태양 복사', 11.3, SOL_D, 'start', 700) + T(x + 104, y - 22, '지구 복사', 11.3, IR_D, 'start', 700) + T(x + 48, y - 18, '지표의 온도', 11.3, INK, weight=700) + arrow(x + 82, y - 28, x + 82, y - 39, INK, 1.4, 6)
        b += g + T(x + 48, y + 26, t, 12, INK, weight=700) + T(x + 48, y + 42, u, 11.8, INK)
        if k < 2:
            b += poly([(x + 142, y - 66), (x + 154, y - 58), (x + 142, y - 50)], GRAY)
    return svg(636, 146, b)


def _gbox(ox, w, h, yr, ylab, yt, dy):
    g = Graph(w, h, (1845, 2032), yr, '연도(년)', ylab, ox=ox, L=36, R=10, Tm=26, B=36)
    g.xdrop = 31
    for x in (1850, 1900, 1950, 2000):
        g.xtick(x)
    for y in yt:
        g.ytick(y, None if dy is None else dy(y))
    return g


def fig_co2temp():
    """대기 중 이산화 탄소 농도와 지구 평균 기온의 변화"""
    a = _gbox(0, 330, 200, (270, 446), '이산화 탄소 농도(ppm)', (280, 320, 360, 400, 440), None)
    a.plot(CO2, '#555b69', 2.8)
    c = _gbox(350, 330, 200, (-0.4, 1.75), '기온 변화(°C)', (0, 0.5, 1.0, 1.5), lambda v: f'{v:.1f}' if v else '0')
    c.y0 = -0.4
    pts = [(y, v / 100) for y, v in zip(YEARS, TEMP)]
    b = a.render()
    X, Y = c.X, c.Y
    b += line(X(1845), Y(-0.4), 676, Y(-0.4), INK, 1.2) + arrow(X(1845), Y(-0.4), X(1845), 6, INK, 1.2, 8) + arrow(660, Y(-0.4), 676, Y(-0.4), INK, 1.2, 8) + T(676, Y(-0.4) + 31, '연도(년)', 11.5, INK, 'end') + T(X(1845) + 8, 14, '기온 변화(°C)', 11.5, INK, 'start')
    b += line(X(1845), Y(0), X(2028), Y(0), GRAY, 1, '4 3') + ''.join(line(X(1845) - 3, Y(v), X(1845) + 3, Y(v), INK, 1.2) + T(X(1845) - 7, Y(v) + 4, t, 11, INK, 'end') for v, t in ((0, '0'), (0.5, '0.5'), (1, '1.0'), (1.5, '1.5')))
    b += ''.join(line(X(v), Y(-0.4) - 3, X(v), Y(-0.4) + 3, INK, 1.2) + T(X(v), Y(-0.4) + 15, v, 11, INK) for v in (1850, 1900, 1950, 2000))
    b += path('M' + ' L'.join(f'{X(u):.1f},{Y(v):.1f}' for u, v in pts), 'none', '#eab0aa', 1.2) + path('M' + ' L'.join(f'{X(u):.1f},{Y(v):.1f}' for u, v in _mean()), 'none', IR, 2.8)
    b += T(a.X(2020) - 4, a.Y(427) + 1, '2025년 427', 11.5, INK, 'end', 700) + circle(a.X(2025), a.Y(427), 3.2, '#555b69', '#ffffff', 1) + T(a.X(1853), a.Y(284.7) - 14, '1850년 285', 11.5, INK, 'start', 700)
    b += circle(X(2025), Y(1.43), 3.2, IR, '#ffffff', 1) + T(X(2016), Y(1.5), '2025년 1.4', 11.5, INK, 'end', 700)
    b += line(X(1862), Y(1.36), X(1876), Y(1.36), '#eab0aa', 1.6) + T(X(1879), Y(1.36) + 4, '해마다의 값', 11, INK, 'start') + line(X(1862), Y(1.1), X(1876), Y(1.1), IR, 2.8) + T(X(1879), Y(1.1) + 4, '11년 평균', 11, INK, 'start')
    return svg(680, 202, b)


def _c_glacier(cx):
    b = rect(cx - 80, 0, 160, 70, SKY, 'none', 0, 0) + poly([(cx - 80, 52), (cx - 52, 20), (cx - 30, 34), (cx, 8), (cx + 34, 36), (cx + 54, 22), (cx + 80, 50), (cx + 80, 70), (cx - 80, 70)], '#a99f92', '#6f675c', 1)
    b += path(f'M{cx},8 L{cx - 18},24 C{cx - 14},32 {cx - 16},38 {cx - 8},44 C{cx - 2},47 {cx + 4},46 {cx + 8},42 C{cx + 12},36 {cx + 10},30 {cx + 21},25Z', '#f7fbff', '#9db8d6', 1) + path(f'M{cx - 18},24 C{cx - 30},40 {cx - 36},52 {cx - 34},64 M{cx + 21},25 C{cx + 26},38 {cx + 32},50 {cx + 36},64', 'none', '#2f6fb8', 1.5, '4 3')
    return b + ellipse(cx + 2, 63, 27, 5.4, '#7fb6e2', '#4a86c0', 1) + path(f'M{cx},47 C{cx + 4},52 {cx - 2},55 {cx + 1},59', 'none', '#7fb6e2', 2.4)


def _palm(x, y, s=1.0):
    b = path('M0,0 C2,-10 1,-18 5,-27', 'none', '#8a5f3c', 3)
    b += ''.join(path(q, '#6aa84f', '#38761d', 0.8) for q in ('M5,-27 q-10,-8 -18,0 q9,-2 18,0Z', 'M5,-27 q10,-8 18,0 q-9,-2 -18,0Z', 'M5,-27 q-10,0 -13,10 q6,-7 13,-10Z', 'M5,-27 q10,0 13,10 q-6,-7 -13,-10Z', 'M5,-27 q-2,-10 -10,-12 q4,6 10,12Z'))
    return group(b, x, y, s)


def _c_island(cx):
    b = rect(cx - 80, 0, 160, 44, SKY, 'none', 0, 0) + path(f'M{cx - 62},62 C{cx - 40},36 {cx - 14},30 {cx + 6},32 C{cx + 34},34 {cx + 48},48 {cx + 62},62Z', '#ead7a4', '#b59a5c', 1) + _palm(cx - 24, 38, 0.86)
    b += rect(cx + 4, 20, 20, 15, '#f3e3cc', '#8a6a42', 0, 1) + poly([(cx, 21), (cx + 14, 10), (cx + 28, 21)], '#c0633f', '#7f3c22', 1) + rect(cx + 11, 26, 6, 9, '#8a6a42', 'none', 0, 0)
    b += f'<g opacity="0.82">{rect(cx - 80, 40, 160, 32, "#5fa3dc", "none", 0, 0)}</g>' + waves(cx - 80, cx + 80, 40, '#2f6fb8', 1.5) + line(cx - 78, 55, cx + 78, 55, '#ffffff', 1.4, '4 3')
    return b + arrow(cx + 62, 56, cx + 62, 40, RED, 2.6, 8)


def _c_storm(cx):
    b = rect(cx - 80, 0, 80, 70, '#fdeec4', 'none', 0, 0) + rect(cx, 0, 80, 70, '#b4bfcf', 'none', 0, 0) + sun(cx - 50, 24, 12) + thermometer(cx - 18, 54, 38, 0.88, RED) + rect(cx - 80, 60, 80, 10, '#d8b98a', 'none', 0, 0)
    b += cloud(cx + 40, 18, 56, '#8a94a6', '#5b6578') + rain(cx + 28, 30, 26, 4, 20) + rain(cx + 54, 30, 22, 4, 20) + rect(cx, 54, 80, 16, '#a58a5e', 'none', 0, 0) + waves(cx + 2, cx + 80, 54, '#7a5a34', 1.4)
    return b + line(cx, 0, cx, 70, '#ffffff', 2)


def _coral(x, y, c, d, s=1.0):
    return group(path('M0,0 C-1,-8 -8,-10 -9,-20 M-4,-9 C-12,-10 -15,-14 -15,-20 M0,-4 C1,-12 2,-16 0,-26 M1,-10 C6,-12 9,-16 9,-22 M6,-13 C12,-13 15,-17 16,-22', 'none', d, 5.4) + path('M0,0 C-1,-8 -8,-10 -9,-20 M-4,-9 C-12,-10 -15,-14 -15,-20 M0,-4 C1,-12 2,-16 0,-26 M1,-10 C6,-12 9,-16 9,-22 M6,-13 C12,-13 15,-17 16,-22', 'none', c, 3.4), x, y, s)


def _c_coral(cx):
    b = rect(cx - 80, 0, 160, 70, SEA, 'none', 0, 0) + path(f'M{cx - 80},60 q40,-8 80,-2 t80,-2 V72 H{cx - 80}Z', '#d9c596', '#9a8455', 1)
    b += _coral(cx - 60, 62, '#e8795a', '#a8431c', 1.0) + _coral(cx - 26, 61, '#d86aa0', '#8f2f62', 1.12) + fish(cx - 42, 20, 0.86) + fish(cx - 18, 14, 0.7, '#f2d467', '#a8812f', True)
    b += _coral(cx + 24, 61, '#f8f8f4', '#a9aeb8', 1.12) + _coral(cx + 58, 62, '#f8f8f4', '#a9aeb8', 1.0)
    return b + poly([(cx - 5, 26), (cx + 6, 33), (cx - 5, 40)], '#ffffff', 'none', 0)


def fig_effects():
    """지구 온난화가 일으키는 변화"""
    it = ((_c_glacier, SKY, '빙하가 줄어든다', '점선이 예전의 빙하이다'), (_c_island, SKY, '해수면이 높아진다', '낮은 섬과 해안이 잠긴다'), (_c_storm, SKY, '기상 이변이 잦아진다', '폭염과 집중호우가 늘어난다'), (_c_coral, SEA, '생물의 서식지가 변한다', '산호가 하얗게 변해 죽는다'))
    return svg(680, 104, _row(it, 0, 66))


def _ice(x, y, s=1.0):
    return group(path('M-22,0 L-16,-20 L-4,-25 L9,-21 L20,-13 L22,0Z', '#eef6fd', '#7fa8cf', 1.3) + path('M-16,-20 L-8,-10 L-10,0 M-8,-10 L9,-21', 'none', '#b7d0e8', 1), x, y, s)


def fig_ex_ice():
    """물에 뜬 얼음과 받침 위의 얼음"""
    b = ''
    for x, t, k in ((68, '(가)', 0), (210, '(나)', 1)):
        g, y = beaker(x, 16, 112, 88, 0.52)
        b += g
        if k:
            b += path(f'M{x - 30},104 L{x - 24},50 Q{x},44 {x + 24},50 L{x + 30},104Z', '#b9a78c', '#7a6a4e', 1.2) + _ice(x, 49, 0.92)
        else:
            b += f'<g opacity="0.92">{path(f"M{x - 25},{y - 2} L{x - 20},{y + 20} L{x - 3},{y + 30} L{x + 15},{y + 23} L{x + 25},{y - 2} L{x + 12},{y - 6} L{x - 12},{y - 5}Z", "#eef6fd", "#7fa8cf", 1.3)}</g>'
        b += line(x - 66, y, x - 55, y, RED, 2) + T(x, 124, t, 12.5, INK, weight=700) + T(x, 140, ('물에 뜬 얼음', '물 밖의 돌 위에 놓인 얼음')[k], 11.3, INK)
    return svg(278, 146, b)


SEASON = (('봄', '#f4bccb', '#8f2f52'), ('여름', '#8fc97c', '#22591a'), ('가을', '#efb068', '#7a4306'), ('겨울', '#b3cfee', '#254a7c'))


def _seasons(y, st, h=26, plain=False):
    """한 해를 계절로 나눈 띠. st = 봄, 여름, 가을, 겨울이 시작하는 날(1월 1일부터 센 날)"""
    X = lambda d: 104 + 562 * (d - 1) / 365
    e = list(st) + [366]
    b = ''
    for (n, c, d), u, v in zip(SEASON, st, list(st[1:]) + [366]):
        b += rect(f'{X(u):.1f}', y, f'{X(v) - X(u):.1f}', h, c, 'none', 0, 0)
    b += rect(f'{X(1):.1f}', y, f'{X(st[0]) - X(1):.1f}', h, SEASON[3][1], 'none', 0, 0) + rect(f'{X(1):.1f}', y, f'{X(366) - X(1):.1f}', h, 'none', INK, 0, 1.1) + ''.join(line(X(u), y, X(u), y + h, INK, 1.1) for u in st)
    return b, X, e


def fig_season():
    """우리나라 계절 길이의 변화"""
    b = ''
    for y, t, st, day, ln in ((16, '1912~1940년', (77, 162, 260, 333), ('3월 18일', '6월 11일', '9월 17일', '11월 29일'), (85, 98, 73, 109)), (64, '1991~2020년', (60, 151, 269, 338), ('3월 1일', '5월 31일', '9월 26일', '12월 4일'), (91, 118, 69, 87))):
        s, X, e = _seasons(y, st)
        b += s + T(94, y + 18, t, 12, INK, 'end', 700)
        for k in range(3):
            b += T((X(e[k]) + X(e[k + 1])) / 2, y + 18, f'{SEASON[k][0]} {ln[k]}일', 12, SEASON[k][2], weight=700)
        b += T((X(1) + X(st[0])) / 2, y + 18, f'겨울 {ln[3]}일', 12, SEASON[3][2], weight=700) + T((X(st[3]) + X(366)) / 2, y + 18, '겨울', 11.5, SEASON[3][2], weight=700)
        b += ''.join(T(X(u), y - 5, d, 10.8, INK) for u, d in zip(st, day))
    b += ''.join(line(X(d), 93, X(d), 98, INK, 1) + T(X(d), 110, f'{m}월', 10.8, MUTED, 'start' if m == 1 else 'middle') for m, d in ((1, 1), (3, 60), (5, 121), (7, 182), (9, 244), (11, 305)))
    return svg(680, 114, b)


# ── 마무리 문제 ───────────────────────────────────────────
def fig_q_balance():
    """지구의 복사 평형"""
    b = rect(0.6, 0.6, 276.8, 158, '#ffffff', '#9aa3b2', 6, 1.1) + line(1, 40, 277, 40, '#9aa3b2', 1, '5 4') + rect(1, 128, 276, 30, '#e3e6eb', 'none', 0, 0) + line(1, 128, 277, 128, INK, 1.3)
    b += T(8, 17, '우주', 11.5, INK, 'start', 700) + T(8, 57, '대기', 11.5, INK, 'start', 700) + T(8, 148, '지표', 11.5, INK, 'start', 700)
    b += arrow(96, 10, 96, 126, INK, 3, 10) + arrow(96, 74, 62, 14, INK, 2, 9) + arrow(96, 86, 134, 98, INK, 2, 9) + T(106, 24, '태양 복사 100', 11.5, INK, 'start', 700) + T(66, 33, '반사 30', 11.5, INK, 'end') + T(140, 90, '대기가 흡수', 11.5, INK, 'start') + T(140, 106, 'A', 13, INK, 'start', 700) + T(88, 114, '지표가 흡수 45', 11.5, INK, 'end')
    b += arrow(232, 80, 232, 14, INK, 3.4, 11) + T(232, 98, '지구 복사 B', 11.5, INK, weight=700)
    return svg(278, 160, b)


def fig_q_air():
    """대기가 없을 때와 있을 때"""
    b = ''
    for x, k in ((0, 0), (144, 1)):
        s = rect(x, 0, 134, 124, '#ffffff', 'none', 0, 0) + rect(x, 96, 134, 30, '#e3e6eb', 'none', 0, 0) + line(x, 96, x + 134, 96, INK, 1.3)
        if k:
            s += rect(x, 40, 134, 24, '#f0f2f6', 'none', 0, 0) + ''.join(circle(x + u, v, 2.6, '#5b6578', 'none', 0) for u, v in ((8, 46), (26, 58), (58, 45), (74, 58), (104, 46), (126, 57), (44, 56), (92, 52)))
            s += arrow(x + 64, 95, x + 64, 60, INK, 2.4, 9) + arrow(x + 86, 40, x + 86, 8, INK, 2.4, 9) + arrow(x + 104, 64, x + 104, 95, INK, 2.4, 9) + T(x + 116, 84, 'A', 12.5, INK, weight=700)
        else:
            s += arrow(x + 86, 95, x + 86, 8, INK, 2.4, 9) + T(x + 94, 52, '지구', 10.8, INK, 'start') + T(x + 94, 66, '복사', 10.8, INK, 'start')
        s += arrow(x + 26, 8, x + 26, 95, INK, 2.4, 9, 1) + T(x + 34, 20, '태양 복사', 10.8, INK, 'start') + T(x + 67, 115, '지표', 11.5, INK)
        b += clip(x + 0.6, 0.6, 132.8, 123, s, 6, '#9aa3b2') + T(x + 67, 142, ('(가) 대기가 없을 때', '(나) 대기가 있을 때')[k], 11.8, INK, weight=700)
    return svg(278, 148, b)


def fig_q_graph():
    """이산화 탄소 농도와 기온 변화 (문제용)"""
    g = Graph(278, 176, (1955, 2027), (300, 440), '연도(년)', '농도(ppm)', L=36, R=40, Tm=26, B=36)
    g.xdrop = 31
    g.plot([p for p in CO2 if p[0] >= 1960], INK, 2.6)
    k = lambda v: 300 + 60 * v
    g.plot([(y, k(v)) for y, v in _mean() if y >= 1960], '#6b7385', 2.2, '6 4')
    for x in (1960, 1980, 2000, 2020):
        g.xtick(x)
    for y in (320, 360, 400, 440):
        g.ytick(y)
    b, xr = g.render(), 278 - 40
    b += line(xr, 20, xr, g.Y(300), INK, 1.2) + ''.join(line(xr - 3, g.Y(k(v)), xr + 3, g.Y(k(v)), INK, 1.2) + T(xr + 7, g.Y(k(v)) + 4, t, 11, INK, 'start') for v, t in ((0.5, '0.5'), (1, '1.0'), (1.5, '1.5')))
    b += T(274, 14, '기온 변화(°C)', 11.5, INK, 'end') + T(g.X(1990), g.Y(374), '이산화 탄소 농도', 11.3, INK, 'end', 700) + T(g.X(1996), g.Y(322), '기온 변화', 11.3, '#4d5565', 'start', 700)
    return svg(278, 178, b)


def fig_q_planet():
    """지구와 금성의 온실 효과"""
    b = rect(0.6, 0.6, 276.8, 150, '#ffffff', '#9aa3b2', 6, 1.1) + ''.join(line(1, y, 277, y, '#c3c9d3', 1) for y in (50, 78, 114)) + ''.join(line(x, 1, x, 150, '#c3c9d3', 1) for x in (102, 189))
    for x, t, c in ((145, '지구', '#d5dae3'), (233, '금성', '#b4bcc9')):
        b += circle(x, 17, 11, c, '#5b6578', 1.2) + T(x, 43, t, 11.8, INK, weight=700)
    b += path('M137,12 q5,-5 9,-2 q-1,6 -6,7Z M146,19 q5,-2 7,1 q-2,5 -6,4Z', '#8a94a6', 'none', 0) + path('M223,13 q10,4 20,-1 M222,18 q11,4 22,0 M225,23 q8,3 16,0', 'none', '#7d8593', 1)
    for y, t in ((68, ('대기의 주성분',)), (92, ('온실 효과가', '없다고 할 때')), (130, ('실제 표면의', '평균 온도'))):
        b += ''.join(T(51, y + 15 * k, u, 11.3, INK, weight=700) for k, u in enumerate(t))
    for x, v in ((145, ('질소, 산소', '약 −18 °C', '약 15 °C')), (233, ('이산화 탄소', '약 −47 °C', '약 464 °C'))):
        b += T(x, 68, v[0], 11.5, INK) + T(x, 100, v[1], 12, INK) + T(x, 137, v[2], 12, INK)
    return svg(278, 152, b)
