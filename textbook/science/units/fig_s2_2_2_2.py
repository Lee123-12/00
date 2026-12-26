"""통합과학2 Ⅱ-2-02 지구 환경 변화와 인간 생활 그림. 색 약속: 공기의 움직임 파랑(AIR), 따뜻한 바닷물·난류 빨강(WARM), 찬 바닷물·한류 남색(COLD), 비가 줄어드는 곳 갈색(DRY), 비가 늘어나는 곳 청록(WET)"""
import math

import worldmap as wm
from draw import BLUE, GRAY, INK, MUTED, RED, T, Graph, _gid, arrow, circle, ellipse, group, line, path, poly, rect, svg
from geo import broadleaf, clip, cloud, conifer, fish, grad, rain, waves
from icons import sun, thermometer
from units.fig_s2_1_2_3 import _smooth
from units.fig_s2_2_1_1 import CARD_L, SKY
from units.fig_s2_2_1_3 import _c_drought, _c_logging, _row, fire
from units.fig_s2_2_2_1 import fat

AIR, AIR_D = '#4f8fd0', '#2b5f93'
WARM, WARM_D = '#e2604a', '#a5302a'
COLD, COLD_D = '#3f74c4', '#234a86'
DRY, DRY_D = '#d19a4e', '#7a4a12'
WET, WET_D = '#3fa9a1', '#12605b'

# 자료: 엘니뇨 감시 구역(남위 5°~북위 5°, 서경 170°~120°)의 표층 수온과 평년의 차이(°C), 석 달 평균. 12~2월, 1~3월, …, 11~1월 순서 (미국 해양대기청 ONI v6)
ONI = {2009: (-0.9, -0.8, -0.6, -0.3, 0.0, 0.3, 0.5, 0.6, 0.7, 0.9, 1.3, 1.5), 2010: (1.5, 1.2, 0.9, 0.4, -0.2, -0.7, -1.0, -1.2, -1.4, -1.5, -1.6, -1.5),
       2011: (-1.3, -1.1, -0.8, -0.7, -0.5, -0.3, -0.4, -0.5, -0.8, -0.9, -1.0, -0.9), 2012: (-0.7, -0.6, -0.4, -0.3, -0.2, 0.0, 0.3, 0.4, 0.4, 0.3, 0.1, 0.0),
       2013: (-0.2, -0.3, -0.2, -0.2, -0.3, -0.4, -0.4, -0.3, -0.3, -0.1, -0.1, -0.1), 2014: (-0.2, -0.2, 0.0, 0.3, 0.4, 0.2, 0.1, 0.1, 0.2, 0.5, 0.7, 0.8),
       2015: (0.7, 0.7, 0.7, 0.9, 1.0, 1.2, 1.4, 1.7, 2.0, 2.3, 2.5, 2.6), 2016: (2.5, 2.2, 1.7, 1.1, 0.6, 0.1, -0.2, -0.3, -0.4, -0.5, -0.5, -0.4),
       2017: (-0.1, 0.1, 0.3, 0.3, 0.4, 0.3, 0.1, -0.1, -0.2, -0.4, -0.6, -0.8), 2018: (-0.7, -0.7, -0.5, -0.3, -0.1, 0.1, 0.2, 0.3, 0.5, 0.8, 1.0, 1.1),
       2019: (1.0, 0.9, 0.9, 0.8, 0.7, 0.6, 0.4, 0.2, 0.3, 0.5, 0.7, 0.8), 2020: (0.7, 0.7, 0.6, 0.3, 0.0, -0.2, -0.3, -0.4, -0.8, -1.0, -1.1, -1.1),
       2021: (-1.0, -0.9, -0.7, -0.6, -0.4, -0.3, -0.3, -0.5, -0.6, -0.8, -0.9, -0.8), 2022: (-0.8, -0.7, -0.8, -0.9, -0.8, -0.7, -0.7, -0.8, -0.9, -0.9, -0.8, -0.7),
       2023: (-0.5, -0.3, -0.1, 0.2, 0.5, 0.7, 1.0, 1.3, 1.5, 1.7, 1.9, 2.0), 2024: (1.8, 1.5, 1.2, 0.8, 0.4, 0.2, 0.1, 0.0, -0.1, -0.2, -0.3, -0.4),
       2025: (-0.5, -0.2, -0.1, 0.0, 0.0, 0.0, -0.1, -0.3, -0.4, -0.6, -0.6, -0.6), 2026: (-0.4, -0.2, 0.1, 0.5, 0.9, 1.4, 1.8, 2.2, 2.5, 2.7)}
# 페루 멸치 어획량(만 t): 유엔 식량농업기구 통계, 남동 태평양 전체
FISH = ((1996, 886), (1997, 769), (1998, 173), (1999, 872), (2000, 1128))


# ── 도구 ──────────────────────────────────────────────────
def _cut(x, y, w, h, body):
    """테두리 없이 네모로 오려 내기"""
    c = _gid('ct')
    return f'<defs><clipPath id="{c}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{c})">{body}</g>'


def _tri(x, y, ang, s, c):
    """화살촉. ang = 가리키는 방향(도, 오른쪽 0°, 위쪽 90°)"""
    a = math.radians(ang)
    ux, uy = math.cos(a), -math.sin(a)
    return poly([(round(x + ux * s, 1), round(y + uy * s, 1)), (round(x - ux * s * 0.6 - uy * s * 0.8, 1), round(y - uy * s * 0.6 + ux * s * 0.8, 1)),
                 (round(x - ux * s * 0.6 + uy * s * 0.8, 1), round(y - uy * s * 0.6 - ux * s * 0.8, 1))], c)


def _curve(P, n=10):
    """점들을 지나는 매끄러운 곡선(되돌아가는 모양도 그릴 수 있다)"""
    Q = [P[0]] + list(P) + [P[-1]]
    out = []
    for a, b, c, d in zip(Q, Q[1:], Q[2:], Q[3:]):
        for j in range(n):
            t = j / n
            out.append(tuple(0.5 * (2 * v + (w - u) * t + (2 * u - 5 * v + 4 * w - z) * t * t + (3 * v - u - 3 * w + z) * t ** 3) for u, v, w, z in zip(a, b, c, d)))
    return out + [P[-1]]


