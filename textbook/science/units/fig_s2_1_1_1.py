"""통합과학2 Ⅰ-1-01 지질시대의 환경과 생물: 그림.

시대 색은 fossil.ERA(선캄브리아시대 회갈색, 고생대 파랑, 중생대 초록, 신생대 주황). 옛 대륙 분포는 paleo.globe.
지질시대의 시작: 고생대 5억 3880만, 중생대 2억 5190만, 신생대 6600만 년 전(국제층서위원회 2024년 연대표).
"""
import math

from draw import BLUE, GRAY, GREEN, INK, MUTED, RED, T, arrow, circle, ellipse, group, line, path, poly, rect, smooth, svg
from fossil import (ERA, ERAS, STONE, ammonite, amphibian, archaeopteryx, armored_fish, bone, clam, coral, dragonfly, ediacaran, fern, flower, footprint,
                    fusulinid, mammoth, nummulite, pterosaur, sauropod, stromatolite, theropod, tree_fern, trilobite)
from geo import bird, broadleaf, clip, cloud, conifer, grad, grass, waves, whale
from icons import KOREA, KYUSHU, MapView, person, ring, sun
from paleo import globe

SEAW = ('#a9d3f2', '#3f7fc0')           # 바닷물: 위, 아래
MUD = ('#d9c19a', '#b79a6c')            # 바닥의 퇴적물
ROCK = ('#e6d6b8', '#d3b98d', '#c2a274', '#ddc7a0')
LN = '#6b5636'


def _g(x, y, w, h, a, b):
    d, f = grad([(0, a), (1, b)])
    return d + rect(x, y, w, h, f, 'none', 0, 0)


def _tag(x, y, s, c, size=12):
    w = 12.2 * len(s) * size / 12 + 14
    return rect(x, y, round(w, 1), 21, c, 'none', 5, 0) + T(round(x + w / 2, 1), y + 15, s, size, '#ffffff', weight=700)


# ── 첫머리: 산에서 나온 삼엽충 ───────────────────────────
def fig_open():
    h = 158
    # 왼쪽: 고생대의 바다
    b = _g(2, 2, 326, h, *SEAW) + _g(2, 2, 326, 18, '#dcecf9', '#c4dff4') + waves(2, 330, 20, '#ffffff', 1.6)
    b += path('M2,128 C60,120 110,134 170,126 C230,119 290,132 328,124 V162 H2Z', MUD[0], LN, 1)
    b += trilobite(92, 118, 1.0, 74) + trilobite(214, 122, 0.8, -66) + trilobite(268, 78, 0.7, 40)
    b += coral(34, 132, 1.0) + coral(296, 130, 0.8, '#f0b25e', '#a86a1c') + clam(150, 132, 0.6)
    for x, y, r in ((60, 60, 3), (66, 48, 2.2), (180, 54, 3), (186, 42, 2), (244, 100, 2)):
        b += circle(x, y, r, 'none', '#ffffff', 1.1)
    out = clip(2, 2, 326, h, b)
    # 오른쪽: 오늘날의 산
    b = _g(352, 2, 326, h, '#bcdcf5', '#f1f8fd') + sun(640, 30, 12) + cloud(420, 30, 52) + cloud(560, 24, 40)
    b += path('M352,96 L400,52 L436,82 L482,34 L536,84 L576,58 L640,100 L678,84 V162 H352Z', '#9dbb86', '#6f8f5a', 1.1)
    d = 0
    for k, c in enumerate(ROCK):
        y = 92 + 17 * k
        b += path(f'M470,{y} C520,{y - 5} 600,{y + 4} 678,{y - 4} V{y + 22} H470Z', c, LN, 0.8)
    b += path('M470,90 C462,110 466,136 456,162 H352 V120 C400,108 440,100 470,90Z', '#8fae76', '#6f8f5a', 1)
    b += trilobite(540, 128, 0.62, 78, True) + trilobite(612, 118, 0.55, -80, True) + trilobite(590, 144, 0.5, 60, True)
    b += conifer(384, 124, 30) + conifer(408, 134, 36) + conifer(432, 122, 28) + broadleaf(366, 142, 30)
    b += person(448, 157, 34, '#2b3a67')
    out += clip(352, 2, 326, h, b)
    out += arrow(331, 81, 350, 81, '#8a93a3', 4, 10)
    out += T(165, 178, '고생대 초기의 태백: 삼엽충이 사는 바다', 12, INK, weight=700) + T(515, 178, '오늘날의 태백: 산속 지층에서 나오는 화석', 12, INK, weight=700)
    return svg(680, 184, out)


