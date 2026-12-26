"""통합과학2 Ⅱ-3-02 전기 에너지의 생산 그림. 색 약속은 induct.py(자석, 코일, 유도 전류)와 energy.py(에너지의 종류)를 따른다"""
import math

from draw import BLUE, GRAY, INK, MUTED, RED, T, arc_arrow, arrow, circle, ellipse, group, line, path, poly, rect, svg
from energy import EN, coal, etag, generator, home, nuclear, steam_turbine, tower, turbine
from geo import clip, waves
from icons import phone
from induct import COPPER, CUR, MAG, N_FILL, S_FILL, bar_magnet, coil, crank, galv, gen3d, lamp, led, v_magnet, vcoil, wire
from units.fig_s1_2_1_2 import _burst
from units.fig_s2_2_1_1 import CARD_L, SKY
from units.fig_s2_2_1_3 import _row, fire
from units.fig_s2_2_3_1 import conv, pill

STEAM, COOL = '#e58a78', '#5b9bd5'
C_NUC, C_COAL, C_GAS, C_REN, C_OIL = '#b23e78', '#4a4f5c', '#8a94a6', '#3b8f4c', '#2a2320'


# ── 첫머리 ────────────────────────────────────────────────
def _o_crank(cx):
    return rect(cx - 90, 0, 180, 90, '#33415f', 'none', 0, 0) + crank(cx - 62, 44, 0.84)


def _o_bike(cx):
    b = rect(cx - 90, 66, 180, 24, '#c9d0db', 'none', 0, 0)
    for u in (-28, 26):
        b += circle(cx + u, 50, 17, 'none', INK, 3) + ''.join(line(cx + u, 50, round(cx + u + 16 * math.cos(math.radians(a)), 1), round(50 + 16 * math.sin(math.radians(a)), 1), '#9aa3b2', 0.8) for a in range(0, 360, 45)) + circle(cx + u, 50, 2.4, INK, 'none', 0)
    b += path(f'M{cx - 28},50 L{cx - 12},24 H{cx + 16} L{cx + 26},50 M{cx - 12},24 L{cx - 2},50 L{cx + 16},24 M{cx - 28},50 H{cx - 2} M{cx + 16},24 L{cx + 13},14 H{cx + 22} M{cx - 12},24 L{cx - 14},17 M{cx - 20},17 H{cx - 8}', 'none', '#c0392b', 2.6)
    return b + poly([(cx + 30, 18), (cx + 74, 4), (cx + 74, 40)], '#fff1b8', 'none', 0) + rect(cx + 22, 13, 9, 10, '#ffe58a', '#b8860b', 2, 1) + rect(cx + 36, 30, 7, 14, '#5b8fd0', '#2f5c9a', 2, 1) + line(cx + 38, 30, cx + 27, 23, INK, 1)


def _o_wind(cx):
    return rect(cx - 90, 68, 180, 22, '#bcdca2', 'none', 0, 0) + ''.join(turbine(cx + u, 74, h, a) for u, h, a in ((-46, 44, 20), (0, 56, 5), (46, 44, 44)))


def _o_plant(cx):
    return rect(cx - 90, 68, 180, 22, '#c9d0db', 'none', 0, 0) + steam_turbine(cx - 32, 42, 1.15) + line(cx - 2, 42, cx + 12, 42, '#3b4356', 4) + generator(cx + 40, 42, 1.15)


def fig_open():
    it = ((_o_crank, SKY, '손잡이가 달린 손전등', '손잡이를 돌린다'), (_o_bike, SKY, '자전거의 전조등', '바퀴가 발전기를 돌린다'), (_o_wind, SKY, '풍력 발전기', '바람이 날개를 돌린다'), (_o_plant, SKY, '발전소의 터빈과 발전기', '뜨거운 증기가 돌린다'))
    return svg(680, 120, _row(it, 0, 82))


