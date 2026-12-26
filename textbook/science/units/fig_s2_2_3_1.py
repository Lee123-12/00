"""통합과학2 Ⅱ-3-01 태양 에너지의 생성과 전환 그림. 색 약속: 에너지의 종류는 energy.EN의 색, 수소 원자핵 빨강, 헬륨 원자핵 보라, 전자 파랑"""
import math

from draw import BLUE, GRAY, INK, MUTED, RED, T, Graph, arrow, car, circle, group, line, path, poly, rect, svg
from energy import EN, bowl, coal, dam, etag, home, nuclear, panel, pinwheel, turbine
from geo import broadleaf, clip, cloud, conifer, grad, rain, starfield, volcano, waves
from icons import moon, p10, runner, sun
from units.fig_s1_2_1_2 import _burst
from units.fig_s2_2_1_1 import CARD_L, SKY, SOIL
from units.fig_s2_2_1_2 import rice
from units.fig_s2_2_1_3 import _row
from units.fig_s2_2_2_2 import _plant

SOL, SOL_D = '#f0b429', '#8f5d00'
HYD_C, HE_C, EL_C = '#d9534f', '#8a63c4', '#3f7fd0'
SHORT = {'빛': '빛에너지', '열': '열에너지', '운동': '운동 에너지', '위치': '위치 에너지', '화학': '화학 에너지', '전기': '전기 에너지', '핵': '핵에너지'}


# ── 도구 ──────────────────────────────────────────────────
def pill(cx, cy, s, size=11.5, h=19):
    """짧은 에너지 이름표 ('빛', '열', …)"""
    w = 15 + size * 0.95 * len(s)
    return rect(f'{cx - w / 2:.1f}', f'{cy - h / 2:.1f}', f'{w:.1f}', h, EN[SHORT[s]][0], '#ffffff', h / 2, 1.1) + T(round(cx, 1), round(cy + size * 0.36, 1), s, size, '#ffffff', weight=700)


def conv(cx, cy, *names, bg=True):
    """에너지 전환: 이름표를 화살표로 잇는다"""
    ws = [15 + 11.5 * 0.95 * len(s) for s in names]
    w = sum(ws) + 15 * (len(names) - 1)
    x = cx - w / 2
    b = rect(round(x - 5, 1), cy - 13, round(w + 10, 1), 26, '#ffffff', '#c9d2e3', 13, 1, ' fill-opacity="0.92"') if bg else ''
    for k, (s, u) in enumerate(zip(names, ws)):
        b += pill(x + u / 2, cy, s)
        x += u
        if k < len(names) - 1:
            b += poly([(round(x + 3.5, 1), cy - 5), (round(x + 11.5, 1), cy), (round(x + 3.5, 1), cy + 5)], INK)
            x += 15
    return b


def nuc(cx, cy, r, kind='H', plain=False):
    """원자핵: 수소(H)는 작은 공, 헬륨(He)은 큰 공. plain = 시험지처럼 이름과 색을 뺀 그림"""
    c = ('#ffffff' if kind == 'H' else '#c3c9d3') if plain else (HYD_C if kind == 'H' else HE_C)
    b = circle(cx, cy, r, c, INK if plain else '#ffffff', 1.2)
    return b if plain else b + T(cx, round(cy + r * 0.36, 1), kind, round(r * (1.05 if kind == 'H' else 0.95), 1), '#ffffff', weight=700)


def _loop(cx, cy, r, c=BLUE):
    """돌고 도는 화살표 (물질의 순환)"""
    b = ''
    for k in (0, 180):
        a, e = math.radians(k + 12), math.radians(k + 150)
        x1, y1, x2, y2 = cx + r * math.cos(a), cy + r * math.sin(a), cx + r * math.cos(e), cy + r * math.sin(e)
        b += path(f'M{x1:.1f},{y1:.1f} A{r},{r} 0 0 1 {x2:.1f},{y2:.1f}', 'none', c, 4)
        t = e + math.pi / 2
        b += poly([(round(x2 + 11 * math.cos(t), 1), round(y2 + 11 * math.sin(t), 1)), (round(x2 + 7 * math.cos(e), 1), round(y2 + 7 * math.sin(e), 1)), (round(x2 - 7 * math.cos(e), 1), round(y2 - 7 * math.sin(e), 1))], c)
    return b


def _next(x, y, c=GRAY):
    return poly([(x, y - 7), (x + 10, y), (x, y + 7)], c)


# ── 첫머리 ────────────────────────────────────────────────
def _o_rice(cx):
    return rect(cx - 80, 62, 160, 24, '#e6d3ac', 'none', 0, 0) + ''.join(rice(cx + u, 66, s) for u, s in ((-58, 0.86), (-42, 1.0), (48, 1.0), (64, 0.86))) + bowl(cx, 72, 1.15)


