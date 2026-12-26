"""통합과학2 Ⅱ-1-01 생태계의 구성 요소 그림. 색 약속: 비생물요소 회청(ABIO), 생산자 초록(PROD), 소비자 적갈(CONS), 분해자 갈색(DECO)"""
import math
import random

from draw import BLUE, GRAY, INK, MUTED, RED, T, Graph, arrow, circle, ellipse, group, line, mix, path, poly, rect, svg
from eco import butterfly, deer, frog, grasshopper, mushroom, tall_grass
from geo import bird, broadleaf, clip, cloud, conifer, fish, grad, rabbit, waves
from icons import person, red_cell, sun, thermometer

ABIO, PROD, CONS, DECO = '#4a6a94', '#2f7d3a', '#a8452f', '#7a5426'
ABIO_F, PROD_F, CONS_F, DECO_F = '#eaf0f8', '#eaf5e8', '#fbeeea', '#f6eee2'
SKY, SOIL, WATER = '#e8f3fd', '#b98f62', '#8fc4ec'
CARD_L = '#b7c4d8'


# ── 작은 그림 ─────────────────────────────────────────────
def shrimp(x, y, s=1.0, c='#d9534a', left=False):
    """작은 새우 (폭 약 34). (x, y) = 몸의 가운데"""
    d = mix(c, '#3a0f0a', 0.45)
    b = ''.join(path(f'M{u},4 q-1,4 {-2 + k * 0.4:.1f},7', 'none', d, 1) for k, u in enumerate((-6, -2, 2, 6)))
    b += path('M14,-5 C6,-9 -6,-7 -11,0 C-14,5 -13,9 -10,12 L-7,9 C-8,6 -6,4 0,4 C6,5 12,3 15,-1Z', c, d, 1) + path('M-10,12 l-5,2 l1,-5Z M-10,12 l1,5 l-5,-1Z', c, d, 0.8)
    b += path('M14,-4 q8,-3 12,-9 M15,-3 q9,-1 14,-3', 'none', d, 0.8) + circle(12, -3.4, 1.1, INK, 'none', 0) + path('M7,-7 C5,-3 6,1 8,3 M2,-7 C0,-3 0,1 2,4 M-4,-5 C-5,-1 -4,2 -3,4', 'none', d, 0.7)
    return group(f'<g transform="scale(-1 1)">{b}</g>' if left else b, x, y, s)


def heron(x, y, s=1.0, left=False):
    """왜가리 (높이 약 62). (x, y) = 발밑"""
    b = line(-2, -22, -3, 0, '#6b5b3a', 1.6) + line(4, -22, 4, 0, '#6b5b3a', 1.6) + path('M-3,0 h5 M4,0 h5', 'none', '#6b5b3a', 1.4)
    b += path('M-22,-19 C-14,-32 2,-36 10,-31 C13,-27 8,-20 0,-19 C-8,-18 -16,-20 -22,-19Z', '#a9b6c8', '#54627a', 1.1) + path('M-22,-19 C-12,-27 -2,-29 5,-26', 'none', '#54627a', 0.9)
    b += path('M9,-30 C16,-36 7,-44 11,-52 C12,-57 18,-58 20,-54 L20,-51 C16,-50 15,-46 17,-41 C18,-35 14,-28 8,-26Z', '#eef2f7', '#54627a', 1.1) + poly([(19.6, -55), (33, -51.6), (20, -51)], '#e6a83a', '#8a5f1a', 0.8)
    b += path('M12,-56 q-6,-1 -10,3', 'none', '#33405a', 1.5) + circle(17, -54.4, 1, INK, 'none', 0)
    return group(f'<g transform="scale(-1 1)">{b}</g>' if left else b, x, y, s)


def worm(x, y, s=1.0, c='#d08a80'):
    d = mix(c, '#4a1c14', 0.5)
    q = 'M-20,3 C-14,-7 -8,-6 -3,1 C2,8 8,7 13,0 C16,-4 19,-5 22,-4'
    return group(path(q, 'none', d, 6.4) + path(q, 'none', c, 4.6) + path(q, 'none', d, 4.6, '0.8 3.6') + path('M4,5.4 C6,5.6 8,4.6 9.4,3.4', 'none', mix(c, '#ffffff', 0.4), 4.8), x, y, s)


def drop(x, y, s=1.0, c='#5ea6e0'):
    return group(path('M0,-11 C5,-4 8,0 8,4 A8,8 0 0 1 -8,4 C-8,0 -5,-4 0,-11Z', c, mix(c, '#112233', 0.45), 1) + path('M-4,4 q0,4 4,5', 'none', '#ffffff', 1.4), x, y, s)


def germs(x, y, s=1.0, n=5, c='#8f6bb0', seed=2):
    """세균 무리"""
    rnd = random.Random(seed)
    b = ''
    for k in range(n):
        a = 2 * math.pi * k / n + rnd.uniform(-0.3, 0.3)
        u, v = 9 * math.cos(a), 6 * math.sin(a)
        b += group(rect(-4, -1.9, 8, 3.8, c, mix(c, '#1c0f2a', 0.5), 1.9, 0.7), u, v, 1, rnd.uniform(0, 180))
    return group(b, x, y, s)


def fallen(x, y, s=1.0, c='#d99a3a', rot=0):
    """떨어진 나뭇잎"""
    return group(path('M-10,0 C-6,-7 5,-7 11,0 C5,6 -6,6 -10,0Z', c, mix(c, '#3a200a', 0.5), 0.9) + line(-13, 1, 9, 0, mix(c, '#3a200a', 0.5), 0.8), x, y, s, rot)


def reed(x, y, s=1.0):
    """부들 (높이 약 60)"""
    b = ''.join(path(f'M{u},0 Q{u + q},-26 {u + q * 2.6:.1f},{-h}', 'none', '#4f8f45', 1.8) for u, q, h in ((-6, -2, 44), (-2, 0.4, 58), (3, 1.6, 50), (7, 3, 36)))
    return group(b + rect(-3.4, -58, 5, 15, '#8a5a32', '#5e3b1e', 2.4, 0.9) + rect(4.6, -48, 4.6, 13, '#8a5a32', '#5e3b1e', 2.2, 0.9), x, y, s)


def lily(x, y, s=1.0, depth=34, flower=True):
    """수련: 물 위의 잎과 꽃, 물속 줄기. (x, y) = 수면"""
    b = path(f'M0,1 C4,{depth * 0.4:.0f} -4,{depth * 0.7:.0f} 1,{depth}', 'none', '#6a9e57', 1.8) + ellipse(0, 0, 17, 4.2, '#79bd6d', '#36883f', 1)
    if flower:
        b += ''.join(path('M0,-2 C-4,-7 -3,-13 0,-16 C3,-13 4,-7 0,-2Z', '#f7c6d8', '#b8567f', 0.8, None, f'transform="rotate({a} 0 -2)"') for a in (-58, 58, -30, 30, 0))
    return group(b, x, y, s)