# ── 1절: 화석이 만들어지는 과정 ───────────────────────────
def fig_making():
    out, w, h = '', 160, 112
    cap = (('생물이 죽어', '바닥에 가라앉는다'), ('퇴적물에', '빨리 묻힌다'), ('지층이 두껍게 쌓여', '굳으면서 화석이 된다'), ('땅이 솟고 깎이면', '화석이 드러난다'))
    for k in range(4):
        x = 4 + k * 171
        if k < 3:
            b = _g(x, 2, w, h, *SEAW)
        else:
            b = _g(x, 2, w, h, '#bcdcf5', '#f1f8fd')
        if k == 0:
            b += path(f'M{x},86 C{x + 50},80 {x + 100},90 {x + w},84 V{h + 4} H{x}Z', MUD[0], LN, 0.9)
            b += ammonite(x + 48, 34, 0.95) + path(f'M{x + 66},50 C{x + 82},58 {x + 90},60 {x + 96},66', 'none', '#ffffff', 1.6, '3 3') + ammonite(x + 108, 74, 0.95, True, 20)
        elif k == 1:
            b += path(f'M{x},58 C{x + 50},53 {x + 100},62 {x + w},56 V{h + 4} H{x}Z', '#cdb283', LN, 0.9) + path(f'M{x},88 C{x + 50},83 {x + 100},92 {x + w},86 V{h + 4} H{x}Z', MUD[0], LN, 0.9)
            b += ammonite(x + 92, 78, 0.95, True, 20)
            for q in range(14):
                b += circle(x + 10 + 11 * q, 14 + (q * 17) % 36, 1.3, '#8a6f45', 'none', 0)
        elif k == 2:
            for q, c in enumerate(('#e6d6b8', '#c2a274', '#ddc7a0', '#cdb283', MUD[0])):
                yy = 22 + 19 * q
                b += path(f'M{x},{yy} C{x + 50},{yy - 3} {x + 100},{yy + 4} {x + w},{yy - 1} V{h + 4} H{x}Z', c, LN, 0.9)
            b += ammonite(x + 92, 91, 0.86, True, 20)
            b += arrow(x + 28, 30, x + 28, 74, '#ffffff', 3.4, 10) + arrow(x + 142, 30, x + 142, 74, '#ffffff', 3.4, 10)
        else:
            for q, c in enumerate(('#e6d6b8', '#c2a274', '#ddc7a0', '#cdb283', MUD[0])):
                yy = 38 + 15 * q
                b += path(f'M{x + 18 + 7 * q},{yy + 8 - q} L{x + w},{yy - 14} V{h + 4} H{x}Z', c, LN, 0.9)
            b += path(f'M{x},{h + 4} V94 C{x + 14},92 {x + 30},96 {x + 52},{h + 4}Z', '#9dbb86', '#6f8f5a', 0.9)
            b += ammonite(x + 106, 84, 0.86, True, 10) + person(x + 26, 100, 32, '#2b3a67')
        out += clip(x, 2, w, h, b)
        if k < 3:
            out += poly([(x + w + 2, 52), (x + w + 9, 58), (x + w + 2, 64)], '#7f8da8')
        out += circle(x + 12, 128, 8, '#24386b', 'none', 0) + T(x + 12, 132.2, k + 1, 11, '#ffffff', weight=700)
        out += T(x + 26, 132.5, cap[k][0], 11.5, INK, 'start', 700) + T(x + 26, 148.5, cap[k][1], 11.5, INK, 'start', 700)
    return svg(680, 154, out)


# ── 1절: 표준 화석과 시상 화석 ────────────────────────────
STD, FAC = '#c4601c', '#2f6fb8'          # 표준 화석, 시상 화석


def _cond(x0, y0, W, H, plain=False):
    """생존 기간(세로)과 분포 면적(가로)의 그림"""
    c1, c2 = (INK, INK) if plain else (STD, FAC)
    f1, f2 = ('#e9ecf2', '#ffffff') if plain else ('#fbe3cf', '#dbe8f8')
    b = arrow(x0, y0, x0, y0 - H, INK, 1.4, 7) + arrow(x0, y0, x0 + W, y0, INK, 1.4, 7)
    b += rect(x0 + 10, y0 - H + 14, W * 0.38, H * 0.40, f2, c2, 10, 1.4) + rect(x0 + W * 0.53, y0 - H * 0.48, W * 0.38, H * 0.40, f1, c1, 10, 1.4)
    return b


def fig_cond():
    x0, y0, W, H = 62, 172, 226, 156
    b = _cond(x0, y0, W, H)
    b += T(x0 - 8, y0 - H + 12, '길다', 11.5, INK, 'end') + T(x0 - 8, y0 - 10, '짧다', 11.5, INK, 'end') + T(x0 + 18, y0 + 16, '좁다', 11.5, INK) + T(x0 + W - 26, y0 + 16, '넓다', 11.5, INK)
    b += T(x0 - 8, y0 - H / 2 - 6, '생존', 11.5, INK, 'end', 700) + T(x0 - 8, y0 - H / 2 + 9, '기간', 11.5, INK, 'end', 700) + T(x0 + W / 2 - 4, y0 + 16, '분포 면적', 11.5, INK, weight=700)
    b += T(x0 + 10 + W * .19, y0 - H + 14 + H * .2 + 5, '시상 화석', 13, FAC, weight=700) + T(x0 + W * .72, y0 - H * .28 + 5, '표준 화석', 13, STD, weight=700)
    # 오른쪽: 예
    for k, (nm, c, f, sub) in enumerate((('표준 화석: 지층이 쌓인 시대를 알려 준다', STD, '#fdf1e6', ('삼엽충', '암모나이트', '화폐석')),
                                         ('시상 화석: 지층이 쌓일 때의 환경을 알려 준다', FAC, '#eef4fc', ('산호', '고사리', '조개')))):
        y = 4 + k * 94
        b += rect(318, y, 358, 86, f, c, 8, 1.2) + T(330, y + 18, nm, 12, c, 'start', 700)
        for j, s in enumerate(sub):
            cx = 378 + 119 * j
            if k == 0:
                b += (trilobite(cx - 28, y + 47, 0.95, 0, True), ammonite(cx - 28, y + 47, 1.05, True), nummulite(cx - 28, y + 47, 1.55, True))[j]
                n2 = ('고생대', '중생대', '신생대')[j]
            else:
                b += (coral(cx - 32, y + 64, 1.05), fern(cx - 32, y + 66, 0.86), clam(cx - 32, y + 49, 1.1))[j]
                n2 = ('따뜻하고', '따뜻하고', '얕은 바다,')[j]
            n3 = '' if k == 0 else ('얕은 바다', '습한 육지', '갯벌')[j]
            tx = cx + 1
            if k == 0:
                b += T(tx, y + 45, s, 11.5, INK, 'start', 700) + T(tx, y + 61, n2, 11.5, ERA[n2][0], 'start', 700)
            else:
                b += T(tx, y + 38, s, 11.5, INK, 'start', 700) + T(tx, y + 54, n2, 11, INK, 'start') + T(tx, y + 69, n3, 11, INK, 'start')
    return svg(680, 194, b)


