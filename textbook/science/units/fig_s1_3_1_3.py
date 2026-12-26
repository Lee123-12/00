"""통합과학1 Ⅲ-1-03 지권의 변화: 그림.

판의 경계 색: 발산형 빨강, 수렴형 파랑, 보존형 초록(worldmap.KIND). 판의 이동 화살표는 남색, 맨틀 대류는 주황.
지도의 해안선은 Natural Earth(공개 자료), 판의 경계는 어림 위치이다.
"""
import math

import worldmap as wm
from draw import GRAY, INK, MUTED, T, arrow, circle, ellipse, group, line, path, poly, rect, smooth, svg
from geo import ATM, BIO, CRUST_C, CRUST_O, EXO, GEO, HYD, MAGMA, broadleaf, clip, cloud, conifer, grad, rain, tag, volcano, waves
from icons import person, sun

DIV, CON, TRA = wm.KIND['D'], wm.KIND['C'], wm.KIND['T']
MOVE = '#22356f'          # 판의 이동
FLOW = '#e0701f'          # 맨틀 대류
LITHO = '#b58c62'         # 암석권에 든 맨틀 윗부분
ASTH, ASTH2 = '#f7c48f', '#f0a05c'
SEAF, LANDT = '#8db6da', '#b5cf92'   # 바다 밑바닥, 육지 윗면
LN = '#5b4630'


def _sky(x, y, w, h, top='#a9cff0', bot='#eef6fc'):
    d, f = grad([(0, top), (1, bot)])
    return d + rect(x, y, w, h, f, 'none', 0, 0)


def _name(cx, cy, s, c):
    w = 12.6 * len(s) + 14
    return rect(round(cx - w / 2, 1), cy - 11, round(w, 1), 21, c, 'none', 5, 0) + T(cx, cy + 4.4, s, 12.2, '#ffffff', weight=700)


# ── 첫머리: 두 판 사이의 골짜기 ───────────────────────────
def fig_open():
    W, H = 676, 168
    b = _sky(2, 2, W, H)
    b += poly([(150, 92), (232, 52), (300, 84), (372, 46), (448, 82), (530, 58), (560, 92)], '#c6d3e2', '#a9b9cc', 1)
    b += poly([(232, 52), (214, 61), (226, 64), (238, 60), (252, 62)], '#ffffff') + poly([(372, 46), (352, 56), (366, 60), (380, 56), (396, 59)], '#ffffff')
    b += path('M150,92 C260,84 430,84 540,92 V172 H150Z', '#cfe0b4', '#a9bf86', 0.8)
    b += path('M334,89 C322,104 356,122 326,172 H384 C396,128 346,106 344,89Z', '#e6dcc4', '#c8b98f', 0.8)
    for s in (1, -1):
        X = (lambda v: 2 + v) if s == 1 else (lambda v: 678 - v)
        b += poly([(X(0), 78), (X(168), 78), (X(196), 96), (X(204), 150), (X(178), 172), (X(0), 172)], '#8c8375', '#5f574b', 1.1)
        for k, yy in enumerate((98, 116, 134, 152)):
            b += line(X(4), yy, X(186 + 4 * k), yy + 4, '#6f675b', 1)
        for vx, y1, y2 in ((40, 80, 98), (92, 99, 117), (140, 80, 100), (66, 118, 136), (122, 118, 136), (168, 101, 119), (30, 136, 153), (104, 137, 154), (160, 137, 155)):
            b += line(X(vx), y1, X(vx), y2, '#6f675b', 1)
        b += path(f'M{X(0)},70 C{X(60)},64 {X(120)},72 {X(172)},78 L{X(168)},84 H{X(0)}Z', '#9dbb78', '#6f8f4d', 1)
    b += person(350, 144, 40, '#2b3a67')
    b += arrow(140, 40, 60, 40, MOVE, 6, 17) + arrow(540, 40, 620, 40, MOVE, 6, 17)
    b += T(100, 26, '북아메리카판', 13, MOVE, weight=700) + T(580, 26, '유라시아판', 13, MOVE, weight=700)
    b += T(340, 28, '해마다 약 2 cm씩 벌어진다', 12.5, DIV, weight=700)
    return svg(680, 172, clip(2, 2, W, H, b))