# ── 1절 전자기 유도 ───────────────────────────────────────
def _set(ox, mx, move=0, d=0.0, ghost=None, n=5, pitch=14, mh=18, fast=False, names=False, plain=False, w=216, h=146, n_left=True, box=True):
    """코일, 막대자석, 검류계 한 벌. mx = 자석의 왼쪽 끝까지의 거리, move = −1 왼쪽으로(넣는다), +1 오른쪽으로(뺀다)"""
    b = rect(ox + 0.6, 0.6, w - 1.2, h - 1.2, '#ffffff' if plain else '#fbfcfe', INK if plain else CARD_L, 8, 1.1) if box else ''
    x0, cy, R = ox + 26, 52, 23
    xe = x0 + n * pitch
    mag = bar_magnet(ox + mx, cy - mh / 2, 70, mh, n_left, 12 if mh < 22 else 14, plain)
    inside = ox + mx < xe + 10
    b += coil(x0, cy, R, n, pitch, 4, True, mag if inside else '', plain) + ('' if inside else mag)
    gx, gy = ox + 61, 113
    b += wire((x0, cy + R), (x0, gy), (gx - 27, gy)) + wire((xe, cy + R), (xe, gy), (gx + 27, gy)) + galv(gx, gy, d, ghost)
    if move:
        m, L = ox + mx + 35, 30 if fast else 21
        b += arrow(m - move * L, cy - mh / 2 - 10, m + move * L, cy - mh / 2 - 10, INK if plain else BLUE, 4 if fast else 2.8, 13 if fast else 10)
    if names:
        b += T(x0 + 35, 19, '코일', 11.5, INK if plain else '#9a5b1e', weight=700) + T(gx + 44, gy + 5, '검류계', 11.5, INK if plain else MUTED, 'start', 700)
    return b


def _cap(ox, y, t, s, w=216):
    return T(ox + w / 2, y, t, 12.3, INK, weight=700) + T(ox + w / 2, y + 17, s, 11.4, MUTED)


def fig_induct():
    """자석을 넣고 뺄 때의 검류계"""
    b = _set(0, 128, -1, 0.7, names=True) + _set(232, 62, 0, 0.0) + _set(464, 100, 1, -0.7)
    b += _cap(0, 163, '자석을 넣을 때', '바늘이 오른쪽으로 움직인다') + _cap(232, 163, '자석이 멈춰 있을 때', '바늘이 움직이지 않는다') + _cap(464, 163, '자석을 뺄 때', '바늘이 왼쪽으로 움직인다')
    return svg(680, 184, b)


def fig_more():
    """유도 전류를 세게 하는 방법 (점선 = 처음 바늘의 위치)"""
    b = _set(0, 128, -1, 0.95, 0.45, fast=True) + _set(232, 128, -1, 0.95, 0.45, mh=30) + _set(464, 128, -1, 0.95, 0.45, n=10, pitch=7)
    b += _cap(0, 163, '자석을 빠르게 움직인다', '자기장이 빠르게 변한다') + _cap(232, 163, '센 자석을 쓴다', '자기장이 많이 변한다') + _cap(464, 163, '코일을 많이 감는다', '감은 수가 많을수록 전류가 세다')
    return svg(680, 184, b)


def _u_card(cx):
    b = rect(cx + 6, 14, 52, 52, '#3b4356', '#1f2636', 7, 1.2) + rect(cx + 13, 21, 38, 16, '#8fd0ff', 'none', 2, 0) + T(cx + 32, 33, '1500', 10, '#1f3a5f', weight=700)
    c = rect(-29, -19, 58, 38, '#ffd873', '#a8812f', 5, 1.2) + ''.join(rect(-25 + 3.4 * k, -15 + 3.4 * k, 50 - 6.8 * k, 30 - 6.8 * k, 'none', COPPER, 2, 1.2) for k in range(3)) + rect(-4, -4, 8, 8, '#dfe5ee', '#4d5668', 1, 1)
    return b + group(c, cx - 30, 44, 1, -12)


def _u_wireless(cx):
    b = rect(cx - 90, 70, 180, 14, '#d9c7a8', 'none', 0, 0) + ellipse(cx, 66, 52, 8, '#dfe5ee', '#4d5668', 1.2) + ''.join(ellipse(cx, 65, r, r * 0.13, 'none', COPPER, 1.6) for r in (16, 25, 34))
    b += ''.join(path(f'M{cx + u},60 C{cx + u - 5},50 {cx + u + 5},46 {cx + u},36', 'none', MAG, 1.8) for u in (-24, -8, 8, 24))
    return b + rect(cx - 44, 18, 88, 13, '#3b4356', '#1f2636', 5, 1.1) + ''.join(ellipse(cx, 26, r, 2.4, 'none', '#f0a35e', 1.4) for r in (14, 24, 33))