# ── 2절: 지구의 역사를 하루로 ─────────────────────────────
START = {'선캄브리아시대': 46.0, '고생대': 5.39, '중생대': 2.52, '신생대': 0.66}      # 억 년 전


def _ang(ma):
    """46억 년을 시계 한 바퀴(하루)로: 억 년 전 → 각도(12시 방향이 0)"""
    return 360 * (1 - ma / 46)


def _sector(cx, cy, r, a0, a1, f, ln='#ffffff', sw=1.2, r0=0):
    p, q = math.radians(a0 - 90), math.radians(a1 - 90)
    big = 1 if a1 - a0 > 180 else 0
    if r0:
        d = (f'M{cx + r0 * math.cos(p):.2f},{cy + r0 * math.sin(p):.2f} L{cx + r * math.cos(p):.2f},{cy + r * math.sin(p):.2f} A{r},{r} 0 {big} 1 {cx + r * math.cos(q):.2f},{cy + r * math.sin(q):.2f} '
             f'L{cx + r0 * math.cos(q):.2f},{cy + r0 * math.sin(q):.2f} A{r0},{r0} 0 {big} 0 {cx + r0 * math.cos(p):.2f},{cy + r0 * math.sin(p):.2f}Z')
    else:
        d = f'M{cx},{cy} L{cx + r * math.cos(p):.2f},{cy + r * math.sin(p):.2f} A{r},{r} 0 {big} 1 {cx + r * math.cos(q):.2f},{cy + r * math.sin(q):.2f}Z'
    return path(d, f, ln, sw)


def fig_clock():
    cx, cy, r = 130, 124, 84
    b = circle(cx, cy, r + 12, '#ffffff', '#8a93a3', 1.6)
    ends = [START[k] for k in ERAS] + [0]
    for k, e in enumerate(ERAS):
        b += _sector(cx, cy, r, _ang(ends[k]), _ang(ends[k + 1]), ERA[e][0] if k else '#cbbfae', '#ffffff', 1.2)
    for h in range(24):
        a = math.radians(15 * h - 90)
        r1 = r + (4 if h % 6 else 1)
        b += line(round(cx + r1 * math.cos(a), 1), round(cy + r1 * math.sin(a), 1), round(cx + (r + 9) * math.cos(a), 1), round(cy + (r + 9) * math.sin(a), 1), INK, 1.4 if h % 6 == 0 else 0.8)
    for h, dx, dy, s in ((0, 42, -13, '0시(24시)'), (6, 26, 4, '6시'), (12, 0, 28, '12시'), (18, -28, 4, '18시')):
        a = math.radians(15 * h - 90)
        b += T(round(cx + r * math.cos(a) + dx, 1), round(cy + r * math.sin(a) + dy, 1), s, 11, INK, weight=700)
    b += T(cx + 34, cy + 26, '선캄브리아시대', 13, '#5b4c3c', weight=700)
    for e, x, y, an in (('고생대', cx - 56, cy - 86, 'end'), ('중생대', cx - 24, cy - 101, 'end'), ('신생대', cx - 7, cy - 113, 'middle')):
        b += T(x, y, e, 11.5, ERA[e][0], an, 700)
    # 오른쪽: 하루의 사건
    ev = [('5시 44분', '가장 오래된 생물의 화석(약 35억 년 전)', '선캄브리아시대'), ('11시 29분', '대기에 산소가 늘기 시작(약 24억 년 전)', '선캄브리아시대'),
          ('21시 11분', '고생대 시작(약 5억 3900만 년 전)', '고생대'), ('22시 41분', '중생대 시작(약 2억 5200만 년 전)', '중생대'),
          ('23시 39분', '신생대 시작(약 6600만 년 전)', '신생대'), ('23시 59분 54초', '현생 인류 출현(약 30만 년 전)', '신생대')]
    x = 268
    for k, (t, s, e) in enumerate(ev):
        y = 26 + 28 * k
        b += rect(x, y - 15, 108, 21, ERA[e][0], 'none', 5, 0) + T(x + 54, y, t, 11.5, '#ffffff', weight=700) + T(x + 118, y, s, 12, INK, 'start')
        if k < len(ev) - 1:
            b += line(x + 54, y + 6, x + 54, y + 14, '#8a93a3', 1.4)
    # 아래: 상대적 길이
    y, x0, W = 196, 268, 408
    pc = (88.2, 6.3, 4.1, 1.4)
    px = x0
    for e, p in zip(ERAS, pc):
        w = W * p / 100
        b += rect(round(px, 1), y, round(w, 1), 20, ERA[e][0] if e != ERAS[0] else '#cbbfae', '#ffffff', 0, 1)
        px += w
    b += T(x0 + 180, y + 14.5, '선캄브리아시대 88.2 %', 11.5, '#4a3d2f', weight=700)
    b += T(x0 + W, y + 34, '고생대 6.3 % · 중생대 4.1 % · 신생대 1.4 %', 11, INK, 'end')
    return svg(680, 242, b)