def cactus(x, y, s=1.0):
    f, d = '#6fae5e', '#33682c'
    b = path('M-8,0 V-46 a8,8 0 0 1 16,0 V0Z', f, d, 1.3) + path('M-8,-18 H-16 a4,4 0 0 1 -4,-4 V-34 a4,4 0 0 1 8,0 V-26 H-8Z M8,-24 H15 a4,4 0 0 0 4,-4 V-40 a4,4 0 0 0 -8,0 V-32 H8Z', f, d, 1.3)
    b += path('M-3,-2 V-48 M3,-2 V-48', 'none', d, 0.7) + ''.join(path(f'M{u},{v} l{du},-3 M{u},{v} l{du},3', 'none', '#f7f3e2', 1.1) for v in range(-46, 0, 9) for u, du in ((-8, -5), (8, 5)))
    return group(b, x, y, s)


def lizard(x, y, s=1.0):
    f, d = '#a9a05a', '#5a5420'
    b = ''.join(path(q, 'none', d, 2.8) for q in ('M-12,-6 L-17,0 h-4', 'M12,-6 L17,0 h4'))
    b += path('M-20,-8 C-12,-15 12,-15 20,-13 C26,-16 34,-15 38,-11 C36,-7 28,-6 21,-7 C12,-3 -10,-3 -20,-6 C-30,-3 -40,0 -52,-3 C-40,-5 -30,-8 -20,-8Z', f, d, 1.1) + circle(32, -12, 1.2, INK, 'none', 0)
    b += ''.join(path(f'M{u},{-13 + abs(u) * 0.05:.1f} q3,3 0,6', 'none', d, 0.7) for u in range(-16, 20, 5)) + ''.join(path(f'M{u + 2.5},{-10} q3,2 0,5', 'none', d, 0.6) for u in range(-16, 16, 5))
    return group(b, x, y, s)


def fox(x, y, s=1.0, ear=1.0, f='#d98a4a', d='#7a3f16', w='#fff6ea'):
    """앉은 여우 (높이 약 66). ear = 귀의 크기. (x, y) = 발밑"""
    b = path('M14,-2 C30,-2 36,-16 30,-28 C27,-22 22,-20 17,-18 C12,-12 10,-6 14,-2Z', f, d, 1.1) + path('M30,-28 C33,-22 33,-16 30,-12 C27,-16 25,-20 24,-22 C27,-23 29,-25 30,-28Z', w, d, 0.8)
    b += path('M-13,0 C-17,-14 -12,-28 -6,-34 H6 C12,-28 17,-14 13,0Z', f, d, 1.2) + path('M-5,-32 C-8,-20 -4,-13 0,-11 C4,-13 8,-20 5,-32Z', w, 'none', 0) + path('M-5,0 V-9 M5,0 V-9', 'none', d, 1) + ellipse(-8, -1.6, 5, 2.6, w, d, 0.9) + ellipse(8, -1.6, 5, 2.6, w, d, 0.9)
    e = ear
    for sx in (-1, 1):
        b += f'<g transform="translate({sx * 8} -49) scale({sx} 1)">' + path(f'M-5,2 L{3 + 5 * e:.1f},{-13 * e - 2:.1f} L7,4Z', f, d, 1.1) + path(f'M-1.6,1 L{2.8 + 4 * e:.1f},{-9.6 * e - 1:.1f} L4.6,2.4Z', mix(w, '#e8a593', 0.5), 'none', 0) + '</g>'
    b += path('M-17,-47 C-12,-54 12,-54 17,-47 C15,-40 6,-34 0,-29 C-6,-34 -15,-40 -17,-47Z', f, d, 1.2) + path('M-17,-47 C-10,-46 -5,-41 0,-29 C5,-41 10,-46 17,-47 C15,-40 6,-34 0,-29 C-6,-34 -15,-40 -17,-47Z', w, 'none', 0)
    b += circle(-6, -46, 1.5, INK, 'none', 0) + circle(6, -46, 1.5, INK, 'none', 0) + ellipse(0, -31, 2.4, 1.8, INK, 'none', 0)
    return group(b, x, y, s)


# ── 첫머리 ────────────────────────────────────────────────
def fig_open():
    """밀봉한 유리공 속의 작은 생태계"""
    cx, cy, r = 176, 82, 70
    b = rect(0.6, 0.6, 678.8, 162, '#f7f9fc', '#d5dbe7', 8, 1)
    cid = 'gb'
    w = rect(cx - r, cy - 30, 2 * r, 110, '#bfe0f5', 'none', 0, 0) + waves(cx - r, cx + r, cy - 30, '#5d9fd6', 1.2)
    w += path(f'M{cx - 80},{cy + 50} q40,-12 80,-2 t80,-2 V{cy + 80} H{cx - 80}Z', '#d9c59d', '#a88a5c', 1)
    rnd = random.Random(4)
    w += ''.join(circle(cx + rnd.uniform(-48, 48), cy + rnd.uniform(52, 64), rnd.uniform(1.6, 3), '#c0a57a', '#8a6d42', 0.5) for _ in range(26))
    for u, h, q in ((-30, 42, -5), (-24, 54, 4), (-18, 40, 6), (24, 46, 5), (31, 36, -5)):
        w += path(f'M{cx + u},{cy + 50} q{q},{-h * 0.3:.0f} 0,{-h * 0.5:.0f} q{-q},{-h * 0.25:.0f} {q * 0.4:.1f},{-h * 0.5:.0f}', 'none', '#4f9a55', 3.2)
    w += shrimp(cx - 4, cy - 2, 0.95) + shrimp(cx + 40, cy + 14, 0.7, left=True) + germs(cx + 6, cy + 45, 0.75)
    b += f'<defs><clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs><g clip-path="url(#{cid})">{w}</g>'
    b += circle(cx, cy, r, 'none', '#5b6b85', 2.2) + path(f'M{cx - 52},{cy - 34} Q{cx - 42},{cy - 54} {cx - 24},{cy - 60}', 'none', '#ffffff', 4)
    b += sun(44, 40, 14) + ''.join(arrow(66 + 4 * k, 46 + 12 * k, 102 - 2 * k, 58 + 9 * k, '#e59a1a', 2.4, 9) for k in (0, 1)) + T(44, 76, '빛', 12, ABIO, weight=700)
    for y, tx, ty, c, n, u in ((30, cx + 28, cy - 42, ABIO, '공기, 물', '산소와 이산화 탄소가 들어 있다'), (62, cx + 34, cy + 12, CONS, '새우', '해조류를 먹고 이산화 탄소와 배설물을 내놓는다'), (94, cx + 28, cy + 30, PROD, '해조류', '빛을 이용해 양분과 산소를 만든다'), (126, cx + 14, cy + 45, DECO, '세균', '배설물을 분해해 해조류에 필요한 물질을 내놓는다')):
        b += line(tx, ty, 284, y, GRAY, 1) + circle(tx, ty, 1.8, GRAY, 'none', 0) + T(292, y + 4, n, 12.5, c, 'start', 700) + T(292 + (58 if '공' in n else 46), y + 4, u, 12, INK, 'start')
    return svg(680, 164, b)


