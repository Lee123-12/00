"""Ⅱ-1 신경 세포와 신경 자극의 전도: 그림

색 약속: 뉴런 NEU 연보라(테두리 보라), 말이집(슈반 세포) MYE 연노랑, 신경 자극의 방향 = 보라 화살표(책 전체 약속).
이온: Na+ = 주홍 동그라미(NA), K+ = 파랑 네모(KC). 이온 화살표, 투과도 그래프의 선도 같은 색(Na+ 실선, K+ 점선).
흑백으로 찍어도 구별되도록 이온은 모양(●, ■)과 선 모양을 함께 다르게 한다. Na+-K+ 펌프 PUMP 청록.
세포막 = 갈색 인지질 두 겹(_membrane), 세포 밖 OUT_BG 연하늘, 세포 안 CYTO 미색.
막전위 그래프의 시기 띠(PHASE): 분극 회색, 탈분극 = Na+ 색 연하게, 재분극 = K+ 색 연하게, 과분극 = 더 연한 파랑.
활동 전위가 일어나는 부위 = 연보라 띠(AP_BG).
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u1_2 import _lw
from units.fig_u1_6 import carrow, _bolt
from units.fig_u1_7 import _axes, _pl

NEU = ('#efe7f8', PURPLE)                  # 뉴런
NEU_NUC = '#cdb9ea'                        # 뉴런의 핵
MYE = ('#fcf1c9', '#b8922e')               # 말이집(슈반 세포)
NA = ('#fcdacb', '#d24f27')                # Na+
KC = ('#d8e4f7', '#2d5fae')                # K+
PUMP = ('#d9efe9', TEAL)                   # Na+-K+ 펌프
OUT_BG = '#eef5fb'                         # 세포 밖
AP_BG = '#e9ddf7'                          # 활동 전위가 일어나는 부위
PHASE = {'pol': '#eceef2', 'dep': '#fde3d8', 'rep': '#dce7f8', 'hyp': '#edf2fb'}
NAt, Kt = chs('Na+'), chs('K+')


# ── 공용 도구 ─────────────────────────────────────────────
def _ion(x, y, kind, r=4.0):
    """이온 하나: Na+ = 주홍 동그라미, K+ = 파랑 네모"""
    if kind == 'na':
        return circle(x, y, r, NA[1], '#fff', 0.6)
    s = r * 0.9
    return rect(f'{x - s:.1f}', f'{y - s:.1f}', f'{2 * s:.1f}', f'{2 * s:.1f}', KC[1], '#fff', 1.2, 0.6)


def _ion_key(x, y, size=9.5):
    """이온 범례 한 줄"""
    return (_ion(x, y - 3.5, 'na') + T(x + 8, y, NAt, size, INK, 'start')
            + _ion(x + 40, y - 3.5, 'k') + T(x + 48, y, Kt, size, INK, 'start'))


def _tube(d, w, fill=NEU[0], stroke=NEU[1], sw=1.2):
    """테두리가 있는 관(가지 돌기, 축삭 돌기). 바깥선과 안쪽 칠을 따로 돌려준다."""
    cap = ' stroke-linecap="round" stroke-linejoin="round"'
    return (path(d, 'none', stroke, w + 2 * sw, None, cap), path(d, 'none', fill, w, None, cap))


def _membrane(x0, x1, y, h=18, gaps=()):
    """가로로 놓인 세포막(인지질 두 겹). y = 위 가장자리, gaps = 단백질 자리 [(xa, xb), ...]"""
    b = rect(f'{x0:.1f}', y, f'{x1 - x0:.1f}', h, '#f6ecd9', 'none', 0, 0)
    x = x0 + 3.2
    while x < x1 - 2:
        if not any(a - 3 < x < c + 3 for a, c in gaps):
            for yy, sgn in ((y + 2.7, 1), (y + h - 2.7, -1)):
                b += line(x - 0.9, yy, x - 0.9, yy + sgn * (h / 2 - 3.6), MEMB, 0.5)
                b += line(x + 0.9, yy, x + 0.9, yy + sgn * (h / 2 - 3.6), MEMB, 0.5)
                b += circle(x, yy, 2.5, '#e6cfa6', MEMB, 0.6)
        x += 6.2
    return b


def _channel(cx, y, h, kind, opened=True, label=True):
    """이온 통로 (막을 꿰뚫는 단백질 두 덩이). 열리면 가운데에 구멍이 생긴다."""
    c = NA if kind == 'na' else KC
    g = 7 if opened else 0
    b = rect(f'{cx - g / 2 - 10:.1f}', y - 5, 10, h + 10, c[0], c[1], 4, 1.2)
    b += rect(f'{cx + g / 2:.1f}', y - 5, 10, h + 10, c[0], c[1], 4, 1.2)
    if not opened:
        b += line(cx, y - 3, cx, y + h + 3, c[1], 1.6)
    return b


def _pump(cx, y, h):
    """Na+-K+ 펌프 (막을 꿰뚫는 큰 단백질)"""
    return rect(f'{cx - 17:.1f}', y - 7, 34, h + 14, PUMP[0], PUMP[1], 10, 1.3)


def _charges(x0, x1, y, sign, step=13, size=10, color=INK):
    """막을 따라 늘어선 전하 기호"""
    b, x = '', x0
    while x <= x1 + 0.1:
        b += T(x, y, '+' if sign > 0 else '−', size, color, weight=700)
        x += step
    return b


def _skin(x, y, w, h):
    """피부 조각 (감각기)"""
    b = rect(x, y, w, h, '#fbe3d9', '#c98d7a', 4, 1.2)
    b += path(f'M{x},{y + 12} Q{x + w / 4},{y + 8} {x + w / 2},{y + 12} T{x + w},{y + 12}', 'none', '#c98d7a', 1)
    return b + T(x + w / 2, y + 9, '', 8)


def _muscle(cx, cy, rx, ry):
    """근육 다발 (반응기)"""
    b = ellipse(cx, cy, rx, ry, '#f4c7bd', '#b5544a', 1.3)
    for k in (-2, -1, 0, 1, 2):
        yy = cy + k * ry * 0.33
        half = rx * math.sqrt(max(0.0, 1 - (k * 0.33) ** 2)) - 4
        b += line(cx - half, yy, cx + half, yy, '#d98b80', 0.8)
    return b


# ── 개념 지도 ─────────────────────────────────────────────
CMAP = [
    ('뉴런의 구조와 종류', [['가지 돌기', '신경 세포체', '축삭 돌기'], ['구심성', '연합', '원심성 뉴런']]),
    ('막전위의 변화', [['휴지 전위(분극)', '약 −70 mV'], ['탈분극', '→', '재분극', '= 활동 전위']]),
    ('신경 자극의 전도', [['이웃 부위로 차례로 전도'], ['말이집 신경: 도약 전도']]),
]


def concept_map():
    b = ''
    for k, (title, rows) in enumerate(CMAP):
        x, w = k * 224, 202
        b += rect(x, 0, w, 100, '#fff', PURPLE, 8, 1.4)
        b += path(f'M{x},26 L{x},8 Q{x},0 {x + 8},0 L{x + w - 8},0 Q{x + w},0 {x + w},8 L{x + w},26Z', NEU[0], PURPLE, 1.4)
        b += T(x + w / 2, 18, title, 12, PURPLE, weight=700)
        for j, items in enumerate(rows):
            y = 36 + j * 32
            widths = [(_lw(s, 9.5) + (0 if s.startswith(('→', '=')) else 12)) for s in items]
            cx = x + (w - sum(widths) - 4 * (len(items) - 1)) / 2
            for s, cw in zip(items, widths):
                if s.startswith(('→', '=')):
                    b += T(cx + cw / 2, y + 15, s, 9.5, MUTED, weight=700)
                else:
                    b += rect(f'{cx:.1f}', y, f'{cw:.1f}', 22, NEU[0], PURPLE, 11, 0.9) + T(cx + cw / 2, y + 15, s, 9.5, INK)
                cx += cw + 4
        if k < 2:
            b += arrow(x + w + 2, 50, x + 222, 50, PURPLE, 2, 8)
    b += T(650, 113, '다음 단원에서는 뉴런에서 다음 세포로 신호를 넘겨주는 시냅스 전달을 배운다.', 8.5, MUTED, 'end')
    return svg(650, 117, b)


# ── 뉴런의 구조 ───────────────────────────────────────────
def _neuron_body(cx, cy, seed=4, r=23):
    """신경 세포체 + 가지 돌기 (바깥선, 칠). 왼쪽으로 가지 돌기가 뻗는다."""
    outer, inner = '', ''
    trunks = [(150, 46, [(-14, 16), (14, 14)]), (180, 52, [(-18, 18), (12, 16), (0, 22)]),
              (210, 48, [(-14, 16), (16, 18)]), (118, 40, [(-16, 15), (14, 14)]), (245, 40, [(-12, 14), (16, 15)])]
    for ang, L, twigs in trunks:
        a = math.radians(ang)
        x1, y1 = cx + (r - 4) * math.cos(a), cy + (r - 4) * math.sin(a)
        x2, y2 = cx + L * math.cos(a), cy + L * math.sin(a)
        o, i = _tube(f'M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}', 4.2)
        outer, inner = outer + o, inner + i
        for da, ll in twigs:
            a2 = a + math.radians(da)
            x3, y3 = x2 + ll * math.cos(a2), y2 + ll * math.sin(a2)
            o, i = _tube(f'M{x2:.1f},{y2:.1f} L{x3:.1f},{y3:.1f}', 2.2, sw=1.0)
            outer, inner = outer + o, inner + i
    return outer, inner


def fig_neuron():
    """뉴런의 구조"""
    cx, cy, ay = 92, 74, 74
    outer, inner = _neuron_body(cx, cy)
    o, i = _tube(f'M{cx + 18},{ay} L540,{ay}', 7.0)
    outer, inner = outer + o, inner + i
    ends = ((588, ay - 32), (600, ay), (588, ay + 32))
    for ex, ey in ends:
        o, i = _tube(f'M540,{ay} Q{(540 + ex) / 2 + 8:.1f},{ey:.1f} {ex},{ey}', 3.0, sw=1.0)
        outer, inner = outer + o, inner + i
    b = outer + blob(cx, cy, 23, 5, 0.08, 3, NEU[0], NEU[1], 1.3) + inner
    for ex, ey in ends:
        b += circle(ex + 4, ey, 5.5, NEU[0], NEU[1], 1.2)
    b += ellipse(cx - 2, cy - 1, 9.5, 8.5, NEU_NUC, PURPLE, 1.0) + circle(cx, cy - 3, 2.8, '#8a68c0', 'none', 0)
    segs = [(150 + k * 63.2, 54.2) for k in range(6)]
    for k, (x, w) in enumerate(segs):
        b += rect(f'{x:.1f}', ay - 10, f'{w:.1f}', 20, MYE[0], MYE[1], 9, 1.2)
        b += path(f'M{x + 8:.1f},{ay - 6} L{x + w - 8:.1f},{ay - 6}', 'none', mix(MYE[1], '#ffffff', 0.55), 0.8)
        b += path(f'M{x + 8:.1f},{ay + 6} L{x + w - 8:.1f},{ay + 6}', 'none', mix(MYE[1], '#ffffff', 0.55), 0.8)
        if k == 1:
            b += ellipse(x + w / 2, ay - 9, 9, 3.6, '#ead392', MYE[1], 0.9)
    node_x = segs[2][0] - 4.5
    b += callout(52, ay - 32, 30, 10, '가지 돌기', 11, anchor='start')
    b += callout(cx - 4, cy - 2, 150, 20, '핵', 11, anchor='start')
    b += callout(cx + 8, cy + 18, 112, 124, '신경 세포체', 11, anchor='middle')
    b += callout(node_x, ay + 4, node_x - 6, 124, '랑비에 결절', 11, anchor='middle')
    b += callout(segs[3][0] + 30, ay + 10, segs[3][0] + 52, 124, '말이집 (슈반 세포)', 11, anchor='middle')
    b += callout(segs[1][0] + 27, ay - 12, segs[1][0] + 40, 24, '슈반 세포의 핵', 9.5, MUTED, anchor='start')
    b += callout(596, ay - 36, 610, 12, '축삭 돌기 말단', 11, anchor='end')
    b += line(118, ay - 22, 118, ay - 14, MUTED, 1) + line(538, ay - 22, 538, ay - 14, MUTED, 1)
    b += line(118, ay - 18, 538, ay - 18, MUTED, 1) + T(470, ay - 23, '축삭 돌기', 11, INK, weight=700, halo=True)
    b += arrow(150, 146, 520, 146, PURPLE, 2.4, 10) + T(335, 166, '신호가 전해지는 방향', 10.5, PURPLE, weight=700)
    sx, sy = 606, 153
    b += circle(sx, sy, 22, MYE[0], MYE[1], 1.2)
    for r in (18, 14.5, 11):
        b += circle(sx, sy, r, 'none', mix(MYE[1], '#ffffff', 0.35), 0.9)
    b += ellipse(sx + 13, sy - 12.5, 5.8, 2.9, '#ead392', MYE[1], 0.8, rot=-40)
    b += circle(sx, sy, 7.5, NEU[0], PURPLE, 1.2)
    b += T(sx, 189, '말이집의 단면', 9.5, MUTED) + T(sx - 4, 125, '슈반 세포가 여러 겹 감쌈', 8.5, MUTED)
    return svg(650, 192, b)


# ── 기능에 따른 뉴런의 종류 ───────────────────────────────
def _myelin_row(x0, x1, y, n, gap=8, h=14):
    w = (x1 - x0 - gap * (n - 1)) / n
    b = ''
    for k in range(n):
        x = x0 + k * (w + gap)
        b += rect(f'{x:.1f}', y - h / 2, f'{w:.1f}', h, MYE[0], MYE[1], 6, 1.0)
    return b


def fig_types(letters=None):
    """구심성 뉴런 → 연합 뉴런 → 원심성 뉴런. letters를 주면 이름 대신 글자를 단다(문제용)."""
    y = 82
    b = _bolt(20, 2, 0.75) + T(36, 16, '자극', 9.5, MUTED, 'start')
    b += _skin(4, 40, 52, 84) + T(30, 140, '감각기', 10.5, INK, weight=700) + T(30, 154, '(피부)', 9, MUTED)
    # 중추 신경계
    b += rect(250, 22, 168, 118, '#f6f1fb', PURPLE, 10, 1.2, ' stroke-dasharray="5 4"')
    b += T(334, 38, '중추 신경계 (뇌, 척수)', 10, PURPLE, weight=700)
    outer, inner = '', ''
    # 구심성 뉴런: 피부 속 가지 돌기 → 긴 축삭 → 중추로. 세포체는 옆에 붙어 있다.
    for d in ('M24,64 L48,78', 'M28,100 L48,86', 'M18,84 L48,82'):
        o, i = _tube(d, 2.0, sw=0.9)
        outer, inner = outer + o, inner + i
    o, i = _tube(f'M46,{y} L268,{y}', 4.0)
    outer, inner = outer + o, inner + i
    o, i = _tube(f'M150,{y} L150,{y - 22}', 3.0)
    outer, inner = outer + o, inner + i
    for d in (f'M268,{y} L278,{y - 8}', f'M268,{y} L279,{y + 7}'):
        o, i = _tube(d, 2.0, sw=0.9)
        outer, inner = outer + o, inner + i
    # 연합 뉴런 (말이집 없음)
    ix, iy = 312, 96
    for d in (f'M{ix},{iy} L{ix - 22},{iy - 10}', f'M{ix},{iy} L{ix - 20},{iy + 10}', f'M{ix},{iy} L{ix - 6},{iy - 22}',
              f'M{ix},{iy} L{ix + 10},{iy - 20}'):
        o, i = _tube(d, 2.0, sw=0.9)
        outer, inner = outer + o, inner + i
    o, i = _tube(f'M{ix},{iy} L{ix + 40},{iy}', 2.6)
    outer, inner = outer + o, inner + i
    # 원심성 뉴런: 세포체는 중추 안, 긴 축삭이 근육으로
    mx, my = 380, 96
    for d in (f'M{mx},{my} L{mx - 18},{my - 20}', f'M{mx},{my} L{mx - 12},{my + 22}', f'M{mx},{my} L{mx + 4},{my - 26}',
              f'M{mx},{my} L{mx + 14},{my + 22}'):
        o, i = _tube(d, 2.2, sw=0.9)
        outer, inner = outer + o, inner + i
    o, i = _tube(f'M{mx},{my} L572,{my}', 4.0)
    outer, inner = outer + o, inner + i
    for ey in (my - 12, my, my + 12):
        o, i = _tube(f'M572,{my} L590,{ey}', 2.0, sw=0.9)
        outer, inner = outer + o, inner + i
    b += _muscle(612, 96, 34, 22)
    b += outer
    b += circle(150, y - 30, 10, NEU[0], NEU[1], 1.2) + circle(ix, iy, 8.5, NEU[0], NEU[1], 1.2)
    b += circle(mx, my, 11, NEU[0], NEU[1], 1.2)
    b += inner
    b += circle(150, y - 30, 3.6, NEU_NUC, 'none', 0) + circle(ix, iy, 3.2, NEU_NUC, 'none', 0) + circle(mx, my, 4, NEU_NUC, 'none', 0)
    b += _myelin_row(66, 136, y, 2) + _myelin_row(164, 244, y, 2) + _myelin_row(400, 560, my, 3)
    for ex, ey in ((590, my - 12), (590, my), (590, my + 12)):
        b += circle(ex + 2, ey, 3, NEU[0], NEU[1], 1)
    b += T(612, 140, '반응기', 10.5, INK, weight=700) + T(612, 154, '(근육)', 9, MUTED)
    # 신호 방향 (보라)
    b += arrow(70, y + 16, 236, y + 16, PURPLE, 1.8, 8) + arrow(300, 112, 346, 112, PURPLE, 1.8, 8)
    b += arrow(420, my + 16, 556, my + 16, PURPLE, 1.8, 8)
    if letters is None:
        names = (('구심성 뉴런', '(감각 뉴런)', 150), ('연합 뉴런', '', 334), ('원심성 뉴런', '(운동 뉴런)', 488))
        for nm, sub, x in names:
            b += T(x, 154 if x != 334 else 132, nm, 11, PURPLE, weight=700)
            if sub:
                b += T(x, 167, sub, 9, MUTED)
        b += callout(150, y - 40, 182, 28, '신경 세포체', 9.5, MUTED, anchor='start')
    else:
        for L, x, yy in zip(letters, (150, 334, 488), (150, 132, 150)):
            b += T(x, yy, L, 12.5, INK, weight=700)
    return svg(650, 172, b)


# ── 휴지 상태 ─────────────────────────────────────────────
def _charge_row(x0, x1, y, sign, skip=(), step=12, size=10):
    """skip 구간을 건너뛰며 전하 기호를 늘어놓는다"""
    b, x = '', x0
    while x <= x1 + 0.1:
        if not any(a - 4 < x < c + 4 for a, c in skip):
            b += T(x, y, '+' if sign > 0 else '−', size, INK, weight=700)
        x += step
    return b


def _scatter(pts, kind):
    return ''.join(_ion(x, y, kind) for x, y in pts)


def fig_resting():
    # (가) 막전위 측정
    b = T(4, 14, '(가) 막전위 측정', 11, INK, 'start', 700)
    b += rect(4, 74, 196, 112, OUT_BG, '#9cb8d4', 6, 1.2)
    b += rect(4, 116, 196, 36, NEU[0], 'none', 0, 0)
    b += line(4, 116, 200, 116, PURPLE, 1.6) + line(4, 152, 200, 152, PURPLE, 1.6)
    b += _charge_row(12, 196, 111, +1, step=14) + _charge_row(12, 196, 129, -1, ((86, 98),), 14)
    b += _charge_row(12, 196, 148, -1, step=14) + _charge_row(12, 196, 167, +1, step=14)
    b += rect(52, 20, 100, 40, '#fff', INK, 5, 1.2) + rect(60, 27, 84, 25, '#eaf4ec', '#7aa58a', 3, 0.8)
    b += T(102, 45, '−70 mV', 13, '#1f6b3e', weight=700) + T(158, 44, '전압계', 9.5, MUTED, 'start')
    b += line(70, 60, 70, 82, INK, 1.2) + poly([(66, 82), (75, 82), (93, 137), (91, 137)], '#e4eef6', '#7d97ad', 1)
    b += line(134, 60, 150, 92, INK, 1.2) + circle(150, 95, 3, '#7d97ad', 'none', 0)
    b += T(156, 101, '세포 밖', 9, MUTED, 'start') + T(140, 140, '세포 안', 9, MUTED, 'start')
    b += T(102, 201, '세포 밖을 0으로 놓고 잰 세포 안의 전위', 9, MUTED)
    # (나) 이온 농도
    b += T(214, 14, '(나) 이온 농도', 11, INK, 'start', 700) + T(274, 32, '(단위: mM)', 8.5, MUTED)
    base, k = 172, 0.72
    for x, val, c, filled in ((224, 150, NA, False), (246, 15, NA, True), (282, 5, KC, False), (304, 140, KC, True)):
        h = val * k
        b += rect(x, f'{base - h:.1f}', 18, f'{h:.1f}', c[1] if filled else c[0], c[1], 1.5, 1.1)
        b += T(x + 9, base - h - 4, str(val), 8.5, INK)
        b += T(x + 9, base + 12, '안' if filled else '밖', 9, MUTED)
    b += line(218, base, 330, base, INK, 1.1)
    b += T(244, 200, NAt, 10, NA[1], weight=700) + T(302, 200, Kt, 10, KC[1], weight=700)
    # (다) 휴지 상태의 이온 이동
    x0, x1 = 345, 650
    b += T(x0, 14, '(다) 휴지 상태의 이온 이동', 11, INK, 'start', 700) + _ion_key(568, 14)
    my, mh = 94, 20
    b += rect(x0, 22, x1 - x0, my - 22, OUT_BG, 'none', 0, 0) + rect(x0, my + mh, x1 - x0, 66, CYTO, 'none', 0, 0)
    gaps = ((402, 438), (500, 530), (584, 616))
    b += _membrane(x0, x1, my, mh, gaps)
    b += _pump(420, my, mh) + _channel(515, my, mh, 'k', True) + _channel(600, my, mh, 'na', False)
    b += _charge_row(354, 646, my - 4, +1, gaps, 13) + _charge_row(354, 646, my + mh + 12, -1, gaps, 13)
    b += T(350, 40, '세포 밖', 9.5, MUTED, 'start', 700) + T(350, 176, '세포 안', 9.5, MUTED, 'start', 700)
    b += _scatter([(372, 66), (380, 38), (452, 44), (470, 70), (540, 48), (560, 72), (585, 52), (622, 70), (636, 44),
                   (488, 54), (604, 34)], 'na')
    b += _scatter([(440, 30), (632, 60)], 'k')
    b += _scatter([(368, 152), (390, 140), (452, 150), (470, 138), (488, 162), (548, 146), (566, 164), (628, 142),
                   (640, 166), (600, 150), (530, 168)], 'k')
    b += _scatter([(560, 136), (462, 168)], 'na')
    # 펌프: Na+ 3개 밖으로, K+ 2개 안으로 (능동 수송), K+ 통로: K+이 밖으로 확산
    b += arrow(411, 140, 411, 62, NA[1], 2.2, 8) + T(406, 60, '3' + NAt, 9.5, NA[1], 'end', 700)
    b += arrow(429, 62, 429, 140, KC[1], 2.2, 8) + T(434, 151, '2' + Kt, 9.5, KC[1], 'start', 700)
    b += T(420, 172, 'ATP 사용', 9, ORANGE, weight=700)
    b += arrow(515, 142, 515, 58, KC[1], 1.6, 7) + T(521, 58, Kt, 9.5, KC[1], 'start', 700)
    for x, nm, sub in ((420, f'{NAt}-{Kt} 펌프', '(능동 수송)'), (515, f'{Kt} 통로', '(일부 열림)'), (600, f'{NAt} 통로', '(닫힘)')):
        b += T(x, 194, nm, 9.5, INK, weight=700) + T(x, 206, sub, 8.5, MUTED)
    return svg(650, 210, b)


# ── 활동 전위 ─────────────────────────────────────────────
def _ss(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def ap_v(t, ts=1.0, rise=0.65, fall=1.25, rec=1.4, peak=30, low=-80, rest=-70, thr=-55, foot=0.3):
    """막전위 모형 곡선 (mV). ts = 자극 시각(ms). 역치까지 천천히, 그 뒤 빠르게 올랐다가 내려간다."""
    t1 = ts + foot
    t2 = t1 + rise
    t3 = t2 + fall
    if t < ts:
        return rest
    if t < t1:
        return rest + (thr - rest) * ((t - ts) / foot) ** 4
    if t < t2:
        return thr + (peak - thr) * math.sin((t - t1) / rise * math.pi / 2)
    if t < t3:
        return peak - (peak - low) * _ss((t - t2) / fall)
    return low + (rest - low) * _ss((t - t3) / rec)


def _curve(f, t0, t1, X, Y, color=INK, w=2.2, dash=None, n=160):
    pts = [(X(t0 + (t1 - t0) * k / n), Y(f(t0 + (t1 - t0) * k / n))) for k in range(n + 1)]
    return _pl(pts, color, w, dash)


def _mini_state(x, y, title, na_open, k_open, flip, na_arrow, k_arrow):
    """활동 전위 각 시기의 세포막 (작은 그림)"""
    b = T(x + 4, y + 11, title, 10, INK, 'start', 700)
    top, mh = y + 34, 14
    b += rect(x, y + 16, 216, 18, OUT_BG, 'none', 0, 0) + rect(x, top + mh, 216, 20, CYTO, 'none', 0, 0)
    gaps = ((x + 52, x + 88), (x + 140, x + 176))
    b += _membrane(x, x + 216, top, mh, gaps)
    b += _channel(x + 70, top, mh, 'na', na_open) + _channel(x + 158, top, mh, 'k', k_open)
    s_out, s_in = (-1, +1) if flip else (+1, -1)
    b += _charge_row(x + 10, x + 210, top - 3, s_out, gaps, 12, 9) + _charge_row(x + 10, x + 210, top + mh + 11, s_in, gaps, 12, 9)
    if na_arrow:
        b += arrow(x + 70, y + 14, x + 70, y + 70, NA[1], 2.2, 8) + T(x + 78, y + 24, NAt, 9, NA[1], 'start', 700)
    if k_arrow:
        b += arrow(x + 158, y + 70, x + 158, y + 14, KC[1], 2.2, 8) + T(x + 166, y + 66, Kt, 9, KC[1], 'start', 700)
    return b


def fig_ap():
    x0, sx = 58, 64.0
    X = (lambda t: x0 + sx * t)
    Y = (lambda v: 34 + (40 - v) * 0.908)
    yb2, hp = 264, 56                     # (나) 막 투과도 그래프의 바닥, 높이
    P = (lambda p: yb2 - hp * p)
    b = T(4, 12, '(가) 막전위의 변화', 11, INK, 'start', 700)
    bands = (('pol', 0, 1.0, '분극'), ('dep', 1.0, 1.95, '탈분극'), ('rep', 1.95, 2.95, '재분극'),
             ('hyp', 2.95, 4.6, '과분극'), ('pol', 4.6, 5.0, ''))
    for key, a, c, nm in bands:
        b += rect(f'{X(a):.1f}', 34, f'{X(c) - X(a):.1f}', Y(-90) - 34, PHASE[key], 'none', 0, 0)
        b += rect(f'{X(a):.1f}', yb2 - hp - 10, f'{X(c) - X(a):.1f}', hp + 10, PHASE[key], 'none', 0, 0)
        if nm:
            b += T((X(a) + X(c)) / 2, 30, nm, 9.5, MUTED, weight=700)
    for v, nm in ((-55, '역치 전위'), (-70, '휴지 전위')):
        b += line(x0, Y(v), X(5), Y(v), GRAY, 1, '4 3') + T(X(5) - 2, Y(v) - 3, nm, 8.5, MUTED, 'end', halo=True)
    b += line(x0, Y(0), X(5), Y(0), '#c3c8d2', 0.8)
    for v in (30, 0, -55, -70):
        b += T(x0 - 4, Y(v) + 3, f'{v:+d}'.replace('-', '−') if v else '0', 8.5, MUTED, 'end')
    b += arrow(x0, Y(-90), x0, 28, INK, 1.2, 7) + T(x0 - 50, 46, '막전위', 9, MUTED, 'start') + T(x0 - 50, 57, '(mV)', 9, MUTED, 'start')
    b += line(x0, Y(-90), X(5), Y(-90), INK, 1)
    b += _curve(ap_v, 0, 5, X, Y, INK, 2.4)
    b += arrow(X(1.0), 96, X(1.0), Y(-70) - 5, ORANGE, 1.8, 7) + T(X(1.0), 92, '자극', 9, ORANGE, weight=700)
    for t, lab, dx, dy in ((0.5, '①', 0, -8), (1.6, '②', -10, 2), (2.45, '③', 11, 0)):
        b += circle(X(t), Y(ap_v(t)), 2.6, INK, 'none', 0) + T(X(t) + dx, Y(ap_v(t)) + dy, lab, 10.5, INK, weight=700, halo=True)
    # (나) 막 투과도
    b += T(4, 178, '(나) 이온의 막 투과도', 11, INK, 'start', 700)
    pna = (lambda t: 0.03 + 0.97 * math.exp(-((t - 1.65) / 0.22) ** 2))
    pk = (lambda t: 0.08 + 0.7 * math.exp(-((t - 2.6) / (0.45 if t < 2.6 else 0.85)) ** 2))
    b += arrow(x0, yb2, x0, yb2 - hp - 12, INK, 1.2, 7) + line(x0, yb2, X(5) + 6, yb2, INK, 1.2)
    b += T(x0 - 50, 212, '투과도', 9, MUTED, 'start') + T(x0 - 50, 223, '(상댓값)', 9, MUTED, 'start')
    b += _curve(pna, 0, 5, X, P, NA[1], 2.2) + _curve(pk, 0, 5, X, P, KC[1], 2.2, '6 3')
    b += T(X(1.65) - 10, P(1) - 3, NAt, 9.5, NA[1], 'end', 700) + T(X(2.6) + 14, P(0.78) - 3, Kt, 9.5, KC[1], 'start', 700)
    for t in range(6):
        b += line(X(t), yb2, X(t), yb2 + 4, INK, 1) + T(X(t), yb2 + 14, str(t), 8.5, MUTED)
    b += T(X(5) + 8, yb2 + 14, '시간(ms)', 8.5, MUTED, 'start')
    # 오른쪽: 각 시기의 이온 통로
    mx = 430
    b += _mini_state(mx, 18, f'① 분극: 두 통로 모두 닫힘', False, False, False, False, False)
    b += _mini_state(mx, 104, f'② 탈분극: {NAt} 통로 열림', True, False, True, True, False)
    b += _mini_state(mx, 190, f'③ 재분극: {Kt} 통로 열림', False, True, False, False, True)
    return svg(650, 284, b)


# ── 역치와 이온 통로 억제 ─────────────────────────────────
def fig_threshold():
    # (가) 자극의 세기
    b = T(4, 12, '(가) 자극의 세기와 활동 전위', 11, INK, 'start', 700)
    x0, sx = 40, 25.5
    X = (lambda t: x0 + sx * t)
    Y = (lambda v: 28 + (40 - v) * 0.6)
    b += line(x0, Y(-55), X(10), Y(-55), GRAY, 1, '4 3') + T(X(10), Y(-55) - 3, '역치 전위', 8, MUTED, 'end', halo=True)
    b += arrow(x0, Y(-85), x0, 24, INK, 1.1, 6) + T(x0 + 6, 26, '막전위', 8.5, MUTED, 'start')

    def v(t):
        if 0.8 <= t < 2.4:
            return -70 + 8 * math.sin((t - 0.8) / 1.6 * math.pi)
        if t >= 6.4:
            return ap_v(t, 6.6, 0.5, 1.0, 1.0, foot=0.2)
        return ap_v(t, 3.2, 0.5, 1.0, 1.0, foot=0.2)
    b += _curve(v, 0, 10, X, Y, INK, 2.2, n=300)
    b += line(X(3.2 + 0.7), Y(30), X(6.6 + 0.7), Y(30), PURPLE, 1, '3 3') + T((X(3.9) + X(7.3)) / 2, Y(30) - 4, '높이가 같다', 8.5, PURPLE, weight=700)
    base = 136
    b += line(x0, base, X(10), base, INK, 1) + T(x0 - 4, base - 6, '자극', 8.5, MUTED, 'end')
    for t, h, nm in ((0.8, 7, '역치보다 약함'), (3.2, 15, '역치'), (6.6, 27, '역치보다 강함')):
        b += rect(f'{X(t) - 5:.1f}', base - h, 10, h, '#fbe3b8', ORANGE, 1, 1) + T(X(t), base + 12, nm, 8.5, INK)
    b += T(X(1.6), 114, '활동 전위 없음', 8.5, MUTED)
    # (나) 이온 통로를 막는 물질
    b += T(344, 12, '(나) 이온 통로를 막는 물질의 영향', 11, INK, 'start', 700)
    x0, sx = 374, 44.0
    X2 = (lambda t: x0 + sx * t)
    b += line(x0, Y(-70), X2(6), Y(-70), GRAY, 1, '4 3') + T(x0 - 4, Y(-70) + 3, '−70', 8, MUTED, 'end')
    b += arrow(x0, Y(-85), x0, 24, INK, 1.1, 6) + T(x0 + 6, 26, '막전위', 8.5, MUTED, 'start')
    b += line(x0, Y(-85), X2(6), Y(-85), INK, 1) + T(X2(6), Y(-85) + 11, '시간', 8, MUTED, 'end')

    def kblock(t):
        if t < 1.0:
            return -70
        if t < 1.95:
            return ap_v(t)
        return -70 + 100 * math.exp(-(t - 1.95) / 1.6)
    b += _curve(lambda t: ap_v(t), 0, 6, X2, Y, GRAY, 2.2)
    b += _curve(lambda t: -70 + 7 * math.exp(-((t - 1.3) / 0.3) ** 2) if t > 0.8 else -70, 0, 6, X2, Y, NA[1], 2.2, '6 3')
    b += _curve(kblock, 0, 6, X2, Y, KC[1], 2.2, '2 3')
    b += arrow(X2(1.0), Y(-30), X2(1.0), Y(-70) - 4, ORANGE, 1.6, 6) + T(X2(1.0), Y(-30) - 3, '자극', 8.5, ORANGE, weight=700)
    items = (('정상', GRAY, None), (f'{NAt} 통로를 막음', NA[1], '6 3'), (f'{Kt} 통로를 막음', KC[1], '2 3'))
    x = 380
    for nm, c, d in items:
        b += line(x, 128, x + 20, 128, c, 2.2, d) + T(x + 24, 131.5, nm, 8.5, INK, 'start')
        x += 24 + _lw(nm.replace(NAt, 'Na+').replace(Kt, 'K+'), 8.5) + 12
    return svg(650, 154, b)


# ── 신경 자극의 전도 ──────────────────────────────────────
def _sign(s):
    return '+' if s > 0 else '−'


ROW_BG = {'rest': '#faf7fd', 'ap': '#dccbf3', 'rep': '#d3e1f6'}


def _axon_row(Y, x0, x1, zones, h=28, skip=(), size=9.5):
    """축삭 돌기 한 토막. zones = [(xa, xb, 'ap'|'rep')]: 활동 전위(탈분극) 부위, 재분극 부위"""
    b = rect(x0, Y, x1 - x0, h, ROW_BG['rest'], 'none', 0, 0)
    for xa, xb, kind in zones:
        b += rect(xa, Y, xb - xa, h, ROW_BG[kind], 'none', 0, 0)
    b += line(x0, Y, x1, Y, PURPLE, 1.6) + line(x0, Y + h, x1, Y + h, PURPLE, 1.6)
    x = x0 + 9
    while x < x1 - 4:
        if not any(abs(x - s) < 7 for s in skip):
            so = -1 if any(xa <= x <= xb and k == 'ap' for xa, xb, k in zones) else 1
            b += T(x, Y - 3, _sign(so), size, INK, weight=700) + T(x, Y + 11, _sign(-so), size, INK, weight=700)
            b += T(x, Y + h - 4, _sign(-so), size, INK, weight=700) + T(x, Y + h + 11, _sign(so), size, INK, weight=700)
        x += 14
    return b


def fig_conduction():
    x0, x1, h = 58, 626, 28
    sub = (lambda n: f't<tspan dy="3" font-size="0.75em">{n}</tspan><tspan dy="-3">\u200b</tspan>')
    b = arrow(70, 10, 80, 26, ORANGE, 1.8, 7) + T(66, 12, '자극', 9, ORANGE, 'end', 700)
    b += arrow(220, 12, 460, 12, PURPLE, 2.4, 10) + T(468, 16, '신경 자극의 전도 방향', 10, PURPLE, 'start', 700)
    rows = ((40, 72), (100, 242), (160, 412))
    for k, (Y, ax) in enumerate(rows):
        w = 70
        zones = [(ax, ax + w, 'ap')] + ([(ax - w, ax, 'rep')] if k else [])
        na_x, k_x = ax + w / 2, ax - w / 2
        b += _axon_row(Y, x0, x1, zones, h, skip=(na_x, k_x) if k else (na_x,))
        b += T(26, Y + 19, sub(k + 1), 13, INK, weight=700)
        b += arrow(na_x, Y - 16, na_x, Y + 12, NA[1], 2.2, 8) + T(na_x + 6, Y - 9, NAt, 9, NA[1], 'start', 700)
        if k:
            b += arrow(k_x, Y + 12, k_x, Y - 16, KC[1], 2.2, 8) + T(k_x + 6, Y - 9, Kt, 9, KC[1], 'start', 700)
        b += arrow(ax + w - 4, Y + 15, ax + w + 34, Y + 15, PURPLE, 1.4, 6)
    ly = 220
    for x, c, nm in ((58, ROW_BG['ap'], '탈분극 (활동 전위가 일어나는 곳)'), (268, ROW_BG['rep'], '재분극'),
                     (346, ROW_BG['rest'], '분극 (휴지 상태)')):
        b += rect(x, ly - 9, 16, 11, c, PURPLE, 2, 0.8) + T(x + 21, ly, nm, 9, INK, 'start')
    b += arrow(470, ly - 4, 470 + 26, ly - 4, PURPLE, 1.4, 6) + T(500, ly, '이웃 부위로 퍼지는 양전하', 9, INK, 'start')
    return svg(650, 226, b)


def _myelin_axon(Y, x0, x1, seg, node, h=12, mh=22):
    """말이집 뉴런의 축삭 토막. 랑비에 결절의 가운데 x 좌표 목록을 함께 돌려준다."""
    b = rect(x0, Y - h / 2, x1 - x0, h, NEU[0], 'none', 0, 0)
    b += line(x0, Y - h / 2, x1, Y - h / 2, PURPLE, 1.3) + line(x0, Y + h / 2, x1, Y + h / 2, PURPLE, 1.3)
    nodes, x = [], x0 + node
    while x + seg <= x1:
        b += rect(f'{x:.1f}', Y - mh / 2, f'{seg:.1f}', mh, MYE[0], MYE[1], 8, 1.1)
        nodes.append(x + seg + node / 2)
        x += seg + node
    return b, nodes


def fig_saltatory():
    b = T(4, 14, '(가) 민말이집 신경', 11, INK, 'start', 700)
    Y1 = 52
    b += rect(40, Y1 - 6, 580, 12, NEU[0], 'none', 0, 0)
    b += line(40, Y1 - 6, 620, Y1 - 6, PURPLE, 1.3) + line(40, Y1 + 6, 620, Y1 + 6, PURPLE, 1.3)
    b += rect(208, Y1 - 6, 24, 12, AP_BG, PURPLE, 0, 1.3)
    b += arrow(46, Y1 - 14, 206, Y1 - 14, PURPLE, 1.8, 7)
    b += T(250, Y1 - 12, '활동 전위가 이웃 부위에서 차례차례 일어난다 → 느리다', 10, INK, 'start', 700)
    b += T(4, 106, '(나) 말이집 신경', 11, INK, 'start', 700)
    Y2 = 142
    ax, nodes = _myelin_axon(Y2, 40, 620, 64, 10)
    b += ax
    act = 4
    b += rect(f'{nodes[act] - 5:.1f}', Y2 - 6, 10, 12, AP_BG, PURPLE, 0, 1.3)
    prev = 42
    for nx in nodes[:act + 1]:
        b += carrow((prev, Y2 - 13), (prev + 14, Y2 - 36), (nx - 14, Y2 - 36), (nx, Y2 - 13), PURPLE, 1.6, 7)
        prev = nx
    b += callout(nodes[5], Y2 + 4, nodes[5] + 20, Y2 + 30, '랑비에 결절', 9.5, anchor='start')
    b += T(nodes[act] + 14, Y2 - 26, '랑비에 결절에서만 활동 전위 → 도약 전도 → 빠르다', 10, INK, 'start', 700)
    # 자극 지점과 같은 시간 동안 간 거리
    b += line(40, 24, 40, 180, ORANGE, 1.2, '3 3') + T(44, 190, '자극 지점', 8.5, ORANGE, 'start', 700)
    b += dim(40, 220, 74, '같은 시간 동안 간 거리', MUTED, True, 8.5)
    b += dim(40, nodes[act], 166, '같은 시간 동안 간 거리', MUTED, True, 8.5)
    return svg(650, 196, b)


def _d(n):
    """그림 속 'd₁' (아래 첨자)"""
    return f'd<tspan dy="3" font-size="0.72em">{n}</tspan><tspan dy="-3">​</tspan>'


def ref_v(t):
    """문제 풀이용 막전위 모형: 신경 자극이 도착한 뒤 0, 1, 2, 3, 4 ms에 −70, −60, +30, −80, −70 mV"""
    keys = ((0, -70, 0), (1, -60, 30), (2, 30, 0), (3, -80, 0), (4, -70, 0))
    if t <= 0:
        return -70
    if t >= 4:
        return -70
    for (ta, va, ma), (tb, vb, mb) in zip(keys, keys[1:]):
        if ta <= t <= tb:
            u = t - ta
            return (va * (2 * u ** 3 - 3 * u ** 2 + 1) + ma * (u ** 3 - 2 * u ** 2 + u)
                    + vb * (-2 * u ** 3 + 3 * u ** 2) + mb * (u ** 3 - u ** 2))
    return -70


def _ref_graph(x0, y0, w=248, h=112, tags=(), size=8.5):
    """ref_v 그래프. (x0, y0) = 왼쪽 위, tags = [(t, '이름', dx, dy)].
    −60과 −80은 세로축에 적고 점까지 점선을 긋는다. 휴지 전위 −70은 세 눈금이 붙지 않게 점선 오른쪽 끝에 적는다."""
    sx = w / 5
    X = (lambda t: x0 + sx * t)
    Y = (lambda v: y0 + (40 - v) * h / 130)
    b = ''
    for t in range(5):
        b += line(X(t), Y(40), X(t), Y(-90), '#dfe3ea', 0.8)
        b += T(X(t), Y(-90) + 12, str(t), size, MUTED)
    for t, v in ((1, -60), (3, -80)):
        b += line(x0, Y(v), X(t), Y(v), '#a9b1be', 0.9, '1.5 2.5')
    b += line(x0, Y(-70), X(4.3), Y(-70), GRAY, 0.9, '4 3') + T(X(4.3) + 3, Y(-70) + 3, '−70', size, MUTED, 'start')
    b += _axes(x0, y0, w, h, '시간(ms)', '막전위(mV)', size)
    for v in (30, 0, -60, -80):
        b += T(x0 - 4, Y(v) + 3, f'{v:+d}'.replace('-', '−') if v else '0', size, MUTED, 'end')
    b += _curve(ref_v, 0, 4.3, X, Y, INK, 2.2)
    for t in range(5):
        b += circle(X(t), Y(ref_v(t)), 2.6, INK, 'none', 0)
    for t, nm, dx, dy in tags:
        tx, ty = X(t) + dx, Y(ref_v(t)) + dy
        tw = 20 if nm.startswith('d') else 14
        lab = _d(nm[1]) if nm.startswith('d') else nm
        b += rect(f'{tx - tw / 2:.1f}', ty - 9, f'{tw:.1f}', 14, '#fff', PURPLE, 7, 1) + T(tx, ty + 2, lab, 9.5, PURPLE, weight=700)
    return b


def fig_points():
    b = T(4, 14, '(가) 자극 후 3 ms일 때 각 지점의 막전위', 11, INK, 'start', 700)
    Y, s = 74, 40
    pts = (('P', 0, '−80'), (_d(1), 2, '+30'), (_d(2), 4, '−60'), (_d(3), 6, '−70'))
    b += rect(38, Y - 7, 288, 14, NEU[0], 'none', 0, 0)
    b += line(38, Y - 7, 326, Y - 7, PURPLE, 1.4) + line(38, Y + 7, 326, Y + 7, PURPLE, 1.4)
    b += _bolt(20, 48, 0.5) + T(18, 42, '자극', 9, ORANGE, weight=700)
    for nm, d, v in pts:
        x = 56 + d * s
        b += line(x, Y - 12, x, Y + 12, INK, 1.2) + T(x, Y + 26, nm, 10.5, INK, weight=700)
        b += T(x, Y + 40, f'{d} cm', 8.5, MUTED)
        b += rect(x - 27, Y - 42, 54, 20, '#fff', PURPLE, 4, 1) + T(x, Y - 28, f'{v} mV', 10, PURPLE, weight=700)
    b += T(182, 146, '전도 속도: 2 cm/ms', 10, INK, weight=700)
    b += T(344, 14, '(나) 한 지점에 신경 자극이 도착한 뒤의 막전위', 11, INK, 'start', 700)
    b += _ref_graph(388, 40, 240, 112, ((0, 'd3', 12, -20), (1, 'd2', -6, -18), (2, 'd1', 22, 4), (3, 'P', 16, -17)))
    return svg(650, 172, b)


# ── 탐구 활동: 모식도 틀 ──────────────────────────────────
def fig_template():
    b = ''
    rows = ('① 휴지 상태', '② 왼쪽 끝을 자극한 직후', '③ 조금 지난 뒤')
    for k, nm in enumerate(rows):
        Y = 20 + k * 40
        b += T(2, Y + 17, nm, 11, INK, 'start', 700)
        b += rect(150, Y, 444, 26, '#fff', PURPLE, 2, 1.4)
        for j in range(1, 6):
            b += line(150 + j * 74, Y + 2, 150 + j * 74, Y + 24, '#cfc3e6', 0.9, '2 2')
        if k == 0:
            for j in range(6):
                b += T(187 + j * 74, Y - 5, f'구역 {j + 1}', 9, MUTED)
    return svg(600, 136, b)


# ── 문제용 그림 ───────────────────────────────────────────
def fig_q_neuron():
    """구조에 A~D를 단 작은 뉴런"""
    cx, cy = 46, 58
    outer, inner = '', ''
    for ang, L in ((150, 34), (185, 38), (215, 34), (125, 30), (240, 30)):
        a = math.radians(ang)
        o, i = _tube(f'M{cx:.1f},{cy:.1f} L{cx + L * math.cos(a):.1f},{cy + L * math.sin(a):.1f}', 2.8, sw=1.0)
        outer, inner = outer + o, inner + i
    o, i = _tube(f'M{cx},{cy} L292,{cy}', 5.0)
    outer, inner = outer + o, inner + i
    for ey in (36, 58, 80):
        o, i = _tube(f'M292,{cy} Q306,{ey} 318,{ey}', 2.2, sw=0.9)
        outer, inner = outer + o, inner + i
    b = outer + blob(cx, cy, 16, 5, 0.08, 3, NEU[0], NEU[1], 1.2) + inner
    b += ellipse(cx - 1, cy, 6.5, 6, NEU_NUC, PURPLE, 0.9)
    for ey in (36, 58, 80):
        b += circle(321, ey, 4, NEU[0], NEU[1], 1)
    segs = [(86 + k * 52, 44) for k in range(4)]
    for x, w in segs:
        b += rect(x, cy - 8, w, 16, MYE[0], MYE[1], 7, 1.1)
    b += callout(22, 34, 12, 12, 'A', 12, weight=700, anchor='middle')
    b += callout(cx + 4, cy + 12, 52, 104, 'B', 12, weight=700, anchor='middle')
    b += callout(segs[1][0] + 22, cy - 8, segs[1][0] + 22, 16, 'C', 12, weight=700, anchor='middle')
    b += callout(segs[2][0] - 4, cy + 5, segs[2][0] - 4, 104, 'D', 12, weight=700, anchor='middle')
    return svg(330, 112, b)


def fig_q_types():
    """감각기 → A → B → C → 반응기"""
    y = 60
    b = _skin(2, 30, 30, 60) + T(17, 106, '피부', 9, MUTED)
    b += rect(128, 14, 92, 84, '#f6f1fb', PURPLE, 8, 1.1, ' stroke-dasharray="4 3"') + T(174, 28, '척수', 9.5, PURPLE, weight=700)
    outer, inner = '', ''
    for d in ('M14,48 L30,58', 'M14,72 L30,62'):
        o, i = _tube(d, 1.6, sw=0.8)
        outer, inner = outer + o, inner + i
    for d in (f'M30,{y} L144,{y}', f'M80,{y} L80,{y - 16}', f'M160,{y + 10} L190,{y + 10}', f'M204,{y + 10} L300,{y + 10}'):
        o, i = _tube(d, 3.0, sw=1.0)
        outer, inner = outer + o, inner + i
    for d in (f'M144,{y} L152,{y + 6}', f'M204,{y + 10} L196,{y - 2}', f'M204,{y + 10} L198,{y + 22}',
              f'M300,{y + 10} L312,{y + 2}', f'M300,{y + 10} L312,{y + 18}'):
        o, i = _tube(d, 1.6, sw=0.8)
        outer, inner = outer + o, inner + i
    b += _muscle(322, y + 10, 16, 14)
    b += outer + circle(80, y - 22, 7, NEU[0], NEU[1], 1.1) + circle(158, y + 10, 6, NEU[0], NEU[1], 1.1)
    b += circle(206, y + 10, 8, NEU[0], NEU[1], 1.1) + inner
    b += _myelin_row(42, 72, y, 1, h=11) + _myelin_row(90, 136, y, 1, h=11) + _myelin_row(226, 292, y + 10, 2, h=11)
    b += T(322, 106, '근육', 9, MUTED)
    for L, x, yy in (('A', 66, 90), ('B', 172, 90), ('C', 258, 96)):
        b += T(x, yy, L, 12, INK, weight=700)
    return svg(340, 112, b)


def fig_q_membrane():
    """휴지 상태의 막: (가) 펌프, (나) 통로, 이온 ㉠·㉡ (무늬로만 구분)"""
    x0, x1, my, mh = 0, 300, 50, 18
    b = rect(x0, 8, x1, my - 8, OUT_BG, 'none', 0, 0) + rect(x0, my + mh, x1, 44, CYTO, 'none', 0, 0)
    gaps = ((76, 112), (186, 214))
    b += _membrane(x0, x1, my, mh, gaps)
    b += rect(77, my - 7, 34, mh + 14, '#eef0f4', MUTED, 10, 1.2)
    b += rect(185, my - 5, 10, mh + 10, '#eef0f4', MUTED, 4, 1.2) + rect(205, my - 5, 10, mh + 10, '#eef0f4', MUTED, 4, 1.2)
    b += T(94, my + mh / 2 + 4, '(가)', 9, INK, weight=700) + T(222, my + mh + 18, '(나)', 9, INK, 'start', 700)
    b += arrow(86, my + 40, 86, my - 26, INK, 1.8, 7) + arrow(102, my - 26, 102, my + 40, MUTED, 1.8, 7)
    b += arrow(200, my + 40, 200, my - 26, MUTED, 1.8, 7)
    b += T(82, my - 30, '㉠', 10, INK, 'end', 700) + T(106, my + 46, '㉡', 10, MUTED, 'start', 700)
    b += T(204, my - 30, '㉡', 10, MUTED, 'start', 700)
    b += T(4, 22, '세포 밖', 9, MUTED, 'start', 700) + T(4, my + mh + 36, '세포 안', 9, MUTED, 'start', 700)
    return svg(300, 116, b)


def fig_q_ap():
    x0, sx = 40, 50.0
    X = (lambda t: x0 + sx * t)
    Y = (lambda v: 20 + (40 - v) * 0.6)
    b = _axes(x0, 20, 250, 78, '시간(ms)', '막전위(mV)', 8.5)
    for v in (30, 0, -70):
        b += T(x0 - 4, Y(v) + 3, f'{v:+d}'.replace('-', '−') if v else '0', 8.5, MUTED, 'end')
    b += line(x0, Y(0), X(5), Y(0), '#c9ced8', 0.8, '3 3')
    b += _curve(lambda t: ap_v(t), 0, 5, X, Y, INK, 2.2)
    for t, nm in ((1.52, 't<tspan dy="2" font-size="0.75em">1</tspan>'), (2.27, 't<tspan dy="2" font-size="0.75em">2</tspan>')):
        b += line(X(t), Y(0), X(t), Y(-90), GRAY, 1, '3 3') + T(X(t), Y(-90) + 12, nm, 9.5, INK, weight=700)
    b += arrow(X(1.0), Y(-30), X(1.0), Y(-70) - 4, ORANGE, 1.5, 6) + T(X(1.0), Y(-30) - 3, '자극', 8.5, ORANGE, weight=700)
    return svg(300, 118, b)


def fig_q_points():
    """축삭 돌기의 지점과 막전위 변화 그래프 (문제용)"""
    Y, s = 24, 29
    b = rect(8, Y - 6, 264, 12, NEU[0], 'none', 0, 0)
    b += line(8, Y - 6, 272, Y - 6, PURPLE, 1.3) + line(8, Y + 6, 272, Y + 6, PURPLE, 1.3)
    for nm, d in (('P', 0), (_d(1), 2), (_d(2), 4), (_d(3), 6), (_d(4), 8)):
        x = 22 + d * s
        b += line(x, Y - 10, x, Y + 10, INK, 1.1) + T(x, Y + 21, nm, 10, INK, weight=700) + T(x, Y + 32, f'{d} cm', 8, MUTED)
    b += T(38, 12, '자극', 8.5, ORANGE, 'start', 700) + arrow(34, 6, 24, Y - 9, ORANGE, 1.4, 5)
    b += _ref_graph(44, 84, 214, 80, (), 8)
    return svg(300, 182, b)