def _u_induction(cx):
    b = rect(cx - 90, 60, 180, 24, '#2b303c', 'none', 0, 0) + ''.join(ellipse(cx, 72, r, r * 0.15, 'none', '#f0a35e', 1.7) for r in (14, 24, 34))
    return b + rect(cx - 38, 24, 76, 34, '#c3c9d3', '#4d5668', 4, 1.3) + rect(cx - 40, 52, 80, 6, '#e2604a', '#8c2f20', 2, 1) + rect(cx - 41, 19, 82, 6, '#dfe5ee', '#4d5668', 3, 1.1) + rect(cx - 52, 32, 14, 6, '#4d5668', 'none', 3, 0) + rect(cx + 38, 32, 14, 6, '#4d5668', 'none', 3, 0) + rect(cx - 7, 13, 14, 6, '#4d5668', 'none', 3, 0)


def _u_mic(cx):
    b = ''.join(path(f'M{cx - 56 - 9 * k},{38 - 9 - 6 * k} q{9 + 3 * k},{9 + 6 * k} 0,{18 + 12 * k}', 'none', '#6b7488', 1.8) for k in range(3))
    b += rect(cx - 42, 16, 8, 44, '#dfe5ee', '#4d5668', 3, 1.2) + ''.join(line(cx - 34, v, cx - 24, v, '#4d5668', 1.6) for v in (24, 52)) + coil(cx - 22, 38, 17, 5, 8, 3, True, bar_magnet(cx - 10, 28, 76, 20, True, 12))
    return b + wire((cx - 22, 55), (cx - 22, 74), (cx + 90, 74), w=1.6) + wire((cx + 18, 55), (cx + 18, 66), (cx + 90, 66), w=1.6)


def fig_use():
    """전자기 유도를 이용한 장치"""
    it = ((_u_card, SKY, '교통 카드', '카드 속 코일에 전류가 흐른다'), (_u_wireless, SKY, '무선 충전기', '스마트폰 속 코일에 전류가 흐른다'), (_u_induction, SKY, '인덕션 레인지', '냄비 바닥에 전류가 흐른다'), (_u_mic, SKY, '마이크', '떨리는 코일에 전류가 흐른다'))
    return svg(680, 120, _row(it, 0, 82, 161, 12))


# ── 2절 발전기 ────────────────────────────────────────────
def _front(ox, y, ang):
    """앞에서 본 코일과 자기장. 코일은 가운데의 구리색 선으로 보인다"""
    cx = ox + 66
    b = rect(ox, y, 18, 44, N_FILL, INK, 0, 1) + T(ox + 9, y + 27, 'N', 12, '#ffffff', weight=700) + rect(ox + 114, y, 18, 44, S_FILL, INK, 0, 1) + T(ox + 123, y + 27, 'S', 12, '#ffffff', weight=700)
    b += ''.join(arrow(ox + 22, y + v, ox + 111, y + v, MAG, 1.4, 6) for v in (7, 17, 27, 37))
    a, r = math.radians(ang), 18
    x, z = r * math.cos(a), r * math.sin(a)
    return b + line(round(cx - x, 1), round(y + 22 - z, 1), round(cx + x, 1), round(y + 22 + z, 1), '#ffffff', 7) + line(round(cx - x, 1), round(y + 22 - z, 1), round(cx + x, 1), round(y + 22 + z, 1), COPPER, 4.6) + circle(cx, y + 22, 3, '#9aa3b2', INK, 0.8)