def _o_car(cx):
    b = rect(cx - 80, 62, 160, 24, '#c9d0db', 'none', 0, 0) + car(cx - 66, 36, '#e88a6a')
    return b + rect(cx + 40, 22, 24, 44, '#5b8fd0', '#2f5c9a', 3, 1.2) + rect(cx + 44, 27, 16, 10, '#ffffff', '#2f5c9a', 1, 0.8) + path(f'M{cx + 40},40 C{cx + 28},34 {cx + 28},56 {cx + 18},48', 'none', '#3b4356', 2) + T(cx + 52, 56, '기름', 9.5, '#ffffff', weight=700)


def _o_wheel(cx):
    b = rect(cx - 80, 62, 160, 24, '#bcdca2', 'none', 0, 0) + ''.join(path(f'M{cx + u},{v} q12,-7 24,0 t24,0', 'none', '#8fb8dc', 2) for u, v in ((-74, 24), (-66, 38), (26, 20), (22, 34)))
    return b + pinwheel(cx - 12, 74, 1.12)


def _o_lamp(cx):
    b = rect(cx - 80, 0, 160, 86, '#33415f', 'none', 0, 0) + starfield(cx - 76, 4, 150, 36, 14, 5) + rect(cx - 80, 66, 160, 20, '#4d6b4a', 'none', 0, 0)
    return b + home(cx, 68, 1.28)


def fig_open():
    it = ((_o_rice, SKY, '밥 한 그릇', '벼가 만든 양분'), (_o_car, SKY, '자동차의 휘발유', '땅속에서 꺼낸 석유'), (_o_wheel, SKY, '바람개비를 돌리는 바람', '움직이는 공기'), (_o_lamp, SKY, '밤을 밝히는 전등', '발전소에서 온 전기'))
    return svg(680, 120, _row(it, 0, 82))


# ── 1절 ───────────────────────────────────────────────────
def fig_core():
    """태양의 내부와 중심부"""
    cx, cy, R = 232, 97, 88
    b = circle(cx, cy, R, '#f08a2c', '#c4621a', 1.4) + circle(cx, cy, 72, '#f6a63a', 'none', 0) + circle(cx, cy, 48, '#fbc75a', 'none', 0) + circle(cx, cy, 24, '#fff3c0', '#e59a1a', 1.4)
    b += line(76, 34, cx - 60, cy - 64, GRAY, 1.1) + T(2, 32, '태양의 표면', 12.5, INK, 'start', 700) + T(2, 49, '약 5800 K', 12, INK, 'start')
    b += line(76, 124, cx - 20, cy + 10, GRAY, 1.1) + T(2, 122, '중심부', 12.5, INK, 'start', 700) + T(2, 139, '약 1500만 K', 12, INK, 'start') + T(2, 160, '핵융합 반응이', 12, RED, 'start', 700) + T(2, 176, '일어나는 곳', 12, RED, 'start', 700)
    X, Y, Q = 446, 97, 90
    b += line(cx + 6, cy - 23, X - 26, Y - Q + 4, '#e59a1a', 1.1, '4 3') + line(cx + 6, cy + 23, X - 26, Y + Q - 4, '#e59a1a', 1.1, '4 3') + circle(X, Y, Q, '#fff8e2', '#e59a1a', 1.6)
    for x, y, a in ((-58, -30, 30), (-18, -62, 200), (34, -58, 120), (62, -14, 250), (-64, 26, -40), (52, 46, 150), (-34, 56, 10), (8, 62, 80)):
        r = math.radians(a)
        b += arrow(round(X + x, 1), round(Y + y, 1), round(X + x + 23 * math.cos(r), 1), round(Y + y - 23 * math.sin(r), 1), HYD_C, 1.5, 5.5) + nuc(X + x, Y + y, 8.5)
    for x, y in ((-44, -54), (6, -72), (50, -36), (76, 14), (30, 62), (-12, 46), (-50, 46), (-78, 0), (-40, 4), (38, 14), (-6, -40)):
        b += circle(X + x, Y + y, 3.6, EL_C, '#ffffff', 0.8)
    b += _burst(X, Y + 4, 24, 12, '#ffe28a', '#f08a3c', 0.72, False) + nuc(X, Y + 4, 12, 'He')
    for y, s, t in ((40, nuc(566, 36, 8.5), '수소 원자핵'), (76, circle(566, 72, 3.6, EL_C, '#ffffff', 0.8), '전자'), (112, nuc(566, 108, 12, 'He'), '헬륨 원자핵')):
        b += s + T(586, y, t, 12, INK, 'start')
    return svg(680, 190, b + T(554, 152, '원자핵과 전자가', 11.8, INK, 'start') + T(554, 169, '떨어져 빠르게 움직인다', 11.8, INK, 'start'))


