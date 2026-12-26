"""통합과학2 Ⅱ-1-02 생태계의 평형 그림. 색 약속: 영양단계 LV(생산자 초록, 1차·2차·3차 소비자는 노랑에서 적갈로), 에너지 주황, 분해자 갈색"""
import math
import random

from draw import BLUE, GRAY, GREEN, INK, MUTED, ORANGE, RED, T, Graph, arrow, circle, ellipse, group, line, mix, path, poly, rect, svg
from eco import frog, grasshopper, hawk, mushroom, snake, tall_grass
from fossil import shrew
from geo import bird, broadleaf, clip, rabbit
from icons import person, sun
from units.fig_s2_1_2_3 import _smooth
from units.fig_s2_2_1_1 import CARD_L, DECO, DECO_F, SKY, fox, germs

LV = (('#dff0d8', '#2f7d3a'), ('#fdf1c7', '#a8821a'), ('#fbdcc0', '#b3590f'), ('#f6c9c2', '#a8452f'))
NAMES = ('생산자', '1차 소비자', '2차 소비자', '3차 소비자')
WHITE = (('#ffffff', INK), ('#eef0f4', INK), ('#d9dee7', INK), ('#bfc7d4', INK))


def rice(x, y, s=1.0):
    """이삭이 익은 벼 (높이 약 34)"""
    b = ''.join(path(f'M{u},0 Q{u + q * 0.4:.1f},-18 {u + q:.1f},-26', 'none', '#6a9e3a', 1.6) for u, q in ((-5, -9), (-1, -2), (3, 6), (6, 12)))
    for u, q in ((-3, -12), (1, 3), (5, 14)):
        b += path(f'M{u},0 Q{u + q * 0.2:.1f},-24 {u + q * 0.6:.1f},-30 Q{u + q * 0.9:.1f},-33 {u + q:.1f},-24', 'none', '#b08a2a', 1.3)
        b += ''.join(ellipse(u + q * (0.62 + 0.13 * k), -31 + (0.4, 0.2, 2.6, 6.4)[k], 2, 1.3, '#e6bb48', '#94701c', 0.5, 60 if q > 0 else 120) for k in range(4))
    return group(b, x, y, s)


def cow(x, y, s=1.0):
    """젖소 (폭 약 62, 높이 약 40)"""
    d = '#4a4038'
    b = ''.join(rect(u, -13, 4.4, 13, '#fbf8f3', d, 1, 0.9) for u in (-20, -13, 9, 16))
    b += path('M-25,-31 C-20,-35 14,-35 20,-32 C24,-29 24,-14 20,-11 C8,-8 -14,-8 -22,-11 C-28,-15 -28,-27 -25,-31Z', '#fbf8f3', d, 1.1) + path('M-25,-29 q-6,6 -4,16', 'none', d, 1.2)
    b += path('M-14,-33 C-18,-26 -10,-20 -4,-24 C2,-28 -2,-34 -14,-33Z M8,-20 C4,-14 12,-9 18,-12 C22,-16 16,-24 8,-20Z', d, 'none', 0)
    b += path('M17,-33 C20,-40 30,-40 33,-34 L37,-28 C37,-24 31,-22 27,-24 L20,-24Z', '#fbf8f3', d, 1.1) + ellipse(34.6, -27, 3.6, 3, '#efb9ae', d, 0.8) + path('M20,-37 l-5,-1 l3,4Z M23,-39 l0,-5 M28,-39.6 l2,-4.6', '#fbf8f3', d, 1.1) + circle(28, -33, 1.1, INK, 'none', 0)
    return group(b, x, y, s)