def _flow(P, c, w=3.2, halo=True, hs=6.5):
    """점들을 잇는 매끄러운 화살표"""
    q = _curve(P)
    (x1, y1), (x2, y2) = q[-4], q[-1]
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    q[-1] = (x2 - ux * hs * 0.6, y2 - uy * hs * 0.6)
    d = 'M' + ' L'.join(f'{u:.1f},{v:.1f}' for u, v in q)
    b = path(d, 'none', '#ffffff', w + 2.4) if halo else ''
    return b + path(d, 'none', c, w) + _tri(x2 - ux * hs * 0.4, y2 - uy * hs * 0.4, math.degrees(math.atan2(-uy, ux)), hs, c)


def _area(m, pts, fill, ln='none', op=1.0, sw=0.8):
    """지도 위의 넓은 곳. pts = 경도와 위도"""
    q = [m.P(*p) for p in pts]
    d = 'M' + ' L'.join(f'{u:.1f},{v:.1f}' for u, v in q) + 'Z'
    return f'<g opacity="{op}">{path(d, fill, ln, sw)}</g>'


def _oval(m, lon, lat, rx, ry, fill, op=0.7, ln='none', rot=0):
    x, y = m.P(lon, lat)
    return f'<g opacity="{op}">{ellipse(round(x, 1), round(y, 1), round(rx * m.kx, 1), round(ry * m.ky, 1), fill, ln, 1, rot)}</g>'


def _tongue(m, op=1.0):
    """적도 부근 동태평양의 따뜻한 바닷물"""
    return ''.join(_oval(m, a, 0, r, q, c, o * op) for a, r, q, c, o in ((232, 54, 11, '#f8c471', 0.75), (240, 44, 7.5, '#f2935c', 0.8), (248, 31, 4.6, '#e2604a', 0.9)))


def _hut(x, y, s=1.0, wall='#f3e3cc', roof='#c0633f'):
    return group(rect(-11, -16, 22, 16, wall, '#8a6a42', 0, 1) + poly([(-15, -15), (0, -27), (15, -15)], roof, '#7f3c22', 1) + rect(-3.5, -9, 7, 9, '#8a6a42', 'none', 0, 0), x, y, s)


# ── 첫머리 ────────────────────────────────────────────────
def fig_open():
    """바닷물의 온도가 바꾼 날씨"""
    w, h = 216, 118
    d, f = grad([(0, '#eac9a0'), (1, '#f8ecd8')])
    a = d + rect(0, 0, w, h, f, 'none', 0, 0) + ''.join(circle(u, v, r, '#b9aca0', 'none', 0) for u, v, r in ((64, 34, 12), (80, 22, 15), (102, 16, 14), (126, 22, 15), (148, 14, 13), (168, 24, 12), (186, 14, 12))) + sun(30, 26, 12)
    a += rect(0, 88, w, 34, '#cfa877', 'none', 0, 0) + path('M0,98 l22,5 l16,-14 M22,103 l8,17 M52,89 l12,15 l30,-4 l12,-11 M64,104 l-5,16 M94,100 l8,20 M118,89 l22,13 l28,-5 l12,-8 M140,102 l4,18 M168,97 l14,12 l34,-5 M182,109 l-3,11', 'none', '#94693a', 1.3)
    a += ''.join(broadleaf(u, 92, q, '#b3974f', '#6f5a26') for u, q in ((66, 40), (104, 46), (146, 42), (186, 38))) + ''.join(fire(u, 94, q) for u, q in ((54, 20), (82, 32), (122, 34), (164, 28), (200, 22)))
    m = wm.Map(0, 0, w, 98, 292, -44, 44, 1.21)
    b = m.base(wm.WORLD, '#cfe4f6') + _cut(0, 0, w, h, _tongue(m))
    x0, y0 = m.P(98, 0)
    b += line(0, y0, w, y0, '#ffffff', 1, '4 3') + rect(76, 12, 64, 27, '#ffffff', '#e2a08f', 6, 1.1) + T(108, 30.5, '+3 °C', 14, WARM_D, weight=700)
    c = rect(0, 0, w, h, '#a9b6c8', 'none', 0, 0) + poly([(0, 78), (40, 40), (70, 60), (112, 26), (158, 62), (186, 46), (216, 70), (216, 90), (0, 90)], '#c4b08c', '#8d7a56', 1)
    c += ''.join(cloud(u, v, q, '#76829a', '#566074') for u, v, q in ((36, 16, 66), (98, 12, 76), (166, 18, 72))) + ''.join(rain(u, v, 40, 6, 26, '#3f74b4') for u, v in ((34, 30), (84, 28), (134, 30), (184, 32)))
    c += _hut(60, 90, 1.15) + _hut(128, 94, 1.25, '#e3e8ef', '#5b7fae') + _hut(184, 88, 1.0) + f'<g opacity="0.93">{path("M0,84 Q54,78 108,84 T216,84 V120 H0Z", "#a98a5e", "none", 0)}</g>' + waves(0, w, 85, '#7a5a34', 1.5) + waves(6, w, 98, '#7a5a34', 1.3) + waves(0, w, 110, '#7a5a34', 1.3)
    out = ''
    for k, (s, t, u) in enumerate(((a, '태평양 서쪽의 인도네시아', '비가 오지 않아 산불이 번진다'), (b, '적도 부근의 태평양', '바닷물이 평년보다 따뜻하다'), (c, '태평양 동쪽의 페루', '큰비가 내려 마을이 잠긴다'))):
        x = 232 * k
        out += clip(x + 0.6, 0.6, w - 1.2, h - 1.2, group(s, x, 0), 8, CARD_L) + T(x + w / 2, h + 18, t, 12.5, INK, weight=700) + T(x + w / 2, h + 35, u, 11.5, MUTED)
    out += poly([(229, 52), (219, 59), (229, 66)], GRAY) + poly([(451, 52), (461, 59), (451, 66)], GRAY)
    return svg(680, h + 39, out)


# ── 1절 대기와 바닷물의 순환 ──────────────────────────────
def _cell(cx, cy, r1, r2, a0, a1, up_first, c=AIR, w=2.2, fill='#e9f3fc'):
    """순환 고리 하나. 위도 a0~a1 사이에서, up_first이면 a0에서 올라가 a1에서 내려온다"""
    P = lambda a, r: (cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)))
    a, b, m = a0 + 3, a1 - 3, (a0 + a1) / 2
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = P(a, r1), P(a, r2), P(b, r2), P(b, r1)
    s = path(f'M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} A{r2},{r2} 0 0 0 {x3:.1f},{y3:.1f} L{x4:.1f},{y4:.1f} A{r1},{r1} 0 0 1 {x1:.1f},{y1:.1f}Z', fill, c, w, None, 'stroke-linejoin="round"')
    k = 1 if up_first else -1
    rm = (r1 + r2) / 2
    for (x, y), t in ((P(a, rm), a if k > 0 else a + 180), (P(m, r2), m + 90 * k), (P(b, rm), b + 180 if k > 0 else b), (P(m, r1), m - 90 * k)):
        s += _tri(x, y, t, 5.6, c)
    return s