def _scale(cx, base, ang, left, right, plain=False, L=84):
    """기울어진 양팔저울. ang > 0이면 왼쪽이 내려간다"""
    a = math.radians(ang)
    c = '#8a94a6' if not plain else '#c3c9d3'
    lx, ly, rx, ry = cx - L * math.cos(a), base - 78 + L * math.sin(a), cx + L * math.cos(a), base - 78 - L * math.sin(a)
    b = poly([(cx - 4, base - 76), (cx + 4, base - 76), (cx + 6, base - 6), (cx - 6, base - 6)], c, '#4d5668', 1.1) + rect(cx - 30, base - 7, 60, 7, c, '#4d5668', 3, 1.1) + line(round(lx, 1), round(ly, 1), round(rx, 1), round(ry, 1), '#4d5668', 4) + circle(cx, base - 78, 5, '#ffffff', '#4d5668', 1.6)
    for x, y, s in ((lx, ly, left), (rx, ry, right)):
        b += line(round(x, 1), round(y, 1), round(x - 28, 1), round(y + 36, 1), '#4d5668', 1.1) + line(round(x, 1), round(y, 1), round(x + 28, 1), round(y + 36, 1), '#4d5668', 1.1) + path(f'M{x - 33:.1f},{y + 36:.1f} H{x + 33:.1f} Q{x:.1f},{y + 50:.1f} {x - 33:.1f},{y + 36:.1f}Z', '#dfe5ee', '#4d5668', 1.2) + group(s, round(x, 1), round(y + 36, 1))
    return b


def fig_mass():
    """핵융합 반응 전후의 질량"""
    h = 146
    b = rect(0.6, 0.6, 352, h - 1.2, '#fbfcfe', CARD_L, 8, 1.1) + rect(368, 0.6, 311.4, h - 1.2, '#fbfcfe', CARD_L, 8, 1.1)
    b += ''.join(nuc(u, v, 13) for u, v in ((36, 42), (68, 34), (42, 74), (76, 66))) + T(56, 114, '수소 원자핵', 12, INK, weight=700) + T(56, 131, '4개', 12, INK, weight=700)
    b += arrow(108, 54, 158, 54, GRAY, 2.6, 11) + T(131, 42, '핵융합', 12, INK, weight=700) + nuc(192, 54, 19, 'He') + T(192, 114, '헬륨 원자핵', 12, INK, weight=700) + T(192, 131, '1개', 12, INK, weight=700)
    b += T(232, 60, '+', 18, INK, weight=700) + _burst(294, 54, 43, 14, '#fff3c4', '#f4a04c', 0.8, False) + T(294, 58.5, '에너지', 13, '#7a2f12', weight=700) + T(294, 114, '줄어든 질량이', 12, SOL_D, weight=700) + T(294, 131, '바뀐 것', 12, SOL_D, weight=700)
    b += _scale(524, 126, 9, ''.join(nuc(u, -8, 7.6) for u in (-23.4, -7.8, 7.8, 23.4)), nuc(0, -14, 13, 'He'))
    return svg(680, h, b + T(388, 24, '질량이 크다', 12, INK, 'start', 700) + T(660, 24, '질량이 작다', 12, INK, 'end', 700))


def _truck(x, y):
    """석탄을 실은 트럭. (x, y) = 짐칸 왼쪽의 바닥"""
    b = ''.join(poly([(x + u - r, y - 21), (x + u - r * 0.6, y - 21 - r), (x + u + r * 0.3, y - 21 - r * 1.2), (x + u + r, y - 21)], c, '#15181f', 0.8) for u, r, c in ((10, 8, '#3a3f4c'), (23, 10, '#2c303b'), (36, 8, '#434857')))
    b += poly([(x, y - 23), (x + 46, y - 23), (x + 43, y - 7), (x + 4, y - 7)], '#d98a3c', '#8a4f16', 1.1) + path(f'M{x + 48},{y - 7} V{y - 26} H{x + 58} L{x + 65},{y - 16} V{y - 7}Z', '#5b8fd0', '#2f5c9a', 1.1) + poly([(x + 52, y - 23), (x + 57, y - 23), (x + 61, y - 16), (x + 52, y - 16)], '#e6f1fa', '#2f5c9a', 0.8)
    return b + ''.join(circle(x + u, y - 5, 5, INK, '#ffffff', 1) + circle(x + u, y - 5, 1.8, '#ffffff', 'none', 0) for u in (12, 24, 55))