# ── 1절: 암석권과 연약권 ──────────────────────────────────
def fig_layers():
    """깊이의 비율을 맞춘 단면 (1 km = 0.42 px)"""
    k, y0, x1, x2 = 0.42, 46, 78, 566
    m = 322
    Y = lambda d: y0 + d * k
    d, f = grad([(0, ASTH), (1, ASTH2)])
    b = d + rect(x1, Y(60), x2 - x1, 340 * k, f, 'none', 0, 0)
    b += rect(x1, Y(400), x2 - x1, 16, '#dd8748', 'none', 0, 0)
    # 대륙판(두께 130 km), 해양판(두께 80 km)
    b += path(f'M{x1},{Y(33)} H{m - 34} Q{m - 6},{Y(32)} {m},{Y(9)} H{x2} V{Y(80)} H{m + 12} Q{m - 12},{Y(84)} {m - 26},{Y(130)} H{x1}Z', LITHO, 'none', 0)
    b += path(f'M{x1},{y0 - 3} L{x1 + 40},{y0 - 5} L{x1 + 62},{y0 - 14} L{x1 + 84},{y0 - 6} L{x1 + 110},{y0 - 16} L{x1 + 136},{y0 - 5} H{m - 36} Q{m - 18},{y0} {m},{Y(9)} Q{m - 6},{Y(32)} {m - 34},{Y(33)} H{x1}Z', CRUST_C, LN, 0.9)
    b += rect(m, Y(9), x2 - m, 4, CRUST_O, 'none', 0, 0)
    b += path(f'M{m - 22},{y0 + 0.5} H{x2} V{Y(9)} H{m} Q{m - 12},{y0 + 1} {m - 22},{y0 + 0.5}Z', '#7fb5e6', 'none', 0)
    b += path(f'M{x1},{Y(130)} H{m - 26} Q{m - 12},{Y(84)} {m + 12},{Y(80)} H{x2}', 'none', LN, 1.5)
    b += line(x1, Y(400), x2, Y(400), LN, 1.1, '5 4')
    b += T(200, Y(17), '대륙 지각', 11.5, INK, weight=700) + T(200, Y(86), '대륙판', 14, '#ffffff', weight=700)
    b += T(452, Y(51) + 4, '해양판', 14, '#ffffff', weight=700)
    b += T(470, y0 - 9, '해양 지각', 11.5, INK, weight=700) + line(470, y0 - 5, 470, Y(13), INK, 1)
    # 대류 화살표
    for cx in (168, 330, 486):
        b += path(f'M{cx - 46},{Y(300)} C{cx - 50},{Y(200)} {cx - 20},{Y(180)} {cx},{Y(180)} C{cx + 30},{Y(182)} {cx + 50},{Y(210)} {cx + 47},{Y(290)}', 'none', FLOW, 2.6)
        b += poly([(cx + 47, Y(312)), (cx + 41.5, Y(284)), (cx + 52.5, Y(284))], FLOW)
    b += T(322, Y(364), '천천히 움직인다(맨틀 대류)', 12, '#6a2c06', weight=700)
    # 깊이 눈금
    b += line(x1 - 8, y0, x1 - 8, Y(400), INK, 1.2)
    for v in (0, 100, 200, 300, 400):
        b += line(x1 - 12, Y(v), x1 - 8, Y(v), INK, 1.2) + T(x1 - 16, Y(v) + 4, str(v), 11, INK, 'end')
    b += T(x1 - 20, y0 - 18, '깊이(km)', 11, INK)
    # 오른쪽 묶음표
    for a, z, s, t, c in ((0, 80, '암석권', '단단하다, 조각이 판', GEO), (84, 400, '연약권', '고체이지만 유동성이 있다', FLOW)):
        ya, yz = Y(a) + (0 if a else -2), Y(z)
        b += path(f'M{x2 + 6},{ya:.1f} h7 V{yz:.1f} h-7', 'none', c, 1.8)
        mid = (ya + yz) / 2
        b += T(x2 + 20, mid - 2 if a == 0 else mid - 4, s, 13, c, 'start', 700)
    b += T(x2 + 20, Y(40) + 13, '단단하다', 11, INK, 'start') + T(x2 + 20, Y(242) + 12, '고체이지만', 11, INK, 'start') + T(x2 + 20, Y(242) + 27, '유동성이 있다', 11, INK, 'start')
    return svg(680, 236, b)


# ── 1절: 맨틀 대류와 판의 이동 ────────────────────────────
def _loop(cx, cy, rx, ry, cw=True):
    """둥근 네모 모양의 대류 (cw = 시계 방향)"""
    b = rect(cx - rx, cy - ry, 2 * rx, 2 * ry, 'none', FLOW, 24, 2.6)
    s = 1 if cw else -1
    for x, y, a in ((cx, cy - ry, 0 if cw else 180), (cx, cy + ry, 180 if cw else 0), (cx + rx, cy, 90 if cw else -90), (cx - rx, cy, -90 if cw else 90)):
        b += group(poly([(9, 0), (-5, -6), (-5, 6)], FLOW), x + (0 if s else 0), y, 1, a)
    return b