# ── 1절 ───────────────────────────────────────────────────
def fig_level():
    """개체, 개체군, 군집, 생태계"""
    b, w, gap = '', 152, 24
    for k, (t, u) in enumerate((('개체', '사슴 한 마리'), ('개체군', '같은 종의 사슴 무리'), ('군집', '여러 종의 개체군'), ('생태계', '군집과 비생물요소'))):
        x = k * (w + gap)
        g = rect(x, 0, w, 100, '#ffffff' if k < 3 else SKY, 'none', 0, 0)
        if k == 0:
            g += deer(x + 72, 88, 0.95)
        elif k == 1:
            g += deer(x + 34, 58, 0.6) + deer(x + 82, 52, 0.55, True, antler=False) + deer(x + 118, 74, 0.62, antler=False) + deer(x + 64, 92, 0.68)
        else:
            if k == 3:
                g += sun(x + 24, 20, 9) + cloud(x + 96, 18, 40) + rect(x, 66, w, 40, '#cfe6b8', 'none', 0, 0) + path(f'M{x + 96},66 q-16,12 6,20 q14,6 4,16 h40 q4,-16 -14,-22 q-16,-6 -6,-14Z', WATER, '#5d9fd6', 1)
            g += conifer(x + 18, 74, 40) + broadleaf(x + 46, 72, 38) + deer(x + 84, 76, 0.55) + rabbit(x + 28, 94, 0.42) + tall_grass(x + 58, 94, 0.7) + bird(x + 122, 34 if k == 2 else 44, 0.8) + (tall_grass(x + 122, 92, 0.8) + butterfly(x + 104, 90, 0.45) if k == 2 else butterfly(x + 78, 92, 0.45))
        b += clip(x + 0.6, 0.6, w - 1.2, 100, g, 8, CARD_L) + T(x + w / 2, 119, t, 13, INK, weight=700) + T(x + w / 2, 136, u, 11.5, MUTED)
        if k < 3:
            b += arrow(x + w + 4, 51, x + w + gap - 4, 51, INK, 2.2, 8)
    return svg(680, 141, b)


def _lab(x, y, s, c, tx=None, ty=None):
    b = line(x, y - 4, tx, ty, c, 1) + circle(tx, ty, 1.7, c, 'none', 0) if tx is not None else ''
    w = len(s) * 11.5 + 12
    return b + rect(x - w / 2, y - 13, w, 18, '#ffffff', c, 4, 1.1) + T(x, y, s, 11.5, c, weight=700)


def fig_pond():
    """연못 생태계의 생물요소와 비생물요소"""
    w, h = 680, 214
    d, g = grad([(0, '#d6eafb'), (1, '#f4fafe')])
    b = d + rect(0, 0, w, h, g, 'none', 0, 0) + rect(80, 107, 532, 70, '#a9d4f2', 'none', 0, 0) + sun(94, 32, 14) + cloud(250, 26, 66) + cloud(560, 24, 50)
    b += path('M0,96 C40,92 70,96 96,112 C140,150 200,172 340,174 C480,176 560,150 592,116 C620,98 650,94 680,94 V214 H0Z', '#c3a078', '#8a6a42', 1.4)
    b += waves(92, 596, 107, '#3f83c4', 1.5)
    b += path('M0,96 C40,92 70,96 90,108', 'none', '#6aa84f', 3) + path('M600,106 C620,98 650,94 680,94', 'none', '#6aa84f', 3)
    b += reed(128, 124, 1.05) + reed(150, 134, 0.95) + lily(230, 107, 1, 52) + lily(276, 107, 0.85, 60, False) + broadleaf(34, 96, 52) + tall_grass(640, 94, 1.1)
    b += frog(90, 104, 0.6) + fish(384, 132, 1.0) + fish(430, 150, 0.8, left=True) + fish(350, 154, 0.66, '#9fb2c9', '#4f6078') + heron(576, 118, 1.05, True)
    rnd = random.Random(7)
    b += ''.join(circle(500 + rnd.uniform(-26, 26), 126 + rnd.uniform(-10, 10), rnd.uniform(1.4, 2.3), '#4f9a55', '#2f6b35', 0.5) for _ in range(22))
    b += germs(306, 186, 1.0) + germs(262, 190, 0.8, seed=5) + fallen(334, 180, 0.8, rot=14)
    b += _lab(142, 37, '빛', ABIO) + _lab(420, 40, '공기', ABIO) + _lab(306, 134, '물', ABIO) + _lab(150, 196, '토양', ABIO)
    b += _lab(194, 70, '생산자', PROD, 150, 86) + _lab(194, 70, '생산자', PROD, 224, 98) + _lab(500, 162, '생산자', PROD, 500, 136)
    b += _lab(60, 134, '소비자', CONS, 84, 104) + _lab(414, 82, '소비자', CONS, 392, 126) + _lab(500, 78, '소비자', CONS, 559, 76)
    b += _lab(408, 200, '분해자', DECO, 318, 188)
    return svg(w, h, clip(0.6, 0.6, w - 1.2, h - 1.2, b, 8, CARD_L))


def fig_relation(plain=False):
    """생태계 구성 요소 사이의 관계"""
    b = rect(0.7, 14, 196, 142, ABIO_F, ABIO, 10, 1.5) + T(98, 36, '비생물요소', 13.5, ABIO, weight=700)
    b += rect(395, 14, 284, 142, '#fbfcfa', '#7f9a78', 10, 1.5) + T(537, 36, '생물요소', 13.5, INK, weight=700)
    b += sun(34, 74, 11, True) + T(34, 104, '빛', 11.5, INK) + thermometer(80, 84, 28, 0.6, RED, 6) + T(82, 104, '온도', 11.5, INK) + drop(130, 74, 1.0) + T(130, 104, '물', 11.5, INK)
    b += rect(38, 116, 34, 14, SOIL, '#7a5a34', 3, 1) + ''.join(circle(43 + 6 * k, 121 + (k % 2) * 4, 1, '#7a5a34', 'none', 0) for k in range(5)) + T(55, 146, '토양', 11.5, INK)
    b += ''.join(path(f'M108,{v} q9,-5 18,0 t18,0', 'none', '#6f93ba', 1.8) for v in (118, 126)) + T(126, 146, '공기', 11.5, INK)
    at = {'생산자': (537, 74, PROD, PROD_F), '소비자': (446, 126, CONS, CONS_F), '분해자': (616, 126, DECO, DECO_F)}
    b += tall_grass(503, 84, 0.95) + rabbit(420, 118, 0.52) + mushroom(658, 128, 0.78)
    b += ''.join(rect(x - 27, y - 13, 54, 21, f, c, 5, 1.3) + T(x, y + 2.4, n, 12, c, weight=700) for n, (x, y, c, f) in at.items() if n == '생산자')
    b += rect(419, 122, 54, 21, CONS_F, CONS, 5, 1.3) + T(446, 137.4, '소비자', 12, CONS, weight=700) + rect(585, 126, 54, 21, DECO_F, DECO, 5, 1.3) + T(612, 141.4, '분해자', 12, DECO, weight=700)
    for x1, y1, x2, y2 in ((514, 90, 470, 118), (560, 90, 594, 121), (480, 134, 578, 137)):
        b += arrow(x1, y1, x2, y2, INK, 1.7, 7) + arrow(x2, y2, x1, y1, INK, 1.7, 7)
    b += arrow(204, 66, 388, 66, ABIO, 3.4, 12) + arrow(388, 116, 204, 116, PROD, 3.4, 12)
    b += T(296, 40, '빛이 강하면 잎이', 11.8, INK) + T(296, 56, '두꺼워진다', 11.8, INK) + T(296, 136, '지렁이가 많으면 흙에', 11.8, INK) + T(296, 152, '공기가 잘 통한다', 11.8, INK)
    b += T(537, 176, '토끼가 늘어나면 풀이 줄어든다', 11.8, INK)
    return svg(680, 182, b)


