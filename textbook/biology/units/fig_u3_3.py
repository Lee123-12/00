"""Ⅲ-3 생물의 진화: 그림

색 약속: 대립유전자는 구슬 하나로 나타내고, 그 대립유전자가 나타내는 몸 색으로 칠한다.
대립유전자 A(갈색, 우성) ALC['A'] 갈색, a(초록) ALC['a'] 연두, 세 번째 대립유전자 ALC['y'] 노랑(유전적 부동 그림).
딱정벌레 몸 색도 같은 색을 쓴다. 상동 기관의 뼈: 위팔뼈 HUM 파랑, 아래팔뼈 FORE 주황, 손목·손가락뼈 HAND 초록.
기린 GIR 노랑·갈색 무늬, 핀치 FINCH 회갈색, 부리 BEAK 미색, 잎 LEAF 초록, 줄기 TRUNK 갈색.
그림 도구: _marble(구슬 = 대립유전자 하나), _pop(개체군 원 안에 구슬 채우기), _beetle(위에서 본 딱정벌레),
_finch(옆에서 본 핀치, 부리 모양 bk), _giraffe(목 길이 neck), _tree, _limb(뼈 모식도), _stone(바둑돌).
"""
import math
import random

from draw import *  # noqa: F401,F403
from units.fig_u1_2 import _lw
from units.fig_u3_1 import THEME

ALC = {'A': ('#b98250', '#6e4a25'), 'a': ('#94cf72', '#3f7a2a'), 'y': ('#f4cf55', '#a8841a')}
FINCH = ('#7a6b5c', '#3f362d')
FINCH_W = ('#a39a6e', '#5f5a3e')       # 휘파람새핀치(올리브색)
BEAK = ('#e6d3a3', '#7d6a45')
GIR = ('#f2c66e', '#9a6a2a')
GIR_SPOT = '#b9772f'
LEAF = ('#a6d68e', '#4f8f45')
TRUNK = ('#b48a5f', '#7a5a3a')
HUM = ('#cfe0fb', '#3a5ba8')
FORE = ('#fde3c8', '#c46a1c')
HAND = ('#d9f0cf', '#4f8a3a')
PANEL = '#f5f7fa'
SOIL = ('#e9dcc6', '#b39a74')


def _it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


# ── 개념 지도 ────────────────────────────────────────────
CMAP = [
    ('진화의 원리', [['과잉 생산', '변이'], ['생존 경쟁', '자연 선택']]),
    ('개체군의 진화', [['유전자풀', '대립유전자 빈도'], ['돌연변이', '유전적 부동', '유전자 흐름']]),
    ('진화 연구 사례', [['화석', '비교 해부학'], ['DNA·단백질', '관찰과 실험']]),
]


def concept_map():
    b = ''
    for k, (title, rows) in enumerate(CMAP):
        x, w = k * 224, 202
        b += rect(x, 0, w, 100, '#fff', THEME[1], 8, 1.4)
        b += path(f'M{x},26 L{x},8 Q{x},0 {x + 8},0 L{x + w - 8},0 Q{x + w},0 {x + w},8 L{x + w},26Z', THEME[0], THEME[1], 1.4)
        b += T(x + w / 2, 18, title, 12, THEME[1], weight=700)
        for j, items in enumerate(rows):
            y = 36 + j * 32
            widths = [_lw(s, 9.5) + 12 for s in items]
            cx = x + (w - sum(widths) - 4 * (len(items) - 1)) / 2
            for s, cw in zip(items, widths):
                b += rect(f'{cx:.1f}', y, f'{cw:.1f}', 22, THEME[0], THEME[1], 11, 0.9) + T(cx + cw / 2, y + 15, s, 9.5, INK)
                cx += cw + 4
        if k < 2:
            b += arrow(x + w + 2, 50, x + 222, 50, THEME[1], 2, 8)
    b += T(650, 113, '진화로 생겨난 생물의 다양성은 Ⅲ-4·Ⅲ-5에서 분류 체계로 정리한다.', 8.5, MUTED, 'end')
    return svg(650, 117, b)


# ── 그림 1: 갈라파고스 핀치의 부리와 먹이 ─────────────────────
def _finch(x, y, s=1.0, bk=(14, 12, 1.5, 0), c=FINCH):
    """옆에서 본 핀치(오른쪽을 봄). bk = (부리 밑 높이, 길이, 끝이 내려가는 정도, 휘는 정도). (x, y) = 몸 가운데"""
    h, L, td, cv = bk
    b = poly([(-18, -2), (-36, 5), (-35, 12), (-16, 7)], c[0], c[1], 1.0)                     # 꼬리
    b += line(-3, 13, -5, 25, '#6b5a48', 1.6) + line(5, 13, 6, 25, '#6b5a48', 1.6)              # 다리
    b += line(-9, 25, 0, 25, '#6b5a48', 1.4) + line(1, 25, 10, 25, '#6b5a48', 1.4)
    b += ellipse(0, 0, 21, 14, c[0], c[1], 1.2, -12)                                          # 몸통
    b += ellipse(-5, 1, 13, 7.5, mix(c[0], c[1], 0.35), c[1], 0.9, -14)                       # 날개
    hx, hy, hr = 15, -13, 11
    b += circle(hx, hy, hr, c[0], c[1], 1.2)                                                  # 머리
    bx, by = hx + hr - 3, hy + 1.5
    up, lo = by - h / 2, by + h / 2
    tip = (bx + L, by + td)
    b += path(f'M{bx:.1f},{up:.1f} Q{bx + L * 0.55:.1f},{up + cv:.1f} {tip[0]:.1f},{tip[1]:.1f} '
              f'Q{bx + L * 0.5:.1f},{lo + cv * 0.6:.1f} {bx:.1f},{lo:.1f}Z', BEAK[0], BEAK[1], 1.1)
    b += line(bx, by + h * 0.08, bx + L * 0.78, by + td * 0.8 + h * 0.05, BEAK[1], 0.8)           # 부리 사이 선
    b += circle(hx + 3, hy - 3, 2.3, '#fff', 'none', 0) + circle(hx + 3.6, hy - 3, 1.3, INK, 'none', 0)
    return group(b, x, y, s)