def fig_convection():
    b = ''
    d, f = grad([(0, ASTH), (1, '#e07d3a')])
    top = 62
    b += d + rect(2, top, 676, 150, f, '#c58a55', 0, 1)
    # 바다
    b += rect(108, top - 14, 464, 18, '#8fc3f0', 'none', 0, 0)
    # 해양판(왼쪽, 오른쪽): 해령에서 멀수록 두꺼워진다
    b += path(f'M336,{top - 6} L112,{top + 4} Q92,{top + 8} 68,{top + 52} L54,{top + 84} L72,{top + 90} L90,{top + 56} Q104,{top + 30} 122,{top + 26} L336,{top + 6}Z', CRUST_O, LN, 1)
    b += path(f'M344,{top - 6} L568,{top + 4} Q588,{top + 8} 612,{top + 52} L626,{top + 84} L608,{top + 90} L590,{top + 56} Q576,{top + 30} 558,{top + 26} L344,{top + 6}Z', CRUST_O, LN, 1)
    # 대륙판
    b += path(f'M2,{top - 18} L34,{top - 20} L52,{top - 34} L62,{top - 28} L74,{top - 40} L90,{top - 18} L110,{top + 3} Q92,{top + 8} 76,{top + 34} H2Z', CRUST_C, LN, 1)
    b += path(f'M678,{top - 18} L646,{top - 20} L628,{top - 34} L618,{top - 28} L606,{top - 40} L590,{top - 18} L570,{top + 3} Q588,{top + 8} 604,{top + 34} H678Z', CRUST_C, LN, 1)
    # 마그마
    b += path(f'M326,{top + 44} Q337,{top + 18} 337,{top - 7} H343 Q343,{top + 18} 354,{top + 44}Z', MAGMA, 'none', 0)
    for x in (74, 606):
        b += path(f'M{x},{top - 38} V{top + 32}', 'none', MAGMA, 3) + circle(x, top - 44, 6, '#b9bec9', 'none', 0) + circle(x + 5, top - 51, 7, '#b9bec9', 'none', 0)
    b += _loop(206, top + 94, 84, 42, False) + _loop(474, top + 94, 84, 42, True)
    b += arrow(256, top + 9, 170, top + 13.5, '#ffffff', 3.6, 11) + arrow(424, top + 9, 510, top + 13.5, '#ffffff', 3.6, 11)
    b += T(224, top + 40, '해양판', 11.5, INK, weight=700) + T(456, top + 40, '해양판', 11.5, INK, weight=700)
    b += T(30, top + 10, '대륙판', 11.5, INK, weight=700) + T(650, top + 10, '대륙판', 11.5, INK, weight=700)
    b += _name(340, 14, '해령(발산형 경계)', DIV) + line(340, 25, 340, top - 9, DIV, 1.2)
    b += _name(158, 26, '해구(수렴형 경계)', CON) + line(132, 37, 111, top + 1, CON, 1.2)
    b += _name(522, 26, '해구(수렴형 경계)', CON) + line(548, 37, 569, top + 1, CON, 1.2)
    b += T(340, top + 74, '뜨거운 물질이', 11.5, '#5a2406', weight=700) + T(340, top + 89, '올라온다', 11.5, '#5a2406', weight=700)
    b += T(38, top + 112, '식은 물질이', 11.5, '#5a2406', weight=700) + T(38, top + 127, '내려간다', 11.5, '#5a2406', weight=700)
    b += T(642, top + 112, '식은 물질이', 11.5, '#5a2406', weight=700) + T(642, top + 127, '내려간다', 11.5, '#5a2406', weight=700)
    return svg(680, 216, b)


# ── 2절: 판의 경계 네 가지 ────────────────────────────────
DX, DY = 46, 30


def _slab(front_top, x0, x1, bottom, side, top, ln=LN):
    """앞면(윗변이 front_top 꺾은선)과 윗면을 가진 덩어리"""
    t = poly(front_top + [(x + DX, y - DY) for x, y in front_top[::-1]], top, ln, 0.8)
    return t + poly(front_top + [(x1, bottom), (x0, bottom)], side, ln, 0.8)