def fig_gen():
    """발전기의 구조와 코일을 통과하는 자기장"""
    b = rect(0.6, 0.6, 372, 206, '#fbfcfe', CARD_L, 8, 1.1) + gen3d(187, 100) + rect(384, 0.6, 295.4, 206, '#fbfcfe', CARD_L, 8, 1.1) + T(532, 22, '앞에서 본 코일과 자기장', 12.3, INK, weight=700)
    for k, (a, t, u) in enumerate(((90, '많이 통과한다', '코일이 서 있을 때'), (45, '적게 통과한다', '코일이 기울어졌을 때'), (0, '통과하지 않는다', '코일이 누웠을 때'))):
        y = 34 + 57 * k
        b += _front(396, y, a) + T(540, y + 18, u, 11.4, MUTED, 'start') + T(540, y + 36, t, 12.3, MAG, 'start', 700)
    return svg(680, 208, b)


def _fan(x, y, s=1.0):
    b = rect(-3, 0, 6, 30, '#7f8ba3', 'none', 0, 0) + rect(-16, 29, 32, 6, '#4d5668', 'none', 3, 0) + circle(0, -8, 24, '#ffffff', '#7f8ba3', 1.6)
    b += ''.join(f'<g transform="translate(0,-8) rotate({a})">{path("M0,0 C-12,-6 -11,-19 0,-20 C6,-14 4,-6 0,0Z", "#8fb8e6", "#3f7fb8", 1)}</g>' for a in (0, 120, 240))
    return group(b + circle(0, -8, 4, '#4d5668', 'none', 0), x, y, s)


def fig_motor():
    """발전기와 전동기의 에너지 전환"""
    b = ''
    for ox, t, a, c in ((0, '발전기', '운동 에너지', '전기 에너지'), (346, '전동기 (선풍기)', '전기 에너지', '운동 에너지')):
        b += rect(ox + 0.6, 0.6, 332.8, 84, '#fbfcfe', CARD_L, 8, 1.1) + T(ox + 214, 25, t, 12.6, INK, weight=700) + etag(ox + 158, 54, a, 84, 12, 24) + arrow(ox + 204, 54, ox + 226, 54, INK, 2.2, 9) + etag(ox + 274, 54, c, 84, 12, 24)
    b += crank(12, 38, 0.62) + _fan(400, 42, 0.98)
    return svg(680, 86, b)


# ── 3절 발전소 ────────────────────────────────────────────
def _vessel(x, y, w=74, h=58, rods=False):
    b = rect(x, y, w, h, '#f4f6fa', '#4d5668', 12, 1.6) + path(f'M{x + 1},{y + 22} H{x + w - 1} V{y + h - 12} Q{x + w - 1},{y + h - 1} {x + w - 12},{y + h - 1} H{x + 12} Q{x + 1},{y + h - 1} {x + 1},{y + h - 12}Z', '#a9d1f0', 'none', 0)
    if rods:
        b += ''.join(rect(x + 14 + 10 * k, y + 27, 6, h - 34, '#d14f8f', '#8a2a5a', 1, 0.9) for k in range(5))
    else:
        b += ''.join(circle(x + u, y + v, 2.6, '#ffffff', '#7db6e4', 0.8) for u, v in ((16, 44), (30, 36), (44, 46), (56, 34), (38, 28), (22, 30)))
    return b + ''.join(path(f'M{x + u},{y + 18} q-3,-4 0,-8 t0,-7', 'none', STEAM, 1.6) for u in (20, 37, 54))


