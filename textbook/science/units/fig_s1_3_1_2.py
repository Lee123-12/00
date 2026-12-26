"""통합과학1 Ⅲ-1-02 지구시스템의 상호작용 그림

색 약속은 geo.py: 지권 갈색, 수권 파랑, 기권 하늘색, 생물권 초록, 외권 남보라.
물질이 옮겨 가는 화살표는 파랑(물)·검정(탄소), 에너지 화살표는 주황.
"""
import math

from draw import *  # noqa: F401,F403
from geo import (ATM, BIO, EXO, GEO, HYD, MAGMA, SPHERE, bird, broadleaf, clip, cloud, conifer, fish, grad, grass, interior, rabbit, rain,
                 starfield, tag, volcano, waves)
from icons import earth, moon, p10, sun, typhoon

CARD_LN = '#c9d2e3'
HEAT = '#e8862a'
WAT = '#2f6fb8'


def _next(x, y, color=GRAY):
    return poly([(x, y - 6.5), (x + 9.5, y), (x, y + 6.5)], color)


def _sky(x, y, w, h, top='#8fc0ec', bot='#e8f4fc'):
    d, f = grad([(0, top), (1, bot)])
    return d + rect(x, y, w, h, f, 'none', 0, 0)


# ── 첫머리: 화산 폭발의 영향 ─────────────────────────────
def fig_open():
    b, w = '', 158
    dat = [('지권', '화산이 폭발한다'), ('기권', '화산재와 기체가 햇빛을 가린다'), ('기권', '기온이 낮아진다'), ('생물권', '식물이 잘 자라지 못한다')]
    for k, (nm, s) in enumerate(dat):
        x = 2 + k * 173.5
        if k == 0:
            body = _sky(x, 2, w, 104, '#c9d3e2', '#eef2f8') + rect(x, 92, w, 16, '#b58a5e', 'none', 0, 0) + volcano(x + w / 2, 93, 120, 50)
        elif k == 1:
            body = _sky(x, 2, w, 104, '#9fb0c9', '#e3eaf4') + sun(x + 30, 22, 11)
            for dx, dy, r in ((20, 44, 15), (44, 38, 18), (72, 46, 17), (98, 38, 18), (124, 45, 16), (146, 40, 14)):
                body += circle(x + dx, dy, r, '#8f97a6', 'none', 0)
            for dx in (34, 74, 114):
                body += arrow(x + dx, 66, x + dx, 84, '#e59a1a', 1.6, 6)
            body += rect(x, 92, w, 16, '#a8c79a', 'none', 0, 0)
        elif k == 2:
            body = _sky(x, 2, w, 104, '#bcd3ea', '#eef5fb') + rect(x, 92, w, 16, '#e8eef4', 'none', 0, 0)
            from icons import thermometer
            body += thermometer(x + w / 2 - 14, 84, 62, 0.3, '#3a6fd8', 9) + arrow(x + w / 2 + 16, 34, x + w / 2 + 16, 74, '#3a6fd8', 4, 12)
        else:
            body = _sky(x, 2, w, 104) + rect(x, 88, w, 20, '#b58a5e', 'none', 0, 0)
            for i in range(5):
                xx = x + 20 + i * 30
                body += path(f'M{xx},89 q-2,-14 5,-24', 'none', '#a8892f', 2) + ellipse(xx + 9, 67, 7, 3.2, '#d3bd6a', '#a8892f', 1, 35) + ellipse(xx - 5, 78, 6, 2.8, '#d3bd6a', '#a8892f', 1, -40)
        b += clip(x, 2, w, 104, body, 7, CARD_LN) + tag(x + w / 2, 121, nm, size=11)
        b += T(x + w / 2, 146, s, 11.3, INK, weight=700)
        if k < 3:
            b += _next(x + w + 3, 54)
    return svg(680, 152, b)