def fig_power():
    """수소 1 kg의 핵융합과 석탄의 연소"""
    b = rect(0.6, 0.6, 190, 88, '#fbfcfe', CARD_L, 8, 1.1) + rect(246, 0.6, 433.4, 88, '#fbfcfe', CARD_L, 8, 1.1)
    b += rect(22, 22, 26, 46, '#f6dcdb', '#b5423e', 9, 1.3) + rect(30, 15, 10, 8, '#b5423e', 'none', 2, 0) + T(35, 50, 'H', 14, '#b5423e', weight=700) + T(64, 40, '수소 1 kg이', 12.5, INK, 'start', 700) + T(64, 58, '핵융합 반응을 할 때', 12.5, INK, 'start', 700)
    b += line(207, 40, 229, 40, INK, 3) + line(207, 50, 229, 50, INK, 3)
    b += ''.join(_truck(262 + 78 * k, 46) for k in range(4)) + ''.join(circle(588 + 14 * k, 36, 3, GRAY, 'none', 0) for k in range(3)) + T(646, 41, '800대', 13, INK, weight=700) + line(262, 47, 620, 47, '#b8c1d1', 1.4)
    return svg(680, 90, b + T(462, 73, '석탄 약 2만 t을 태울 때 (한 대에 25 t을 실은 트럭 800대)', 12.5, INK, weight=700))


# ── 2절 ───────────────────────────────────────────────────
def fig_hour():
    """지구가 한 시간 동안 받는 태양 에너지와 세계의 한 해 에너지 사용량"""
    b = ''
    for k, (t, v, c, ln) in enumerate((('지구가 1시간 동안 받는 태양 에너지', 6.2, SOL, SOL_D), ('세계가 2025년 1년 동안 쓴 에너지', 6.0, '#8a94a6', '#4d5668'))):
        y = 6 + 36 * k
        b += T(236, y + 17, t, 12.2, INK, 'end', 700) + rect(248, y, round(v * 52, 1), 25, c, ln, 3, 1) + T(round(258 + v * 52, 1), y + 17.5, f'약 {p10(20, 12, v)} J', 12, INK, 'start', 700)
    return svg(680, 72, b + line(248, 0, 248, 72, INK, 1.2))


def fig_flow():
    """지구에서 일어나는 태양 에너지의 전환"""
    w, h = 680, 306
    d, f = grad([(0, '#a5cff0'), (1, '#eef7fd')])
    b = d + rect(0, 0, w, h, f, 'none', 0, 0)
    b += path('M196,220 C250,140 300,122 342,122 C392,122 412,100 440,82 C478,96 500,150 520,220Z', '#b5d09c', '#7f9f6a', 1.1)
    b += path('M0,184 C60,174 140,176 220,184 C320,194 420,198 520,204 V306 H0Z', '#c4deab', '#7f9f6a', 1.1)
    b += path('M508,212 C540,204 600,204 680,204 V306 H500Z', '#6fb0e6', '#3f7fb8', 1.1) + waves(530, 676, 216, '#3f7fb8', 1.3) + waves(546, 676, 228, '#3f7fb8', 1.2)
    # 땅속의 화석 연료
    b += path('M0,256 C120,250 300,252 507,256 L500,306 H0Z', SOIL, '#8a6a42', 1.1) + path('M26,276 C70,268 120,274 168,270 C190,280 180,294 140,294 C96,298 50,296 30,292Z', '#3a3f4c', '#15181f', 1)
    b += T(100, 287, '석탄', 11.3, '#ffffff', weight=700) + path('M330,272 C372,264 430,266 462,272 C470,286 440,296 396,294 C350,296 322,288 330,272Z', '#4a3a2c', '#241a12', 1) + T(396, 285, '석유', 11.3, '#ffffff', weight=700)
    # 햇빛: 나란하게 들어온다
    b += sun(40, 36, 20) + ''.join(arrow(u, v, u + 24, v + 34, SOL, 2.6, 9) for u, v in ((24, 116), (62, 106), (134, 118), (172, 124), (352, 78), (530, 154), (644, 154)))
    # 식물, 태양 전지, 바람, 댐
    b += ''.join(rice(u, v, s) for u, v, s in ((18, 200, 0.9), (34, 203, 0.95), (50, 200, 0.9), (66, 203, 0.95))) + broadleaf(96, 198, 42)
    b += panel(142, 190, 42, 20) + panel(184, 196, 42, 20)
    b += turbine(272, 176, 60, 18) + turbine(318, 166, 62, 40) + ''.join(path(f'M{u},{v} q13,-7 26,0 t26,0', 'none', '#5f97cf', 2) + poly([(u + 51, v - 4), (u + 60, v + 1), (u + 51, v + 5)], '#5f97cf') for u, v in ((176, 88), (190, 74)))
    b += clip(392, 124, 116, 72, dam(392, 124, 116, 72), 3, '#6d7685', 1)
    # 증발과 구름
    b += ''.join(arrow(u, 200, u, 142, '#e2604a', 2.2, 8) for u in (580, 606, 632)) + cloud(612, 70, 96, '#ffffff', '#8fa9c8') + cloud(452, 34, 70, '#c3cedd', '#7f8fa8') + rain(452, 46, 42, 5, 18) + arrow(560, 52, 500, 40, INK, 2, 8)
    for x, y, t, e in ((62, 241, '식물의 광합성', ('빛', '화학')), (190, 241, '태양 전지', ('빛', '전기')), (306, 210, '바람', ('빛', '열', '운동')), (446, 236, '높은 곳의 물', ('위치', '운동', '전기')), (612, 124, '물의 증발과 구름', ('빛', '열', '위치'))):
        b += T(x, y - 18, t, 11.8, INK, weight=700, halo=True) + conv(x, y, *e)
    b += T(248, 273, '화석 연료', 11.8, INK, weight=700) + conv(248, 290, '화학')
    return svg(w, h, clip(0.6, 0.6, w - 1.2, h - 1.2, b, 9, CARD_L))