def fig_plant():
    """화력 발전과 핵발전의 구조"""
    b = rect(0.6, 0.6, 192, 118, '#fbfcfe', CARD_L, 8, 1.1) + rect(0.6, 126, 192, 118, '#fbfcfe', CARD_L, 8, 1.1)
    b += T(12, 22, '화력 발전', 12.6, INK, 'start', 700) + T(12, 148, '핵발전', 12.6, INK, 'start', 700)
    # 증기 관(위)과 되돌아가는 물(아래)
    b += wire((152, 40), (212, 40), (212, 92), (262, 92), w=9, color=STEAM) + wire((152, 172), (212, 172), (212, 92), w=9, color=STEAM)
    b += wire((300, 206), (226, 206), (226, 100), (226, 100), w=1, color='#ffffff')
    b += _vessel(106, 26) + ''.join(fire(u, 112, 24) for u in (118, 134, 150, 166)) + _vessel(106, 156, 74, 76, True) + coal(46, 100, 1.2)
    b += T(46, 58, '석탄, 석유,', 11.4, INK) + T(46, 73, '천연가스', 11.4, INK) + T(150, 22, '보일러', 11.6, INK, weight=700) + T(46, 184, '우라늄의', 11.4, INK) + T(46, 199, '핵분열', 11.4, INK) + T(150, 150, '원자로', 11.6, INK, weight=700)
    b += T(238, 78, '증기', 12, '#a63a24', weight=700)
    # 터빈, 발전기, 송전탑, 집
    b += steam_turbine(304, 92, 1.8) + line(352, 92, 388, 92, '#3b4356', 6) + generator(428, 92, 1.8) + T(304, 40, '터빈', 12.6, INK, weight=700) + T(428, 50, '발전기', 12.6, INK, weight=700) + arc_arrow(368, 92, 14, -160, 20, BLUE, 2.4, 8)
    b += tower(536, 140, 92) + wire((464, 82), (512, 68)) + wire((560, 68), (622, 96)) + home(640, 140, 1.15) + line(470, 140, 676, 140, '#9fc58a', 3)
    # 식히는 곳과 바닷물
    b += rect(262, 158, 84, 48, '#eef3fa', '#4d5668', 6, 1.4) + wire((304, 128), (304, 158), w=9, color=STEAM) + T(304, 180, '증기를', 11.4, INK) + T(304, 195, '식힌다', 11.4, INK)
    b += rect(420, 166, 258, 66, '#7db6e4', '#3f7fb8', 6, 1) + waves(424, 674, 174, '#e6f1fa', 1.4) + T(566, 206, '바닷물', 12.3, '#ffffff', weight=700)
    b += arrow(418, 176, 350, 176, COOL, 4, 11) + arrow(350, 196, 418, 196, '#d9795f', 4, 11) + T(384, 166, '찬물', 11.2, '#2f6ea8', weight=700) + T(384, 216, '따뜻한 물', 11.2, '#a63a24', weight=700)
    b += wire((262, 194), (224, 194), (224, 224), (200, 224), w=4, color=COOL) + arrow(214, 224, 184, 224, COOL, 4, 11) + T(324, 236, '물은 보일러나 원자로로 되돌아간다', 11.4, '#2f6ea8', weight=700)
    # 에너지 전환
    y = 266
    b += etag(72, y, '화학 에너지', 82, 11.8, 23) + T(131, y + 4.5, '또는', 11.4, INK) + etag(185, y, '핵에너지', 72, 11.8, 23) + etag(290, y, '열에너지', 72, 11.8, 23) + etag(400, y, '운동 에너지', 82, 11.8, 23) + etag(515, y, '전기 에너지', 82, 11.8, 23)
    b += ''.join(arrow(u, y, u + 14, y, INK, 1.8, 7) for u in (230, 335, 450))
    return svg(680, 282, b)


def fig_fission():
    """우라늄의 핵분열"""
    nt = lambda x, y: circle(x, y, 6, '#8a94a6', '#4d5668', 1)
    b = nt(28, 52) + arrow(40, 52, 86, 52, GRAY, 2, 8) + T(30, 82, '중성자', 11.8, INK, weight=700) + circle(128, 52, 30, '#b23e78', '#7a2450', 1.4) + T(128, 57, '우라늄', 13, '#ffffff', weight=700)
    b += arrow(170, 52, 222, 52, INK, 2.6, 11)
    b += circle(268, 28, 20, '#cf7aa5', '#7a2450', 1.3) + circle(272, 78, 21, '#cf7aa5', '#7a2450', 1.3) + T(322, 40, '가벼운', 11.8, INK, weight=700) + T(322, 56, '원자핵 2개', 11.8, INK, weight=700)
    b += T(368, 57, '+', 17, INK, weight=700) + nt(400, 34) + nt(418, 54) + nt(400, 74) + T(462, 57, '중성자 2~3개', 11.8, INK, weight=700) + T(518, 57, '+', 17, INK, weight=700) + _burst(596, 52, 50, 15, '#fff3c4', '#f4a04c', 0.8, False) + T(596, 57, '에너지', 13.5, '#7a2f12', weight=700)
    return svg(680, 104, b)