# ── 1. 에너지원 ──────────────────────────────────────────
def fig_energy():
    b, w = '', 220
    for k in range(3):
        x = 2 + k * 228
        d, f = grad([(0, '#141b3f'), (1, '#27336b')])
        body = d + rect(x, 2, w, 112, f, 'none', 0, 0) + starfield(x + 4, 6, w - 8, 104, 22, 5 + k)
        if k == 0:
            body += circle(x - 26, 58, 66, '#ffd25e', '#f0a92e', 2.4) + earth(x + 172, 58, 26)
            for dy in (-26, -9, 9, 26):
                body += arrow(x + 50, 58 + dy, x + 134, 58 + dy, '#ffb84d', 2.2, 8)
        elif k == 1:
            body += interior(x + 110, 58, 46, -70, 70)
            for a in (-48, -16, 16, 48):
                q = math.radians(a)
                body += arrow(x + 110 + 21 * math.cos(q), 58 + 21 * math.sin(q), x + 110 + 42 * math.cos(q), 58 + 42 * math.sin(q), '#ffffff', 2, 7)
        else:
            body += ellipse(x + 78, 58, 47, 33, '#8fc3f2', '#3d6fb0', 1) + earth(x + 78, 58, 31) + moon(x + 186, 58, 11)
            body += arrow(x + 172, 58, x + 134, 58, '#ffd84d', 2.2, 8)
        b += clip(x, 2, w, 112, body, 8, '#27336b')
        nm, v, pc = [('태양 에너지', p10(17, 11.5, '1.7'), '약 99.97 %'), ('지구 내부 에너지', p10(13, 11.5, '4.7'), '약 0.03 %'), ('조력 에너지', p10(12, 11.5, '3.7'), '약 0.002 %')][k]
        b += T(x + w / 2, 134, nm, 13, [HEAT, '#a8431c', EXO][k], weight=700) + T(x + w / 2, 152, f'약 {v} W ({pc})', 11.5, INK)
    return svg(680, 158, b)


def fig_balance():
    b = rect(1, 1, 678, 158, '#f7f9fd', CARD_LN, 8, 1.2)
    cx, cy, r = 206, 80, 62
    b += earth(cx, cy, r)
    for k in range(-3, 4):
        y = cy + k * 17
        dx = math.sqrt(max(0, r * r - (k * 17) ** 2))
        b += arrow(cx - r - 92, y, cx - dx - 3, y, HEAT, 2, 8)
    b += line(cx - r - 6, cy, cx + r + 8, cy, '#ffffff', 1, '4 3')
    for s in (-1, 1):
        b += path(f'M{cx + 26},{cy + s * 8} Q{cx + 44},{cy + s * 26} {cx + 22},{cy + s * 45}', 'none', '#ffb03b', 3.4)
        b += poly([(cx + 14, cy + s * 50), (cx + 29, cy + s * 49), (cx + 21, cy + s * 39)], '#ffb03b')
    b += T(62, 20, '태양 에너지', 11.5, HEAT, weight=700)
    b += T(cx + r + 14, cy + 4, '저위도', 11.5, INK, 'start', 700) + T(cx + 34, 22, '고위도', 11.5, INK, 'start', 700) + T(cx + 34, 146, '고위도', 11.5, INK, 'start', 700)
    for y, nm, a, c, s in ((20, '저위도', 190, 140, '에너지가 남는다'), (84, '고위도', 78, 120, '에너지가 모자란다')):
        x = 360
        b += T(x, y, nm, 12.5, INK, 'start', 700) + T(x + 48, y, s, 12, '#c93b3b', 'start', 700)
        b += rect(x, y + 7, a, 15, '#ffcf8f', '#c98a3a', 2, 1) + T(x + a + 7, y + 18.5, '들어오는 에너지', 11, INK, 'start')
        b += rect(x, y + 25, c, 15, '#f3b3a6', '#b0553f', 2, 1) + T(x + c + 7, y + 36.5, '나가는 에너지', 11, INK, 'start')
    b += T(360, 148, '대기와 해수의 순환이 남는 에너지를 고위도로 옮긴다', 11.8, INK, 'start', 700)
    return svg(680, 160, b)