def _wind(x1, y1, x2, y2, c=AIR_D, w=2.6):
    return arrow(x1, y1, x2, y2, c, w, 8.5)


def _globe(cx, cy, R, S=19, step=60):
    """북반구가 보이는 지구와 지표 가까이에서 부는 바람"""
    y = lambda a: cy - R * math.sin(math.radians(a))
    hw = lambda a: R * math.cos(math.radians(a))
    d, f = grad([(0, '#eef6fd'), (1, '#cfe4f6')])
    b = d + circle(cx, cy, R, f, '#7fa5cc', 1.4)
    b += ''.join(line(round(cx - hw(a), 1), round(y(a), 1), round(cx + hw(a), 1), round(y(a), 1), '#7fa5cc' if a else '#d1483f', 1 if a else 1.3, '4 3') for a in (0, 30, 60))
    q = R / 132
    for u in (-step, 0, step):
        b += _wind(cx + u + 22 * q, y(30) + 12 * q, cx + u - 18 * q, y(0) - 12 * q)
        b += _wind(cx + u * 0.82 - 20 * q, y(30) - 9 * q, cx + u * 0.82 + 20 * q, y(60) + 9 * q)
        if S > 12:
            b += _wind(cx + u + 20 * q, cy + 36 * q, cx + u - 16 * q, cy + 10 * q)
    return b + _wind(cx + 36 * q, y(60) - 12 * q, cx + 5 * q, y(60) - 4 * q) + _wind(cx - 4 * q, y(60) - 12 * q, cx - 35 * q, y(60) - 4 * q)


def fig_circ():
    """대기 대순환"""
    cx, cy, R, h = 212, 186, 132, 230
    P = lambda a, r: (cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)))
    b = _cut(0, 0, 680, h, _globe(cx, cy, R))
    b += _cell(cx, cy, R + 7, R + 35, 0, 30, True) + _cell(cx, cy, R + 7, R + 35, 30, 60, False) + _cell(cx, cy, R + 7, R + 35, 60, 90, True)
    for a, t in ((60, '60°'), (30, '30°'), (0, '0°')):
        x, y = P(180 - a, R + 6)
        b += T(round(x, 1), round(y + 4, 1), t, 11.5, INK, 'end')
    b += T(cx - 52, 52, '극동풍', 12.5, AIR_D, 'end', 700) + T(cx - 112, 98, '편서풍', 12.5, AIR_D, 'end', 700) + T(cx - 142, 156, '무역풍', 12.5, AIR_D, 'end', 700) + T(cx - 142, 214, '무역풍', 12.5, AIR_D, 'end', 700)
    for a, t in ((74, '극순환'), (45, '페렐 순환'), (15, '해들리 순환')):
        x, y = P(a, R + 42)
        b += T(round(x, 1), round(y + 3, 1), t, 12, AIR_D, 'start', 700)
    for a, y, t, u, k in ((60, 0, '위도 60° 부근', '공기가 올라가 비나 눈이 잦다', 1), (30, 0, '위도 30° 부근', '공기가 내려와 맑고 건조하다', 0), (0, 0, '적도 부근', '공기가 올라가 비가 많이 온다', 1)):
        x, y = P(a, R + 39)
        y = max(y, 34)
        b += line(round(x, 1), round(y, 1), 452, round(y, 1), GRAY, 1.1, '3 3')
        b += (cloud(478, y - 5, 38, '#aeb9ca', '#74819a') + rain(478, y + 5, 22, 4, 15)) if k else sun(478, y, 9)
        b += T(504, y - 3, t, 12.5, INK, 'start', 700) + T(504, y + 14, u, 11.8, INK, 'start')
    return svg(680, h, b)


CUR = ((((243, 15), (205, 13), (165, 13), (138, 14)), GRAY), (((129, 17), (124, 23), (130, 31), (142, 36), (154, 38.5)), WARM), (((160, 41), (185, 43), (210, 43), (226, 42)), GRAY), (((232, 41), (236, 34), (242, 27), (246, 21)), COLD),
       (((268, -7), (230, -7), (195, -9), (172, -10)), GRAY), (((160, -16), (155, -24), (154, -32), (158, -38)), WARM), (((282, -41), (284, -30), (282, -20), (276, -11)), COLD), (((112, -46), (160, -48), (210, -48), (268, -47)), GRAY))


def fig_current():
    """태평양의 바람과 표층 해류"""
    m = wm.Map(1, 1, 428, 100, 291, -52, 56, 0.9)
    b = m.base(wm.WORLD)
    for a in (30, 0, -30):
        x, y = m.P(100, a)
        b += line(1, round(y, 1), 429, round(y, 1), '#8fb0d6' if a else '#d1483f', 0.9, '4 3')
    b += ''.join(_flow([m.P(*p) for p in q], '#5b6b86' if c == GRAY else c, 3) for q, c in CUR)
    for lon, lat, t, c, an in ((192, 17.5, '북적도 해류', INK, 'middle'), (148, 25.5, '쿠로시오 해류', WARM_D, 'start'), (193, 47.5, '북태평양 해류', INK, 'middle'), (232, 31, '캘리포니아 해류', COLD_D, 'end'),
                               (222, -14.5, '남적도 해류', INK, 'middle'), (163, -27, '동오스트레일리아 해류', WARM_D, 'start'), (277, -27, '페루 해류', COLD_D, 'end'), (195, -43, '남극 순환 해류', INK, 'middle')):
        x, y = m.P(lon, lat)
        b += T(round(x, 1), round(y + 4, 1), t, 11, c, an, 700, True)
    b += m.frame()
    for a0, a1, t, s in ((56, 30, '편서풍', 1), (30, 0, '무역풍', -1), (0, -30, '무역풍', -1), (-30, -52, '편서풍', 1)):
        y0, y1 = m.P(100, a0)[1], m.P(100, a1)[1]
        y = (y0 + y1) / 2
        b += rect(438, round(y0 + 1, 1), 78, round(y1 - y0 - 2, 1), '#eef5fc' if s > 0 else '#fdf4e8', '#c9d6e8' if s > 0 else '#ecd2ac', 4, 1) + T(477, round(y - 3, 1), t, 12, AIR_D, weight=700) + arrow(477 - 24 * s, y + 9, 477 + 24 * s, y + 9, AIR_D, 2.6, 9)
    for y, c, t, *u in ((16, WARM, '난류', '저위도에서 고위도로 흐르는', '따뜻한 해류'), (78, COLD, '한류', '고위도에서 저위도로 흐르는', '찬 해류'), (140, '#5b6b86', '동서로 흐르는 해류', '무역풍이 부는 곳은 서쪽으로,', '편서풍이 부는 곳은 동쪽으로', '흐른다')):
        b += line(530, y, 550, y, c, 3.2) + _tri(552, y, 0, 6.5, c) + T(564, y + 4, t, 12.3, INK, 'start', 700) + ''.join(T(530, y + 22 + 16 * j, v, 11.3, INK, 'start') for j, v in enumerate(u))
    return svg(680, round(m.h + 2), b)