def fig_stream():
    """물질의 순환과 에너지의 흐름"""
    y = 43
    d, f = grad([(0, '#f7c948'), (0.45, '#f29a4a'), (1, '#dd5a45')], 0, 0, 1, 0)
    b = d + poly([(88, y - 19), (622, y - 19), (622, y - 33), (664, y), (622, y + 33), (622, y + 19), (88, y + 19)], f, '#b8552f', 1.1)
    b += sun(44, y, 26) + T(44, 101, '태양', 12.5, INK, weight=700) + T(144, y + 4.5, '빛에너지', 12.5, '#5a3b00', weight=700) + T(552, y + 4.5, '열에너지', 12.5, '#ffffff', weight=700) + T(640, 101, '우주', 12.5, INK, weight=700)
    for cx, t, k in ((250, '물의 순환', 0), (424, '탄소의 순환', 1)):
        b += circle(cx, y, 42, '#ffffff', '#c9d2e3', 1.2) + _loop(cx, y, 34)
        if k == 0:
            b += cloud(cx, y - 13, 32, '#dfe6f0', '#8fa9c8') + rain(cx, y - 7, 22, 4, 10) + path(f'M{cx - 20},{y + 13} q5,-4 10,0 t10,0 t10,0 t10,0 V{y + 20} H{cx - 20}Z', '#6fb0e6', '#3f7fb8', 1)
        else:
            b += broadleaf(cx - 11, y + 18, 32) + T(cx + 12, y - 4, 'CO₂', 10, INK, weight=700) + path(f'M{cx + 3},{y + 18} H{cx + 21}', 'none', '#7f9f6a', 2.4) + ''.join(path(f'M{cx + u},{y + 18} l-2,-9 M{cx + u},{y + 18} l2,-8', 'none', '#5f8f4c', 1.6) for u in (6, 12, 18))
        b += T(cx, 101, t, 12.5, BLUE, weight=700)
    return svg(680, 106, b + T(337, 101, '지구', 12.5, INK, weight=700))


def _chain(items, h=70, w=144, names=True):
    """그림 카드를 화살표로 이은 한 줄. items = (그리는 함수, 제목, 설명, 에너지)"""
    n = len(items)
    gap = (680 - n * w) / (n - 1)
    b = ''
    for k, (f, t, u, e) in enumerate(items):
        x = k * (w + gap)
        b += clip(round(x + 0.6, 1), 0.6, w - 1.2, h, group(rect(x - 10, 0, w + 20, h + 2, SKY, 'none', 0, 0) + f(x + w / 2), 0, 0), 8, CARD_L) + T(round(x + w / 2, 1), h + 18, t, 12.2, INK, weight=700) + T(round(x + w / 2, 1), h + 34, u, 11.2, MUTED)
        b += etag(round(x + w / 2, 1), h + 52, e)
        if k < n - 1:
            b += _next(round(x + w + gap / 2 - 5, 1), h / 2)
    return svg(680, h + 64, b)


def _w_evap(cx):
    return rect(cx - 90, 42, 180, 32, '#6fb0e6', 'none', 0, 0) + waves(cx - 90, cx + 90, 43, '#3f7fb8', 1.4) + sun(cx - 46, 21, 10.5) + ''.join(arrow(cx + u, 38, cx + u, 12, '#e2604a', 2, 7) for u in (-12, 14, 40))