def _seed(x, y, rx, ry, rot=0, c=('#a77b4f', '#5e3d1d')):
    return ellipse(x, y, rx, ry, c[0], c[1], 1.0, rot) + ellipse(x - rx * 0.3, y - ry * 0.35, rx * 0.3, ry * 0.22, '#d9b88f', 'none', 0, rot)


def _cactus(x, y):
    b = ellipse(x, y + 8, 8, 13, '#86c06e', '#3f7a2a', 1.1)
    b += ''.join(circle(x + dx, y + dy, 0.8, '#3f7a2a', 'none', 0) for dx, dy in ((-3, 2), (3, 6), (-2, 12), (3, 15), (0, 20)))
    for a in range(0, 360, 60):
        t = math.radians(a)
        b += ellipse(x + 4.5 * math.cos(t), y - 7 + 4.5 * math.sin(t), 3.6, 2.2, '#ffd75e', '#c79a12', 0.7, a)
    return b + circle(x, y - 7, 2.4, '#f08a24', 'none', 0)


def _insect(x, y, s=1.0):
    b = ''.join(line(dx, 0, dx + sx * 4, 5, INK, 0.9) + line(dx, 0, dx - sx * 4, -5, INK, 0.9) for dx, sx in ((-2, 1), (1.5, -1), (4.5, 1)))
    b += ellipse(0, 0, 7, 3.4, '#5b4a3a', INK, 0.8) + circle(8, -0.5, 2.6, '#5b4a3a', INK, 0.8)
    b += path('M9.5,-2.5 Q12,-7 15,-7', 'none', INK, 0.8) + ellipse(-1, -3.5, 5, 2.2, '#d8e6f2', '#7f9cc4', 0.6, -15)
    return group(b, x, y, s)


FINCHES = [
    ('큰땅핀치', (21, 16, 2, -1), FINCH, '부리: 크고 두껍다', '먹이: 크고 단단한 씨'),
    ('작은땅핀치', (9, 9, 1, 0), FINCH, '부리: 작다', '먹이: 작은 씨'),
    ('선인장핀치', (8, 21, 4.5, 2.5), FINCH, '부리: 길고 뾰족하다', '먹이: 선인장 꽃과 열매'),
    ('휘파람새핀치', (5, 13, 1, 0), FINCH_W, '부리: 가늘고 뾰족하다', '먹이: 곤충'),
]


def fig_finch():
    b = ''
    for k, (name, bk, c, d1, d2) in enumerate(FINCHES):
        x0 = k * 164
        b += rect(x0, 0, 158, 152, PANEL, '#dfe4ec', 8, 1)
        b += _finch(x0 + 50, 58, 1.15, bk, c)
        fx = x0 + 120
        if k == 0:
            b += _seed(fx - 6, 66, 8.5, 6.5, -20) + _seed(fx + 10, 74, 7.5, 6, 25)
        elif k == 1:
            b += ''.join(_seed(fx + dx, 70 + dy, 3, 2.2, r) for dx, dy, r in ((-9, 0, 10), (-2, 5, -30), (5, -1, 40), (10, 6, 0), (1, -6, 70)))
        elif k == 2:
            b += _cactus(fx + 2, 58)
        else:
            b += _insect(fx - 4, 66, 1.2)
        b += T(x0 + 79, 112, name, 11.5, INK, weight=700)
        b += T(x0 + 79, 128, d1, 9.5, MUTED) + T(x0 + 79, 142, d2, 9.5, MUTED)
    return svg(650, 152, b)


# ── 그림 2: 기린의 목 길이와 자연 선택 ───────────────────────
def _giraffe(x, yg, neck, s=1.0, faded=False):
    """오른쪽을 보는 기린. (x, yg) = 몸통 가운데 아래 땅. neck = 목 길이(px)"""
    fill, stroke, spot = (('#e4e6ea', '#a6abb4', '#c9cdd4') if faded else (GIR[0], GIR[1], GIR_SPOT))
    yb = -30
    b = ''
    for lx, sh in ((-10, -1), (-6, 1), (7, -1), (11, 1)):
        b += line(lx, yb + 4, lx + sh, 0, stroke, 2.4)
    b += path(f'M-14,{yb - 4} Q-19,{yb + 2} -18,{yb + 10}', 'none', stroke, 1.2)               # 꼬리
    xt, yt = 12 + neck * 0.22, yb - 6 - neck
    b += poly([(6, yb - 6), (14, yb - 2), (xt + 3.5, yt + 3), (xt - 2.5, yt)], fill, stroke, 1.1)  # 목
    b += ellipse(0, yb, 15, 8.5, fill, stroke, 1.2)                                             # 몸통
    for dx, dy in ((-7, -2), (1, -4), (-2, 3), (7, 1)):
        b += rect(f'{dx - 2.2:.1f}', f'{yb + dy - 1.8:.1f}', 4.4, 3.6, spot, 'none', 1.2, 0)
    for t in (0.3, 0.6):
        sx, sy = 10 + (xt - 10) * t, yb - 4 + (yt - yb + 4) * t
        b += rect(f'{sx - 1.6:.1f}', f'{sy - 1.6:.1f}', 3.4, 3.2, spot, 'none', 1, 0)
    b += line(xt - 1, yt - 1, xt - 2, yt - 6, stroke, 1.3) + line(xt + 1.5, yt - 1, xt + 1, yt - 6, stroke, 1.3)
    b += ellipse(xt + 4, yt + 0.5, 6.5, 3.4, fill, stroke, 1.1, 18) + circle(xt + 2.5, yt - 0.5, 0.8, stroke, 'none', 0)
    return group(b, x, yg, s)