MIX = (('핵발전', 31.0, C_NUC), ('석탄', 28.7, C_COAL), ('천연가스', 27.4, C_GAS), ('석유', 0.2, C_OIL), ('신재생 에너지 등', 12.7, C_REN))


def fig_mix():
    """우리나라의 발전량 비중 (2025년)"""
    b, x = '', 0.6
    for t, v, c in MIX:
        w = 678.8 * v / 100
        b += rect(round(x, 1), 24, round(w, 1), 34, c, '#ffffff', 0, 1)
        if v > 1:
            b += T(round(x + w / 2, 1), 45.5, f'{t} {v:.1f} %' if v > 20 else f'{v:.1f} %', 12.5, '#ffffff', weight=700)
        x += w
    a, e = 0.6 + 678.8 * 0.31, 0.6 + 678.8 * 0.873
    b += path(f'M{a + 2:.1f},19 V12 H{e - 2:.1f} V19', 'none', INK, 1.3) + rect(round((a + e) / 2 - 98, 1), 3, 196, 17, '#ffffff', 'none', 0, 0) + T(round((a + e) / 2, 1), 16, '화석 연료 56.3 % (석유 0.2 % 포함)', 12, INK, weight=700)
    return svg(680, 60, b + T(round((e + 679.4) / 2, 1), 16, '신재생 등', 12, C_REN, weight=700))


CO2 = (('석탄', 820, C_COAL), ('천연가스', 490, C_GAS), ('태양광', 48, C_REN), ('수력', 24, C_REN), ('핵발전', 12, C_NUC), ('풍력', 11, C_REN))


def fig_ex_co2():
    """전기 1 kWh를 만들 때 나오는 이산화 탄소"""
    b = T(0, 13, '이산화 탄소의 양(g)', 11.8, INK, 'start', 700) + T(278, 13, '발전소를 짓고 없애는 과정 포함', 10.4, MUTED, 'end')
    for k, (t, v, c) in enumerate(CO2):
        y = 21 + 22 * k
        w = max(2, v * 0.212)
        b += T(56, y + 13, t, 12, INK, 'end') + rect(62, y, round(w, 1), 17, c, 'none', 2, 0) + T(round(68 + w, 1), y + 13, str(v), 12, INK, 'start', 700)
    return svg(278, 151, b + line(62, 18, 62, 150, INK, 1.2))


# ── 예제 ──────────────────────────────────────────────────
def fig_ex_test():
    """자석을 넣는 방법과 검류계의 바늘"""
    b = ''
    for k, (n, t, d, left) in enumerate((('(가)', 'N극을 천천히 넣는다', 0.38, True), ('(나)', 'N극을 빠르게 넣는다', 0.92, True), ('(다)', 'S극을 천천히 넣는다', -0.38, False))):
        y = 58 * k
        b += rect(0.6, y + 0.6, 276.8, 53, '#fbfcfe', CARD_L, 7, 1.1) + T(10, y + 22, n, 12, INK, 'start', 700) + T(36, y + 22, t, 12, INK, 'start') + galv(244, y + 27, d)
        m = 92
        b += bar_magnet(m + 14, y + 31, 60, 15, left, 10.5) + arrow(m + 6, y + 38.5, m - (34 if k == 1 else 18), y + 38.5, BLUE, 3.6 if k == 1 else 2.4, 11 if k == 1 else 8)
    return svg(278, 171, b)