# ── 2절 엘니뇨 ────────────────────────────────────────────
def _pacific(x, k, w=332, h=170, plain=False):
    """적도 부근 태평양의 동서 단면(왼쪽이 서쪽). k = 0 평상시, 1 엘니뇨, -1 라니냐"""
    yl, yr = ((74, 81), (77, 79), (72, 83))[k]
    dl, dr = ((58, 7), (36, 28), (66, 3))[k]
    d, f = grad([(0, '#a9cfee'), (1, '#e9f4fc')])
    d2, f2 = grad([(0, '#7fb0e2'), (1, '#2f5fa8')])
    d3, f3 = grad([(0, '#ee7a5c'), (1, '#f6b48e')], 0, 0, *((1, 0) if k != 1 else (0, 1)))
    b = d + d2 + d3 + rect(0, 0, w, h, f, 'none', 0, 0) + path(f'M0,{yl} L{w},{yr} V{h} H0Z', f2, 'none', 0)
    b += path(f'M0,{yl} L{w},{yr} V{yr + dr} C{w * 0.7:.0f},{yr + dr + (3 if k != 1 else 5)} {w * 0.42:.0f},{yl + dl - 4} 0,{yl + dl}Z', f3, '#c9543c', 0.9)
    b += path(f'M0,56 C12,54 24,58 34,{yl} C38,{yl + 26} 42,{h - 40} 50,{h} H0Z', '#9cbf7c', '#5f7f45', 1.2) + path(f'M{w},36 L{w - 10},42 L{w - 18},58 L{w - 28},{yr} C{w - 32},{yr + 26} {w - 36},{h - 40} {w - 46},{h} H{w}Z', '#cdb58c', '#8a6f45', 1.2)
    cu = w * ((0.2, 0.5, 0.18)[k])
    b += cloud(cu, 21, 70 if k != -1 else 78, '#b4bfd0', '#74819a') + rain(cu, 34, 46, 6, 24, '#3f74b4')
    wt, x1, x2 = ((13, 0.82, 0.40), (6, 0.84, 0.72), (20, 0.82, 0.38))[k]
    b += fat(w * x1, 55, w * x2, 55, wt, AIR)
    up = ((9, 34), (4, 22), (13, 38))[k]
    b += fat(w - 62, h - 14, w - 62, h - 14 - up[1] - 18, up[0], '#bfe0ff')
    return group(b, x, 0)


def fig_walker():
    """평상시와 엘니뇨 때의 적도 부근 태평양"""
    w, h, out = 332, 170, ''
    for k, (t, u) in enumerate((('평상시', '무역풍이 따뜻한 바닷물을 서쪽으로 민다'), ('엘니뇨가 나타났을 때', '무역풍이 약해져 따뜻한 바닷물이 동쪽으로 퍼진다'))):
        x = 348 * k
        s = _pacific(x, k)
        s += T(x + (182 if k == 0 else 262), 44 if k == 0 else 43, '무역풍' if k == 0 else '약한 무역풍', 11.8, AIR_D, weight=700)
        s += T(x + 8, 16, '서쪽', 11.5, INK, 'start', 700) + T(x + w - 8, 16, '동쪽', 11.5, INK, 'end', 700)
        a, c = ((112, 288), (212, 92))[k]
        s += arrow(x + a, 72, x + a, 42, AIR_D, 2.2, 8) + arrow(x + c, 28, x + c, 66 if k else 62, AIR_D, 2.2, 8)
        if k == 0:
            s += T(x + 116, 104, '따뜻한 바닷물', 11.8, '#ffffff', weight=700) + T(x + 150, 152, '찬 바닷물', 11.8, '#ffffff', weight=700) + T(x + w - 76, 124, '용승', 11.8, '#ffffff', 'end', 700)
            s += T(x + 108, 24, '비가 많다', 11.5, INK, 'start') + sun(x + 270, 15, 7.5) + T(x + 256, 19, '건조하다', 11.5, INK, 'end')
        else:
            s += arrow(x + 118, 96, x + 206, 96, '#ffffff', 2.6, 9) + T(x + 162, 89, '따뜻한 바닷물', 11.8, '#ffffff', weight=700) + T(x + 150, 152, '찬 바닷물', 11.8, '#ffffff', weight=700) + T(x + w - 76, 138, '용승이 약하다', 11.8, '#ffffff', 'end', 700)
            s += T(x + 206, 24, '비가 늘어난다', 11.5, INK, 'start') + sun(x + 48, 14, 7.5) + T(x + 60, 18, '가뭄이 든다', 11.5, INK, 'start')
        s += T(x + 4, h - 26, '인도', 10.8, '#2f4a1c', 'start') + T(x + 4, h - 12, '네시아', 10.8, '#2f4a1c', 'start') + T(x + w - 5, h - 12, '페루', 10.8, '#5a4420', 'end')
        out += clip(x + 0.6, 0.6, w - 1.2, h - 1.2, s, 8, CARD_L) + T(x + w / 2, h + 18, t, 12.8, INK, weight=700) + T(x + w / 2, h + 35, u, 11.5, MUTED)
    return svg(680, h + 40, out)