# ── 2. 물의 순환 ─────────────────────────────────────────
def _num(x, y, s, n, c=WAT, anchor='middle'):
    return T(x, y, s, 11.5, INK, anchor, 700) + T(x, y + 16, n, 13, c, anchor, 700)


def fig_water():
    d2, sea = grad([(0, '#6fb0ea'), (1, '#2b66ab')])
    b = _sky(0, 0, 680, 200, '#a9d0f0', '#eef7fd') + d2
    b += poly([(0, 252), (0, 118), (34, 96), (62, 62), (84, 84), (104, 74), (150, 132), (230, 160), (330, 172), (372, 184), (420, 206), (680, 222), (680, 252)], '#a9c49a', '#5d7d55', 1.3)
    b += poly([(62, 62), (48, 79), (57, 82), (66, 76), (76, 84), (84, 84)], '#ffffff', '#8ea3b8', 0.7) + poly([(0, 252), (0, 206), (200, 214), (380, 224), (680, 238), (680, 252)], '#8a6a4a', 'none', 0)
    b += path('M352,176 L372,184 L420,206 L680,222 V176 Z', sea, 'none', 0) + waves(352, 684, 176, '#ffffff', 1.5)
    # 강과 지하수
    b += path('M96,92 C120,126 150,140 190,152 S300,166 356,177', 'none', '#4a86c9', 4.5) + path('M110,196 C190,204 280,206 372,210', 'none', '#4a86c9', 2.4, '7 5')
    b += conifer(170, 138, 22) + conifer(186, 145, 19) + broadleaf(262, 160, 24) + broadleaf(284, 164, 20)
    b += cloud(150, 40, 86) + cloud(560, 42, 104) + cloud(486, 54, 60)
    # 화살표
    b += arrow(420, 172, 420, 74, WAT, 7, 16) + _num(392, 108, '증발', '413')
    b += arrow(610, 70, 610, 168, WAT, 6.4, 15) + _num(640, 112, '강수', '373')
    b += arrow(158, 64, 158, 128, WAT, 3.4, 11) + _num(188, 90, '강수', '113')
    b += arrow(300, 154, 300, 92, WAT, 2.8, 10) + _num(334, 112, '증발산', '73')
    b += arrow(398, 34, 232, 34, WAT, 2.2, 9) + T(316, 24, '수증기의 이동', 11.5, INK, weight=700) + T(316, 52, '40', 13, WAT, weight=700)
    b += T(236, 186, '강과 지하수', 11.5, INK, weight=700) + T(290, 186, '40', 13, WAT, weight=700)
    b += sun(646, 26, 11)
    b += T(560, 206, '바다', 13, '#ffffff', weight=700) + T(56, 176, '육지', 13, INK, weight=700)
    return svg(680, 254, clip(1, 1, 678, 250, b))


# ── 3. 탄소의 순환 ───────────────────────────────────────
def _up(x, y1, y2, s, side_=1, c=INK, w=2.2):
    """세로 화살표와 이름 (side_ = 1이면 오른쪽에 글자)"""
    return arrow(x, y1, x, y2, c, w, 9) + T(x + 7 * side_, (y1 + y2) / 2 + 4, s, 11.5, INK, 'start' if side_ > 0 else 'end', 700)