def _w_cloud(cx):
    return poly([(cx - 90, 74), (cx - 90, 60), (cx - 40, 46), (cx, 56), (cx + 44, 40), (cx + 90, 62), (cx + 90, 74)], '#b5d09c', '#7f9f6a', 1) + cloud(cx - 26, 20, 62, '#ffffff', '#8fa9c8') + cloud(cx + 34, 25, 50, '#dfe6f0', '#8fa9c8')


def _w_river(cx):
    b = path(f'M{cx - 90},14 C{cx - 40},16 {cx - 10},44 {cx + 90},56 V74 H{cx - 90}Z', '#b5d09c', '#7f9f6a', 1) + path(f'M{cx - 66},16 C{cx - 30},24 {cx - 24},36 {cx + 6},44 C{cx + 30},50 {cx + 46},58 {cx + 88},64', 'none', '#5fa3dc', 9)
    return b + arrow(cx - 34, 30, cx - 6, 44, '#ffffff', 2, 7) + arrow(cx + 26, 52, cx + 54, 59, '#ffffff', 2, 7) + conifer(cx + 4, 34, 22) + conifer(cx + 24, 40, 20)


def _w_dam(cx):
    return dam(cx - 74, 6, 148, 66)


def fig_water():
    """물의 순환과 수력 발전"""
    return _chain(((_w_evap, '물의 증발', '햇빛이 바닷물을 데운다', '열에너지'), (_w_cloud, '구름', '물이 높은 곳에 모인다', '위치 에너지'), (_w_river, '비와 강물', '물이 낮은 곳으로 흐른다', '운동 에너지'), (_w_dam, '수력 발전', '물의 힘으로 전기를 만든다', '전기 에너지')))


def _f_photo(cx):
    return rect(cx - 90, 58, 180, 16, '#a9cf93', 'none', 0, 0) + sun(cx - 50, 18, 11) + arrow(cx - 40, 26, cx - 18, 38, SOL, 2, 7) + arrow(cx - 34, 18, cx + 10, 28, SOL, 2, 7) + broadleaf(cx - 4, 62, 40) + broadleaf(cx + 26, 64, 46) + ''.join(rice(cx + u, 66, 0.7) for u in (-46, -34, 52))


def _f_bury(cx):
    b = rect(cx - 90, 0, 180, 16, '#a9cf93', 'none', 0, 0) + rect(cx - 90, 15, 180, 60, SOIL, 'none', 0, 0) + ''.join(path(f'M{cx - 90},{v} C{cx - 40},{v - 5} {cx + 30},{v + 5} {cx + 90},{v - 1}', 'none', '#a88455', 1.3) for v in (29, 43, 57))
    return b + path(f'M{cx - 58},36 l22,-4 l20,5 l18,-3 M{cx - 40},33 l-6,-8 M{cx - 20},36 l5,-9', 'none', '#6b4a26', 3) + path(f'M{cx + 8},50 q12,-9 26,0 q-12,8 -26,0 M{cx + 8},50 l-8,-5 v10Z', '#8a6a42', '#5e3f22', 1) + arrow(cx + 58, 18, cx + 58, 58, INK, 2.2, 8)


def _f_coal(cx):
    return rect(cx - 90, 0, 180, 74, '#c9ab7d', 'none', 0, 0) + path(f'M{cx - 90},30 C{cx - 40},24 {cx + 30},32 {cx + 90},26 V50 C{cx + 40},56 {cx - 30},46 {cx - 90},52Z', '#3a3f4c', '#15181f', 1) + coal(cx - 28, 46, 0.9) + T(cx + 26, 43, '석탄', 12, '#ffffff', weight=700)


def _f_plant(cx):
    return rect(cx - 90, 58, 180, 16, '#c9d0db', 'none', 0, 0) + _plant(cx - 36, 60, 0.86) + group(car(0, 0, '#e88a6a'), cx + 6, 43, 0.72)


def fig_fossil():
    """화석 연료에 담긴 태양 에너지"""
    return _chain(((_f_photo, '식물의 광합성', '햇빛으로 양분을 만든다', '화학 에너지'), (_f_bury, '땅속에 묻힘', '죽은 생물이 쌓여 묻힌다', '화학 에너지'), (_f_coal, '화석 연료', '오랜 시간 열과 압력을 받는다', '화학 에너지'), (_f_plant, '연소', '태워서 여러 곳에 쓴다', '열에너지')))


def _n_nuclear(cx):
    return rect(cx - 110, 58, 220, 16, '#bcdca2', 'none', 0, 0) + nuclear(cx - 6, 62, 0.94) + rect(cx + 56, 52, 60, 24, '#7db6e4', 'none', 0, 0) + waves(cx + 56, cx + 110, 53, '#3f7fb8', 1.2)