# ── 3절: 시대별 환경과 생물 ───────────────────────────────
def _scene(k):
    w, h = 334, 156
    e = ERAS[k]
    out = ''
    if k == 0:      # 선캄브리아시대
        b = _g(0, 0, w, h, '#f3d9b8', '#fbf0df') + sun(300, 26, 11)
        b += path(f'M0,52 C20,40 44,44 62,54 L88,76 L104,{h} H0Z', '#a89a86', '#6f6250', 1)
        b += _g(0, 78, w, h, '#9fcbea', '#3f7fc0').replace('rect x="0"', 'rect x="0"')
        b += path(f'M0,78 V{h} H112 C96,120 92,96 82,78Z', '#97886f', '#6f6250', 1) + waves(84, w, 78, '#ffffff', 1.4)
        b += path(f'M96,{h} C120,134 180,140 230,136 C270,134 310,140 {w},134 V{h}Z', MUD[1], LN, 0.9)
        b += stromatolite(142, 138, 0.86) + stromatolite(180, 138, 0.72) + stromatolite(122, 141, 0.5)
        b += ediacaran(236, 130, 0.9) + ediacaran(276, 137, 0.92, 'frond') + ediacaran(312, 136, 0.8, 'frond') + ediacaran(212, 98, 0.8, 'jelly')
        b += T(150, 112, '스트로마톨라이트', 11, INK, weight=700, halo=True) + T(282, 95, '에디아카라 생물', 11, INK, weight=700, halo=True)
        b += T(42, 100, '육지에는', 11, '#ffffff', weight=700) + T(42, 114, '생물이 없다', 11, '#ffffff', weight=700)
    elif k == 1:    # 고생대
        b = _g(0, 0, w, h, '#bfe0f3', '#f0f8fc')
        b += path(f'M{w},60 H206 C190,62 180,72 172,88 L150,{h} H{w}Z', '#b5c98a', '#7f9a58', 1)
        b += _g(0, 84, 200, h, '#9fcbea', '#3f7fc0') + path(f'M{w},62 H208 C190,66 184,76 176,90 C168,112 160,134 146,{h} H{w}Z', '#a8bf7c', '#7f9a58', 1)
        b += waves(0, 178, 84, '#ffffff', 1.4) + path(f'M0,140 C40,134 100,146 150,142 L146,{h} H0Z', MUD[1], LN, 0.9)
        b += trilobite(40, 134, 0.6, 76) + trilobite(116, 140, 0.5, -70) + armored_fish(96, 108, 0.86) + coral(14, 146, 0.7)
        b += tree_fern(226, 118, 88) + tree_fern(262, 108, 78) + tree_fern(308, 118, 92) + fern(196, 128, 0.5)
        b += amphibian(240, 146, 0.78) + dragonfly(176, 40, 0.85, 60)
        b += T(40, 116, '삼엽충', 11, '#ffffff', weight=700) + T(100, 97 - 5, '갑주어', 11, INK, weight=700, halo=True) + T(206, 138, '양서류', 11, INK, 'end', 700, halo=True)
        b += T(302, 134, '양치식물', 11, INK, weight=700, halo=True)
    elif k == 2:    # 중생대
        b = _g(0, 0, w, h, '#c4e6ef', '#f4fbf4') + sun(306, 24, 11)
        b += path(f'M0,74 C60,60 120,72 180,66 C240,62 300,72 {w},66 V{h} H0Z', '#bcd49a', '#8fae6a', 1)
        b += _g(0, 118, 128, h, '#9fcbea', '#3f7fc0') + path(f'M0,118 H112 C126,128 134,140 138,{h} H{w} V100 H0Z', '#a9c884', '#8fae6a', 0.9) + waves(0, 112, 118, '#ffffff', 1.3)
        b += conifer(24, 104, 52) + conifer(52, 100, 42) + conifer(318, 112, 60) + conifer(292, 100, 44)
        b += sauropod(132, 108, 0.98) + theropod(244, 144, 0.9, left=True) + archaeopteryx(236, 50, 0.72)
        b += ammonite(26, 138, 0.85)
        b += T(128, 121, '공룡', 11, INK, weight=700, halo=True) + T(80, 144, '암모나이트', 11, '#ffffff', weight=700) + T(262, 38, '시조새', 11, INK, 'start', 700)
        b += T(38, 113, '겉씨식물', 11, INK, weight=700, halo=True)
    else:           # 신생대
        b = _g(0, 0, w, h, '#d5e8f6', '#fbfdfe') + path('M0,66 L44,30 L78,58 L118,24 L162,64 L208,40 L252,68 L296,44 L334,64 V100 H0Z', '#cfdbe8', '#a9b9cc', 1)
        for p in ([(44, 30), (30, 42), (40, 44), (48, 40), (56, 45), (58, 42)], [(118, 24), (103, 38), (114, 41), (122, 36), (130, 42), (134, 38)], [(296, 44), (284, 51), (294, 53), (302, 50), (310, 51)]):
            b += poly(p, '#ffffff')
        b += path(f'M0,82 C70,74 150,84 {w},76 V{h} H0Z', '#dfe3bd', '#b8c08a', 1)
        b += _g(230, 122, 104, h, '#9fcbea', '#3f7fc0') + path(f'M0,100 H{w} V122 H242 C228,130 220,142 216,{h} H0Z', '#cfd8a6', '#b8c08a', 0.9) + waves(242, w, 122, '#ffffff', 1.3)
        b += broadleaf(24, 108, 52) + broadleaf(244, 102, 40) + broadleaf(304, 106, 44, '#f0b04a', '#b87820') + flower(52, 126, 0.9) + flower(66, 134, 0.8, '#f6d04a')
        b += mammoth(122, 122, 0.98) + line(205, 98, 205, 131, '#8a5a32', 1.8) + person(196, 130, 34, '#2b3a67')
        b += nummulite(262, 146, 0.8) + nummulite(280, 149, 0.6) + nummulite(246, 150, 0.5) + whale(312, 140, 0.4)
        b += T(118, 137, '매머드', 11, INK, weight=700, halo=True) + T(38, 149, '속씨식물', 11, INK, weight=700, halo=True) + T(196, 146, '사람', 11, INK, weight=700, halo=True)
        b += T(268, 135, '화폐석', 11, '#ffffff', weight=700)
    b = clip(0, 0, w, h, b)
    span = ('약 46억 년 전~', '약 5억 3900만 년 전~', '약 2억 5200만 년 전~', '약 6600만 년 전~현재')[k]
    b += _tag(6, 6, e, ERA[e][0]) + T(12.2 * len(e) + 28, 21, span, 11, INK, 'start', 700, halo=True)
    return b