def fig_carbon():
    """탄소가 권역 사이를 옮겨 가는 과정"""
    b = rect(2, 2, 676, 46, SPHERE['기권'][1], ATM, 8, 1.5) + tag(36, 25, '기권', size=11.5)
    b += T(330, 30, f'이산화 탄소({chs("CO2", 12.5)}), 메테인({chs("CH4", 12.5)})', 12.5, INK, weight=700) + cloud(628, 26, 44) + cloud(586, 29, 32)
    yb, h = 122, 104
    # 생물권
    b += rect(2, yb, 200, h, SPHERE['생물권'][1], BIO, 8, 1.5) + tag(40, yb + 16, '생물권', size=11.5) + T(192, yb + 21, '탄소 화합물', 12, INK, 'end', 700)
    b += line(14, yb + 92, 190, yb + 92, '#8a6a3a', 1.6) + conifer(38, yb + 92, 48) + broadleaf(78, yb + 92, 50) + rabbit(140, yb + 92, 0.72) + grass(106, yb + 92) + grass(168, yb + 92)
    # 지권
    d, f = grad([(0, '#efe0cb'), (1, '#c29a6d')])
    b += d + rect(240, yb, 200, h, f, GEO, 8, 1.5) + tag(274, yb + 16, '지권', size=11.5)
    for k in range(3):
        for j in range(3):
            b += rect(250 + j * 28 - (6 if k % 2 else 0) + (6 if k % 2 else 0), yb + 36 + k * 19, 28, 19, '#f7f2e6', '#a08a63', 0, 0.9)
    b += rect(258, yb + 55, 68, 19, '#f7f2e6', 'none', 0, 0) + T(292, yb + 69, '석회암', 12, '#5e3b1e', weight=700)
    b += path(f'M346,{yb + 94} Q344,{yb + 42} 388,{yb + 40} Q432,{yb + 42} 430,{yb + 94}Z', '#3b3b3b', '#1c1c1c', 1) + T(388, yb + 66, '화석 연료', 11.8, '#ffffff', weight=700) + T(388, yb + 83, '석탄, 석유', 10.5, '#d9d9d9')
    # 수권
    d2, f2 = grad([(0, '#b9dcf7'), (1, '#4f8fd0')])
    b += d2 + rect(478, yb, 200, h, f2, HYD, 8, 1.5) + tag(512, yb + 16, '수권', size=11.5) + waves(479, 677, yb + 34, '#ffffff', 1.4)
    b += T(578, yb + 60, '물에 녹은 탄산 이온', 11.8, '#123a66', weight=700) + T(578, yb + 77, '(탄산수소 이온 등)', 10.8, '#123a66') + fish(640, yb + 93, 0.75)
    # 기권과 주고받기
    b += _up(52, 50, yb - 3, '광합성', -1) + _up(118, yb - 3, 50, '호흡', 1)
    b += _up(292, yb - 3, 50, '화산 활동', -1) + _up(388, yb - 3, 50, '화석 연료 연소', 1)
    b += _up(546, 50, yb - 3, '녹음', -1) + _up(612, yb - 3, 50, '방출', 1)
    # 지권으로
    b += arrow(204, yb + 74, 238, yb + 74, INK, 2.2, 9) + arrow(476, yb + 74, 442, yb + 74, INK, 2.2, 9)
    b += T(221, yb + h + 18, '생물의 유해가 화석 연료가 된다', 11.5, INK, weight=700) + T(470, yb + h + 18, '탄산염이 쌓여 석회암이 된다', 11.5, INK, weight=700)
    return svg(680, yb + h + 24, b)


# ── 4. 상호작용 ──────────────────────────────────────────
def _cave(x, y, w, h):
    b = rect(x, y, w, h, '#cdb691', 'none', 0, 0) + path(f'M{x},{y + 26} Q{x + w / 2},{y + 6} {x + w},{y + 28} V{y + h - 16} Q{x + w / 2},{y + h - 4} {x},{y + h - 14}Z', '#4b3f35', '#2d251e', 1)
    for k, (dx, q) in enumerate(((22, 28), (40, 18), (60, 34), (84, 22), (104, 38), (126, 20), (144, 26))):
        t = y + 26 - 17 * math.sin(math.pi * dx / w)
        b += poly([(x + dx - 5, t), (x + dx + 5, t), (x + dx, t + q)], '#e8dcc3', '#9c8a68', 0.8)
        if k in (0, 2, 4, 6):
            bt = y + h - 13 + 5 * math.sin(math.pi * dx / w)
            b += poly([(x + dx - 6, bt), (x + dx + 6, bt), (x + dx, bt - q * 0.6)], '#e8dcc3', '#9c8a68', 0.8)
        b += circle(x + dx, t + q + 5, 1.6, '#8fc3f2', 'none', 0)
    return b