def fig_impact():
    """엘니뇨가 나타날 때 날씨가 달라지는 곳"""
    m = wm.Map(1, 1, 678, 8, 336, -46, 54, 0.84)
    b = m.base(wm.WORLD, '#e4eef8', '#f4efe4') + m._clip(_tongue(m))
    for lon, lat, rx, ry, c in ((120, -2, 20, 9, DRY), (123, 13, 7, 6, DRY), (140, -22, 15, 9, DRY), (27, -23, 9, 9, DRY), (300, -3, 14, 8, DRY), (78, 21, 8, 8, DRY), (280, -5, 4.6, 9, WET), (304, -28, 8, 8, WET), (262, 31, 18, 5, WET), (40, 2, 7, 8, WET)):
        b += _oval(m, lon, lat, rx, ry, c, 0.62, DRY_D if c == DRY else WET_D)
    b += line(1, m.P(0, 0)[1], 679, m.P(0, 0)[1], '#8a93a3', 0.8, '4 3')
    for lon, lat, t, an in ((108, -14.8, '인도네시아: 가뭄, 산불', 'middle'), (140, -36, '오스트레일리아: 가뭄', 'middle'), (138, 14.6, '필리핀: 가뭄', 'start'), (78, 32.5, '인도: 비가 적음', 'middle'), (27, -36, '남아프리카: 가뭄', 'start'), (18, 13, '동아프리카: 홍수', 'start'),
                            (262, 39, '미국 남부: 비가 많음', 'middle'), (273, -12.5, '페루·에콰도르: 홍수', 'end'), (314, -13.8, '아마존: 가뭄', 'middle'), (292, -40.5, '남아메리카 남동부: 비가 많음', 'middle'), (225, 1.2, '따뜻해진 바다', 'middle')):
        x, y = m.P(lon, lat)
        b += T(round(x, 1), round(y + 4, 1), t, 11.3, INK, an, 700, True)
    h = m.h + 2
    out = b + m.frame()
    for x, c, t in ((150, DRY, '비가 줄어들기 쉬운 곳'), (330, WET, '비가 늘어나기 쉬운 곳'), (510, '#f2935c', '평년보다 따뜻한 바다')):
        out += rect(x - 26, h + 9, 20, 10, c, 'none', 2, 0) + T(x, h + 18, t, 11.5, INK, 'start')
    return svg(680, round(h + 23), out)


def fig_oni():
    """적도 부근 태평양의 표층 수온과 평년의 차이"""
    w, h, L, top, bot = 680, 164, 36, 20, 22
    R = 46
    X = lambda t: L + (t - 2009) / 18.1 * (w - L - R)
    Y = lambda v: top + (3 - v) / 5 * (h - top - bot)
    P = [(y + (i + 0.5) / 12, v) for y, q in ONI.items() for i, v in enumerate(q)]
    b = rect(X(2009), round(Y(0.5), 1), round(w - R - L, 1), round(Y(-0.5) - Y(0.5), 1), '#f3f5f9', 'none', 0, 0)
    for s, c in ((1, '#ee8a72'), (-1, '#7fa9e0')):
        run = []
        for (t1, v1), (t2, v2) in zip(P, P[1:] + [P[-1]]):
            on1, on2 = s * v1 >= 0.5, s * v2 >= 0.5
            if on1:
                run.append((t1, v1))
            if on1 != on2 and v1 != v2:
                run.append((t1 + (t2 - t1) * (0.5 * s - v1) / (v2 - v1), 0.5 * s))
            if (on1 and not on2 or (t2, v2) == P[-1]) and len(run) > 2:
                b += poly([(round(X(run[0][0]), 1), round(Y(0.5 * s), 1))] + [(round(X(t), 1), round(Y(v), 1)) for t, v in run] + [(round(X(run[-1][0]), 1), round(Y(0.5 * s), 1))], c)
            if on1 and not on2:
                run = []
    b += line(X(2009), Y(0), w - R, Y(0), GRAY, 1) + line(X(2009), Y(0.5), w - R, Y(0.5), WARM, 1, '4 3') + line(X(2009), Y(-0.5), w - R, Y(-0.5), COLD, 1, '4 3') + T(w - R + 5, Y(0.5) + 3, '+0.5', 11, WARM_D, 'start', 700) + T(w - R + 5, Y(-0.5) + 5, '−0.5', 11, COLD_D, 'start', 700)
    b += path('M' + ' L'.join(f'{X(t):.1f},{Y(v):.1f}' for t, v in P), 'none', INK, 1.7)
    y0 = Y(-2)
    b += arrow(L, y0, w - R + 14, y0, INK, 1.2, 8) + arrow(L, y0, L, 6, INK, 1.2, 8) + T(w - 2, y0 + 4, '연도', 11.5, INK, 'end') + T(L + 8, 14, '수온 편차(°C)', 11.5, INK, 'start')
    b += ''.join(line(L - 3, Y(v), L + 3, Y(v), INK, 1.2) + T(L - 7, Y(v) + 4, t, 11, INK, 'end') for v, t in ((2, '+2'), (1, '+1'), (0, '0'), (-1, '−1'), (-2, '−2')))
    b += ''.join(line(X(v), y0 - 3, X(v), y0 + 3, INK, 1.2) + T(X(v), y0 + 16, v, 11, INK) for v in range(2010, 2027, 2))
    for t, v, k in ((2010.35, 1.5, '엘니뇨'), (2015.1, 2.45, '2015~2016년 엘니뇨'), (2023.35, 2.05, '2023~2024년 엘니뇨'), (2026.0, 2.72, '2026년 엘니뇨')):
        b += T(X(t), Y(v) + 4, k, 11.3, WARM_D, 'start' if k == '엘니뇨' else 'end', 700)
    b += T(X(2011.35), Y(-1.55) + 4, '라니냐', 11.3, COLD_D, 'start', 700) + T(X(2022), Y(-1.32) + 4, '라니냐', 11.3, COLD_D, 'middle', 700)
    return svg(w, h, b)


def fig_ex_fish():
    """페루 멸치 어획량"""
    w, h = 278, 172
    X, Y = lambda k: 62 + k * 44, lambda v: 138 - v / 1200 * 106
    b = ''.join(line(38, Y(v), 270, Y(v), '#dfe4ec', 1) for v in (400, 800, 1200))
    for k, (y, v) in enumerate(FISH):
        b += rect(X(k) - 13, round(Y(v), 1), 26, round(138 - Y(v), 1), '#e2604a' if y == 1998 else '#7fa9d8', 'none', 2, 0) + T(X(k), round(Y(v) - 5, 1), v, 11.5, INK, weight=700) + T(X(k), 154, y, 11, INK)
    b += ''.join(T(32, Y(v) + 4, v, 11, INK, 'end') for v in (0, 400, 800, 1200)) + line(38, 138, 272, 138, INK, 1.2) + line(38, 138, 38, 22, INK, 1.2) + T(6, 13, '어획량(만 t)', 11.3, INK, 'start') + T(272, 170, '연도(년)', 11.3, INK, 'end')
    return svg(w, h, b)