def fig_eras():
    return svg(680, 322, ''.join(group(_scene(k), 2 + 342 * (k % 2), 2 + 162 * (k // 2)) for k in range(4)))


# ── 3절: 산소와 오존층 ────────────────────────────────────
def fig_oxygen():
    out = ''
    cap = (('남세균이 광합성으로', '산소를 만든다'), ('바다와 대기에', '산소가 늘어난다'), ('오존층이 생겨', '자외선을 막는다'), ('생물이 육지로', '올라온다'))
    for k in range(4):
        cx = 86 + 169.5 * k
        r = 46
        if k == 0:
            b = _g(-r, -r, 2 * r, 2 * r, *SEAW) + path('M-46,24 C-20,18 20,28 46,22 V46 H-46Z', MUD[1], LN, 0.9) + stromatolite(-14, 28, 0.85) + stromatolite(20, 30, 0.6)
            for x, y, q in ((-20, -2, 3.4), (-8, -14, 2.8), (6, 2, 3), (18, -10, 3.6), (-28, -20, 2.4), (28, 6, 2.6), (4, -28, 3)):
                b += circle(x, y, q, '#ffffff', '#5b8fc4', 0.9)
        elif k == 1:
            b = _g(-r, -r, 2 * r, 60, '#cfe6f7', '#eef7fd') + _g(-r, 12, 2 * r, 40, *SEAW) + waves(-46, 46, 12, '#ffffff', 1.4)
            for x, y in ((-22, -20), (14, -26), (-4, -4), (26, -8), (-20, 28), (18, 30)):
                b += circle(x - 4, y, 5, '#e2463f', '#a02a25', 0.8) + circle(x + 4, y, 5, '#e2463f', '#a02a25', 0.8)
        elif k == 2:
            b = _g(-r, -r, 2 * r, 2 * r, '#1b2550', '#a9d3f2') + path('M-50,2 Q0,-22 50,2 V12 Q0,-12 -50,12Z', '#8fd0e6', '#2f8fb0', 1)
            b += path('M-60,60 Q0,14 60,60Z', '#7fb069', '#4f7a42', 1)
            for x in (-26, 0, 26):
                b += arrow(x + 6, -44, x, -12 if x else -16, '#c9a0ea', 2.6, 8)
            b += T(0, 1.5, '오존층', 11, '#0f3f52', weight=700)
        else:
            b = _g(-r, -r, 2 * r, 2 * r, '#bfe0f3', '#f0f8fc') + path('M-46,14 C-20,8 20,10 46,6 V46 H-46Z', '#a8bf7c', '#7f9a58', 1) + _g(-r, 26, 40, 30, *SEAW) + path('M-46,26 H-14 C-6,32 -2,40 0,46 H46 V22 H-46Z', '#a8bf7c', 'none', 0)
            b += waves(-46, -14, 26, '#ffffff', 1.2) + tree_fern(16, 18, 44) + tree_fern(34, 22, 38) + fern(-18, 20, 0.5) + amphibian(2, 38, 0.62)
        out += ring(cx, 50, r, b, '#ffffff', '#8fa3bf', 1.6)
        if k < 3:
            out += arrow(cx + 58, 50, cx + 110, 50, '#7f8da8', 4, 11)
        out += T(cx, 114, cap[k][0], 11.8, INK, weight=700) + T(cx, 130, cap[k][1], 11.8, INK, weight=700)
    return svg(680, 136, out)


# ── 3절: 평균 기온의 변화 ─────────────────────────────────
# 단순하게 나타낸 값: (몇백만 년 전, 높이)
TEMP = [(540, 58), (500, 64), (465, 56), (445, 34), (425, 56), (390, 62), (350, 42), (315, 18), (285, 14), (262, 44), (248, 72), (215, 60),
        (170, 56), (140, 58), (95, 78), (66, 62), (52, 68), (34, 46), (15, 36), (3, 18), (0, 12)]


def fig_temp():
    """고생대부터 현재까지의 평균 기온 변화"""
    x0, y0, W, H = 62, 118, 574, 112
    X = lambda t: x0 + W * (540 - t) / 540
    b = ''
    for e, a, z in (('고생대', 540, 252), ('중생대', 252, 66), ('신생대', 66, 0)):
        b += rect(round(X(a), 1), y0 - H, round(X(z) - X(a), 1), H, ERA[e][1], '#ffffff', 0, 1.2) + _tag(round((X(a) + X(z)) / 2 - 25, 1), y0 - H + 4, e, ERA[e][0], 11.5)
    b += smooth([(round(X(t), 1), round(y0 - q, 1)) for t, q in TEMP], 'none', RED, 2.6, closed=False)
    b += arrow(x0, y0, x0, y0 - H - 4, INK, 1.4, 7) + arrow(x0, y0, x0 + W + 14, y0, INK, 1.4, 7)
    b += T(x0 - 8, y0 - H + 12, '높다', 11, INK, 'end') + T(x0 - 8, y0 - 5, '낮다', 11, INK, 'end') + T(x0 - 8, y0 - H / 2 - 4, '평균', 11, INK, 'end', 700) + T(x0 - 8, y0 - H / 2 + 10, '기온', 11, INK, 'end', 700)
    for t, dx, y, tx, an in ((445, -8, y0 - 16, '빙하기', 'middle'), (300, 0, y0 - 28, '긴 빙하기', 'middle'), (160, 0, y0 - 32, '빙하기 없이 따뜻하다', 'middle')):
        b += T(round(X(t) + dx, 1), y, tx, 11.5, INK, an, 700, True)
    b += T(round(X(66) + 2, 1), y0 - 4, '빙하기와 간빙기', 9, INK, 'start', 700)
    for t, s in ((540, '5.39'), (252, '2.52'), (66, '0.66'), (0, '0(현재)')):
        b += line(round(X(t), 1), y0, round(X(t), 1), y0 + 4, INK, 1.2) + T(round(X(t), 1), y0 + 16, s, 11, INK)
    b += T(round(X(160), 1), y0 + 16, '시간(억 년 전)', 11, INK)
    return svg(680, 140, b)


# ── 3절: 대륙 분포의 변화 ─────────────────────────────────
def fig_globes():
    b = ''
    for k, (a, e, t, s) in enumerate(((250, '고생대', '고생대 말', '대륙이 모여 판게아를 이룬다'), (100, '중생대', '중생대 후기', '갈라져 대서양이 넓어진다'), (0, '신생대', '신생대(현재)', '오늘날과 비슷한 모습이 된다'))):
        cx = 112 + 228 * k
        b += globe(cx, 58, 218, a) + T(cx, 130, t, 12.2, ERA[e][0], weight=700) + T(cx, 146, s, 11.5, INK)
        if k < 2:
            b += poly([(cx + 111, 52), (cx + 118, 58), (cx + 111, 64)], '#7f8da8')
    x, y = 105, 62
    b += T(x, y, '판게아', 12.5, INK, weight=700, halo=True)
    b += line(292, 82, 335, 71, '#1f4f8a', 1) + circle(335, 71, 1.8, '#1f4f8a', 'none', 0) + T(288, 88, '대서양', 11, '#1f4f8a', 'end', 700)
    return svg(680, 152, b)


# ── 3절: 우리나라의 화석 ──────────────────────────────────
SITES = [('선캄브리아시대', 124.74, 37.77, '인천 소청도', '스트로마톨라이트', '얕은 바다'), ('고생대', 129.0, 37.1, '강원 태백', '삼엽충', '바다'),
         ('중생대', 128.2, 34.95, '경남 고성', '공룡 발자국', '호숫가'), ('신생대', 126.56, 33.26, '제주 서귀포', '조개', '얕은 바다')]


def fig_korea():
    m = MapView(2, 2, 214, 200, 123.4, 131.4, 32.9, 38.9)
    b = m.draw([KOREA, KYUSHU])
    for k, (e, lon, lat, a, s, env) in enumerate(SITES):
        x, y = m.P(lon, lat)
        c = ERA[e][0]
        b += circle(round(x, 1), round(y, 1), 8.6, c, '#ffffff', 1.4) + T(round(x, 1), round(y + 4.4, 1), k + 1, 12, '#ffffff', weight=700)
        X, Y = 230 + 226 * (k % 2), 2 + 103 * (k // 2)
        b += rect(X, Y, 220, 96, ERA[e][1], c, 8, 1.2) + circle(X + 16, Y + 17, 8.6, c, 'none', 0) + T(X + 16, Y + 21.4, k + 1, 12, '#ffffff', weight=700)
        b += T(X + 31, Y + 21.4, a, 12.5, INK, 'start', 700)
        b += (stromatolite(X + 46, Y + 78, 1.35, True), trilobite(X + 46, Y + 59, 1.1, 0, True), footprint(X + 46, Y + 62, 1.6), clam(X + 46, Y + 60, 1.7, True))[k]
        b += T(X + 92, Y + 48, s, 12.5, INK, 'start', 700) + T(X + 92, Y + 66, e, 11.5, c, 'start', 700) + T(X + 92, Y + 83, f'그때의 환경: {env}', 11.5, INK, 'start')
    return svg(680, 204, b)


# ── 예제와 문제 그림 ──────────────────────────────────────
def _column(x, y, w, layers, plain=True, lab=True, gap=0):
    """지층 단면. layers = [(높이, 채우기, 이름, 그림 함수)] 위에서부터"""
    b, yy = '', y
    for h, f, s, g in layers:
        b += rect(x, yy, w, h, f, INK, 0, 1.2) + g(x + w / 2, yy + h / 2)
        if s:
            b += T(x - 10, yy + h / 2 + 5, s, 13, INK, 'end', 700)
        yy += h
    return b


def fig_ex_strata():
    """예제 1: 지층 A~C와 화석"""
    ly = [(48, '#ffffff', 'C', lambda x, y: fern(x - 34, y + 19, 0.86, True) + T(x + 34, y + 5, '고사리', 12, INK, weight=700)),
          (48, '#eceff4', 'B', lambda x, y: ammonite(x - 34, y, 1.0, True) + T(x + 34, y + 5, '암모나이트', 12, INK, weight=700)),
          (48, '#dfe3ea', 'A', lambda x, y: trilobite(x - 34, y, 0.86, 0, True) + T(x + 34, y + 5, '삼엽충', 12, INK, weight=700))]
    return svg(232, 152, _column(36, 4, 190, ly))


PIE = ('#d9dde5', '#8f98a8', '#c0c6d2', '#5f6878')


def fig_ex_pie():
    """예제 2: 지질시대의 상대적 길이 (A 선캄브리아시대, B 고생대, C 중생대, D 신생대)"""
    cx, cy, r = 90, 100, 78
    p, b = 0, ''
    for f, q in zip(PIE, (88.2, 6.3, 4.1, 1.4)):
        b += _sector(cx, cy, r, 3.6 * p, 3.6 * (p + q), f, INK, 1.1)
        p += q
    b += T(cx + 22, cy + 30, 'A', 14, INK, weight=700) + T(cx + 22, cy + 46, '88.2 %', 11.5, INK)
    b += T(cx - 50, cy - 74, 'B', 13, INK, weight=700) + T(cx - 22, cy - 85, 'C', 13, INK, weight=700) + T(cx - 1, cy - 86, 'D', 13, INK, weight=700)
    b += T(196, 40, 'B: 6.3 %', 11.5, INK, 'start') + T(196, 58, 'C: 4.1 %', 11.5, INK, 'start') + T(196, 76, 'D: 1.4 %', 11.5, INK, 'start')
    return svg(250, 182, b)


def fig_ex_oxygen():
    """예제 4: 대기 중 산소량의 변화(단순하게 나타냄)"""
    x0, y0, W, H = 34, 136, 226, 112
    X = lambda t: x0 + W * (46 - t) / 48
    Y = lambda p: y0 - H * p / 36
    b = arrow(x0, y0, x0, 10, INK, 1.4, 7) + arrow(x0, y0, x0 + W + 6, y0, INK, 1.4, 7)
    pts = [(46, 0.2), (30, 0.2), (24.6, 0.3), (23.4, 1.6), (18, 1.8), (10, 2.2), (7.6, 4.5), (5.8, 12), (4.4, 18.5), (3.0, 21.5), (1.6, 21.6), (0, 21)]
    b += smooth([(round(X(t), 1), round(Y(p), 1)) for t, p in pts], 'none', INK, 2.2, closed=False)
    b += line(x0, Y(21), X(0), Y(21), INK, 0.8, '3 3') + T(x0 - 5, Y(21) + 4, '21', 11, INK, 'end')
    for s, t, h in (('A', 35, 26), ('B', 4.7, 90)):
        b += line(round(X(t), 1), y0, round(X(t), 1), round(y0 - h, 1), INK, 1, '4 3') + circle(round(X(t), 1), round(y0 - h - 9, 1), 9, '#ffffff', INK, 1.2) + T(round(X(t), 1), round(y0 - h - 4.8, 1), s, 12, INK, weight=700)
    for t in (46, 35, 4.7, 0):
        b += line(round(X(t), 1), y0, round(X(t), 1), y0 + 4, INK, 1)
    b += T(X(46), y0 + 17, '46', 11, INK) + T(X(35), y0 + 17, '35', 11, INK) + T(X(4.7), y0 + 17, '4.7', 11, INK) + T(X(0) + 2, y0 + 17, '0', 11, INK)
    b += T(x0 + W / 2 + 10, y0 + 32, '시간(억 년 전)', 11, INK) + T(x0 - 26, 6 + 4, '산소의 비율(%)', 11, INK, 'start')
    return svg(270, 172, group(b, 0, 2))


def fig_q_cond():
    """마무리 1: 생존 기간과 분포 면적"""
    x0, y0, W, H = 50, 146, 206, 132
    b = _cond(x0, y0, W, H, True)
    b += T(x0 + 10 + W * .19, y0 - H + 14 + H * .2 + 5, 'B', 14, INK, weight=700) + T(x0 + W * .72, y0 - H * .28 + 5, 'A', 14, INK, weight=700)
    b += T(x0 - 6, y0 - H + 12, '길다', 11, INK, 'end') + T(x0 - 6, y0 - 8, '짧다', 11, INK, 'end') + T(x0 + 16, y0 + 15, '좁다', 11, INK) + T(x0 + W - 22, y0 + 15, '넓다', 11, INK)
    b += T(x0 - 6, y0 - H / 2 - 4, '생존', 11, INK, 'end', 700) + T(x0 - 6, y0 - H / 2 + 10, '기간', 11, INK, 'end', 700) + T(x0 + W / 2 - 2, y0 + 15, '분포 면적', 11, INK, weight=700)
    return svg(262, 168, b)


def fig_q_strata():
    """마무리 3: 두 지역의 지층과 화석"""
    t = lambda s: (lambda x, y: T(x + 26, y + 4, s, 11, INK, weight=700))
    A = [(38, '#ffffff', '', lambda x, y: nummulite(x - 34, y, 1.2, True) + T(x + 18, y + 4, '화폐석', 11, INK, weight=700)),
         (38, '#eceff4', '', lambda x, y: footprint(x - 34, y + 2, 0.95, 0, '#cfd5df', INK) + T(x + 18, y - 3, '공룡', 11, INK, weight=700) + T(x + 18, y + 11, '발자국', 11, INK, weight=700)),
         (38, '#dfe3ea', '', lambda x, y: trilobite(x - 34, y, 0.7, 0, True) + T(x + 18, y + 4, '삼엽충', 11, INK, weight=700))]
    B = [(38, '#ffffff', '', lambda x, y: nummulite(x - 34, y, 1.2, True) + T(x + 18, y + 4, '화폐석', 11, INK, weight=700)),
         (76, '#eceff4', '', lambda x, y: ammonite(x - 32, y, 0.95, True) + T(x + 22, y + 4, '암모나이트', 11, INK, weight=700))]
    b = _column(4, 6, 126, A) + _column(144, 6, 126, B) + T(67, 138, '지역 (가)', 12, INK, weight=700) + T(207, 138, '지역 (나)', 12, INK, weight=700)
    return svg(274, 144, b)


def fig_q_temp():
    """마무리 5: 지질시대의 평균 기온 변화(단순하게 나타냄)"""
    x0, y0, W, H = 40, 132, 224, 104
    X = lambda t: x0 + W * (540 - t) / 552
    b = ''
    for k, (a, z, s) in enumerate(((540, 252, 'A'), (252, 66, 'B'), (66, 0, 'C'))):
        b += rect(round(X(a), 1), y0 - H, round(X(z) - X(a), 1), H, ('#f3f5f9', '#e3e7ee', '#f3f5f9')[k], 'none', 0, 0) + T(round((X(a) + X(z)) / 2, 1), y0 - H + 15, s, 13, INK, weight=700)
        b += line(round(X(z), 1), y0, round(X(z), 1), y0 - H, INK, 0.9, '4 3')
    b += smooth([(round(X(t), 1), round(y0 - q, 1)) for t, q in TEMP], 'none', INK, 2.2, closed=False)
    b += arrow(x0, y0, x0, y0 - H - 12, INK, 1.4, 7) + arrow(x0, y0, x0 + W + 8, y0, INK, 1.4, 7)
    b += T(x0 - 6, y0 - H + 12, '높다', 11, INK, 'end') + T(x0 - 6, y0 - 6, '낮다', 11, INK, 'end') + T(x0 - 6, y0 - H / 2 - 4, '평균', 11, INK, 'end', 700) + T(x0 - 6, y0 - H / 2 + 10, '기온', 11, INK, 'end', 700)
    for t, s in ((540, '5.4'), (252, '2.5'), (66, '0.7'), (0, '0')):
        b += T(round(X(t) + (3 if t == 0 else 0), 1), y0 + 15, s, 11, INK)
    b += T(x0 + W / 2, y0 + 31, '시간(억 년 전)', 11, INK)
    return svg(280, 170, b)


def fig_q_globes():
    """마무리 6: 대륙 분포 (가) 현재, (나) 판게아, (다) 중생대 후기"""
    b = ''
    for k, (a, s) in enumerate(((0, '(가)'), (250, '(나)'), (100, '(다)'))):
        cx, cy = 68 + 138 * (k % 2), 36 + 90 * (k // 2)
        if k == 2:
            cx = 137
        b += globe(cx, cy, 132, a, '#c9ced8', '#ffffff', '#5b6578', 0.45, INK, False) + T(cx, cy + 47, s, 12, INK, weight=700)
    return svg(274, 178, b)