def _dune(x, y, w, h):
    b = _sky(x, y, w, h, '#bfe0f7', '#fdf3dc') + sun(x + w - 24, y + 20, 9)
    b += path(f'M{x},{y + h - 18} Q{x + 40},{y + 34} {x + 74},{y + 42} Q{x + 84},{y + 70} {x + 104},{y + h - 24} Q{x + 130},{y + 56} {x + w},{y + 60} V{y + h} H{x}Z', '#eccb8a', '#b98f3e', 1.2)
    b += path(f'M{x + 74},{y + 42} Q{x + 84},{y + 70} {x + 104},{y + h - 24} L{x + 66},{y + h - 22} Q{x + 78},{y + 66} {x + 74},{y + 42}Z', '#c99d55', 'none', 0)
    for dy in (20, 30, 40):
        b += path(f'M{x + 12},{y + dy} q14,-5 28,0 t28,0', 'none', '#7f9bb8', 1.5) + poly([(x + 67, y + dy - 3.5), (x + 75, y + dy), (x + 67, y + dy + 3.5)], '#7f9bb8')
    return b


def _typhoon(x, y, w, h):
    d, f = grad([(0, '#3f7fc4'), (1, '#1f4f8f')])
    return d + rect(x, y, w, h, f, 'none', 0, 0) + path(f'M{x},{y} H{x + 44} Q{x + 30},{y + 30} {x + 42},{y + 52} Q{x + 18},{y + 60} {x},{y + 56}Z', '#9cc08f', '#5d7d55', 1) + typhoon(x + 96, y + 56, 40)


def _aurora(x, y, w, h):
    d, f = grad([(0, '#10183a'), (1, '#24356b')])
    b = d + rect(x, y, w, h, f, 'none', 0, 0) + starfield(x + 2, y + 2, w - 4, 60, 26, 9)
    d2, g = grad([(0, '#6fe0b0'), (0.55, '#3fc59a'), (1, '#24356b')])
    b += d2
    for k in range(26):
        t = k / 25
        xx = x + 10 + t * (w - 26)
        yy = y + 22 + 13 * math.sin(t * 7.5)
        b += path(f'M{xx:.1f},{yy:.1f} l5.6,{1.8 * math.cos(t * 7.5):.1f} v{38 + 9 * math.sin(t * 11):.1f} h-5.6Z', g, 'none', 0, extra=' fill-opacity="0.72"')
    b += poly([(x, y + h), (x, y + h - 20), (x + 30, y + h - 34), (x + 58, y + h - 18), (x + 92, y + h - 30), (x + 130, y + h - 16), (x + w, y + h - 26), (x + w, y + h)], '#0c1230')
    return b


def fig_cases():
    b, w, h = '', 163, 104
    dat = [(_cave, '석회 동굴', ('수권', '지권'), '지하수가 석회암을 녹인다'), (_dune, '사구(모래 언덕)', ('기권', '지권'), '바람이 모래를 날라 쌓는다'),
           (_typhoon, '태풍', ('수권', '기권'), '바다에서 증발한 수증기로 생긴다'), (_aurora, '오로라', ('외권', '기권'), '태양의 입자가 공기와 부딪친다')]
    for k, (ic, nm, (s1, s2), ds) in enumerate(dat):
        x = 2 + k * 171
        b += clip(x, 2, w, h, ic(x, 2, w, h), 7, CARD_LN) + T(x + w / 2, 124, nm, 12.5, INK, weight=700)
        b += tag(x + w / 2 - 34, 140, s1, size=11) + _next(x + w / 2 - 4.5, 140) + tag(x + w / 2 + 34, 140, s2, size=11) + T(x + w / 2, 166, ds, 11, MUTED)
    return svg(680, 172, b)


# ── 예제·문제 그림 ───────────────────────────────────────
def _box(cx, cy, s, w=64, h=30, plain=True):
    return rect(cx - w / 2, cy - h / 2, w, h, '#ffffff', INK, 5, 1.3) + T(cx, cy + 4.5, s, 12.5, INK, weight=700)