def _n_geo(cx):
    b = rect(cx - 110, 40, 220, 36, '#a9805a', 'none', 0, 0) + rect(cx - 110, 62, 220, 14, '#e2572c', 'none', 0, 0) + line(cx - 110, 40, cx + 110, 40, '#5f8f4c', 3) + volcano(cx - 60, 40, 58, 22, smoke=True, lava=True)
    return b + rect(cx + 14, 26, 34, 14, '#d9dee7', '#5b6578', 1, 1.1) + line(cx + 22, 40, cx + 22, 60, '#ffffff', 3) + line(cx + 40, 40, cx + 40, 60, '#ffffff', 3) + arrow(cx + 40, 60, cx + 40, 44, RED, 1.8, 6) + ''.join(circle(cx + u, v, r, '#ffffff', '#b7c0ce', 0.8) for u, v, r in ((26, 20, 4), (33, 14, 5), (42, 9, 5.6)))


def _n_tide(cx):
    b = rect(cx - 110, 0, 220, 76, '#33415f', 'none', 0, 0) + starfield(cx - 100, 4, 120, 26, 12, 8) + moon(cx + 62, 20, 12) + rect(cx - 110, 36, 104, 40, '#5fa3dc', 'none', 0, 0) + rect(cx + 6, 52, 104, 24, '#5fa3dc', 'none', 0, 0) + rect(cx - 7, 28, 14, 48, '#c3c9d3', '#6d7685', 0, 1.2)
    return b + waves(cx - 110, cx - 8, 37, '#e6f1fa', 1.2) + waves(cx + 8, cx + 110, 53, '#e6f1fa', 1.2) + arrow(cx - 34, 60, cx + 36, 60, '#ffffff', 2.4, 8)


def fig_not():
    """태양에서 오지 않은 에너지"""
    it = ((_n_nuclear, SKY, '핵발전', '우라늄의 원자핵이 쪼개질 때 나온다'), (_n_geo, SKY, '지열 발전', '지구 내부의 뜨거운 열에서 나온다'), (_n_tide, SKY, '조력 발전', '달과 태양의 중력이 일으킨 밀물과 썰물'))
    return svg(680, 106, _row(it, 0, 68, 216, 16))


def fig_ex_rice():
    """햇빛에서 달리기까지"""
    b = ''
    for k, (f, t, e) in enumerate(((lambda x, y: sun(x, y, 9.6), '태양', '빛에너지'), (lambda x, y: ''.join(rice(x + u, y + 14, 0.64) for u in (-9, 1, 11)), '벼의 광합성', '㉠ 에너지'), (lambda x, y: bowl(x, y + 11.5, 0.76, False), '밥을 먹은 사람', '㉡ 에너지'), (lambda x, y: runner(x, y + 14, 29), '달리기', '㉢ 에너지, 열에너지'))):
        y = 17 + 42 * k
        b += rect(0.6, y - 16.4, 276.8, 33, '#fbfcfe', CARD_L, 7, 1.1) + f(32, y) + T(62, y + 4.5, t, 12.3, INK, 'start', 700)
        w = 132 if k == 3 else 80
        b += rect(269 - w, y - 12, w, 24, '#ffffff' if k else EN['빛에너지'][1], '#8a94a6' if k else EN['빛에너지'][0], 12, 1.2) + T(269 - w / 2, y + 4.5, e, 12, INK, weight=700)
        if k < 3:
            b += poly([(132, y + 17.6), (146, y + 17.6), (139, y + 24.4)], GRAY)
    return svg(278, 161, b)


def fig_ex_carbon():
    """탄소의 순환"""
    b = rect(0.6, 0.6, 276.8, 36, '#e3f0fb', '#8fb3dc', 8, 1.1) + T(139, 23, '대기의 이산화 탄소', 12.5, INK, weight=700)
    b += rect(0.6, 116, 108, 66, '#eaf6e6', '#8fbf86', 8, 1.1) + broadleaf(34, 160, 36) + broadleaf(56, 162, 30) + T(84, 153, '생물', 12.5, INK, weight=700) + rect(169, 116, 108.4, 66, '#efe6da', '#b39a78', 8, 1.1) + coal(196, 162, 0.95) + T(243, 145, '화석', 12.5, INK, weight=700) + T(243, 162, '연료', 12.5, INK, weight=700)
    b += arrow(54, 42, 54, 110, BLUE, 4, 13) + arrow(223, 110, 223, 42, BLUE, 4, 13) + arrow(113, 149, 164, 149, BLUE, 4, 13)
    for x, y, t in ((76, 80, 'A'), (201, 80, 'B'), (138, 129, 'C')):
        b += circle(x, y, 10, '#ffffff', INK, 1.2) + T(x, y + 4.7, t, 12.5, INK, weight=700)
    return svg(278, 183, b)