# ── 3절 사막화 ────────────────────────────────────────────
DESERT = [((-16, 21), (-13, 27), (-5, 30), (4, 32), (12, 31), (22, 30), (32, 30), (35, 24), (37, 18), (30, 17), (18, 17), (6, 18), (-6, 18), (-16, 18)), ((36, 29), (44, 31), (48, 28), (56, 23), (55, 18), (48, 16), (44, 17), (38, 23)),
          ((53, 34), (60, 34), (62, 28), (57, 27)), ((69, 28), (73, 29), (74, 26), (70, 24)), ((53, 41), (60, 44), (67, 44), (66, 39), (58, 37)), ((77, 40), (84, 42), (90, 41), (88, 37), (79, 37)), ((95, 43), (103, 45), (112, 44.5), (112, 41), (104, 39), (97, 40)),
          ((117, -22), (124, -18), (134, -19), (141, -23), (142, -28), (135, -31), (124, -31), (118, -27)), ((12.5, -18), (17, -21), (23, -22), (24, -26), (19, -29), (15.5, -28)), ((288, -18), (291.5, -20), (291.5, -27), (289.5, -29), (288.5, -24)),
          ((291, -40), (295, -41), (294, -48), (290, -49)), ((241, 36), (246, 38), (250, 34), (256, 30), (257, 25), (251, 27), (246, 30), (243, 32))]
RISK = [((-16, 17.5), (-6, 17.5), (6, 17.5), (18, 16.5), (30, 16.5), (37, 17), (39, 12), (30, 11), (18, 11), (4, 11.5), (-8, 12), (-16, 13)), ((50, 49), (62, 50), (76, 49), (80, 45), (70, 43), (60, 45), (52, 44)), ((92, 48), (104, 49), (117, 48.5), (122, 45), (117, 40), (112, 38), (106, 37), (98, 38), (92, 42)),
        ((112, -25), (118, -17), (130, -15.5), (141, -18), (147, -24), (146, -33), (138, -34), (124, -33), (115, -31)), ((14, -14), (24, -17), (28, -23), (27, -31), (20, -33), (16, -30), (13, -22)), ((-7, 41), (-1, 42), (0, 38), (-6, 37)),
        ((236, 42), (247, 44), (258, 45), (262, 38), (261, 29), (258, 22), (250, 26), (243, 32)), ((291, -20), (296, -24), (296, -38), (297, -46), (291, -50), (289, -40), (290, -30)), ((317, -4), (324, -6), (322, -12), (317, -12)), ((26, 38), (36, 39), (46, 38), (52, 35), (47, 31), (38, 33), (30, 36))]


def fig_desert():
    """세계의 사막과 사막화가 일어나는 곳"""
    m = wm.Map(1, 1, 678, -20, 338, -52, 60, 0.9)
    b = m.base(wm.WORLD, '#e4eef8', '#eef3e4')
    s = ''.join(_area(m, [(a + k, c) for a, c in p], '#f2b880', '#c98a4a', 0.95) for p in RISK for k in (0, 360) if min(a for a, _ in p) + k < 338)
    s += ''.join(_area(m, [(a + k, c) for a, c in p], '#c4803a', '#8a5420', 1) for p in DESERT for k in (0, 360) if min(a for a, _ in p) + k < 338)
    b += m._clip(s)
    for a, t in ((30, '북위 30°'), (0, '적도'), (-30, '남위 30°')):
        y = round(m.P(0, a)[1], 1)
        b += line(1, y, 679, y, AIR_D if a else '#d1483f', 1.1, '5 4') + T(196 * m.kx, y - 4, t, 11.3, AIR_D if a else WARM_D, 'start', 700, True)
    for lon, lat, t, an in ((9, 24, '사하라 사막', 'middle'), (12, 7.5, '사헬 지대', 'middle'), (47, 23.5, '아라비아 사막', 'middle'), (104, 52.5, '고비 사막', 'middle'), (129, -25.5, '오스트레일리아 사막', 'middle'), (283, -24, '아타카마 사막', 'end'), (21, -37.5, '칼라하리 사막', 'middle'), (250, 48.5, '북아메리카 서부', 'middle')):
        x, y = m.P(lon, lat)
        b += T(round(x, 1), round(y + 4, 1), t, 11.3, INK, an, 700, True)
    h = m.h + 2
    out = b + m.frame()
    for x, c, t in ((236, '#c4803a', '사막'), (330, '#f2b880', '사막화가 일어나거나 일어나기 쉬운 곳')):
        out += rect(x - 26, h + 9, 20, 10, c, '#8a5420', 2, 0.6) + T(x, h + 18, t, 11.5, INK, 'start')
    return svg(680, round(h + 23), out)


def _sheep(x, y, s=1.0, left=False):
    b = ''.join(line(u, 0, u, 7, '#4a4038', 1.6) for u in (-6, -3, 4, 7)) + ellipse(0, -3, 11, 7, '#f7f3ea', '#a99c86', 1) + ''.join(circle(u, v, 3.4, '#f7f3ea', '#a99c86', 0.8) for u, v in ((-7, -7), (-1, -9), (5, -7)))
    b += ellipse(13, -1, 4.6, 3.4, '#5b4d40', '#3a3028', 0.8, 30)
    return group(f'<g transform="scale(-1,1)">{b}</g>' if left else b, x, y, s)


def _c_graze(cx):
    b = rect(cx - 80, 34, 160, 36, '#dcc18f', 'none', 0, 0) + path(f'M{cx - 80},40 C{cx - 40},30 {cx + 10},32 {cx + 80},38 V46 H{cx - 80}Z', '#cfd49a', 'none', 0)
    b += ''.join(path(f'M{cx + u},{v} q-1,-4 -3,-5 M{cx + u},{v} v-6 M{cx + u},{v} q1,-4 3,-5', 'none', '#8a9a4a', 1.1) for u, v in ((-70, 46), (-52, 62), (6, 64), (30, 46), (70, 60), (60, 44)))
    return b + ''.join(_sheep(cx + u, v, s, l) for u, v, s, l in ((-56, 46, 0.86, False), (-22, 44, 0.8, True), (12, 47, 0.86, False), (50, 50, 0.9, True), (-38, 60, 1.0, False), (24, 62, 1.0, True)))