# ── 2절 빛 ────────────────────────────────────────────────
def leaf_sec(x, y, w, rows, ph, sh, plain=False):
    """잎의 단면: 위 표피, 울타리 조직(rows 줄, 한 줄 높이 ph), 해면 조직(두께 sh), 아래 표피. (그림, 울타리 가운데 y, 해면 가운데 y, 아래 끝 y)"""
    ew, n = 10, int(w // 10)
    sk, skl, pf, pl, dot, sf, sl = ('#ffffff', INK, '#e3e7ee', INK, '#55607a', '#ffffff', INK) if plain else ('#f1f7ec', '#8cb37d', '#a9d98f', '#4f8f45', '#3f7a33', '#d3ecc3', '#6a9e57')
    b = ''.join(rect(x + k * ew, y, ew, 7, sk, skl, 1.5, 0.8) for k in range(n))
    yy = y + 7
    for _ in range(rows):
        for k in range(n):
            b += rect(x + k * ew + 0.8, yy + 0.8, ew - 1.6, ph - 1.6, pf, pl, 3, 0.8) + ''.join(circle(x + k * ew + 5, yy + 5 + j * 8, 1.3, dot, 'none', 0) for j in range(int(ph // 8)))
        yy += ph
    py, sy = y + 7 + rows * ph / 2, yy + sh / 2
    b += rect(x, yy, n * ew, sh, '#ffffff' if plain else '#f6faf2', 'none', 0, 0)
    for j in range(int(sh // 11)):
        b += ''.join(circle(x + 6 + k * 13 + (j % 2) * 5, yy + 6 + j * 11, 5, sf, sl, 0.8) for k in range(int(w // 13)) if (k + 2 * j) % 3)
    yy += sh
    b += ''.join(rect(x + k * ew, yy, ew, 7, sk, skl, 1.5, 0.8) for k in range(n)) + rect(x, y, n * ew, yy + 7 - y, 'none', skl, 1, 1)
    return b, py, sy, yy + 7


def fig_leaf():
    """빛의 세기와 잎의 두께"""
    b = rect(0, 0, 202, 150, SKY, 'none', 0, 0) + sun(28, 26, 11) + ''.join(arrow(44 + 9 * k, 28 - 3 * k, 62 + 9 * k, 44 - 3 * k, '#e59a1a', 2, 7) for k in range(2))
    b += rect(0, 132, 202, 18, '#cfe6b8', 'none', 0, 0) + path('M104,134 L107,84 H117 L120,134Z', '#8a5a32', '#5e3b1e', 1) + path('M112,14 C70,12 62,46 78,60 C64,78 78,100 100,98 C108,104 126,102 134,96 C156,98 166,74 152,58 C162,34 144,12 112,14Z', '#79bd6d', '#36883f', 1.4)
    b = clip(0.6, 0.6, 200, 148, b, 8, CARD_L) + circle(112, 28, 9, 'none', RED, 1.8) + circle(94, 86, 9, 'none', BLUE, 1.8) + T(134, 33, '(가)', 12, INK, weight=700) + T(94, 74, '(나)', 12, INK, weight=700)
    s1, p1, q1, e1 = leaf_sec(300, 24, 110, 2, 24, 34)
    s2, p2, q2, e2 = leaf_sec(520, 24, 110, 1, 16, 23)
    b += T(355, 15, '(가) 강한 빛을 받는 잎', 12.5, RED, weight=700) + T(575, 15, '(나) 약한 빛을 받는 잎', 12.5, BLUE, weight=700) + s1 + s2
    b += T(290, p1 + 4, '울타리 조직', 11.5, INK, 'end') + line(293, p1, 303, p1, GRAY, 1) + T(290, q1 + 4, '해면 조직', 11.5, INK, 'end') + line(293, q1, 303, q1, GRAY, 1)
    b += T(510, p2 + 4, '울타리 조직', 11.5, INK, 'end') + line(513, p2, 523, p2, GRAY, 1) + T(510, q2 + 4, '해면 조직', 11.5, INK, 'end') + line(513, q2, 523, q2, GRAY, 1)
    b += T(355, 142, '두껍고 좁다', 12, INK, weight=700) + T(575, 142, '얇고 넓다', 12, INK, weight=700)
    return svg(680, 150, b)


def _daylen(day, lat=37.5):
    """위도 lat에서 1월 1일부터 day일째의 낮 길이(시간)"""
    dec = math.radians(-23.44 * math.cos(2 * math.pi * (day + 9) / 365.25))
    p = math.radians(lat)
    c = (math.sin(math.radians(-0.833)) - math.sin(p) * math.sin(dec)) / (math.cos(p) * math.cos(dec))
    return 2 * math.degrees(math.acos(c)) / 15


def fig_day():
    """(가) 일조 시간과 번식 (나) 빛의 파장과 해조류"""
    g = Graph(340, 178, (0, 13.9), (8, 16.4), '월', '낮의 길이(시간)', L=30, R=18, Tm=24, B=24)
    g.plot([(1 + m / 30.44, _daylen(m)) for m in range(0, 366, 3)], '#e08a1a', 2.8)
    for m in (3, 6, 9, 12):
        g.xtick(m)
    for y in (10, 12, 14, 16):
        g.ytick(y)
    b = rect(g.X(3.9), g.Y(16), g.X(6.7) - g.X(3.9), g.Y(8) - g.Y(16), '#e9f5e4', 'none', 0, 0) + rect(g.X(9.2), g.Y(16), g.X(12) - g.X(9.2), g.Y(8) - g.Y(16), '#fbeedd', 'none', 0, 0) + g.render()
    b += T(g.X(5.3), g.Y(10.6), '길어질 때', 11.5, PROD, weight=700) + T(g.X(5.3), g.Y(9.75), '붓꽃,', 11.5, INK) + T(g.X(5.3), g.Y(8.9), '꾀꼬리', 11.5, INK)
    b += T(g.X(10.6), g.Y(15.2), '짧아질 때', 11.5, '#b3590f', weight=700) + T(g.X(10.6), g.Y(14.35), '국화,', 11.5, INK) + T(g.X(10.6), g.Y(13.5), '노루', 11.5, INK)
    X, W = 372, 300
    s = ''.join(rect(X, 34 + 24 * k, W, 24.5, c, 'none', 0, 0) for k, c in enumerate(('#dcedf9', '#c5ddf2', '#a9cbe8', '#8cb7dc', '#6f9fcc')))
    s += path(f'M{X + W},36 L{X + W},154 L{X + 96},154Z', '#ddcba9', '#a88a5c', 1.2) + waves(X, X + W - 8, 34, '#3f83c4', 1.4)
    s += arrow(X + 24, 20, X + 24, 62, '#d9534f', 4, 11) + arrow(X + 62, 20, X + 62, 140, '#3d63b8', 4, 11) + T(X + 24, 14, '적색광', 11, '#c0453b', weight=700) + T(X + 62, 14, '청색광', 11, '#3d63b8', weight=700)

    def on(y):
        return X + W - (y - 36) * 204 / 118

    for y, c, n in ((56, '#4f9a55', '녹조류(파래)'), (92, '#a07a2e', '갈조류(미역)'), (130, '#c0486a', '홍조류(김)')):
        x = on(y)
        s += ''.join(path(f'M{x + u},{y + 1 - u * 0.58:.1f} q{q},-7 0,-13 q{-q},-6 {q * 0.5},-11', 'none', c, 2.8) for u, q in ((-7, -4), (0, 4), (7, -4)))
        s += T(x - 16, y - 8, n, 11.5, INK, 'end', 700)
    b += s + rect(X, 34, W, 120, 'none', CARD_L, 2, 1)
    return svg(680, 180, b + T(X + W / 2, 172, '청색광은 적색광보다 깊은 곳까지 도달한다', 11.5, MUTED))


# ── 2절 온도, 물, 토양, 공기 ──────────────────────────────
def _cube(x, y, n, u, f, c):
    """한 변에 작은 정육면체가 n개인 정육면체. (x, y) = 앞면의 왼쪽 아래"""
    a, k = n * u, 0.42
    b = rect(x, y - a, a, a, f, c, 0, 1.3) + poly([(x, y - a), (x + a * k, y - a - a * k), (x + a + a * k, y - a - a * k), (x + a, y - a)], mix(f, '#ffffff', 0.45), c, 1.3) + poly([(x + a, y), (x + a + a * k, y - a * k), (x + a + a * k, y - a - a * k), (x + a, y - a)], mix(f, c, 0.22), c, 1.3)
    for i in range(1, n):
        q = i * u
        b += line(x + q, y, x + q, y - a, c, 0.9) + line(x, y - q, x + a, y - q, c, 0.9) + line(x + q, y - a, x + q + a * k, y - a - a * k, c, 0.9) + line(x + q * k, y - a - q * k, x + a + q * k, y - a - q * k, c, 0.9)
        b += line(x + a + q * k, y - q * k, x + a + q * k, y - a - q * k, c, 0.9) + line(x + a, y - q, x + a + a * k, y - q - a * k, c, 0.9)
    return b


def fig_fox():
    """온도와 여우의 생김새, 몸집과 표면적"""
    b = ''
    for k, (t, u, s, e, f, d, w, bg, gd, n) in enumerate((('더운 곳의 사막여우', '몸집이 작고 귀가 크다', 1.0, 2.05, '#e6c08a', '#8a6230', '#fff8ea', '#fff3e4', '#ecd3a2', 5), ('추운 곳의 북극여우', '몸집이 크고 귀가 작다', 1.42, 0.6, '#f4f7fb', '#6d7f97', '#ffffff', '#e6f1fb', '#ffffff', 2))):
        x, w0 = k * 216, 200
        g = rect(x, 0, w0, 118, bg, 'none', 0, 0) + rect(x, 104, w0, 20, gd, 'none', 0, 0) + fox(x + 62, 112, s, e, f, d, w)
        g += ''.join(path(f'M{x + 122 + 13 * j + (20 if n < 5 else 0)},{76} q5,-6 0,-12 q-5,-6 0,-12', 'none', '#e0702a', 2.2) for j in range(n)) + T(x + 152, 97, '내보내는 열', 11.5, INK)
        b += clip(x + 0.6, 0.6, w0 - 1.2, 118, g, 8, CARD_L) + T(x + w0 / 2, 137, t, 12.5, INK, weight=700) + T(x + w0 / 2, 154, u, 11.8, INK)
    x = 432
    g = rect(x, 0, 248, 124, '#f7f8fb', 'none', 0, 0) + _cube(x + 32, 74, 1, 24, '#cfe0f4', '#3f74ae') + _cube(x + 142, 74, 2, 24, '#cfe0f4', '#3f74ae')
    g += T(x + 50, 94, '표면적 6, 부피 1', 11.3, INK) + T(x + 50, 111, '6 : 1', 12.5, INK, weight=700) + T(x + 178, 94, '표면적 24, 부피 8', 11.3, INK) + T(x + 178, 111, '3 : 1', 12.5, BLUE, weight=700)
    b += clip(x + 0.6, 0.6, 246.8, 118, g, 8, CARD_L) + T(x + 124, 137, '몸집과 표면적', 12.5, INK, weight=700) + T(x + 124, 154, '몸집이 크면 부피에 비해 표면적이 작다', 11.8, INK)
    return svg(680, 160, b)


def _cards(items, h=92, w=158, gap=16):
    """그림 카드 여러 개: (그리는 함수, 바탕색, 제목, 설명 1, 설명 2)"""
    b = ''
    for k, (f, bg, t, u, v) in enumerate(items):
        x = k * (w + gap)
        b += clip(x + 0.6, 0.6, w - 1.2, h, rect(x, 0, w, h + 2, bg, 'none', 0, 0) + f(x + w / 2), 8, CARD_L)
        b += T(x + w / 2, h + 19, t, 12.5, INK, weight=700) + T(x + w / 2, h + 36, u, 11.5, MUTED) + T(x + w / 2, h + 51, v, 11.5, MUTED)
    return svg(680, h + 56, b)


def _hiber(cx):
    b = rect(cx - 80, 34, 160, 62, SOIL, 'none', 0, 0) + rect(cx - 80, 30, 160, 7, '#ffffff', '#c3d3e4', 0, 0.8) + ellipse(cx, 66, 34, 18, '#8a6a42', '#6b4f2e', 1) + frog(cx, 80, 0.95)
    return b + ''.join(circle(cx + u, v, 1.8, '#ffffff', '#a9c3de', 0.6) for u, v in ((-60, 12), (-34, 20), (-10, 8), (20, 18), (44, 9), (64, 21))) + T(cx + 40, 56, 'z z', 11, '#ffffff', weight=700)


def _autumn(cx):
    b = rect(cx - 80, 78, 160, 20, '#dccba0', 'none', 0, 0) + broadleaf(cx - 18, 82, 70, '#f0b93a', '#a8701c')
    return b + ''.join(fallen(cx + u, v, 0.55, c, r) for u, v, c, r in ((22, 34, '#f0b93a', 30), (36, 56, '#e08a3a', -20), (18, 72, '#f0b93a', 60), (-46, 84, '#e08a3a', 5), (4, 87, '#f0b93a', -8), (44, 85, '#d9713a', 12)))


def _migrate(cx):
    b = sun(cx + 56, 20, 9) + ''.join(bird(cx + u, v, 0.8) for u, v in ((-40, 30), (-24, 38), (-8, 46), (-54, 40), (-68, 50)))
    return b + arrow(cx + 6, 52, cx + 50, 66, INK, 2, 8) + T(cx - 34, 74, '겨울', 11.5, BLUE, weight=700) + T(cx + 45, 84, '따뜻한 남쪽', 11.3, '#b3590f', weight=700)


def _fur(cx):
    b = rect(cx - 80, 76, 160, 20, '#ffffff', 'none', 0, 0)
    for u in (-26, 0, 26):
        b += line(cx + u, 80, cx + u, 44, '#7a9a5a', 2.4) + ''.join(path(f'M{cx + u},{v} q{q},-6 {q * 1.7:.1f},-8 q{-q * 0.2:.1f},7 {-q * 1.7:.1f},8Z', '#a9c088', '#5f7a42', 0.8) for v, q in ((76, -7), (72, 7), (62, -6), (57, 6)))
        b += circle(cx + u, 38, 9, '#c98ab8', '#7a3f6a', 1) + ''.join(line(cx + u + 8 * math.cos(a), 38 + 8 * math.sin(a), cx + u + 14 * math.cos(a), 38 + 14 * math.sin(a), '#8a94a6', 0.9) for a in [k * math.pi / 8 for k in range(16)])
        b += ''.join(line(cx + u + sx * 1.4, v, cx + u + sx * 6, v - 2, '#8a94a6', 0.8) for v in range(48, 78, 5) for sx in (-1, 1))
    return b


def fig_temp():
    """온도의 영향을 받는 생물"""
    return _cards(((_hiber, '#dbe6f1', '개구리의 겨울잠', '온도가 낮아지면', '땅속에서 겨울잠을 잔다'), (_autumn, '#fdf5e3', '나무의 단풍과 낙엽', '온도가 낮아지면', '잎의 색이 변하고 떨어진다'), (_migrate, SKY, '철새의 이동', '계절에 따라 알맞은', '온도를 찾아 옮겨 간다'), (_fur, '#e6f1fb', '추운 곳의 털송이풀', '잎과 꽃에 털이 많아', '열을 적게 잃는다')))


def _w_cactus(cx):
    return sun(cx + 54, 20, 9) + rect(cx - 80, 78, 160, 20, '#ecd3a2', 'none', 0, 0) + cactus(cx - 14, 82, 1.15) + cactus(cx + 44, 86, 0.62)


def _w_lily(cx):
    b = rect(cx - 80, 40, 160, 60, '#a9d4f2', 'none', 0, 0) + waves(cx - 80, cx + 80, 40, '#3f83c4', 1.3) + lily(cx - 36, 40, 1.05, 44) + circle(cx + 34, 64, 21, '#e6f3dd', '#4f8f45', 1.5) + ''.join(circle(cx + 34 + 11 * math.cos(a), 64 + 11 * math.sin(a), 4.4, '#ffffff', '#6a9e57', 1) for a in [k * math.pi / 3 for k in range(6)]) + circle(cx + 34, 64, 3.4, '#ffffff', '#6a9e57', 1)
    return b + line(cx - 35, 64, cx + 13, 62, GRAY, 1) + T(cx + 34, 34, '줄기의 단면', 10.5, INK)


def _w_lizard(cx):
    return rect(cx - 80, 70, 160, 30, '#ecd3a2', 'none', 0, 0) + ellipse(cx, 76, 60, 9, '#d3b27c', 'none', 0) + lizard(cx + 6, 76, 1.18)


def _w_egg(cx):
    b = path(f'M{cx - 56},70 C{cx - 50},92 {cx + 50},92 {cx + 56},70 C{cx + 30},80 {cx - 30},80 {cx - 56},70Z', '#b98f4a', '#7a5a24', 1.2)
    e = ''.join(group(path('M0,-19 C9,-19 13,-6 13,2 C13,10 7,15 0,15 C-7,15 -13,10 -13,2 C-13,-6 -9,-19 0,-19Z', '#fdf3e2', '#a88a5c', 1.2), cx + u, 60, 1, r) for u, r in ((-26, -10), (0, 3), (26, 12)))
    return e + b + ''.join(line(cx + u, 74, cx + u + q, 88, '#7a5a24', 1) for u, q in ((-44, 14), (-28, 20), (-8, -16), (10, 18), (30, -18), (44, -12)))


def fig_water():
    """물에 적응한 생물"""
    return _cards(((_w_cactus, '#fff3e4', '선인장', '잎이 가시로 변해 물을', '적게 잃고, 줄기에 저장한다'), (_w_lily, SKY, '수련', '줄기에 공기가 지나는', '통로가 있어 물에서 산다'), (_w_lizard, '#fff3e4', '도마뱀', '비늘이 몸 표면을 덮어', '물의 손실을 막는다'), (_w_egg, '#eef6ea', '새의 알', '단단한 껍데기가 있어', '알 속의 물을 지킨다')))


def fig_soil_air():
    """토양과 공기의 영향"""
    g = rect(0, 0, 332, 24, SKY, 'none', 0, 0) + rect(0, 24, 332, 44, '#c9a271', 'none', 0, 0) + rect(0, 66, 332, 60, '#94704a', 'none', 0, 0) + path('M0,24 H332', 'none', '#6aa84f', 3)
    g += tall_grass(30, 24, 0.7) + tall_grass(230, 24, 0.7) + path('M30,24 q-2,14 -10,24 M30,24 q4,16 12,22 M30,24 v30', 'none', '#f3e6cf', 1.4)
    g += path('M70,24 C74,44 92,50 112,48 C130,46 138,56 150,58', 'none', '#7a5a34', 9) + path('M70,24 C74,44 92,50 112,48 C130,46 138,56 150,58', 'none', '#a98256', 6) + worm(136, 54, 0.8)
    g += germs(206, 46, 0.95, c='#4f8fc4') + germs(120, 98, 0.95, c='#9a5fae', seed=5) + germs(44, 92, 0.85, c='#9a5fae', seed=8)
    g += T(226, 44, '산소가 많은 곳:', 11.3, INK, 'start', 700) + T(226, 59, '산소를 쓰는 세균', 11.3, INK, 'start') + T(146, 94, '산소가 적은 깊은 곳:', 11.3, '#ffffff', 'start', 700) + T(146, 109, '산소 없이도 사는 세균', 11.3, '#ffffff', 'start')
    b = clip(0.6, 0.6, 330.8, 118, g, 8, CARD_L)
    m = rect(348, 0, 332, 124, SKY, 'none', 0, 0) + path('M348,124 V104 L396,96 L452,30 L470,20 L486,34 L540,96 L680,104 V124Z', '#9fae98', '#5e6f58', 1.2) + path('M452,30 L470,20 L486,34 L478,40 L470,34 L462,42Z', '#ffffff', '#9fb0cc', 0.8)
    m += person(498, 58, 24) + person(566, 102, 24)
    for cx, cy, n, sd in ((394, 60, 11, 3), (636, 60, 6, 9)):
        rnd = random.Random(sd)
        P = []
        while len(P) < n:
            p, q = rnd.uniform(-20, 20), rnd.uniform(-20, 20)
            if math.hypot(p, q) < 20 and all(math.hypot(p - u, q - v) > 9.2 for u, v in P):
                P.append((p, q))
        m += circle(cx, cy, 28, '#fff6f2', '#c0705e', 1.4) + ''.join(group(red_cell(0, 0, 4.6), cx + p, cy + q) for p, q in P)
    m += line(423, 56, 490, 47, GRAY, 1, '3 3') + line(576, 88, 612, 74, GRAY, 1, '3 3') + T(394, 22, '적혈구가 많다', 11.3, INK, weight=700) + T(636, 22, '적혈구가 적다', 11.3, INK, weight=700) + T(504, 24, '산소가 적은', 11.3, INK, 'start', 700) + T(504, 39, '높은 산', 11.3, INK, 'start', 700) + T(566, 115, '산소가 많은 평지', 11.3, INK, weight=700)
    b += clip(348.6, 0.6, 330.8, 118, m, 8, CARD_L)
    return svg(680, 140, b + T(166, 137, '토양 속 공기의 양과 세균의 분포', 12.5, INK, weight=700) + T(514, 137, '공기 중 산소의 양과 적혈구 수', 12.5, INK, weight=700))


# ── 3절 ───────────────────────────────────────────────────
def _e_forest(cx):
    b = rect(cx - 80, 80, 160, 18, '#a9cf8f', 'none', 0, 0) + ''.join(broadleaf(cx + u, 84, h) for u, h in ((-58, 60), (-20, 70), (20, 64), (58, 60)))
    return b + thermometer(cx, 82, 32, 0.32, BLUE, 6) + ''.join(drop(cx + u, v, 0.42) for u, v in ((-38, 18), (0, 10), (38, 16)))


def _e_worm(cx):
    b = rect(cx - 80, 20, 160, 80, SOIL, 'none', 0, 0) + line(cx - 80, 20, cx + 80, 20, '#6aa84f', 3)
    for q in (f'M{cx - 50},20 C{cx - 46},46 {cx - 20},44 {cx - 10},60 C{cx - 4},72 {cx - 26},80 {cx - 40},84', f'M{cx + 40},20 C{cx + 36},40 {cx + 56},50 {cx + 44},66 C{cx + 36},78 {cx + 20},76 {cx + 8},86'):
        b += path(q, 'none', '#7a5a34', 11) + path(q, 'none', '#e9f2fb', 7.6)
    return b + worm(cx - 14, 62, 0.8) + worm(cx + 44, 60, 0.72) + arrow(cx - 50, 6, cx - 48, 32, '#5d9fd6', 2.2, 8) + arrow(cx + 40, 6, cx + 39, 32, '#5d9fd6', 2.2, 8)


def _e_decay(cx):
    b = rect(cx - 80, 58, 160, 40, '#8f6a42', 'none', 0, 0) + mushroom(cx - 40, 58, 1.0) + mushroom(cx - 18, 58, 0.7)
    b += ''.join(fallen(cx + u, v, 0.8, c, r) for u, v, c, r in ((10, 55, '#d99a3a', 10), (34, 53, '#c97a3a', -16), (56, 56, '#d99a3a', 22))) + germs(cx + 26, 76, 0.9) + ''.join(arrow(cx + u, 70, cx + u, 90, '#f6e2b4', 1.8, 6) for u in (-44, -14, 56))
    return b


def _e_oxygen(cx):
    b = rect(cx - 80, 46, 160, 56, '#a9d4f2', 'none', 0, 0) + waves(cx - 80, cx + 80, 46, '#3f83c4', 1.3) + rect(cx - 80, 46, 34, 56, '#a9cf8f', 'none', 0, 0) + broadleaf(cx - 60, 50, 42)
    rnd = random.Random(3)
    b += ''.join(circle(cx + rnd.uniform(-30, 70), 60 + rnd.uniform(0, 26), rnd.uniform(1.5, 2.6), '#4f9a55', '#2f6b35', 0.5) for _ in range(24)) + sun(cx + 60, 16, 8)
    return b + ''.join(arrow(cx + u, 48, cx + u, 26, '#cf4b3f', 2.2, 8) for u in (-12, 14, 38)) + T(cx + 13, 18, '산소', 11.5, '#cf4b3f', weight=700)


def fig_effect():
    """생물이 환경에 주는 영향"""
    return _cards(((_e_forest, SKY, '숲', '그늘과 증산 작용으로', '서늘하고 습하게 한다'), (_e_worm, SKY, '지렁이', '흙 속에 길을 내어', '공기가 잘 통하게 한다'), (_e_decay, '#f6f3ea', '버섯과 세균', '낙엽과 사체를 분해해', '흙을 기름지게 한다'), (_e_oxygen, SKY, '식물과 조류', '광합성을 하여 공기 중의', '산소를 늘린다')))


def _flower(x, y, s=1.0, c='#f29ab8'):
    b = line(0, 0, 0, -34, '#4f8f45', 2.2) + path('M0,-10 q12,-8 16,0 q-8,6 -16,0Z', '#79bd6d', '#36883f', 0.9)
    return group(b + ''.join(group(ellipse(0, -9, 5, 8, c, mix(c, '#5a1030', 0.5), 0.9), 0, -40, 1, a) for a in range(0, 360, 60)) + circle(0, -40, 5, '#f6c844', '#a8821a', 0.9), x, y, s)


def _bee(x, y, s=1.0):
    b = ellipse(-3, -7, 7, 4.4, '#eef5fd', '#8fa3bf', 0.8, -24) + ellipse(4, -7, 6, 4, '#eef5fd', '#8fa3bf', 0.8, 18) + ellipse(0, 0, 9.4, 6, '#f6c844', '#6b4a14', 1) + path('M-3,-5.6 V5.6 M1.6,-5.8 V5.8', 'none', '#3a2a12', 2.2) + circle(8, -1, 3.4, '#4a3a1c', 'none', 0)
    return group(b, x, y, s)


def fig_biotic():
    """생물 사이의 관계"""
    def eat(cx):
        return rect(cx - 110, 82, 220, 20, '#cfe6b8', 'none', 0, 0) + frog(cx - 44, 88, 1.35) + grasshopper(cx + 46, 88, 1.1, left=True) + arrow(cx + 18, 50, cx - 14, 50, CONS, 2.6, 10) + T(cx + 2, 40, '먹힌다', 11.5, CONS, weight=700) + tall_grass(cx + 92, 88, 1.1)

    def rival(cx):
        b = rect(cx - 110, 74, 220, 30, SOIL, 'none', 0, 0) + sun(cx + 88, 18, 9)
        for u, h, c in ((-70, 36, '#8fae3f'), (-46, 38, '#8fae3f'), (-22, 35, '#8fae3f'), (18, 50, '#3f7a4a'), (42, 52, '#3f7a4a'), (66, 48, '#3f7a4a')):
            b += ''.join(path(f'M{cx + u},76 q{q},{-h * 0.5:.0f} {q * 2.4:.1f},{-h}', 'none', c, 2.2) for q in (-3, 0.6, 3.4)) + ''.join(path(f'M{cx + u},76 q{q},8 {q * 1.6:.1f},14', 'none', '#f3e6cf', 1.2) for q in (-3, 3))
        return b + T(cx - 46, 28, '벼', 12, '#5d7a1c', weight=700) + T(cx + 34, 17, '잡초', 12, '#2c5f38', weight=700)

    def help_(cx):
        return rect(cx - 110, 84, 220, 20, '#cfe6b8', 'none', 0, 0) + _flower(cx - 40, 88, 1.2) + _flower(cx + 58, 90, 0.95, '#b9a1e6') + _bee(cx + 8, 40, 1.3) + path(f'M{cx + 22},38 q18,-14 32,4', 'none', '#8a94a6', 1.2, '3 3')
    return _cards(((eat, '#f2f8ee', '먹고 먹히는 관계', '개구리가 늘어나면', '메뚜기의 수가 줄어든다'), (rival, SKY, '경쟁하는 관계', '잡초가 자라면 빛과 양분이', '줄어 벼가 잘 자라지 못한다'), (help_, '#fdf4f7', '서로 돕는 관계', '벌은 꿀을 얻고, 꽃은', '꽃가루를 옮길 수 있다')), 92, 216, 16)


# ── 예제, 마무리 문제 ─────────────────────────────────────
def fig_ex_leaf():
    """한 나무의 두 잎"""
    s1, p1, q1, e1 = leaf_sec(18, 22, 100, 2, 24, 34, True)
    s2, p2, q2, e2 = leaf_sec(160, 22, 100, 1, 16, 23, True)
    b = s1 + s2 + T(68, 14, '(가)', 12.5, INK, weight=700) + T(210, 14, '(나)', 12.5, INK, weight=700) + T(139, 140, 'A', 13, INK, weight=700)
    b += line(134, 130, 112, p1, GRAY, 1) + line(144, 130, 166, p2, GRAY, 1)
    return svg(278, 146, b)


def fig_ex_fox():
    """생김새가 다른 두 여우"""
    b = fox(66, 112, 1.42, 0.6, '#f4f6f9', INK, '#ffffff') + fox(206, 112, 1.0, 2.05, '#dde2ea', INK, '#ffffff') + line(10, 113, 268, 113, GRAY, 1.2)
    return svg(278, 136, b + T(66, 131, 'A', 13, INK, weight=700) + T(206, 131, 'B', 13, INK, weight=700))


def fig_q_rel():
    """생태계 구성 요소 사이의 관계 ㉠~㉢"""
    b = rect(1, 34, 92, 56, '#ffffff', INK, 8, 1.4) + T(47, 67, '비생물요소', 12.5, INK, weight=700) + rect(163, 4, 114, 116, '#ffffff', INK, 8, 1.4) + T(220, 22, '생물요소', 12.5, INK, weight=700)
    b += rect(186, 32, 68, 24, '#f1f3f7', INK, 5, 1.2) + T(220, 48, '개체군 A', 11.5, INK) + rect(186, 88, 68, 24, '#f1f3f7', INK, 5, 1.2) + T(220, 104, '개체군 B', 11.5, INK)
    b += arrow(98, 50, 158, 50, INK, 1.8, 8) + arrow(158, 76, 98, 76, INK, 1.8, 8) + T(128, 42, '㉠', 13, INK, weight=700) + T(128, 94, '㉡', 13, INK, weight=700)
    b += arrow(212, 72, 212, 58, INK, 1.8, 7) + line(212, 72, 212, 80, INK, 1.8) + arrow(226, 72, 226, 86, INK, 1.8, 7) + line(226, 64, 226, 74, INK, 1.8) + T(243, 77, '㉢', 13, INK, weight=700)
    return svg(278, 124, b)


def fig_q_day():
    """낮의 길이와 두 식물이 꽃을 피우는 시기"""
    g = Graph(278, 164, (0, 13.9), (8, 16.6), '월', '낮의 길이(시간)', L=32, R=16, Tm=22, B=24)
    g.plot([(1 + m / 30.44, _daylen(m)) for m in range(0, 366, 3)], INK, 2.2)
    for m in (3, 6, 9, 12):
        g.xtick(m)
    for y in (10, 12, 14, 16):
        g.ytick(y)
    b = ''.join(rect(g.X(a), g.Y(9.2), g.X(z) - g.X(a), 15, f, INK, 2, 1) + T(g.X((a + z) / 2), g.Y(9.2) + 12, n, 12, INK, weight=700) for a, z, n, f in ((4.8, 6.6, 'A', '#ffffff'), (9.4, 11.4, 'B', '#d3d8e2')))
    return svg(278, 166, g.render() + b)


def fig_q_sea():
    """바다의 깊이에 따른 빛의 세기와 해조류의 분포"""
    L, y0, y1 = 40, 30, 150
    b = arrow(L, y0, 168, y0, INK, 1.3, 8) + arrow(L, y0, L, y1 + 8, INK, 1.3, 8) + T(104, 14, '빛의 세기', 11.5, INK) + T(L - 6, y1 + 4, '깊이', 11.5, INK, 'end') + T(L - 5, y0 + 4, '0', 11, INK, 'end')
    f = lambda k: ' L'.join(f'{L + 112 * math.exp(-k * t):.1f},{y0 + 112 * t:.1f}' for t in [i / 30 for i in range(31)])
    b += path('M' + f(6), 'none', INK, 2, '5 3') + path('M' + f(1.5), 'none', INK, 2.2) + T(66, 70, '적색광', 11.5, INK, 'start') + T(100, 98, '청색광', 11.5, INK, 'start')
    b += rect(190, y0, 82, 116, 'none', INK, 0, 1.2) + ''.join(rect(190, y0 + v, 82, h, c, INK, 0, 1) + T(231, y0 + v + h / 2 + 4, n, 11.5, INK, weight=700) for v, h, n, c in ((0, 32, '녹조류', '#ffffff'), (32, 38, '갈조류', '#eef0f4'), (70, 46, '홍조류', '#d9dee7')))
    return svg(278, 164, b + T(231, 14, '해조류의 분포', 11.5, INK))


def fig_q_worm():
    """지렁이를 넣은 화분과 넣지 않은 화분"""
    b = ''
    for cx, n, h, sec, cm in ((70, '(가)', 46, 12, 24), (208, '(나)', 32, 35, 17)):
        b += path(f'M{cx - 40},62 L{cx - 30},118 H{cx + 30} L{cx + 40},62Z', '#dfe3ea', INK, 1.4) + rect(cx - 44, 56, 88, 8, '#ffffff', INK, 1.5, 1.3)
        b += line(cx, 57, cx, 57 - h, INK, 1.8) + ''.join(path(f'M{cx},{57 - h * q:.1f} q{sx * 7},-7 {sx * 15},-3 q{-sx * 6},7 {-sx * 15},3Z', '#ffffff', INK, 1.1) for q, sx in ((0.3, 1), (0.55, -1), (0.8, 1), (0.98, -1)))
        if n == '(가)':
            b += path(f'M{cx - 22},66 C{cx - 18},84 {cx + 4},80 {cx + 8},94 C{cx + 10},104 {cx - 6},108 {cx - 16},110', 'none', INK, 8) + path(f'M{cx - 22},66 C{cx - 18},84 {cx + 4},80 {cx + 8},94 C{cx + 10},104 {cx - 6},108 {cx - 16},110', 'none', '#ffffff', 5.6) + worm(cx + 14, 84, 0.62, '#aab0bc')
        b += T(cx, 134, n, 12, INK, weight=700) + T(cx, 151, f'물이 스며든 시간 {sec}초', 11, INK) + T(cx, 166, f'식물의 키 {cm} cm', 11, INK)
    return svg(278, 172, b)