def fig_ex_carbon():
    b = _box(130, 20, '기권', 90) + _box(44, 128, '생물권', 74) + _box(130, 164, '지권', 74) + _box(216, 128, '수권', 74)
    b += arrow(108, 37, 50, 111, INK, 1.8, 8) + T(66, 74, 'A', 13, INK, weight=700)
    b += arrow(130, 147, 130, 38, INK, 1.8, 8) + T(141, 98, 'B', 13, INK, weight=700)
    b += arrow(152, 37, 210, 111, INK, 1.8, 8) + T(194, 74, 'C', 13, INK, weight=700)
    b += arrow(206, 145, 169, 162, INK, 1.8, 8) + T(196, 168, 'D', 13, INK, weight=700)
    return svg(262, 184, b)


def fig_ex_inter():
    b = _box(50, 26, '지권', 70) + _box(212, 26, '수권', 70) + _box(50, 146, '생물권', 70) + _box(212, 146, '기권', 70)
    b += arrow(87, 26, 175, 26, INK, 1.8, 8) + T(131, 18, 'A', 13, INK, weight=700)
    b += arrow(212, 43, 212, 129, INK, 1.8, 8) + T(223, 90, 'B', 13, INK, weight=700)
    b += arrow(87, 146, 175, 146, INK, 1.8, 8) + T(131, 162, 'C', 13, INK, weight=700)
    b += arrow(184, 128, 78, 44, INK, 1.8, 8) + T(140, 80, 'D', 13, INK, weight=700)
    return svg(262, 168, b)


def fig_q_energy():
    """세 에너지원과 현상"""
    b = ''
    for k, (s, ds) in enumerate((('(가)', '밀물과 썰물'), ('(나)', '화산 활동과 지진'), ('(다)', '물의 순환과 바람'))):
        y = 8 + k * 44
        b += rect(4, y, 74, 32, '#eceff4', INK, 5, 1.2) + T(41, y + 21, s, 12.5, INK, weight=700) + arrow(82, y + 16, 112, y + 16, INK, 1.8, 8)
        b += rect(116, y, 138, 32, '#ffffff', INK, 5, 1.2) + T(185, y + 21, ds, 12, INK)
    return svg(260, 134, b)


def fig_q_water():
    """물의 순환(상댓값)"""
    b = rect(2, 122, 132, 40, '#e3e6ec', INK, 0, 1.2) + rect(134, 132, 132, 30, '#ffffff', INK, 0, 1.2) + T(68, 147, '육지', 12, INK, weight=700) + T(200, 152, '바다', 12, INK, weight=700)
    b += rect(30, 4, 208, 28, '#ffffff', INK, 14, 1.2) + T(134, 23, '대기 중의 수증기와 구름', 11.5, INK)
    for x, up, y2, s in ((44, False, 118, '강수 ㉠'), (100, True, 118, '증발산 14'), (166, True, 128, '증발 86'), (226, False, 128, '강수 78')):
        b += arrow(x, y2, x, 36, INK, 1.7, 7.5) if up else arrow(x, 36, x, y2, INK, 1.7, 7.5)
        b += rect(x - 26, 68, 52, 17, '#ffffff', 'none', 0, 0) + T(x, 81, s, 10.8, INK, weight=700)
    b += arrow(110, 175, 160, 175, INK, 1.7, 7.5) + T(104, 179, '강과 지하수', 10.8, INK, 'end', 700) + T(166, 179, '㉡', 12, INK, 'start', 700)
    return svg(268, 185, b)


def fig_q_carbon():
    b = _box(130, 20, '기권', 90) + _box(40, 126, '생물권', 70) + _box(130, 126, '지권', 62) + _box(220, 126, '수권', 70)
    b += arrow(96, 37, 34, 109, INK, 1.8, 8) + T(50, 72, 'A', 13, INK, weight=700)
    b += arrow(56, 109, 112, 37, INK, 1.8, 8) + T(96, 82, 'B', 13, INK, weight=700)
    b += arrow(134, 109, 134, 37, INK, 1.8, 8) + T(145, 78, 'C', 13, INK, weight=700)
    b += arrow(162, 37, 214, 109, INK, 1.8, 8) + T(200, 72, 'D', 13, INK, weight=700)
    return svg(262, 146, b)