def _c_farm(cx):
    b = rect(cx - 80, 32, 160, 38, '#c9a06a', 'none', 0, 0) + ''.join(line(cx + u * 0.42, 32, cx + u * 1.25, 70, '#a87c46', 2) for u in range(-150, 151, 25))
    b += ''.join(path(f'M{cx + u},{v} v-{q} M{cx + u},{v - q * 0.5} l-4,-4 M{cx + u},{v - q * 0.7} l4,-4', 'none', '#a8892f', 1.5) for u, v, q in ((-58, 60, 13), (-32, 50, 11), (-6, 62, 13), (18, 48, 10), (44, 58, 13), (66, 46, 10)))
    return b + ''.join(path(f'M{cx + u},{v} q12,-7 24,0 t24,0', 'none', '#e8d2a8', 2) for u, v in ((-66, 26), (-10, 20), (28, 27)))


def fig_causes():
    """사막화의 원인"""
    it = ((_c_drought, SKY, '오랜 가뭄', '대기 대순환이 변해', '비가 적게 온다'), (_c_graze, SKY, '지나친 방목', '가축이 풀을 뿌리까지', '먹어 치운다'), (_c_farm, SKY, '지나친 경작', '쉬지 않고 농사를 지어', '흙이 메마르고 날아간다'), (_c_logging, SKY, '숲의 파괴', '나무를 베어 흙을', '붙잡아 줄 뿌리가 없다'))
    return svg(680, 120, _row(it, 0, 66))


def _asia(w=278, h=172, plain=False):
    m = wm.Map(1, 1, w - 2, 88, 146, 22, 54, 1.0)
    m.ky = (h - 2) / 32
    m.h = h - 2
    b = m.base(wm.WORLD, '#ffffff' if plain else '#dcebf8', '#e4e7ec' if plain else '#f1ecda', '#8a93a3' if plain else wm.COAST)
    return m, b


GOBI = ((94, 43.5), (99, 45), (106, 45.5), (112, 45), (113, 42.5), (108, 41), (103, 39.5), (97, 40.5))


def fig_ex_dust():
    """황사가 오는 길"""
    m, b = _asia()
    s = _area(m, GOBI, '#c4803a', '#8a5420', 1) + _area(m, ((112, 44.5), (118, 45.5), (119, 42), (113, 40.5)), '#e0a766', '#8a5420', 1)
    s += ''.join(_flow([m.P(*p) for p in q], '#b0762c', 4, True, 8) for q in (((112, 43), (118, 41.5), (124, 39), (130, 36.5)), ((106, 40), (113, 37.5), (120, 36), (127, 34.5))))
    b += m._clip(s)
    for lon, lat, t, an, z in ((103, 47.5, '고비 사막', 'middle', 12), (121, 47.5, '내몽골', 'middle', 11.5), (131, 40, '우리나라', 'start', 12), (138.5, 34, '일본', 'start', 11), (103, 33, '중국', 'middle', 11.5), (103, 51, '몽골', 'middle', 11.5)):
        x, y = m.P(lon, lat)
        b += T(round(x, 1), round(y + 4, 1), t, z, INK, an, 700, True)
    x, y = m.P(121, 27)
    b += arrow(x - 38, y, x + 38, y, AIR_D, 5, 13) + T(x, y + 18, '편서풍', 12, AIR_D, weight=700, halo=True)
    return svg(278, 172, b + m.frame())


# ── 4절 대처 방안 ─────────────────────────────────────────
def _plant(x, y, s=1.0):
    """굴뚝이 있는 공장"""
    b = ''.join(circle(u, v, r, '#b9bfca', 'none', 0) for u, v, r in ((8, -44, 5), (15, -50, 6.4), (25, -54, 7), (-10, -40, 4), (-4, -46, 5)))
    b += rect(-14, -36, 7, 36, '#a9b1bf', '#5b6578', 0, 1) + rect(3, -40, 7, 40, '#a9b1bf', '#5b6578', 0, 1) + path('M-22,0 V-20 L-8,-26 V-20 L6,-26 V-20 L20,-26 V0Z', '#d9dee7', '#5b6578', 1.1)
    return group(b + ''.join(rect(u, -13, 6, 6, '#8fb0d6', 'none', 0, 0) for u in (-16, -4, 8)), x, y, s)


def _woods(x, y, s=1.0):
    return group(broadleaf(-18, 0, 30) + conifer(0, 0, 38) + broadleaf(18, 0, 32), x, y, s)


def fig_neutral():
    """탄소 중립"""
    out, w, h = '', 332, 116
    for k, (up, dn, t, u) in enumerate(((34, 14, '지금', '내보내는 양이 흡수하는 양보다 많아 온실 기체가 쌓인다'), (14, 14, '탄소 중립', '내보내는 양과 흡수하는 양이 같아 더 늘어나지 않는다'))):
        x = 348 * k
        s = rect(x, 0, w, h, '#edf5fc', 'none', 0, 0) + rect(x, 98, w, 20, '#a9cf93', 'none', 0, 0)
        s += _plant(x + 46, 100, 1.05 if k == 0 else 0.8) + _woods(x + 284, 100, 1.0 if k == 0 else 1.18)
        s += fat(x + 116, 92, x + 116, 14, up, '#8a94a6') + fat(x + 206, 14, x + 206, 92, dn, '#5fa463')
        s += T(x + 116, 111, '내보내는 양', 11.3, INK, weight=700) + T(x + 206, 111, '흡수하는 양', 11.3, INK, weight=700) + (path(f'M{x + 156},47 l11,6 l-11,6', 'none', INK, 2.4) if k == 0 else line(x + 155, 50, x + 168, 50, INK, 2.4) + line(x + 155, 56, x + 168, 56, INK, 2.4))
        out += clip(x + 0.6, 0.6, w - 1.2, h - 1.2, s, 8, CARD_L) + T(x + w / 2, h + 18, t, 12.5, INK, weight=700) + T(x + w / 2, h + 35, u, 11.5, MUTED)
    return svg(680, h + 40, out)


def fig_treaty():
    """국제 협약"""
    b = line(4, 13, 664, 13, '#9fb0c9', 2) + _tri(670, 13, 0, 7, '#9fb0c9')
    for k, (y, t, u, v, c, bg) in enumerate(((1992, '기후 변화 협약', '온실 기체를 줄이기로', '처음 약속하였다', COLD_D, '#eef4fc'), (1994, '사막화 방지 협약', '사막화를 겪는 나라를', '함께 돕기로 하였다', DRY_D, '#fbf3e6'),
                                             (1997, '교토 의정서', '선진국들이 줄여야 할', '온실 기체의 양을 정했다', COLD_D, '#eef4fc'), (2015, '파리 협정', '모든 나라가 스스로', '감축 목표를 세워 실천한다', COLD_D, '#eef4fc'))):
        x = 174 * k
        b += rect(x + 0.6, 28, 156.8, 66, bg, '#c9d2e3', 7, 1.1) + circle(x + 79, 13, 5, c, '#ffffff', 1.4) + rect(x + 51, 2, 56, 22, c, '#ffffff', 11, 1.4) + T(x + 79, 17.4, f'{y}년', 12, '#ffffff', weight=700)
        b += T(x + 79, 47, t, 12.5, INK, weight=700) + T(x + 79, 66, u, 11.3, INK) + T(x + 79, 83, v, 11.3, INK)
    return svg(680, 96, b)