def _tree(x, yg, top, leaves):
    """나무: 줄기 + 잎 뭉치. leaves = [(dx, y, r)] (y는 그림 좌표)"""
    b = poly([(x - 3, yg), (x + 3, yg), (x + 2, top), (x - 2, top)], TRUNK[0], TRUNK[1], 1)
    for dx, y, r in leaves:
        b += circle(x + dx, y, r, LEAF[0], LEAF[1], 1)
    return b


GIR_PANELS = [
    ('① 과잉 생산과 변이', [(26, 16, False), (58, 40, False), (90, 26, False)], 'full',
     '목 길이가 서로 다른 기린이|많이 태어난다.'),
    ('② 생존 경쟁', [(26, 16, False), (58, 40, False), (90, 26, False)], 'high',
     '낮은 곳의 잎이 줄어 먹이를|두고 경쟁한다.'),
    ('③ 자연 선택', [(26, 16, True), (58, 40, False), (90, 26, True)], 'high',
     '목이 긴 기린이 더 많이|살아남아 자손을 남긴다.'),
    ('④ 유전과 진화', [(26, 40, False), (58, 46, False), (90, 34, False)], 'high',
     '여러 세대가 지나면 목이 긴|기린이 많은 집단이 된다.'),
]


def fig_giraffe():
    b = ''
    yg = 142
    for k, (title, gs, food, cap) in enumerate(GIR_PANELS):
        x0 = k * 166
        b += rect(x0, 0, 150, 190, PANEL, '#dfe4ec', 8, 1)
        b += T(x0 + 75, 18, title, 11, PURPLE, weight=700)
        b += line(x0 + 6, yg, x0 + 144, yg, '#b39a74', 1.2)
        high = [(-8, 44, 9), (4, 38, 10), (13, 48, 8), (-2, 56, 7)]
        low = [(-7, 82, 7), (6, 92, 7), (-4, 104, 6)]
        b += _tree(x0 + 128, yg, 46, high + (low if food == 'full' else []))
        if food != 'full':
            b += ''.join(line(x0 + 128 + dx, y, x0 + 128 + dx + 7, y - 3, TRUNK[1], 1.1) for dx, y in ((2, 88), (-9, 98)))
        for gx, neck, faded in gs:
            b += _giraffe(x0 + gx, yg, neck, 0.95, faded)
            if faded:
                yx = yg - 32 - neck * 0.5
                b += line(x0 + gx + 2, yx - 5, x0 + gx + 12, yx + 5, RED, 1.8) + line(x0 + gx + 12, yx - 5, x0 + gx + 2, yx + 5, RED, 1.8)
        for j, s in enumerate(cap.split('|')):
            b += T(x0 + 75, 162 + j * 14, s, 9.5, INK)
        if k < 3:
            b += arrow(x0 + 151, 95, x0 + 165, 95, GRAY, 1.8, 7)
    return svg(650, 192, b)


# ── 그림: 가뭄 전후 부리 크기 분포(모식도) ────────────────────
def _bell(x0, base, mu, sd, hmax, xs):
    pts = []
    for i in range(61):
        v = xs[0] + (xs[1] - xs[0]) * i / 60
        pts.append((x0 + (v - xs[0]) / (xs[1] - xs[0]) * xs[2], base - hmax * math.exp(-((v - mu) / sd) ** 2 / 2)))
    return pts