# ── 마무리 문제 ───────────────────────────────────────────
def fig_q_fusion():
    """수소 핵융합 반응 (이름을 지운 그림)"""
    star = [(round(238 + (35 if k % 2 == 0 else 24) * math.cos(math.pi * k / 13), 1), round(50 + (35 if k % 2 == 0 else 24) * math.sin(math.pi * k / 13), 1)) for k in range(26)]
    b = ''.join(nuc(u, v, 11.5, 'H', True) for u, v in ((26, 38), (56, 31), (32, 68), (62, 61))) + T(44, 104, 'A 4개', 12.5, INK, weight=700)
    b += arrow(86, 50, 128, 50, INK, 2, 9) + nuc(156, 50, 17, 'He', True) + T(156, 104, 'B 1개', 12.5, INK, weight=700) + T(188, 56, '+', 17, INK, weight=700) + poly(star, '#ffffff', INK, 1.1) + T(238, 54.5, '에너지', 12, INK, weight=700)
    return svg(278, 112, b)


def fig_q_conv():
    """세 가지 에너지 전환"""
    out = ''
    for k, (s, t, u) in enumerate(((sun(22, 20, 7) + ''.join(rice(48 + a, 78, 1.05) for a in (-18, -1, 16)), '(가)', '벼의 광합성'), (panel(18, 64, 46, 24), '(나)', '태양 전지'), (turbine(50, 80, 47, 16) + ''.join(path(f'M4,{v} q6,-5 12,0 t12,0', 'none', '#8a94a6', 1.6) for v in (46, 57)), '(다)', '바람과 풍력 발전기'))):
        out += clip(round(93.4 * k + 0.6, 1), 0.6, 90, 88, group(rect(0, 0, 92, 90, '#ffffff', 'none', 0, 0) + s, 93.4 * k, 0), 6, INK, 1.1) + T(round(93.4 * k + 45.6, 1), 106, t, 12, INK, weight=700) + T(round(93.4 * k + 45.6, 1), 122, u, 10.6, INK)
    return svg(278, 128, out)


def fig_q_core():
    """태양 중심부의 수소와 헬륨의 비율"""
    g = Graph(278, 178, (0, 112), (0, 112), '태양의 나이(억 년)', '질량비(%)', L=36, R=14, Tm=24, B=36)
    g.xdrop = 31
    g.plot([(0, 24), (46, 60), (96, 98)], INK, 2.4).plot([(0, 74), (46, 38), (96, 0)], INK, 2.2, '6 4')
    for x in (20, 40, 60, 80, 100):
        g.xtick(x)
    for y in (20, 40, 60, 80, 100):
        g.ytick(y)
    X, Y = g.X, g.Y
    return svg(278, 178, line(X(46), Y(0), X(46), Y(104), GRAY, 1.1, '3 3') + g.render() + T(X(46) + 5, Y(104) + 4, '현재', 11.5, INK, 'start') + T(X(90), Y(80), 'A', 13, INK, 'start', 700) + T(X(84), Y(19), 'B', 13, INK, 'start', 700))


def fig_q_hydro():
    """물의 순환과 수력 발전"""
    ln, wt = INK, '#c9d8ec'
    b = rect(0, 0, 278, 150, '#ffffff', 'none', 0, 0) + path('M0,118 H70 C84,130 96,140 112,152 H0Z', wt, ln, 1.1) + path('M64,118 C96,116 112,98 128,82 L148,62 H164 C172,64 176,70 180,84 C186,112 196,132 214,136 H280 V152 H112 C96,140 84,130 64,118Z', '#e4e7ec', ln, 1.1)
    b += path('M177,76 H228 V136 H214 C196,132 186,112 180,84Z', wt, ln, 1.1) + rect(246, 126, 34, 11, wt, ln, 0, 1) + poly([(224, 138), (227, 66), (236, 66), (252, 138)], '#aab2c0', ln, 1.1)
    b += ''.join(arrow(u, 112, u, 74, ln, 1.8, 7) for u in (18, 36, 54)) + cloud(48, 30, 52, '#ffffff', ln) + cloud(158, 24, 58, '#dfe3ea', ln) + rain(158, 34, 38, 5, 16, '#5b6578') + arrow(84, 28, 120, 26, ln, 1.6, 7)
    for x, y, t in ((76, 92, 'A'), (206, 26, 'B'), (258, 98, 'C')):
        b += circle(x, y, 9.5, '#ffffff', ln, 1.2) + T(x, y + 4.6, t, 12.3, INK, weight=700)
    return svg(278, 151, clip(0.6, 0.6, 276.8, 149.8, b, 6, INK, 1.1))