# ── 마무리 문제 ───────────────────────────────────────────
def fig_q_circ():
    """대기 대순환 (이름을 지운 그림)"""
    cx, cy, R = 122, 138, 94
    P = lambda a, r: (cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)))
    b = circle(cx, cy, R, '#ffffff', INK, 1.3) + ''.join(line(round(P(180 - a, R)[0], 1), round(P(a, R)[1], 1), round(P(a, R)[0], 1), round(P(a, R)[1], 1), GRAY, 1, '4 3') for a in (0, 30, 60))
    for u in (-34, 8, 50):
        b += arrow(cx + u + 15, cy - 38, cx + u - 13, cy - 9, INK, 1.8, 7)
    for u in (-20, 28):
        b += arrow(cx + u - 14, cy - 54, cx + u + 16, cy - 74, INK, 1.8, 7)
    b += arrow(cx + 24, cy - 89, cx - 8, cy - 84, INK, 1.8, 7)
    b = _cut(0, 0, 278, 148, b)
    for a0, a1, k in ((0, 30, True), (30, 60, False), (60, 90, True)):
        b += _cell(cx, cy, R + 6, R + 27, a0, a1, k, '#5b6578', 1.6, '#f3f5f9')
    for a, t in ((60, '60°'), (30, '30°'), (0, '적도')):
        x, y = P(180 - a, R + 4)
        b += T(round(x, 1), round(y + 3, 1), t, 11, INK, 'end')
    for a, t in ((30, '㉠'), (0, '㉡')):
        x, y = P(a, R + 32)
        b += T(round(x + 1, 1), round(y + 5, 1), t, 14, INK, 'start', 700)
    b += T(cx - 73, cy - 17, 'A', 13, INK, weight=700) + T(cx - 53, cy - 58, 'B', 13, INK, weight=700)
    return svg(278, 150, b)


def _plain_pacific(y, k, name, w=262, h=84):
    """시험지 모양의 태평양 단면. k = 0 평상시, 1 엘니뇨"""
    yl, yr = ((40, 45), (42, 43))[k]
    dl, dr = ((34, 5), (20, 17))[k]
    b = rect(0, 0, w, h, '#ffffff', 'none', 0, 0) + path(f'M0,{yl} L{w},{yr} V{h} H0Z', '#c9d8ec', 'none', 0)
    b += path(f'M0,{yl} L{w},{yr} V{yr + dr} C{w * 0.7:.0f},{yr + dr + 3} {w * 0.42:.0f},{yl + dl - 3} 0,{yl + dl}Z', '#f0b9a8', '#a5675a', 0.9)
    b += path(f'M0,30 C10,29 18,32 25,{yl} C28,{yl + 14} 30,{h - 18} 36,{h} H0Z', '#e4e7ec', INK, 1.1) + path(f'M{w},18 L{w - 8},22 L{w - 14},32 L{w - 20},{yr} C{w - 23},{yr + 14} {w - 26},{h - 18} {w - 34},{h} H{w}Z', '#e4e7ec', INK, 1.1)
    c = w * (0.21, 0.55)[k]
    b += cloud(c, 12, 42, '#d5dae3', '#5b6578') + rain(c, 20, 26, 5, 14, '#5b6578') + T(98 if k == 0 else w / 2 - 6, yl + (17 if k == 0 else 14), '따뜻한 바닷물', 11, INK)
    b += circle(w - 42, 28, 8.5, '#ffffff', INK, 1.2) + T(w - 42, 32.2, 'A', 11.5, INK, weight=700) + line(w - 42, 37, w - 42, yr + 1, INK, 1.1)
    return clip(0.6, y + 0.6, w, h, group(b, 0.6, y + 0.6), 5, INK, 1.1) + T(w / 2, y + h + 15, name, 12, INK, weight=700)


def fig_q_walker():
    return svg(264, 208, _plain_pacific(0, 1, '(가)') + _plain_pacific(106, 0, '(나)'))


# 북반구의 위도 10°마다의 연평균 강수량과 증발량(cm): 바움가르트너와 라이헬(1975)
RAIN = (189, 112, 68, 76, 87, 84, 51)
EVAP = (125, 128, 111, 97, 64, 45, 28)


def fig_q_evap():
    """위도에 따른 강수량과 증발량"""
    g = Graph(278, 184, (0, 75), (0, 218), '위도(°N)', '연평균(cm)', L=36, R=16, Tm=24, B=36)
    g.xdrop = 31
    lat = (5, 15, 25, 35, 45, 55, 65)
    g.plot(_smooth(list(zip(lat, RAIN))), INK, 2.4).plot(_smooth(list(zip(lat, EVAP))), INK, 2.2, '6 4')
    for x in (10, 20, 30, 40, 50, 60, 70):
        g.xtick(x)
    for y in (50, 100, 150, 200):
        g.ytick(y)
    return svg(278, 184, g.render() + T(g.X(12.5), g.Y(178), '강수량', 12, INK, 'start', 700) + T(g.X(28), g.Y(121), '증발량', 12, INK, 'start', 700))


def fig_q_current():
    """태평양의 표층 해류 A, B, C"""
    m = wm.Map(1, 1, 276, 108, 290, -34, 56, 1.12)
    b = m.base(wm.WORLD, '#ffffff', '#e4e7ec', '#8a93a3', 0.5) + line(1, round(m.P(0, 0)[1], 1), 277, round(m.P(0, 0)[1], 1), GRAY, 1, '4 3') + T(8, round(m.P(0, 0)[1] - 5, 1), '적도', 11, INK, 'start', halo=True)
    b += ''.join(_flow([m.P(*p) for p in CUR[k][0]], INK, 2.6, True, 6) for k in (0, 1, 2, 3))
    for lon, lat, t in ((150, 27, 'A'), (226, 31, 'B'), (192, 21, 'C')):
        x, y = m.P(lon, lat)
        b += circle(round(x, 1), round(y, 1), 9, '#ffffff', INK, 1.2) + T(round(x, 1), round(y + 4.4, 1), t, 12, INK, weight=700)
    return svg(278, round(m.h + 2), b + m.frame(INK, 1))