def fig_ex_fall():
    """코일 속으로 떨어지는 자석"""
    b = ''
    for ox, t, top, g in ((0, '(가)', 46, True), (142, '(나)', 4, True)):
        cx = ox + 92
        b += rect(ox + 0.6, 0.6, 134.8, 172, '#fbfcfe', CARD_L, 8, 1.1) + T(ox + 20, 22, t, 12.3, INK, weight=700)
        b += path(f'M{cx - 17},98 V160 M{cx + 17},98 V160', 'none', '#b8c0cc', 1.4) + rect(cx - 17, 98, 34, 62, '#e9edf3', 'none', 0, 0, ' fill-opacity="0.7"') + vcoil(cx, 106, 21, 5, 9, 4)
        b += v_magnet(cx - 7, top + 4, 14, 36, False, 10) + arrow(cx + 20, top + 10, cx + 20, top + 38, BLUE, 2.4, 9)
        k = 0.9 if ox == 0 else 1.2
        b += wire((ox + 34 - 3.4 * k, 128), (ox + 34 - 3.4 * k, 151), (cx - 21, 151)) + wire((ox + 34 + 3.4 * k, 128), (ox + 34 + 3.4 * k, 136), (ox + 56, 136), (ox + 56, 106), (cx - 21, 106)) + led(ox + 34, 128, True, k)
        b += line(cx - 32, 98, cx + 32, 98, '#9aa3b2', 1, '4 3')
    return svg(278, 174, b)


# ── 마무리 문제 ───────────────────────────────────────────
def fig_q_coil():
    """자석을 움직이는 방향 A, B"""
    b = _set(0, 134, 0, 0.0, names=True, plain=True, w=278, h=150)
    b += arrow(164, 28, 132, 28, INK, 2.4, 9) + T(122, 33, 'A', 13, INK, weight=700) + arrow(174, 28, 206, 28, INK, 2.4, 9) + T(217, 33, 'B', 13, INK, weight=700)
    return svg(278, 150, b)


def fig_q_gen():
    """발전기"""
    return svg(278, 138, rect(0.6, 0.6, 276.8, 136.8, '#ffffff', INK, 8, 1.1) + group(gen3d(183, 75, True, True), 0, 0, 0.76))


def fig_q_plant():
    """화력 발전과 핵발전의 과정"""
    bx = lambda x, y, w, s, f='#ffffff', h=30: rect(x, y, w, h, f, INK, 5, 1.2) + T(x + w / 2, y + h / 2 + 4.5, s, 12, INK, weight=700)
    b = T(4, 20, '(가)', 12.5, INK, 'start', 700) + bx(34, 0.6, 108, '석탄의 연소') + T(4, 70, '(나)', 12.5, INK, 'start', 700) + bx(34, 50, 108, '우라늄의 ㉠')
    b += bx(180, 25, 97, '물 → 증기') + arrow(143, 18, 178, 34, INK, 1.8, 7) + arrow(143, 64, 178, 47, INK, 1.8, 7)
    b += arrow(228, 56, 228, 96, INK, 1.8, 7) + bx(180, 98, 97, '㉡ 회전') + arrow(178, 113, 144, 113, INK, 1.8, 7) + bx(62, 98, 80, '발전기') + arrow(60, 113, 34, 113, INK, 1.8, 7) + T(16, 118, '전기', 12.5, INK, weight=700)
    return svg(278, 130, b)


def fig_q_mix():
    """2020년과 2025년의 발전량 비중(석유 0.4 %, 0.2 %는 뺌)"""
    a = (('석탄', 35.6, 28.7, '#6b7280'), ('천연가스', 26.4, 27.4, '#b4bac6'), ('핵발전', 29.0, 31.0, '#ffffff'), ('신재생 등', 8.6, 12.7, '#dfe3ea'))
    k, base = 1.46, 172
    b = ''
    p = [base, base]
    for t, u, v, c in a:
        ys = []
        for j, (x, w) in enumerate(((44, u), (178, v))):
            h = w * k
            p[j] -= h
            b += rect(x, round(p[j], 1), 60, round(h, 1), c, INK, 0, 1.1) + T(x + 30, round(p[j] + h / 2 + 4.5, 1), f'{w:.1f}', 12, '#ffffff' if c == '#6b7280' else INK, weight=700)
            ys.append(p[j] + h / 2)
        b += T(141, round((ys[0] + ys[1]) / 2 + 4.5, 1), t, 11.6, INK, weight=700)
    b += T(74, 188, '2020년', 12, INK, weight=700) + T(208, 188, '2025년', 12, INK, weight=700) + T(0, 14, '(%)', 11.5, INK, 'start')
    return svg(278, 208, b + T(139, 205, '0.4 % 이하인 석유는 나타내지 않았다.', 11, MUTED))