# ── 첫머리 ────────────────────────────────────────────────
def fig_open():
    """토끼가 끝없이 늘어나지 않는 까닭"""
    a = rect(0, 0, 332, 124, SKY, 'none', 0, 0) + rect(0, 34, 332, 90, '#d9c79a', 'none', 0, 0)
    rnd = random.Random(11)
    P = [(22 + 37 * i + (12 if j % 2 else 0) + rnd.uniform(-3, 3), 52 + 17 * j + rnd.uniform(-1.5, 1.5)) for j in range(5) for i in range(9)]
    a += ''.join(rabbit(p, q, 0.42 + 0.03 * ((q - 52) // 17)) for p, q in sorted(P, key=lambda t: t[1]))
    b = rect(348, 0, 332, 124, SKY, 'none', 0, 0) + rect(348, 34, 332, 90, '#cfe6b8', 'none', 0, 0)
    b += ''.join(tall_grass(348 + u, v, 0.9) for u, v in ((22, 66), (96, 58), (152, 112), (206, 60), (300, 112), (60, 112), (258, 74))) + rabbit(400, 96, 0.62) + rabbit(452, 82, 0.5) + rabbit(536, 104, 0.58)
    b += fox(630, 104, 0.92, 1.15) + hawk(490, 30, 0.72)
    out = clip(0.6, 0.6, 330.8, 122, a, 8, CARD_L) + clip(348.6, 0.6, 330.8, 122, b, 8, CARD_L)
    return svg(680, 146, out + T(166, 141, '상상: 모두 살아남아 끝없이 늘어난다', 12.5, INK, weight=700) + T(514, 141, '실제: 먹이는 한정되고 천적이 있다', 12.5, INK, weight=700))


# ── 1절 ───────────────────────────────────────────────────
def _nd(name, x, y, lv=None, w=78):
    """먹이 관계의 생물 하나 (78 × 44). (x, y) = 가운데"""
    d = {'벼': lambda: rice(x, y + 8, 0.78), '풀': lambda: tall_grass(x - 9, y + 8, 1.0) + tall_grass(x + 8, y + 8, 1.1, '#7bb35c'), '도토리나무': lambda: broadleaf(x, y + 8, 28),
         '메뚜기': lambda: grasshopper(x - 2, y + 5, 0.84), '개구리': lambda: frog(x, y + 7, 0.88), '뱀': lambda: snake(x - 3, y + 6, 0.78), '토끼': lambda: rabbit(x, y + 8, 0.54), '쥐': lambda: shrew(x + 4, y + 4, 0.9),
         '매': lambda: hawk(x, y - 5, 0.66), '여우': lambda: fox(x - 2, y + 8, 0.46, 1.15)}
    f, c = LV[lv] if lv is not None else ('#ffffff', '#b8c2d4')
    return rect(x - w / 2, y - 22, w, 44, f, c, 7, 1.3) + d[name]() + T(x, y + 19, name, 11, INK, weight=700)


def fig_web():
    """먹이 그물과 그 속의 먹이 사슬"""
    ys = (224, 159, 94, 29)
    b = rect(1, 1, 208, 253, '#fff7ef', '#f0cda9', 8, 1.2)
    for k, y in enumerate(ys):
        b += T(62, y - 2, NAMES[k], 12, LV[k][1], weight=700) + T(62, y + 14, f'영양단계 {k + 1}', 10.5, MUTED)
    at = {'벼': (158, 224), '메뚜기': (158, 159), '개구리': (158, 94), '뱀': (158, 29), '도토리나무': (340, 224), '풀': (500, 224), '쥐': (340, 159), '토끼': (500, 159), '여우': (630, 94), '매': (420, 29)}
    gy = '#8a94a6'
    for x1, y1, x2, y2 in ((199, 212, 299, 173), (340, 200, 340, 184), (500, 200, 500, 184), (460, 208, 381, 174), (306, 135, 199, 46), (358, 135, 400, 54), (488, 135, 440, 54), (381, 148, 588, 102), (541, 146, 590, 114), (199, 29, 378, 29)):
        b += arrow(x1, y1, x2, y2, gy, 1.7, 8)
    for y in ys[:3]:
        b += arrow(158, y - 24, 158, y - 41, ORANGE, 4.4, 10)
    b += ''.join(_nd(n, *q, {'벼': 0, '메뚜기': 1, '개구리': 2, '뱀': 3}.get(n)) for n, q in at.items())
    return svg(680, 255, b)


def _heat(x, y, h, w=2.4, n=1, c=ORANGE):
    return ''.join(path(f'M{x + 10 * (k - (n - 1) / 2):.1f},{y} q-6,{-h / 6:.1f} 0,{-h / 3:.1f} q6,{-h / 6:.1f} 0,{-h / 3:.1f} V{y - h + 6}', 'none', c, w) + path(f'M{x + 10 * (k - (n - 1) / 2) - 5:.1f},{y - h + 8} l5,-9 l5,9Z', c, c, 0.5) for k in range(n))


def fig_flow():
    """영양단계를 따라 흐르는 에너지"""
    b, base = sun(36, 92, 17), 136
    b += arrow(64, 92, 106, 92, '#e59a1a', 9, 18) + T(36, 130, '빛에너지', 12, '#b3590f', weight=700)
    xs, E, H, D = (164, 316, 456, 588), (1000, 100, 15, 3), (650, 60, 8, 2), (250, 25, 4, 1)
    for k, (x, e, h, d, bh, w) in enumerate(zip(xs, E, H, D, (84, 62, 48, 40), (104, 92, 86, 84))):
        b += rect(x - w / 2, base - bh, w, bh, LV[k][0], LV[k][1], 6, 1.5) + T(x, base - bh / 2 - 3, NAMES[k], 12.5, LV[k][1], weight=700) + T(x, base - bh / 2 + 15, e, 14, INK, weight=700)
        b += _heat(x, base - bh - 4, 28, (4.4, 3.2, 2.4, 1.8)[k]) + T(x + 14, base - bh - 14, f'열 {h}', 11.5, '#b3590f', 'start')
        b += line(x, base + 3, x, base + 20, DECO, (4.4, 3, 2.2, 1.6)[k]) + path(f'M{x - 6},{base + 18} h12 l-6,9Z', DECO, 'none', 0) + T(x + 10, base + 17, d, 11.5, DECO, 'start')
        if k < 3:
            x1, x2 = x + w / 2 + 3, xs[k + 1] - (92, 86, 84)[k] / 2 - 3
            b += arrow(x1, base - 20, x2, base - 20, LV[0][1], (6, 4, 2.6)[k], (15, 12, 9)[k]) + T((x1 + x2) / 2 - 2, base - 29, E[k + 1], 11.5, LV[0][1], weight=700)
    b += rect(112, base + 29, 518, 30, DECO_F, DECO, 6, 1.4) + T(371, base + 49, '분해자(세균, 곰팡이, 버섯)  280', 12.5, DECO, weight=700)
    b += mushroom(150, base + 56, 0.72) + germs(596, base + 44, 0.8) + arrow(632, base + 44, 662, base + 44, ORANGE, 3.4, 11) + T(648, base + 32, '열 280', 11.5, '#b3590f')
    return svg(680, 200, b)


def caterpillar(x, y, s=1.0):
    """기어가는 애벌레 (폭 약 52)"""
    b = ''.join(line(u, -2, u - 1, 5, '#4b6b1f', 1.6) for u in (-18, -9, 0, 9, 17))
    b += ''.join(circle(u, v, 7.4, f, '#5b7d26', 1.1) for u, v, f in ((-20, -5, '#b7d56a'), (-11, -8, '#c8e07f'), (-1, -9, '#b7d56a'), (9, -8, '#c8e07f'), (18, -7, '#b7d56a')))
    b += circle(26, -10, 7, '#8fb345', '#5b7d26', 1.1) + circle(28.6, -11.6, 1.3, INK, 'none', 0) + path('M24,-16.6 q0,-5 -3,-7 M28,-16.6 q1,-5 4,-6', 'none', '#5b7d26', 1.2)
    return group(b, x, y, s)


def _band(x0, y0, x1, y1, h, f):
    """폭이 h인 휘어진 띠. (x0, y0)·(x1, y1)은 띠의 위쪽 끝"""
    m = (x0 + x1) / 2
    return path(f'M{x0},{y0} C{m},{y0} {m},{y1} {x1},{y1} V{y1 + h} C{m},{y1 + h} {m},{y0 + h} {x0},{y0 + h}Z', f, 'none', 0) + poly([(x1 - 0.5, y1 - 5), (x1 + 13 + h * 0.12, y1 + h / 2), (x1 - 0.5, y1 + h + 5)], f, 'none', 0)


def fig_eaten():
    """애벌레가 먹은 잎에 든 에너지가 가는 곳. 띠의 폭은 에너지양에 비례한다"""
    b = path('M16,98 C30,58 96,46 136,74 C120,112 52,124 16,98Z', '#a9d18e', '#3f7d33', 1.4) + path('M16,98 C54,90 96,84 136,74 M52,91 L62,66 M84,85 L94,63 M66,89 L80,108', 'none', '#3f7d33', 1.1)
    b += path('M100,50 C104,66 122,66 128,58 L146,72 L136,40Z', '#ffffff', 'none', 0) + caterpillar(72, 68, 1.0) + T(76, 134, '애벌레가 먹은 잎', 12.5, INK, weight=700)
    x0, y0 = 172, 32
    b += rect(x0, y0, 74, 90, '#8cc07a', 'none', 0, 0) + T(x0 + 38, y0 + 50, '100', 17, '#ffffff', weight=700)
    y = y0
    for h, y1, f, c, n, t, u in ((45, 8, '#b08a5a', DECO, '50', '배설물', '분해자에게 간다'), (30, 72, '#ec9f4f', '#b3590f', '33', '호흡', '생명활동에 쓰이고 열이 되어 나간다'), (15, 122, '#5f9f57', '#2f7d3a', '17', '애벌레의 몸', '애벌레를 먹는 새에게 전달될 수 있다')):
        b += _band(x0 + 74, y, 372, y1, h, f) + T(400, y1 + h / 2 + 5, n, 15, c, 'start', 700) + T(428, y1 + h / 2 - 3, t, 12.5, c, 'start', 700) + T(428, y1 + h / 2 + 13, u, 11.5, INK, 'start')
        y += h
    return svg(680, 146, b)


# ── 2절 ───────────────────────────────────────────────────
def _pyr(cx, bottom, rows, h=27, gap=2, size=11.5, lv=LV):
    """막대를 아래(생산자)부터 쌓는다. rows = [(폭, 글자)]"""
    b = ''
    for k, (w, t) in enumerate(rows):
        y = bottom - (k + 1) * h - k * gap
        b += rect(cx - w / 2, y, w, h, lv[k][0], lv[k][1], 3, 1.3) + T(cx, y + h / 2 + 4, t, size, INK, weight=700)
    return b


def fig_pyramid():
    """개체 수, 생물량, 에너지양 피라미드"""
    b = ''.join(T(76, 142 - 29 * k - 9.5, NAMES[k], 11.5, LV[k][1], 'end', 700) for k in range(4))
    for cx, t, u, r in ((184, '개체 수', '초원 0.4 ha의 식물과 동물(개체)', ('584만', '71만', '35만', '3')), (384, '생물량', '샘에 사는 생물(g/m²)', ('809', '37', '11', '1.5')), (584, '에너지양', '같은 샘의 생물(kcal/m²·년)', ('20810', '3368', '383', '21'))):
        b += _pyr(cx, 142, tuple(zip((184, 128, 82, 40), r)))
        b += T(cx, 161, t, 13, INK, weight=700) + T(cx, 178, u, 11.3, MUTED)
    return svg(680, 184, b)


def fig_food():
    """사람의 먹이와 에너지"""
    b = ''
    for y, rows in ((0, ((190, rice, '곡식', '1000'), (400, None, '사람', '100'))), (76, ((190, rice, '곡식', '1000'), (400, cow, '소', '100'), (610, None, '사람', '10')))):
        b += rect(0.6, y + 0.6, 678.8, 66, '#fbfcfe', '#d5dbe7', 8, 1.1) + T(66, y + 30, '곡식을' if not y else '고기를', 12.5, INK, weight=700) + T(66, y + 47, '먹을 때', 12.5, INK, weight=700)
        for k, (x, f, n, e) in enumerate(rows):
            b += (person(x - 26, y + 60, 52, '#55607a') if f is None else ''.join(rice(x - 40 + 11 * j, y + 58, 0.98) for j in range(3)) if f is rice else cow(x - 40, y + 57, 1.05)) + T(x + 6, y + 30, n, 12.5, INK, 'start', 700) + T(x + 6, y + 48, e, 14, '#b3590f', 'start', 700)
            if k:
                b += arrow(x - 142, y + 36, x - 88, y + 36, ORANGE, (0, 5, 2.6)[k], (0, 13, 9)[k])
    return svg(680, 146, b)


# ── 3절 ───────────────────────────────────────────────────
NORMAL = (132, 88, 44)
STATES = (('(가) 평형', NORMAL, ('', '', ''), ('안정한 상태',)), ('(나) 1차 소비자 증가', (132, 120, 44), ('', '+', ''), ('1차 소비자가', '일시적으로 늘어난다')),
          ('(다) 위아래의 변화', (100, 120, 62), ('-', '', '+'), ('생산자는 줄고', '2차 소비자는 늘어난다')), ('(라) 1차 소비자 감소', (100, 68, 62), ('', '-', ''), ('먹이가 적고 많이', '잡아먹혀 줄어든다')))


def _mini(cx, base, ws, marks, h=24, lv=LV, names=('생산자', '1차', '2차'), size=11.3):
    b = ''
    for k, w in enumerate(ws):
        y = base - (k + 1) * (h + 2)
        b += rect(cx - w / 2, y, w, h, lv[k][0], lv[k][1], 3, 1.3)
        if NORMAL[k] != w:
            b += rect(cx - NORMAL[k] / 2, y, NORMAL[k], h, 'none', '#7d8796', 3, 1.1, 'stroke-dasharray="3 2.4"')
        b += T(cx, y + h / 2 + 4, names[k], size, INK, weight=700)
        if marks[k]:
            up, xm = marks[k] == '+', cx + (w + NORMAL[k]) / 4
            b += path(f'M{xm - 3.9:.1f},{y + 15.5} h7.8 l-3.9,-7.4Z' if up else f'M{xm - 3.9:.1f},{y + 8.5} h7.8 l-3.9,7.4Z', GREEN if up else RED, 'none', 0)
    return b


def fig_recover():
    """1차 소비자가 늘어났을 때 생태계 평형이 회복되는 과정"""
    b = ''
    for k, (t, ws, mk, d) in enumerate(STATES):
        cx = 74 + 176 * k
        b += T(cx, 16, t, 12.3, INK, weight=700) + _mini(cx, 106, ws, mk) + ''.join(T(cx, 124 + 16 * j, s, 11.5, INK) for j, s in enumerate(d))
        if k < 3:
            b += arrow(cx + 78, 66, cx + 98, 66, INK, 2.2, 9)
    b += path('M602,148 C602,176 580,176 540,176 H130 C90,176 74,176 74,140', 'none', BLUE, 2.4) + path('M68,142 l6,-11 l6,11Z', BLUE, 'none', 0)
    b += rect(176, 164, 330, 22, '#ffffff', 'none', 0, 0) + T(341, 180, '생산자는 늘고 2차 소비자는 줄어 다시 평형을 이룬다', 12.3, BLUE, weight=700)
    return svg(680, 188, b)


HARE = (30, 47.2, 70.2, 77.4, 36.3, 20.6, 18.1, 21.4, 22, 25.4, 27.1, 40.3, 57, 76.6, 52.3, 19.5, 11.2, 7.6, 14.6, 16.2, 24.7)
LYNX = (4, 6.1, 9.8, 35.2, 59.4, 41.7, 19, 13, 8.3, 9.1, 7.4, 8, 12.3, 19.5, 45.7, 51.1, 29.7, 15.8, 9.7, 10.1, 8.6)


def fig_lynx():
    """눈신토끼와 스라소니의 수 (1900~1920년)"""
    g = Graph(560, 196, (1899.4, 1921.4), (0, 92), '연도(년)', '모피의 수(천 장)', L=44, R=20, Tm=24, B=36)
    g.xdrop = 30
    for y in (20, 40, 60, 80):
        g.ytick(y)
    for x in (1900, 1905, 1910, 1915, 1920):
        g.xtick(x)
    g.plot(_smooth([(1900 + k, v) for k, v in enumerate(HARE)], 8), BLUE, 2.4).plot(_smooth([(1900 + k, v) for k, v in enumerate(LYNX)], 8), RED, 2.4, '6 3')
    b = g.render() + ''.join(circle(g.X(1900 + k), g.Y(v), 2.4, BLUE, 'none', 0) for k, v in enumerate(HARE)) + ''.join(circle(g.X(1900 + k), g.Y(v), 2.4, RED, 'none', 0) for k, v in enumerate(LYNX))
    b += rabbit(596, 74, 0.82) + T(618, 58, '눈신토끼', 12, BLUE, 'start', 700) + line(618, 66, 660, 66, BLUE, 2.4) + _lynx(598, 142, 0.86) + T(622, 122, '스라소니', 12, RED, 'start', 700) + line(622, 130, 664, 130, RED, 2.4, '6 3')
    return svg(680, 198, b)


def _lynx(x, y, s=1.0):
    """앉은 스라소니"""
    f, d = '#d9b98a', '#6b4f2e'
    b = path('M-13,0 C-17,-14 -12,-26 -6,-32 H6 C12,-26 17,-14 13,0Z', f, d, 1.1) + path('M12,-6 q9,-2 9,-8 l-4,0 q0,4 -6,4Z', '#4a3a28', d, 0.8) + path('M-5,0 V-8 M5,0 V-8', 'none', d, 1)
    for sx in (-1, 1):
        b += f'<g transform="scale({sx} 1)">' + path('M4,-49 L10,-62 L14,-46Z', f, d, 1) + line(10, -61, 11, -68, d, 1.5) + path('M12,-38 L18,-30 L9,-33Z', '#fbf3e4', d, 0.8) + '</g>'
    b += circle(0, -41, 13, f, d, 1.1) + ellipse(0, -35, 6, 4.6, '#fbf3e4', 'none', 0) + circle(-5, -43, 1.4, INK, 'none', 0) + circle(5, -43, 1.4, INK, 'none', 0) + poly([(-2, -38), (2, -38), (0, -35.6)], '#8a4a3a', 'none', 0)
    return group(b + ''.join(circle(u, v, 1.1, d, 'none', 0) for u, v in ((-7, -20), (0, -24), (6, -18), (-3, -12), (8, -9), (-9, -8))), x, y, s)


# ── 예제, 마무리 문제 ─────────────────────────────────────
def _org(x, y, t, w=50, h=24):
    return rect(x - w / 2, y - h / 2, w, h, '#ffffff', INK, 5, 1.3) + T(x, y + 4.4, t, 12, INK, weight=700)


def _to(a, c, w=50, h=24):
    """먹히는 생물 → 먹는 생물. 칸의 가장자리에서 가장자리까지"""
    (x1, y1), (x2, y2) = a, c
    dx, dy = x2 - x1, y2 - y1

    def cut(m):
        return min((w / 2 + m) / abs(dx) if dx else 9, (h / 2 + m) / abs(dy) if dy else 9)
    p, q = cut(1), cut(3)
    return arrow(x1 + dx * p, y1 + dy * p, x2 - dx * q, y2 - dy * q, INK, 1.4, 7)


def _webq(at, edges, w, h, foot=''):
    return svg(w, h, ''.join(_to(at[p], at[q]) for p, q in edges) + ''.join(_org(*v, k) for k, v in at.items()) + foot)


def fig_ex_web():
    at = {'풀': (140, 142), '메뚜기': (50, 98), '토끼': (228, 98), '개구리': (50, 54), '매': (140, 16)}
    return _webq(at, (('풀', '메뚜기'), ('풀', '토끼'), ('메뚜기', '개구리'), ('개구리', '매'), ('토끼', '매')), 278, 158)


def fig_ex_pyr():
    """개체 수와 에너지양 피라미드"""
    b = ''.join(T(54, 100 - 29 * k - 9.5, n, 11.5, INK, 'end', 700) for k, n in enumerate(('나무', '애벌레', '새')))
    b += _pyr(118, 100, ((34, '1'), (108, '600'), (52, '8')), lv=WHITE) + _pyr(218, 100, ((104, '10000'), (62, '800'), (40, '120')), lv=WHITE)
    return svg(278, 126, b + T(118, 120, '(가)', 12.5, INK, weight=700) + T(218, 120, '(나)', 12.5, INK, weight=700))


def fig_ex_hunt():
    """여우를 사냥한 뒤 풀, 토끼, 여우의 양"""
    g = Graph(278, 164, (0, 10.8), (0, 11.4), '시간', '양(상댓값)', L=22, R=14, Tm=22, B=22)
    x1, x2, y1, y2 = g.X(2), g.X(4.6), g.Y(10.2), g.Y(0)
    b = rect(x1, y1, x2 - x1, y2 - y1, '#e9ecf2', 'none', 0, 0) + T((x1 + x2) / 2, y1 + 13, '사냥 기간', 11, MUTED)
    for P, d in ((((0, 8.6), (2, 8.6), (2.9, 8.55), (4.2, 7.9), (5.4, 7.0), (6.3, 6.9), (7.3, 7.5), (8.4, 8.3), (9.3, 8.6), (10.2, 8.6)), None),
                 (((0, 4.4), (1.9, 4.4), (2.8, 4.7), (3.8, 5.4), (4.9, 6.1), (5.7, 6.0), (6.8, 5.1), (7.8, 4.5), (8.8, 4.4), (10.2, 4.4)), '7 3'),
                 (((0, 2.2), (1.9, 2.2), (2.8, 1.5), (3.8, 0.9), (4.6, 0.7), (5.4, 1.0), (6.4, 1.9), (7.4, 2.45), (8.6, 2.25), (10.2, 2.2)), '2 3')):
        g.plot(_smooth(P, 8), INK, 2.2, d)
    return svg(278, 166, b + g.render() + ''.join(T(g.X(0.9), g.Y(v), t, 13, INK, weight=700) for t, v in (('A', 9.0), ('B', 4.8), ('C', 2.6))))


def fig_q_web():
    at = {'A': (90, 142), 'B': (208, 142), 'C': (46, 98), 'D': (164, 98), 'E': (90, 54), 'F': (172, 16)}
    return _webq(at, (('A', 'C'), ('A', 'D'), ('B', 'D'), ('C', 'E'), ('D', 'E'), ('D', 'F'), ('E', 'F')), 278, 158)


def fig_q_pyr():
    b = ''.join(T(84, 116 - 29 * k - 9.5, NAMES[k], 11.5, INK, 'end', 700) for k in range(4))
    return svg(278, 140, b + _pyr(184, 116, ((180, '4000'), (124, '400'), (80, '60'), (40, '9')), lv=WHITE) + T(184, 134, '에너지양(상댓값)', 11.5, MUTED))


def fig_q_cycle():
    """먹고 먹히는 두 개체군의 크기 변화"""
    g = Graph(278, 158, (0, 10.6), (0, 11.5), '시간', '개체 수', L=22, R=14, Tm=22, B=22)
    f = lambda a, c, p: [(t / 20, a + c * math.sin(2 * math.pi * (t / 20 - p) / 4.4)) for t in range(0, 201)]
    g.plot(f(6.6, 2.6, 0.2), INK, 2.3).plot(f(3.4, 1.6, 1.15), INK, 2, '5 3')
    return svg(278, 160, g.render() + T(g.X(1.3), g.Y(9.9), 'A', 13, INK, weight=700) + T(g.X(2.25), g.Y(3.3), 'B', 13, INK, weight=700))


def fig_q_recover():
    """평형이 회복되는 과정을 순서 없이 나타낸 것"""
    b = ''
    for k, (t, ws) in enumerate((('(가)', (100, 68, 62)), ('(나)', (132, 120, 44)), ('(다)', (100, 120, 62)))):
        cx = 46 + 93 * k
        for j, w in enumerate(ws):
            y, u = 92 - 26 * (j + 1), w * 0.66
            b += rect(cx - u / 2, y, u, 24, WHITE[j][0], INK, 2, 1.2) + rect(cx - NORMAL[j] * 0.33, y, NORMAL[j] * 0.66, 24, 'none', '#7d8796', 2, 1, 'stroke-dasharray="3 2.4"') + T(cx, y + 16, ('생산자', '1차', '2차')[j], 10.5, INK)
        b += T(cx, 110, t, 12, INK, weight=700)
    return svg(278, 132, b + T(139, 128, '점선: 평형 상태일 때의 양', 11, MUTED))