def fig_grant(q=False):
    """가뭄 전 집단과 가뭄 뒤 다음 세대의 부리 깊이 분포(모식도). q=True이면 문제용(이름 대신 (가), (나))."""
    x0, base, w = 34, 112, (210 if q else 250)
    b = line(x0, base, x0 + w, base, INK, 1.2) + line(x0, base, x0, 18, INK, 1.2)
    b += T(x0 + w, base + 16, '부리 깊이 →', 9.5, MUTED, 'end') + T(x0 - 6, 14, '개체 수', 9.5, MUTED, 'start')
    xs = (7.6, 11.4, w)
    before = _bell(x0, base, 9.2, 0.62, 78, xs)
    after = _bell(x0, base, 9.7, 0.6, 62, xs)
    b += path('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in before), 'none', GRAY, 2)
    b += path('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in after), 'none', ORANGE, 2.2)
    mb = x0 + (9.2 - xs[0]) / (xs[1] - xs[0]) * w
    ma = x0 + (9.7 - xs[0]) / (xs[1] - xs[0]) * w
    b += line(mb, base, mb, base - 78, GRAY, 1, '3 2') + line(ma, base, ma, base - 62, ORANGE, 1, '3 2')
    b += arrow(mb + 1, 26, ma - 1, 26, PURPLE, 1.6, 7)
    b += T((mb + ma) / 2, 20, '평균', 9, PURPLE, weight=700)
    if q:
        b += T(mb - 40, base - 62, '(가)', 10, GRAY, weight=700) + T(ma + 50, base - 42, '(나)', 10, ORANGE, weight=700)
    else:
        b += T(mb - 46, base - 76, '가뭄 전', 9.5, GRAY, 'end', 700) + T(mb - 46, base - 64, '집단', 9.5, GRAY, 'end', 700)
        b += T(ma + 58, base - 52, '가뭄 뒤', 9.5, ORANGE, 'start', 700) + T(ma + 58, base - 40, '다음 세대', 9.5, ORANGE, 'start', 700)
    return svg(x0 + w + 8, base + 22, b)


# ── 구슬(대립유전자)과 개체군 ────────────────────────────────
def _marble(x, y, k, r=5.5):
    c = ALC[k]
    return circle(x, y, r, c[0], c[1], 1.0) + circle(x - r * 0.32, y - r * 0.35, r * 0.28, '#ffffff', 'none', 0).replace('/>', ' opacity="0.55"/>')


def _slots(cx, cy, r, n, mr):
    """원 안에 구슬 n개를 놓을 자리(가운데에서 가까운 차례)."""
    d = 2 * mr + 1.6
    pts = []
    for j in range(-8, 9):
        for i in range(-8, 9):
            x = cx + i * d + (d / 2 if j % 2 else 0)
            y = cy + j * d * 0.87
            if math.hypot(x - cx, y - cy) <= r - mr - 2:
                pts.append((x, y))
    pts.sort(key=lambda p: (math.hypot(p[0] - cx, p[1] - cy), p[1], p[0]))
    return sorted(pts[:n], key=lambda p: (round(p[1]), p[0]))


def _pop(cx, cy, r, counts, mr=5.5, seed=1, fill='#ffffff', stroke='#9aa3b0', order=None):
    """개체군(원) 안에 구슬을 채운다. counts = {'A': 수, ...}"""
    ks = order or [k for k, n in counts.items() for _ in range(n)]
    if order is None:
        random.Random(seed).shuffle(ks)
    b = circle(cx, cy, r, fill, stroke, 1.3)
    for (x, y), k in zip(_slots(cx, cy, r, len(ks), mr), ks):
        b += _marble(x, y, k, mr)
    return b


def _beetle(x, y, k, s=1.0):
    """위에서 본 딱정벌레(머리가 위). k = 'A'(갈색) 또는 'a'(초록)"""
    c = ALC[k]
    b = ''
    for yy, a in ((-4, -25), (1, 0), (6, 25)):
        t = math.radians(a)
        b += line(-6, yy, -15 * math.cos(t), yy - 15 * math.sin(t) * -0.6 + 3, INK, 1.0)
        b += line(6, yy, 15 * math.cos(t), yy - 15 * math.sin(t) * -0.6 + 3, INK, 1.0)
    b += path('M-2,-14 Q-6,-20 -9,-21', 'none', INK, 0.9) + path('M2,-14 Q6,-20 9,-21', 'none', INK, 0.9)
    b += circle(0, -11.5, 4.2, mix(c[1], '#000000', 0.2), INK, 0.8)
    b += ellipse(0, 2, 8.5, 11, c[0], c[1], 1.2) + line(0, -8.5, 0, 13, c[1], 1.0)
    return group(b, x, y, s)


POOL_G = ['AA', 'Aa', 'aa', 'AA', 'aa', 'AA', 'Aa']


def fig_pool():
    b = rect(0, 0, 330, 168, PANEL, '#dfe4ec', 8, 1)
    b += T(12, 17, '개체군', 11, INK, 'start', 700) + T(56, 17, '(딱정벌레 7마리)', 9.5, MUTED, 'start')
    spots = [(48, 48), (124, 48), (200, 48), (276, 48), (86, 118), (162, 118), (238, 118)]
    for (x, y), g in zip(spots, POOL_G):
        b += _beetle(x, y, 'A' if 'A' in g else 'a', 1.1)
        b += _marble(x - 6.5, y + 23, g[0], 5) + _marble(x + 6.5, y + 23, g[1], 5)
        b += T(x, y + 42, _it(g), 10.5, INK, weight=700)
    b += arrow(338, 84, 392, 84, PURPLE, 2, 8)
    b += T(365, 66, '대립유전자를', 9, PURPLE, weight=700) + T(365, 77, '모두 모으면', 9, PURPLE, weight=700)
    # 유전자풀 주머니
    jx, jy = 462, 92
    b += path(f'M{jx - 44},{jy - 52} Q{jx - 58},{jy + 10} {jx - 46},{jy + 52} Q{jx},{jy + 70} {jx + 46},{jy + 52} '
              f'Q{jx + 58},{jy + 10} {jx + 44},{jy - 52}', '#fbf7ee', '#9a8a6e', 1.4)
    b += path(f'M{jx - 48},{jy - 52} Q{jx},{jy - 44} {jx + 48},{jy - 52}', 'none', '#9a8a6e', 2.2)
    b += T(jx, 18, '유전자풀', 11, INK, weight=700)
    order = ['A', 'a', 'A', 'A', 'a', 'A', 'a', 'A', 'a', 'A', 'a', 'A', 'A', 'a']
    k = 0
    for row, n in enumerate((4, 4, 4, 2)):
        for i in range(n):
            x = jx - (n - 1) * 8 + i * 16
            b += _marble(x, jy - 30 + row * 17, order[k], 6)
            k += 1
    b += T(jx, 166, '구슬 1개 = 대립유전자 1개', 9, MUTED)
    tx = 532
    b += _marble(tx + 6, 52, 'A', 6) + T(tx + 17, 56, f'{_it("A")}: 8개', 10.5, INK, 'start', 700)
    b += T(tx + 4, 74, f'빈도 = 8/14 = 4/7', 10, INK, 'start')
    b += _marble(tx + 6, 108, 'a', 6) + T(tx + 17, 112, f'{_it("a")}: 6개', 10.5, INK, 'start', 700)
    b += T(tx + 4, 130, f'빈도 = 6/14 = 3/7', 10, INK, 'start')
    return svg(650, 170, b)


# ── 그림: 돌연변이와 자연 선택 ───────────────────────────────
def _bird(x, y, s=1.0, c=('#8d96a3', '#4b5563')):
    """나는 새(오른쪽 아래를 봄)."""
    b = path('M-16,-6 Q-8,-14 0,-2 Q8,-14 16,-6 Q8,-6 2,2 Q0,5 -2,2 Q-8,-6 -16,-6Z', c[0], c[1], 1.0)
    b += circle(0, 3, 3.2, c[0], c[1], 0.9) + poly([(0, 6), (-1.6, 9.5), (1.6, 9.5)], '#e0a21a')
    return group(b, x, y, s)


def _flow_arrow(x1, x2, y, top, bottom='', color=PURPLE):
    b = arrow(x1, y, x2, y, color, 2, 8)
    for j, s in enumerate(top.split('|')):
        b += T((x1 + x2) / 2, y - 10 - (len(top.split('|')) - 1 - j) * 11, s, 9, color, weight=700)
    if bottom:
        b += T((x1 + x2) / 2, y + 16, bottom, 9, MUTED)
    return b


def fig_factors():
    b = ''
    R, MR, CY = 40, 7, 84
    # (가) 돌연변이
    x0 = 0
    b += rect(x0, 0, 318, 156, PANEL, '#dfe4ec', 8, 1)
    b += T(x0 + 12, 18, '(가) 돌연변이', 11, PURPLE, 'start', 700)
    b += T(x0 + 98, 18, '새로운 대립유전자가 생긴다.', 9.5, MUTED, 'start')
    b += _pop(x0 + 62, CY, R, {'A': 12}, MR)
    after = ['A'] * 11
    after.insert(7, 'a')
    b += _pop(x0 + 256, CY, R, {}, MR, order=after)
    sl = _slots(x0 + 256, CY, R, 12, MR)[7]
    b += circle(sl[0], sl[1], 10.5, 'none', RED, 1.4)
    b += _flow_arrow(x0 + 110, x0 + 208, CY, 'DNA 염기 서열이|바뀜')
    b += T(x0 + 62, 142, f'모두 {_it("A")}', 9.5, INK) + T(x0 + 256, 142, f'새 대립유전자 {_it("a")}가 생김', 9.5, RED, weight=700)
    # (나) 자연 선택
    x0 = 332
    b += rect(x0, 0, 318, 156, PANEL, '#dfe4ec', 8, 1)
    b += T(x0 + 12, 18, '(나) 자연 선택', 11, PURPLE, 'start', 700)
    b += T(x0 + 104, 18, '환경에 유리한 대립유전자가 늘어난다.', 9.5, MUTED, 'start')
    b += _pop(x0 + 62, CY, R, {'A': 6, 'a': 6}, MR, seed=3, fill=SOIL[0], stroke=SOIL[1])
    b += _bird(x0 + 106, 40, 0.9)
    b += _pop(x0 + 256, CY, R, {'A': 9, 'a': 3}, MR, seed=5, fill=SOIL[0], stroke=SOIL[1])
    b += _flow_arrow(x0 + 110, x0 + 208, CY, '갈색 땅에서 눈에 띄는|초록 개체가 잡아먹힘')
    b += T(x0 + 62, 142, f'{_it("A")}의 빈도 0.5', 9.5, INK) + T(x0 + 256, 142, f'{_it("A")}의 빈도 0.75', 9.5, INK, weight=700)
    b += T(x0 + 159, 112, '(바탕색 = 갈색 흙)', 8.5, MUTED)
    return svg(650, 158, b)


# ── 그림: 유전적 부동(병목 효과, 창시자 효과) ─────────────────
def _island(cx, cy, rx, ry):
    pts = []
    for i in range(40):
        a = 2 * math.pi * i / 40
        rr = 1 + 0.06 * math.sin(5 * a + 1) + 0.04 * math.sin(9 * a)
        pts.append((cx + rx * rr * math.cos(a), cy + ry * rr * math.sin(a)))
    return smooth(pts, '#f3e6c4', '#c2a46a', 1.3)


def _waves(x1, x2, y, color='#7fa7d6'):
    b = ''
    x = x1
    while x < x2 - 10:
        b += path(f'M{x:.1f},{y} q4,-4 8,0 q4,4 8,0', 'none', color, 1.1)
        x += 22
    return b


def fig_drift():
    b = ''
    R, MR, CY = 40, 6, 92
    # (가) 병목 효과
    x0 = 0
    b += rect(x0, 0, 318, 182, PANEL, '#dfe4ec', 8, 1)
    b += T(x0 + 12, 18, '(가) 병목 효과', 11, PURPLE, 'start', 700)
    orig = {'A': 8, 'a': 7, 'y': 3}
    # 병: 둥근 몸통 + 오른쪽 좁은 목
    bx = x0 + 58
    b += path(f'M{bx + 30},{CY - 30} A44,44 0 1 0 {bx + 30},{CY + 30} L{bx + 52},{CY + 9} L{bx + 74},{CY + 9} '
              f'L{bx + 74},{CY - 9} L{bx + 52},{CY - 9}Z', '#ffffff', '#9aa3b0', 1.3)
    order = ['A', 'a', 'y', 'A', 'a', 'A', 'a', 'A', 'y', 'a', 'A', 'a', 'A', 'y', 'a', 'A', 'a', 'A']
    for (x, y), k in zip(_slots(bx - 2, CY, 42, 18, MR), order):
        b += _marble(x, y, k, MR)
    for i, k in enumerate(('a', 'A', 'a')):
        b += _marble(bx + 90 + i * 14, CY, k, MR)
    b += T(bx + 104, CY - 14, '살아남은', 8.5, MUTED) + T(bx + 104, CY - 4 - 22, '우연히', 8.5, MUTED)
    b += arrow(bx + 128, CY, bx + 150, CY, PURPLE, 1.8, 7)
    b += _pop(x0 + 268, CY, R, {}, MR, order=['a', 'A', 'a', 'a', 'A', 'a', 'a', 'a', 'A', 'a', 'a', 'A', 'a', 'a'])
    b += T(bx, 150, '재해로 개체 수가 급감', 9, INK) + T(x0 + 268, 150, '노란 대립유전자가 사라짐', 9, RED, weight=700)
    b += T(x0 + 159, 170, '살아남는 개체는 적응과 관계없이 우연히 정해진다.', 9, MUTED)
    # (나) 창시자 효과
    x0 = 332
    b += rect(x0, 0, 318, 182, PANEL, '#dfe4ec', 8, 1)
    b += T(x0 + 12, 18, '(나) 창시자 효과', 11, PURPLE, 'start', 700)
    b += _pop(x0 + 56, CY, R + 2, {}, MR, order=order)
    b += _waves(x0 + 104, x0 + 206, CY + 24) + _waves(x0 + 112, x0 + 200, CY + 34)
    for i, k in enumerate(('y', 'a', 'y')):
        b += _marble(x0 + 134 + i * 14, CY - 4, k, MR)
    b += arrow(x0 + 104, CY - 18, x0 + 206, CY - 18, PURPLE, 1.8, 7)
    b += T(x0 + 155, CY - 26, '일부가 섬으로 이주', 8.5, PURPLE, weight=700)
    b += _island(x0 + 262, CY, 48, 44)
    for (x, y), k in zip(_slots(x0 + 262, CY, 44, 11, MR), ['y', 'a', 'y', 'y', 'y', 'a', 'y', 'a', 'y', 'y', 'a']):
        b += _marble(x, y, k, MR)
    b += T(x0 + 56, 150, '원래 개체군', 9, INK) + T(x0 + 262, 150, '새 개체군: 노랑이 많음', 9, RED, weight=700)
    b += T(x0 + 159, 170, '소수의 창시자가 가진 대립유전자 구성이 새 유전자풀이 된다.', 9, MUTED)
    return svg(650, 184, b)


# ── 그림: 유전자 흐름 ──────────────────────────────────────
def fig_flow():
    b = _pop(56, 70, 44, {'A': 10, 'a': 2}, 6.5, seed=7)
    b += _pop(244, 70, 44, {'a': 10, 'A': 2}, 6.5, seed=8)
    b += path('M104,46 Q150,14 196,46', 'none', PURPLE, 1.8) + arrow(188, 41, 197, 47, PURPLE, 1.8, 7)
    b += path('M196,96 Q150,128 104,96', 'none', PURPLE, 1.8) + arrow(112, 101, 103, 95, PURPLE, 1.8, 7)
    b += _marble(150, 30, 'A', 6.5) + _marble(150, 112, 'a', 6.5)
    b += T(150, 58, '개체나', 9, PURPLE, weight=700) + T(150, 70, '꽃가루', 9, PURPLE, weight=700) + T(150, 82, '이동', 9, PURPLE, weight=700)
    b += T(56, 130, '개체군 1', 9.5, INK, weight=700) + T(244, 130, '개체군 2', 9.5, INK, weight=700)
    return svg(300, 136, b)


# ── 탐구: 바둑돌로 하는 유전적 부동 모의실험 ───────────────────
def _stone(x, y, white, r=4.6):
    if white:
        return circle(x, y, r, '#ffffff', '#6b7280', 1.0)
    return circle(x, y, r, '#2b2f36', '#111111', 1.0) + circle(x - 1.4, y - 1.6, 1.2, '#6b7280', 'none', 0)


def _bag(cx, cy, w, h, n_white, n_black, cols):
    b = path(f'M{cx - w / 2},{cy - h / 2} Q{cx - w / 2 - 8},{cy + h * 0.2} {cx - w / 2 + 4},{cy + h / 2} '
             f'Q{cx},{cy + h / 2 + 10} {cx + w / 2 - 4},{cy + h / 2} Q{cx + w / 2 + 8},{cy + h * 0.2} {cx + w / 2},{cy - h / 2}',
             '#fbf7ee', '#9a8a6e', 1.3)
    b += path(f'M{cx - w / 2 - 4},{cy - h / 2} Q{cx},{cy - h / 2 + 6} {cx + w / 2 + 4},{cy - h / 2}', 'none', '#9a8a6e', 2)
    ks = [True] * n_white + [False] * n_black
    random.Random(n_white * 7 + cols).shuffle(ks)
    rows = (len(ks) + cols - 1) // cols
    d = min((w - 14) / cols, (h - 12) / rows)
    for i, k in enumerate(ks):
        r, c = divmod(i, cols)
        b += _stone(cx - (cols - 1) * d / 2 + c * d, cy - h / 2 + 12 + r * d, k, min(4.6, d * 0.45))
    return b


def fig_tamgu():
    b = _bag(52, 50, 62, 52, 5, 5, 4)
    b += T(52, 98, '주머니 Ⅰ (작은 개체군)', 9.5, INK, weight=700) + T(52, 111, '흰 돌 5 + 검은 돌 5', 8.5, MUTED)
    b += _bag(172, 50, 96, 60, 25, 25, 10)
    b += T(172, 98, '주머니 Ⅱ (큰 개체군)', 9.5, INK, weight=700) + T(172, 111, '흰 돌 25 + 검은 돌 25', 8.5, MUTED)
    # 빈 그래프
    gx, gy, gw, gh = 300, 10, 316, 86
    for i in range(6):
        x = gx + gw * i / 5
        b += line(x, gy, x, gy + gh, '#dfe4ec', 0.8) + T(x, gy + gh + 13, str(i), 9, MUTED)
    for j, v in enumerate(('0', '0.5', '1')):
        y = gy + gh - gh * j / 2
        b += line(gx, y, gx + gw, y, '#dfe4ec', 0.8) + T(gx - 5, y + 3, v, 9, MUTED, 'end')
    b += line(gx, gy + gh, gx + gw, gy + gh, INK, 1.1) + line(gx, gy, gx, gy + gh, INK, 1.1)
    b += circle(gx, gy + gh / 2, 3, PURPLE, 'none', 0)
    b += T(gx + gw + 4, gy + gh + 13, '세대', 9, MUTED, 'start') + T(gx - 24, gy + gh / 2 - 26, '흰 돌의', 9, MUTED, 'end')
    b += T(gx - 24, gy + gh / 2 - 14, '빈도', 9, MUTED, 'end')
    return svg(650, 116, b)


# ── 그림: 상동 기관과 상사 기관 ──────────────────────────────
def _bone(x1, y1, x2, y2, w, c, knob=True):
    d = f'M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}'
    b = path(d, 'none', c[1], w + 2.2)
    if knob:
        b += circle(x1, y1, w * 0.62 + 1.1, c[1], 'none', 0) + circle(x2, y2, w * 0.62 + 1.1, c[1], 'none', 0)
        b += circle(x1, y1, w * 0.62, c[0], 'none', 0) + circle(x2, y2, w * 0.62, c[0], 'none', 0)
    return b + path(d, 'none', c[0], w)


def _digit(x, y, ang, segs, w):
    """손가락 하나: (x, y)에서 ang(도, 아래 = 0, 오른쪽 = +) 방향으로 마디 segs를 잇는다. 끝점을 돌려준다."""
    t = math.radians(ang)
    ux, uy = math.sin(t), math.cos(t)
    b = ''
    for i, L in enumerate(segs):
        x2, y2 = x + ux * L, y + uy * L
        b += _bone(x, y, x2, y2, max(1.6, w - i * 0.5), HAND, knob=False)
        x, y = x2 + ux * 1.8, y2 + uy * 1.8
    return b, (x, y)


LIMBS = {
    'human': dict(hum=((0, 4), (0, 60), 8.5), fore=[((-3.4, 67), (-4.4, 112), 4.2), ((3.4, 67), (4.8, 112), 4.2)],
                  carp=[(-6, 118), (0, 117), (6, 118), (-3, 123.5), (3, 123.5)], cr=2.7,
                  dig=[((-7.5, 127), -34, [11, 8, 6]), ((-3.5, 129), -11, [15, 10, 7, 5]), ((0, 129), 0, [16, 11, 8, 5]),
                       ((3.5, 129), 10, [15, 10, 7, 5]), ((7, 128), 21, [13, 8, 6, 4])], dw=3.4),
    'cat': dict(hum=((0, 4), (0, 46), 10), fore=[((-3.6, 53), (-3.6, 88), 4.8), ((3.6, 53), (4, 88), 4.8)],
                carp=[(-5, 94), (0, 93), (5, 94), (-2.5, 98.5), (2.5, 98.5)], cr=2.4,
                dig=[((-7, 101), -28, [6, 4]), ((-3.5, 103), -9, [9, 6, 4]), ((0, 103), 0, [10, 6, 4]),
                     ((3.5, 103), 9, [10, 6, 4]), ((7, 102), 19, [8, 5, 4])], dw=3.0),
    'whale': dict(hum=((0, 4), (0, 26), 13), fore=[((-5, 32), (-6, 52), 7.5), ((5, 32), (6, 52), 7.5)],
                  carp=[(-8, 58), (-2.7, 58), (2.7, 58), (8, 58), (-5, 64), (0, 64), (5, 64)], cr=2.5,
                  dig=[((-10, 69), -14, [9, 7, 6]), ((-5, 70), -6, [10, 9, 8, 7, 6, 5, 4]), ((0, 70), 1, [10, 9, 8, 7, 6, 5, 4, 3]),
                       ((5, 70), 8, [10, 9, 8, 7, 6, 5]), ((10, 69), 15, [9, 7, 6, 4])], dw=3.6,
                  skin=[(-11, -2), (-15, 28), (-19, 66), (-22, 104), (-16, 140), (-2, 162), (10, 150), (19, 118), (22, 80), (17, 44), (12, 8), (0, -6)]),
    'bat': dict(hum=((0, 4), (0, 44), 6), fore=[((0, 50), (0, 116), 4.4), ((2.6, 50), (3.2, 66), 2.2)],
                carp=[(-2, 121), (2, 121)], cr=2.6,
                dig=[((-4, 125), -50, [6, 4]), ((-2, 126), -34, [32, 26, 12]), ((0, 127), -13, [35, 31, 15]),
                     ((2, 127), 9, [31, 25, 11]), ((3, 126), 30, [28, 21, 9])], dw=2.6, membrane=True),
}


def _limb(kind):
    sp = LIMBS[kind]
    b = ''
    tips = []
    digs = ''
    for (x, y), ang, segs in sp['dig']:
        d, tip = _digit(x, y, ang, segs, sp['dw'])
        digs += d
        tips.append(tip)
    if 'skin' in sp:
        b += smooth(sp['skin'], '#e4ecf4', '#9fb3c8', 1.2)
    if sp.get('membrane'):
        t2, t3, t4, t5 = tips[1:]

        def _q(p, q, k=9):
            mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            dx, dy = q[0] - p[0], q[1] - p[1]
            L = math.hypot(dx, dy) or 1
            return f'Q{mx - dy / L * k:.1f},{my + dx / L * k:.1f} {q[0]:.1f},{q[1]:.1f} '
        d = (f'M{t2[0]:.1f},{t2[1]:.1f} ' + _q(t2, t3) + _q(t3, t4) + _q(t4, t5)
             + f'Q{t5[0] + 4:.1f},{t5[1] - 50:.1f} 16,40 L6,4 L0,124Z')
        b += path(d, '#ece6f5', '#a594c4', 1.1)
    (x1, y1), (x2, y2), w = sp['hum']
    b += _bone(x1, y1, x2, y2, w, HUM)
    for (x1, y1), (x2, y2), w in sp['fore']:
        b += _bone(x1, y1, x2, y2, w, FORE)
    for x, y in sp['carp']:
        b += circle(x, y, sp['cr'], HAND[0], HAND[1], 0.9)
    return b + digs


def _bird_wing(x, y):
    """펼친 새 날개(왼쪽이 어깨, (x, y)). 깃털 날개 + 앞쪽 가장자리 속의 뼈"""
    trail = [(166, 22), (148, 34), (128, 43), (106, 49), (84, 51), (62, 49), (40, 45), (20, 38), (6, 28)]
    d = f'M{x},{y} Q{x + 40},{y - 10} {x + 90},{y - 6} Q{x + 130},{y - 2} {x + trail[0][0]},{y + trail[0][1]} '
    for (ax, ay), (bx, by) in zip(trail, trail[1:]):
        mx, my = (ax + bx) / 2, (ay + by) / 2
        d += f'Q{x + mx + 2:.1f},{y + my + 7:.1f} {x + bx},{y + by} '
    d += f'L{x - 2},{y + 8}Z'
    b = path(d, '#f1f2f6', '#9aa3b0', 1.1)
    for (fx, fy), (bx, by) in zip(trail[1:-1], ((124, 4), (108, 3), (92, 1), (74, 2), (56, 4), (38, 6), (22, 6))):
        b += line(x + bx, y + by, x + fx, y + fy - 1, '#b9c0cb', 0.8)
    b += _bone(x + 2, y + 4, x + 38, y + 6, 4.6, HUM)
    b += _bone(x + 42, y + 4, x + 88, y - 1, 2.6, FORE) + _bone(x + 42, y + 9, x + 88, y + 3, 2.0, FORE)
    b += _bone(x + 92, y + 1, x + 120, y + 6, 2.6, HAND) + _bone(x + 124, y + 7, x + 140, y + 12, 1.8, HAND)
    return b


def _insect_wing(x, y):
    b = ellipse(x + 2, y + 4, 10, 6, '#7d6b5a', INK, 0.9) + circle(x + 14, y + 3, 4.5, '#7d6b5a', INK, 0.9)
    b += ellipse(x - 22, y + 6, 18, 4.5, '#8e7c6a', INK, 0.9)
    for dy, L, rot in ((-2, 78, -14), (6, 70, -3)):
        cx = x + 4 + L / 2 * math.cos(math.radians(rot))
        cy = y + dy + L / 2 * math.sin(math.radians(rot))
        b += ellipse(cx, cy, L / 2, 8, '#e7f0fa', '#7f9cc4', 1.0, rot)
        for t in (-0.45, 0, 0.45):
            b += line(x + 6, y + dy, cx + (L / 2 - 6) * math.cos(math.radians(rot)), cy + (L / 2 - 6) * math.sin(math.radians(rot)) + t * 9, '#9fb6d6', 0.7)
    return b


def fig_homolog():
    b = rect(0, 0, 424, 204, PANEL, '#dfe4ec', 8, 1)
    b += T(12, 18, '(가) 상동 기관', 11, PURPLE, 'start', 700) + T(104, 18, '기본 구조가 같다.', 9.5, MUTED, 'start')
    lx = 232
    for c, name in ((HUM, '위팔뼈'), (FORE, '아래팔뼈'), (HAND, '손목·손가락뼈')):
        b += rect(lx, 9, 14, 10, c[0], c[1], 2, 1) + T(lx + 18, 18, name, 9, INK, 'start')
        lx += 22 + _lw(name, 9) + 4
    cols = [('human', 56, 28, 0.78, '사람의 팔', '물건 잡기'), ('cat', 156, 36, 0.98, '고양이의 앞다리', '걷기'),
            ('whale', 262, 30, 0.79, '고래의 가슴지느러미', '헤엄치기'), ('bat', 362, 30, 0.63, '박쥐의 날개', '날기')]
    for kind, x, y, s, name, use in cols:
        b += group(_limb(kind), x, y, s)
        b += T(x, 180, name, 10, INK, weight=700) + T(x, 193, use, 9, MUTED)
    x0 = 436
    b += rect(x0, 0, 214, 204, PANEL, '#dfe4ec', 8, 1)
    b += T(x0 + 12, 18, '(나) 상사 기관', 11, PURPLE, 'start', 700) + T(x0 + 104, 18, '기본 구조가 다르다.', 9.5, MUTED, 'start')
    b += _bird_wing(x0 + 22, 36)
    b += T(x0 + 107, 102, '새의 날개', 10, INK, weight=700) + T(x0 + 107, 115, '뼈와 깃털로 되어 있다.', 9, MUTED)
    b += _insect_wing(x0 + 70, 148)
    b += T(x0 + 107, 180, '곤충의 날개', 10, INK, weight=700) + T(x0 + 107, 193, '뼈가 없는 얇은 막이다.', 9, MUTED)
    return svg(650, 206, b)


# ── 문제 그림 ─────────────────────────────────────────────
def fig_q_factors():
    """(가) 병목 효과, (나) 유전자 흐름, (다) 돌연변이 (이름은 숨김). 원 하나에 구슬은 13개까지."""
    b = ''
    R, MR = 22, 3.7
    rows = [(24, '(가)'), (72, '(나)'), (120, '(다)')]
    for y, lab in rows:
        b += T(12, y + 4, lab, 10, INK, weight=700)
    y = rows[0][0]
    b += _pop(66, y, R, {}, MR, order=['A', 'a', 'y', 'A', 'a', 'A', 'y', 'a', 'A', 'a', 'A', 'a', 'y'])
    b += _flow_arrow(96, 198, y, '지진으로 개체 수 급감')
    b += _pop(232, y, R, {}, MR, order=['a', 'a', 'A', 'a', 'a', 'a', 'A', 'a', 'a', 'a'])
    y = rows[1][0]
    b += _pop(66, y, R, {'A': 10, 'a': 3}, MR, seed=11)
    b += _pop(232, y, R, {'a': 10, 'A': 3}, MR, seed=12)
    b += arrow(94, y - 8, 204, y - 8, PURPLE, 1.6, 7) + arrow(204, y + 8, 94, y + 8, PURPLE, 1.6, 7)
    b += _marble(149, y - 8, 'A', MR) + _marble(149, y + 8, 'a', MR)
    b += T(149, y - 16, '개체 이동', 9, PURPLE, weight=700)
    y = rows[2][0]
    b += _pop(66, y, R, {'A': 7, 'a': 6}, MR, seed=13)
    b += _flow_arrow(96, 198, y, '방사선')
    after = ['A', 'a', 'A', 'y', 'a', 'A', 'A', 'a', 'A', 'a', 'A', 'a', 'A']
    b += _pop(232, y, R, {}, MR, order=after)
    return svg(300, 144, b)