def _panel(k, name, color, body, cap):
    x, y = (0, 344)[k % 2], (0, 172)[k // 2]
    b = rect(2, 2, 332, 160, '#fbfcfe', '#cfd8e6', 8, 1.1) + body + _name(12 + (12.6 * len(name) + 14) / 2, 18, name, color)
    return group(b + T(324, 22, cap, 11.5, INK, 'end', 700), x, y)


def fig_types():
    d, f = grad([(0, ASTH), (1, ASTH2)])
    y = 82
    out = ''
    # (1) 발산형: 해령
    b = d + rect(16, y + 5, 268, 63, f, LN, 0, 0.8) + poly([(284, y + 5), (284 + DX, y + 5 - DY), (284 + DX, y + 68 - DY), (284, y + 68)], '#e8a268', LN, 0.8)
    b += _slab([(16, y + 4), (147, y - 6)], 16, 147, y + 26, CRUST_O, SEAF) + poly([(16, y + 26), (147, y + 26), (147, y + 6)], f) + line(16, y + 26, 147, y + 6, LN, 0.8)
    b += _slab([(153, y - 6), (284, y + 4)], 153, 284, y + 26, CRUST_O, SEAF) + poly([(284, y + 26), (153, y + 26), (153, y + 6)], f) + line(284, y + 26, 153, y + 6, LN, 0.8)
    b += poly([(284, y + 4), (284 + DX, y + 4 - DY), (284 + DX, y + 26 - DY), (284, y + 26)], '#5b6a79', LN, 0.8)
    b += poly([(147, y - 6), (153, y - 6), (153 + DX, y - 6 - DY), (147 + DX, y - 6 - DY)], MAGMA, 'none')
    b += path(f'M136,{y + 44} Q147,{y + 20} 147,{y - 6} H153 Q153,{y + 20} 164,{y + 44}Z', MAGMA, '#a83a18', 0.8)
    b += arrow(112, y + 12, 46, y + 17, '#ffffff', 4, 12) + arrow(188, y + 12, 254, y + 17, '#ffffff', 4, 12)
    b += path(f'M144,{y + 64} C142,{y + 48} 128,{y + 42} 96,{y + 42}', 'none', FLOW, 2.4) + poly([(88, y + 42), (98, y + 37), (98, y + 47)], FLOW)
    b += path(f'M156,{y + 64} C158,{y + 48} 172,{y + 42} 204,{y + 42}', 'none', FLOW, 2.4) + poly([(212, y + 42), (202, y + 37), (202, y + 47)], FLOW)
    b += T(212, y - 41, '해령', 12, DIV, weight=700)
    out += _panel(0, '발산형 경계', DIV, b, '대서양 중앙 해령')
    # (2) 수렴형: 섭입
    b = rect(16, y + 3, 268, 65, f, LN, 0, 0.8) + poly([(284, y + 3), (284 + DX, y + 3 - DY), (284 + DX, y + 68 - DY), (284, y + 68)], '#e8a268', LN, 0.8)
    b += poly([(16, y + 2), (132, y + 2), (132 + DX, y + 2 - DY), (16 + DX, y + 2 - DY)], SEAF, LN, 0.8)
    b += path(f'M16,{y + 2} H122 Q146,{y + 6} 166,{y + 30} L196,{y + 68} H172 L148,{y + 38} Q134,{y + 22} 118,{y + 20} H16Z', CRUST_O, LN, 0.8)
    b += poly([(138, y - 2), (284, y - 8), (284 + DX, y - 8 - DY), (138 + DX, y - 2 - DY)], LANDT, LN, 0.8)
    b += path(f'M138,{y - 2} L284,{y - 8} V{y + 32} H168 Q152,{y + 10} 138,{y - 2}Z', CRUST_C, LN, 0.8)
    b += poly([(284, y - 8), (284 + DX, y - 8 - DY), (284 + DX, y + 32 - DY), (284, y + 32)], '#ab8a63', LN, 0.8)
    for vx, vy in ((258, y - 25), (238, y - 13)):
        b += poly([(vx - 20, vy), (vx - 4, vy - 21), (vx + 4, vy - 21), (vx + 20, vy)], '#a98a6a', '#6b4a30', 1) + poly([(vx - 4, vy - 21), (vx + 4, vy - 21), (vx + 2, vy - 12), (vx - 3, vy - 14)], MAGMA)
    b += circle(240, y - 40, 5, '#c1c6d0', 'none', 0) + circle(246, y - 46, 6, '#c1c6d0', 'none', 0)
    b += path(f'M206,{y + 58} C214,{y + 40} 226,{y + 20} 236,{y - 10}', 'none', MAGMA, 4) + ellipse(206, y + 58, 9, 5, MAGMA, 'none', 0)
    b += arrow(40, y + 11, 106, y + 11, '#ffffff', 4, 12)
    b += T(154, y - 38, '해구', 12, CON, weight=700) + line(158, y - 34, 158, y - 13, CON, 1.1)
    b += T(52, y + 34, '해양판', 11, INK, weight=700) + T(262, y + 20, '대륙판', 11, INK, weight=700)
    out += _panel(1, '수렴형 경계(섭입)', CON, b, '일본 해구, 안데스산맥')
    # (3) 수렴형: 충돌
    b = rect(16, y, 268, 68, f, LN, 0, 0.8) + poly([(284, y), (284 + DX, y - DY), (284 + DX, y + 68 - DY), (284, y + 68)], '#e8a268', LN, 0.8)
    b += poly([(16, y - 2), (284, y - 2), (284 + DX, y - 2 - DY), (16 + DX, y - 2 - DY)], LANDT, LN, 0.8)
    for dx, dy, s in ((34, -22, 0.8), (14, -9, 0.95)):
        for mx, mh in ((116, 26), (146, 38), (176, 30)):
            q = [(mx - 22 * s + dx, y + dy), (mx + dx, y + dy - mh * s), (mx + 22 * s + dx, y + dy)]
            b += poly(q, '#a99a86', '#6d5c49', 0.9) + poly([(mx + dx, y + dy - mh * s), (mx - 7 * s + dx, y + dy - mh * s * 0.68), (mx + dx, y + dy - mh * s * 0.74), (mx + 7 * s + dx, y + dy - mh * s * 0.68)], '#ffffff')
    b += path(f'M16,{y - 2} H100 L118,{y - 14} L132,{y - 6} L150,{y - 24} L166,{y - 8} L182,{y - 16} L200,{y - 2} H284 V{y + 34} H196 Q150,{y + 60} 104,{y + 34} H16Z', CRUST_C, LN, 0.9)
    for q in (8, 18, 28):
        b += path(f'M16,{y - 2 + q} H96 C112,{y - 2 + q} 116,{y - 14 + q} 126,{y - 8 + q} C136,{y + q} 140,{y - 14 + q} 150,{y - 14 + q} C160,{y - 14 + q} 164,{y + q} 174,{y - 8 + q} C184,{y - 14 + q} 190,{y - 2 + q} 204,{y - 2 + q} H284', 'none', '#9c7a50', 1)
    b += line(150, y - 24, 150, y + 47, LN, 1.2, '4 3')
    b += poly([(284, y - 2), (284 + DX, y - 2 - DY), (284 + DX, y + 34 - DY), (284, y + 34)], '#ab8a63', LN, 0.8)
    b += arrow(34, y + 23, 92, y + 23, MOVE, 4, 12) + arrow(266, y + 23, 208, y + 23, MOVE, 4, 12)
    b += T(56, y + 52, '대륙판', 11, INK, weight=700) + T(244, y + 52, '대륙판', 11, INK, weight=700) + T(244, y - 41, '습곡 산맥', 12, CON, weight=700)
    out += _panel(2, '수렴형 경계(충돌)', CON, b, '히말라야산맥')
    # (4) 보존형: 변환 단층
    b = rect(16, y, 268, 68, f, LN, 0, 0.8) + poly([(284, y), (284 + DX, y - DY), (284 + DX, y + 68 - DY), (284, y + 68)], '#e8a268', LN, 0.8)
    b += _slab([(16, y - 2), (150, y - 2)], 16, 150, y + 30, CRUST_C, LANDT) + _slab([(150, y - 2), (284, y - 2)], 150, 284, y + 30, '#bd966a', '#c3d9a4')
    b += poly([(284, y - 2), (284 + DX, y - 2 - DY), (284 + DX, y + 30 - DY), (284, y + 30)], '#a2805a', LN, 0.8)
    P = lambda u, v: (u + DX * v, y - 2 - DY * v)
    b += line(*P(150, 0), *P(150, 1), TRA, 3) + line(150, y - 2, 150, y + 30, TRA, 3)
    b += poly([P(16, .62), P(150, .62), P(150, .84), P(16, .84)], '#7fb5e6', '#4a86c9', 0.8) + poly([P(150, .16), P(284, .16), P(284, .38), P(150, .38)], '#7fb5e6', '#4a86c9', 0.8)
    b += arrow(*P(96, .08), *P(96, .98), MOVE, 4, 12) + arrow(*P(214, .96), *P(214, .06), MOVE, 4, 12)
    b += T(196, y - 41, '변환 단층', 12, TRA, weight=700) + T(80, y + 18, '어긋난 강줄기', 11, INK, weight=700)
    out += _panel(3, '보존형 경계', TRA, b, '산안드레아스 단층')
    return svg(680, 336, out)


# ── 2절: 세계의 판과 경계 ─────────────────────────────────
SPOT = [('①', 318, 24, 'D'), ('②', 37, 1, 'D'), ('③', 144, 38, 'C'), ('④', 289, -24, 'C'), ('⑤', 84, 28, 'C'), ('⑥', 240, 35.6, 'T')]


def fig_world():
    m = wm.Map(2, 2, 676, -20, 352, -58, 77)
    b = m.base(wm.WORLD) + m.plates(2.2) + m.frame()
    for s, lon, lat, sz in (('유라시아판', 78, 54, 12), ('아프리카판', 19, 8, 12), ('인도-오스트레일리아판', 110, -36, 11.5), ('태평양판', 200, 8, 13), ('북아메리카판', 262, 46, 12),
                            ('남아메리카판', 303, -12, 11.5), ('나스카판', 265, -18, 11), ('필리핀판', 134, 17, 10.5), ('남극판', 205, -62.5, 11)):
        if lat > -58:
            x, y = m.P(lon, lat)
            b += T(round(x, 1), round(y + 4, 1), s, sz, INK, weight=700, halo=True)
    for s, lon, lat, k in SPOT:
        x, y = m.P(lon, lat)
        b += circle(round(x, 1), round(y, 1), 8.5, '#ffffff', wm.KIND[k], 1.8) + T(round(x, 1), round(y + 4.6, 1), '①②③④⑤⑥'.index(s) + 1, 12.5, wm.KIND[k], weight=700)
    y = round(m.y + m.h + 18, 1)
    x = 8
    for k, nm in (('D', '발산형'), ('C', '수렴형'), ('T', '보존형')):
        b += line(x, y - 4, x + 24, y - 4, wm.KIND[k], 3) + T(x + 30, y, nm, 11.5, INK, 'start', 700)
        x += 78
    b += line(8, y + 13, 32, y + 13, wm.KIND['?'], 1.6, '4 3') + T(38, y + 17, '경계가 뚜렷하지 않은 곳', 11, INK, 'start')
    names = ('대서양 중앙 해령', '동아프리카 열곡대', '일본 해구', '안데스산맥', '히말라야산맥', '산안드레아스 단층')
    for i, nm in enumerate(names):
        px, py = (292, 430, 562)[i % 3], y + 17 * (i // 3)
        b += T(px, py, SPOT[i][0], 13, wm.KIND[SPOT[i][3]], 'start', 700) + T(px + 17, py, nm, 11.5, INK, 'start')
    return svg(680, round(y + 24), b)


# ── 3절: 화산 활동의 피해와 이용 ──────────────────────────
def _house(x, y, s=1.0, c='#e9d8b8'):
    return group(rect(-10, -13, 20, 13, c, '#6d5c49', 0, 1) + poly([(-13, -13), (0, -24), (13, -13)], '#b5533c', '#7a3020', 1) + rect(-3, -8, 6, 8, '#8a5a32', 'none', 0, 0), x, y, s)


def _plane(x, y, s=1.0, rot=0):
    b = path('M-22,0 C-18,-4 12,-5 20,-1 C22,0 20,2 16,3 C4,4 -14,4 -22,0Z', '#ffffff', '#5b6785', 1.1)
    b += poly([(-2, 1), (-12, 12), (-6, 12), (7, 1)], '#cfd8e6', '#5b6785', 1) + poly([(-20, -1), (-25, -10), (-20, -10), (-13, -2)], '#cfd8e6', '#5b6785', 1)
    return group(b, x, y, s, rot)


def fig_effects():
    # 피해
    b = _sky(2, 2, 332, 152, '#b9c4d6', '#eef1f6')
    b += path('M2,134 C80,126 200,130 334,136 V156 H2Z', '#9fbf7c', '#6f8f4d', 1)
    b += volcano(78, 134, 128, 74, False, True)
    for x, y, r in ((78, 52, 10), (90, 42, 14), (72, 36, 14), (104, 32, 17), (126, 36, 15), (148, 32, 17), (172, 36, 15), (196, 33, 14), (218, 36, 11)):
        b += circle(x, y, r, '#8f94a2', 'none', 0)
    for x in range(132, 226, 13):
        b += line(x, 58 + (x % 5) * 2, x - 2, 66 + (x % 5) * 2, '#7a7f8d', 1.4)
    b += path('M92,96 C104,112 128,122 152,130 C160,134 150,140 140,138 C116,132 96,122 86,104Z', MAGMA, '#a83a18', 0.9)
    b += _house(166, 137, 1.0) + _house(196, 139, 0.9, '#dfe5ee') + conifer(222, 140, 30, '#a8a57c', '#6d6a45') + conifer(242, 141, 25, '#a8a57c', '#6d6a45')
    b += _plane(286, 40, 0.95, 10) + line(268, 24, 304, 58, '#c93b3b', 3.2) + line(304, 24, 268, 58, '#c93b3b', 3.2)
    b += rain(284, 84, 40, 6, 26, '#7d6fb0') + cloud(286, 78, 52, '#d7d3e6', '#9a92bd')
    b += T(286, 126, '산성비', 11.5, INK, weight=700) + T(286, 16, '항공기 운항 중단', 11.5, INK, weight=700) + T(150, 16, '햇빛을 가리는 화산재', 11.5, INK, weight=700)
    b += T(110, 150, '마을과 숲을 덮는 용암', 11.5, INK, weight=700, halo=True)
    out = clip(2, 2, 332, 154, b)
    # 이용
    b = _sky(346, 2, 332, 154, '#a9d2f3', '#f3f9fd') + sun(650, 28, 13)
    b += path('M346,132 C420,122 560,126 678,132 V156 H346Z', '#b5d391', '#6f8f4d', 1)
    b += poly([(546, 128), (600, 76), (612, 82), (622, 76), (678, 128)], '#b9a88c', '#8a7758', 1)
    # 지열 발전소
    b += rect(364, 96, 52, 34, '#dfe5ee', '#5b6785', 1, 1.2) + rect(372, 104, 9, 9, '#8fb8e6', '#5b6785', 0, 0.8) + rect(388, 104, 9, 9, '#8fb8e6', '#5b6785', 0, 0.8)
    b += path('M424,130 L429,92 H447 L452,130Z', '#eef1f6', '#5b6785', 1.2)
    for x, y, r in ((438, 84, 8), (446, 74, 10), (436, 66, 9), (450, 58, 11)):
        b += circle(x, y, r, '#ffffff', '#cfd8e6', 0.8)
    # 온천
    b += ellipse(514, 134, 38, 10, '#8fd0e6', '#4a86c9', 1.2) + circle(502, 125, 6, '#f2cfa8', '#8a5a32', 1) + circle(524, 126, 6, '#f2cfa8', '#8a5a32', 1)
    for x in (496, 512, 528):
        b += path(f'M{x},114 q5,-6 0,-12 q-5,-6 0,-12', 'none', '#9fb0c8', 1.8)
    # 밭
    for k in range(4):
        b += path(f'M{584 + k * 22},150 C{588 + k * 21},142 {592 + k * 19},136 {596 + k * 17},131', 'none', '#7a5a34', 5)
        for t in (0.15, 0.5, 0.85):
            b += circle(round(584 + k * 22 + (12 - 5 * k) * t, 1), round(149 - 18 * t, 1), 3.6, '#5fa463', '#2f6b35', 0.7)
    b += T(424, 24, '지열 발전', 12, INK, weight=700) + T(424, 40, '땅속의 열로 전기를 만든다', 11, INK) + T(514, 80, '온천과 관광', 11.5, INK, weight=700)
    b += T(612, 66, '기름진 화산재 땅', 11.5, INK, weight=700)
    out += clip(346, 2, 332, 154, b)
    out += T(168, 176, '피해', 13, '#b3302f', weight=700) + T(512, 176, '이용', 13, '#1f6b3a', weight=700)
    return svg(680, 182, out)


def fig_tsunami():
    """해저 지진이 지진 해일을 일으키는 과정"""
    out, w, h = '', 220, 112
    for k in range(3):
        x = 2 + k * 228
        d, f = grad([(0, '#7fbaf0'), (1, '#2f6fb8')])
        b = _sky(x, 2, w, h, '#cfe3f5', '#f6fafd') + d
        if k == 0:
            b += path(f'M{x},44 H{x + 74} C{x + 92},44 {x + 96},34 {x + 110},33 H{x + 148} C{x + 162},34 {x + 166},44 {x + 184},44 H{x + w} V{h + 2} H{x}Z', f, 'none', 0)
            b += path(f'M{x},92 H{x + 112} L{x + 98},{h + 4} H{x}Z', '#a98a6a', LN, 1) + path(f'M{x + 118},80 H{x + w} V{h + 4} H{x + 104}Z', '#c2a37e', LN, 1)
            b += line(x + 124, 74, x + 100, h + 4, '#c93b3b', 2)
            b += arrow(x + 156, 106, x + 156, 84, MOVE, 4, 11) + arrow(x + 134, 70, x + 134, 48, '#ffffff', 4, 11) + arrow(x + 170, 74, x + 170, 54, '#ffffff', 4, 11)
        elif k == 1:
            b += path(f'M{x},44 C{x + 14},34 {x + 28},34 {x + 42},44 S{x + 70},50 {x + 84},44 S{x + 122},50 {x + 136},44 S{x + 164},34 {x + 178},44 S{x + 206},50 {x + w},44 V{h + 2} H{x}Z', f, 'none', 0)
            b += path(f'M{x},92 H{x + 106} L{x + 112},80 H{x + w} V{h + 4} H{x}Z', '#b59772', LN, 1)
            b += arrow(x + 92, 66, x + 36, 66, '#ffffff', 4, 12) + arrow(x + 128, 66, x + 184, 66, '#ffffff', 4, 12)
        else:
            b += path(f'M{x},48 H{x + 46} C{x + 70},48 {x + 84},46 {x + 98},30 C{x + 106},20 {x + 122},18 {x + 130},28 C{x + 120},28 {x + 116},38 {x + 126},52 L{x + 150},58 V{h + 2} H{x}Z', f, 'none', 0)
            b += path(f'M{x},100 C{x + 70},96 {x + 100},76 {x + 140},58 C{x + 160},50 {x + 190},47 {x + w},46 V{h + 4} H{x}Z', '#b59772', LN, 1)
            b += path(f'M{x + 150},54 C{x + 170},48 {x + 190},46 {x + w},45', 'none', '#7fa35c', 4)
            b += _house(x + 178, 49, 0.9) + _house(x + 204, 47, 0.9, '#dfe5ee') + arrow(x + 34, 66, x + 86, 66, '#ffffff', 4, 12)
        out += clip(x, 2, w, h, b)
        out += T(x + w / 2, 132, ('① 해저 지진으로 바다 밑이 솟는다', '② 들린 바닷물이 파도로 퍼진다', '③ 얕은 해안에서 파도가 높아진다')[k], 11.8, INK, weight=700)
    return svg(680, 138, out)


# ── 예제·문제 그림 ────────────────────────────────────────
def fig_ex_section():
    """예제 2: 맨틀 대류와 두 경계 A(해령), B(해구)"""
    b = rect(2, 42, 268, 106, '#f4e3d2', '#9aa3b5', 0, 1) + rect(2, 32, 200, 12, '#d6e8f8', 'none', 0, 0)
    b += path('M96,38 L2,43 V56 L96,48Z', '#a9b4c2', INK, 1) + path('M102,38 L186,43 Q200,46 214,74 L228,104 L214,110 L200,82 Q190,62 178,58 L102,48Z', '#a9b4c2', INK, 1)
    b += path('M196,42 L212,30 L222,34 L234,20 L246,30 H270 V66 H212 Q206,50 196,42Z', '#dccbb2', INK, 1)
    for x in (52, 150):
        s = -1 if x < 99 else 1
        b += path(f'M{99 + 7 * s},136 C{99 + 5 * s},100 {99 + 14 * s},76 {99 + 40 * s},74', 'none', INK, 2) + poly([(99 + 50 * s, 74), (99 + 39 * s, 69), (99 + 39 * s, 79)], INK)
    b += path('M238,86 C244,104 246,118 242,130', 'none', INK, 2) + poly([(240, 141), (236, 129), (247, 130)], INK)
    b += circle(99, 16, 10, '#ffffff', INK, 1.3) + T(99, 20.5, 'A', 12.5, INK, weight=700) + line(99, 26, 99, 37, INK, 1.1)
    b += circle(178, 16, 10, '#ffffff', INK, 1.3) + T(178, 20.5, 'B', 12.5, INK, weight=700) + line(182, 25, 194, 41, INK, 1.1)
    b += T(58, 124, '맨틀', 12, INK, weight=700)
    return svg(272, 152, b)


def _east(w=262):
    m = wm.Map(2, 2, w, 121, 150, 27, 45, 1.22)
    b = m.base(wm.EASIA, '#ffffff', '#dfe3ea', '#8a93a3', 0.8)
    return m, b


def fig_ex_map():
    """예제 3: 우리나라 부근의 판(단순하게 나타냄)"""
    m, b = _east()
    b += m.plates(2.6, 'C', INK) + m.frame(INK, 1.1)
    for s, lon, lat in (('A', 134.2, 40.6), ('B', 138.4, 28.9), ('C', 146.8, 34.6)):
        x, y = m.P(lon, lat)
        b += circle(round(x, 1), round(y, 1), 11, '#ffffff', INK, 1.3) + T(round(x, 1), round(y + 4.8, 1), s, 13, INK, weight=700)
    p, q = m.P(149.2, 37.2), m.P(145.4, 38.8)
    b += arrow(round(p[0], 1), round(p[1], 1), round(q[0], 1), round(q[1], 1), INK, 2.6, 9)
    p, q = m.P(137.6, 30.3), m.P(135.1, 31.7)
    b += arrow(round(p[0], 1), round(p[1], 1), round(q[0], 1), round(q[1], 1), INK, 2.6, 9)
    x, y = m.P(127.6, 36.6)
    b += T(round(x, 1), round(y, 1), '한국', 11, INK, weight=700, halo=True)
    x, y = m.P(138.6, 36.5)
    b += T(round(x, 1), round(y, 1), '일본', 11, INK, weight=700, halo=True)
    return svg(268, round(m.h + 4), b)


def fig_q_layers():
    """마무리 1: 암석권 A와 연약권 B"""
    b = rect(48, 26, 140, 14, '#dfe3ea', INK, 0, 1.1) + rect(48, 40, 140, 26, '#f1f3f7', INK, 0, 1.1) + rect(48, 66, 140, 76, '#ffffff', INK, 0, 1.1)
    b += T(118, 37, '지각', 11, INK, weight=700) + T(118, 57, '맨틀의 윗부분', 11, INK) + T(118, 100, '맨틀 대류가', 11, INK) + T(118, 115, '일어난다', 11, INK)
    for v, y in (('0', 26), ('100', 66), ('400', 142)):
        b += line(44, y, 48, y, INK, 1.1) + T(40, y + 4, v, 11, INK, 'end')
    b += T(30, 12, '깊이(km)', 11, INK)
    for y1, y2, s in ((27, 65, 'A'), (67, 141, 'B')):
        b += path(f'M194,{y1} h8 V{y2} h-8', 'none', INK, 1.4) + T(216, (y1 + y2) / 2 + 5, s, 14, INK, weight=700)
    return svg(236, 150, b)


def fig_q_types():
    """마무리 3: 두 판의 상대적인 이동(위에서 본 모습)"""
    b = ''
    for k, s in enumerate(('(가)', '(나)', '(다)')):
        x = 4 + k * 90
        b += rect(x, 6, 38, 74, '#e9ecf2', INK, 0, 1.2) + rect(x + 42, 6, 38, 74, '#f8f9fb', INK, 0, 1.2)
        if k == 0:
            b += arrow(x + 32, 43, x + 7, 43, INK, 2.6, 9) + arrow(x + 48, 43, x + 73, 43, INK, 2.6, 9)
        elif k == 1:
            b += arrow(x + 7, 43, x + 32, 43, INK, 2.6, 9) + arrow(x + 73, 43, x + 48, 43, INK, 2.6, 9)
        else:
            b += arrow(x + 19, 62, x + 19, 24, INK, 2.6, 9) + arrow(x + 61, 24, x + 61, 62, INK, 2.6, 9)
        b += T(x + 40, 98, s, 12, INK, weight=700)
    return svg(270, 104, b)


def fig_q_map():
    """마무리 5: 세계의 판의 경계와 A~D"""
    m = wm.Map(2, 2, 276, -20, 352, -55, 74, 1.15)
    b = m.base(wm.WORLD, '#ffffff', '#dfe3ea', '#a3aab8', 0.4) + m.plates(1.5, 'DCT', '#4a5470') + m.frame(INK, 1)
    for s, lon, lat, dx, dy in (('A', 314.5, 22, -3, 0), ('B', 84, 28, 0, -1), ('C', 288.5, -24, 0, 0), ('D', 240, 35.5, 0, 0)):
        x, y = m.P(lon, lat)
        b += circle(round(x + dx, 1), round(y + dy, 1), 8.4, '#ffffff', INK, 1.3) + T(round(x + dx, 1), round(y + dy + 4.2, 1), s, 11.5, INK, weight=700)
    return svg(280, round(m.h + 4), b)
