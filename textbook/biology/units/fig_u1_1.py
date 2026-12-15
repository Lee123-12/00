"""Ⅰ-1 생물의 특성과 생명과학: 그림

색 약속: 생물 = 초록 테두리, 바이러스 = 빨강 계열, 휴머노이드(기계) = 회색 계열로 구분한다.
특성 카드의 번호 색은 여섯 특성을 구별하기 위한 것이며, 에너지 화살표는 책 전체 약속대로 주황이다.
"""
import math

from draw import *  # noqa: F401,F403

TRAIT = [GREEN, ORANGE, PURPLE, BLUE, TEAL, RED]       # 여섯 특성 카드의 머리 색
VIR, VIR_D = '#f6d5d0', '#b0413e'                       # 바이러스 단백질 껍질
NUC_ACID = '#6a4fb3'                                    # 바이러스 유전 물질(핵산)
BACT, BACT_D = '#e3f1d8', '#5d8a3a'                     # 세균(대장균)
METAL, METAL_D = '#dfe3ea', '#6b7385'                   # 로봇
FOX_D, FOX_A = '#efcf98', '#f4f5f8'                     # 사막여우, 북극여우


# ── 작은 그림 조각 ───────────────────────────────────────
def _paramecium(cx, cy, s=1.0, rot=-12):
    """짚신벌레: 길쭉한 몸 + 섬모 + 핵"""
    b = ''
    L, W = 46, 17
    for i in range(30):
        a = 2 * math.pi * i / 30
        x, y = L * math.cos(a), W * math.sin(a)
        nx, ny = math.cos(a) / L, math.sin(a) / W
        n = math.hypot(nx, ny)
        b += line(x, y, x + 6 * nx / n, y + 6 * ny / n, '#7aa860', 0.9)
    b += path(f'M{-L},0 C{-L},{-W * 1.35} {L * 0.2},{-W * 1.25} {L},{-W * 0.1} '
              f'C{L * 0.9},{W * 1.1} {-L * 0.1},{W * 1.3} {-L},0Z', BACT, BACT_D, 1.4)
    b += ellipse(4, 1, 9, 6, NUC[0], NUC[1], 1.1)
    b += path(f'M{-8},{W * 0.55} Q{-2},{W * 0.2} {6},{W * 0.75}', 'none', BACT_D, 1.1)
    return group(b, cx, cy, s, rot)


def _cell_cluster(cx, cy, r=11):
    """다세포 생물의 세포들 (벌집 모양)"""
    b = ''
    pts = [(0, 0), (2, 0), (-2, 0), (1, 1.7), (-1, 1.7), (1, -1.7), (-1, -1.7)]
    for i, j in pts:
        x, y = cx + i * r * 0.95, cy + j * r * 0.95
        hexa = [(x + r * math.cos(math.radians(30 + 60 * k)), y + r * math.sin(math.radians(30 + 60 * k))) for k in range(6)]
        b += poly(hexa, CYTO, MEMB, 1.2)
        b += circle(x, y, 3.2, NUC[0], NUC[1], 0.9)
    return b


def _chain(x, y, n, r=5.5, color=GREEN, gap=0):
    """작은 단위(원)를 이은 큰 분자"""
    b = ''
    for k in range(n):
        b += circle(x + k * (2 * r + gap), y, r, '#fff', color, 1.4)
    return b


def _burst(cx, cy, r=9, color=ORANGE):
    """에너지 표시(별)"""
    pts = []
    for k in range(16):
        rr = r if k % 2 == 0 else r * 0.5
        a = math.pi * k / 8
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return poly(pts, '#ffd9a8', color, 1.1)


def _mimosa(cx, base, folded=False):
    """미모사 줄기 하나. folded=True면 잎이 접힌다."""
    b = line(cx, base, cx, base - 66, '#5c8a3c', 2.2)
    for k in range(5):
        y = base - 18 - k * 11
        if folded:
            b += ellipse(cx - 3.5, y - 3, 2.4, 6, '#9fd08a', '#5c8a3c', 0.9, -15)
            b += ellipse(cx + 3.5, y - 3, 2.4, 6, '#9fd08a', '#5c8a3c', 0.9, 15)
        else:
            b += ellipse(cx - 10, y, 8, 3, '#9fd08a', '#5c8a3c', 0.9, -12)
            b += ellipse(cx + 10, y, 8, 3, '#9fd08a', '#5c8a3c', 0.9, 12)
    return b


def _thermo(x, y, t='37 °C'):
    b = rect(x - 5, y, 10, 50, '#fff', MUTED, 5, 1.2)
    b += circle(x, y + 55, 8, '#f2a7a7', RED, 1.2)
    b += rect(x - 2, y + 18, 4, 34, '#f2a7a7', 'none', 2, 0)
    for k in range(5):
        b += line(x + 5, y + 8 + k * 8, x + 9, y + 8 + k * 8, MUTED, 0.9)
    b += T(x + 14, y + 22, t, 11, RED, 'start', 700)
    return b


def _tadpole(cx, cy, s=1.0):
    b = path('M2,0 C14,-7 26,6 38,-1', 'none', '#4f6b3a', 2.2)
    b += ellipse(0, 0, 8, 6.5, '#7d9b62', '#4f6b3a', 1.2)
    b += circle(-3, -2, 1.3, INK, 'none', 0)
    return group(b, cx, cy, s)


def _frog(cx, cy, s=1.0):
    """옆에서 본 개구리"""
    g, gd = '#8cc26a', '#4f7d35'
    b = path('M-4,10 C-16,12 -20,4 -10,0 L2,4Z', g, gd, 1.2)          # 뒷다리
    b += path('M-20,6 C-22,-8 -4,-16 10,-10 C20,-6 24,2 18,8 C10,13 -12,14 -20,6Z', g, gd, 1.3)
    b += circle(10, -11, 4, g, gd, 1.2) + circle(10.6, -11.4, 1.5, INK, 'none', 0)
    b += path('M12,8 L16,15 L21,15', 'none', gd, 1.6)                    # 앞다리
    b += path('M-12,10 C-20,14 -26,16 -30,15', 'none', gd, 1.8)
    return group(b, cx, cy, s)


def _amoeba(cx, cy, r=14, seed=1, pinch=0.0):
    """아메바 모양 단세포 생물. pinch > 0 이면 가운데가 잘록하게(분열 중)."""
    pts = []
    n = 44
    for i in range(n):
        a = 2 * math.pi * i / n
        rr = r * (1 + 0.1 * math.sin(5 * a + seed))
        x, y = rr * math.cos(a) * (1 + pinch * 0.9), rr * math.sin(a)
        y *= 1 - pinch * 0.85 * math.exp(-(x / (r * 0.5)) ** 2)
        pts.append((cx + x, cy + y))
    b = smooth(pts, BACT, BACT_D, 1.4)
    if pinch > 0:
        b += ellipse(cx - r * 0.7, cy, 3.6, 3.2, NUC[0], NUC[1], 0.9)
        b += ellipse(cx + r * 0.7, cy, 3.6, 3.2, NUC[0], NUC[1], 0.9)
    else:
        b += ellipse(cx, cy, 4.2, 3.6, NUC[0], NUC[1], 0.9)
    return b


def _fox(cx, cy, ear=1.0, fill=FOX_D, s=1.0):
    """여우 얼굴. ear = 귀 크기 배율"""
    d = '#8a6a3a' if fill == FOX_D else '#9aa3b5'
    b = ''
    for sx in (-1, 1):
        bx = sx * 11
        tip = (sx * (13 + 6 * ear), -14 - 24 * ear)
        b += poly([(bx - 7, -8), (bx + 7, -10), tip], fill, d, 1.3)
        b += poly([(bx - 3, -10), (bx + 4, -11), (tip[0] * 0.92, tip[1] * 0.85)], '#f6d8d0', 'none', 0)
    b += path('M-20,-10 C-22,4 -10,16 0,22 C10,16 22,4 20,-10 C12,-16 -12,-16 -20,-10Z', fill, d, 1.4)
    b += circle(-7, -2, 1.9, INK, 'none', 0) + circle(7, -2, 1.9, INK, 'none', 0)
    b += circle(0, 18, 2.4, INK, 'none', 0)
    return group(b, cx, cy, s)


# ── 개념 지도 ────────────────────────────────────────────
def concept_map():
    b = ''
    b += node(232, 4, 186, 40, '생물의 특성 6가지', '#eef7f1', GREEN, GREEN, 12.5)
    b += node(8, 74, 190, 52, '바이러스', '#fdf0ef', VIR_D, VIR_D, 12.5,
              sub='세포 밖: 결정 / 세포 안: 증식')
    b += node(232, 74, 186, 52, '생물과 비생물 구분', '#fff', MUTED, INK, 12.5, sub='여러 특성을 함께 본다')
    b += node(452, 74, 190, 52, '휴머노이드', '#f1f3f6', METAL_D, METAL_D, 12.5, sub='자극에 반응하지만 비생물')
    b += arrow(325, 45, 325, 72, MUTED, 1.6, 7)
    b += arrow(230, 100, 200, 100, MUTED, 1.6, 7) + arrow(420, 100, 450, 100, MUTED, 1.6, 7)
    b += arrow(325, 127, 325, 150, MUTED, 1.6, 7)
    b += node(178, 152, 294, 40, '생명과학: 여러 학문과 함께 생명 현상을 탐구', '#eef3ff', BLUE, BLUE, 12)
    return svg(650, 196, b)


# ── 1. 생물의 특성 ───────────────────────────────────────
def _card(x, y, k, title, icon, cap):
    w, h = 206, 176
    b = rect(x, y, w, h, '#fff', '#c9d2e3', 7, 1.1)
    b += rect(x, y, w, 26, mix(TRAIT[k], '#ffffff', 0.85), 'none', 7, 0)
    b += circle(x + 15, y + 13, 9, TRAIT[k], 'none', 0) + T(x + 15, y + 17.5, str(k + 1), 11, '#fff', weight=700)
    b += T(x + 30, y + 18, title, 12, INK, 'start', 700)
    b += icon
    for i, c in enumerate(cap):
        b += T(x + w / 2, y + 146 + i * 15, c, 10.5, MUTED)
    return b


def fig_traits():
    """생물의 여섯 가지 특성"""
    W, gx, gy = 206, 11, 10
    xs = [2, 2 + W + gx, 2 + 2 * (W + gx)]
    ys = [2, 2 + 176 + gy]
    b = ''
    # 1 세포
    x, y = xs[0], ys[0]
    ic = _paramecium(x + 56, y + 80, 0.82) + _cell_cluster(x + 158, y + 80, 11)
    ic += T(x + 56, y + 122, '단세포 생물', 10, INK) + T(x + 158, y + 122, '다세포 생물', 10, INK)
    b += _card(x, y, 0, '세포로 구성', ic, ['생물의 몸은 세포로 되어 있다.', '세포 = 구조와 기능의 단위'])
    # 2 물질대사
    x, y = xs[1], ys[0]
    r1 = y + 60
    ic = T(x + 12, r1 + 4, '동화', 11, GREEN, 'start', 700)
    ic += _chain(x + 49, r1, 3, 5) + arrow(x + 80, r1, x + 106, r1, MUTED, 1.6, 7)
    ic += _chain(x + 116, r1, 6, 5, GREEN, -2)
    ic += arrow(x + 92, r1 - 22, x + 92, r1 - 6, ORANGE, 2, 7) + T(x + 100, r1 - 13, '에너지 흡수', 9.5, ORANGE, 'start', 700)
    r2 = y + 104
    ic += T(x + 12, r2 + 4, '이화', 11, BLUE, 'start', 700)
    ic += _chain(x + 49, r2, 6, 5, BLUE, -2) + arrow(x + 98, r2, x + 124, r2, MUTED, 1.6, 7)
    ic += _chain(x + 134, r2, 3, 5, BLUE, 4)
    ic += arrow(x + 110, r2 + 6, x + 110, r2 + 22, ORANGE, 2, 7) + T(x + 118, r2 + 20, '에너지 방출', 9.5, ORANGE, 'start', 700)
    b += _card(x, y, 1, '물질대사', ic, ['동화: 광합성, 단백질 합성', '이화: 세포 호흡, 소화'])
    # 3 자극에 대한 반응과 항상성
    x, y = xs[2], ys[0]
    ic = _mimosa(x + 34, y + 110) + arrow(x + 50, y + 68, x + 74, y + 68, MUTED, 1.6, 7) + _mimosa(x + 92, y + 110, True)
    ic += T(x + 63, y + 126, '건드리면 잎이 접힌다', 9.5, INK)
    ic += _thermo(x + 150, y + 42)
    ic += T(x + 160, y + 126, '체온 유지', 9.5, INK)
    b += _card(x, y, 2, '자극에 대한 반응과 항상성', ic, ['환경 변화에 반응하고,', '몸 안의 상태를 일정하게 유지'])
    # 4 발생과 생장
    x, y = xs[0], ys[1]
    ic = circle(x + 22, y + 82, 9, '#f4f1e4', '#8a7d55', 1.2) + circle(x + 22, y + 82, 3, '#4f4a3a', 'none', 0)
    ic += arrow(x + 34, y + 82, x + 50, y + 82, MUTED, 1.4, 6)
    ic += _tadpole(x + 62, y + 82, 0.95) + arrow(x + 102, y + 82, x + 118, y + 82, MUTED, 1.4, 6)
    ic += _frog(x + 158, y + 84, 1.05)
    ic += T(x + 22, y + 108, '수정란', 10, INK) + T(x + 78, y + 108, '올챙이', 10, INK) + T(x + 158, y + 108, '개구리', 10, INK)
    b += _card(x, y, 3, '발생과 생장', ic, ['수정란이 개체가 되고(발생),', '세포 수가 늘어 자란다(생장).'])
    # 5 생식과 유전
    x, y = xs[1], ys[1]
    ic = _amoeba(x + 34, y + 80, 15) + arrow(x + 56, y + 80, x + 74, y + 80, MUTED, 1.4, 6)
    ic += _amoeba(x + 103, y + 80, 15, 2, 0.75) + arrow(x + 135, y + 80, x + 151, y + 80, MUTED, 1.4, 6)
    ic += _amoeba(x + 168, y + 66, 11, 3) + _amoeba(x + 176, y + 96, 11, 4)
    ic += T(x + 103, y + 112, '아메바의 분열', 10, INK)
    b += _card(x, y, 4, '생식과 유전', ic, ['자손을 만들고(생식), 유전 물질로', '형질을 물려준다(유전).'])
    # 6 적응과 진화
    x, y = xs[2], ys[1]
    ic = _fox(x + 56, y + 92, 1.25, FOX_D, 0.9) + _fox(x + 150, y + 92, 0.38, FOX_A, 0.9)
    ic += T(x + 56, y + 128, '사막여우: 큰 귀', 10, INK) + T(x + 150, y + 128, '북극여우: 작은 귀', 10, INK)
    b += _card(x, y, 5, '적응과 진화', ic, ['', ''])
    b += T(xs[2] + 103, ys[1] + 146, '큰 귀로 열을 내보내고,', 10.5, MUTED)
    b += T(xs[2] + 103, ys[1] + 161, '작은 귀로 열 손실을 줄인다.', 10.5, MUTED)
    return svg(650, 2 * 176 + gy + 4, b)


# ── 2. 바이러스 ──────────────────────────────────────────
def _phage(x, y, s=1.0, rot=0, dna=True, empty=False):
    """박테리오파지. (x, y) = 꼬리 끝(기판). 머리는 위쪽."""
    b = ''
    hx, hy, hr = 0, -62, 17
    hexa = [(hx + hr * math.cos(math.radians(90 + 60 * k)), hy + hr * math.sin(math.radians(90 + 60 * k))) for k in range(6)]
    b += poly(hexa, '#fff' if empty else VIR, VIR_D, 1.5)
    if dna and not empty:
        b += path('M-9,-66 C-4,-76 4,-50 8,-62 C11,-72 -6,-72 -8,-58 C-9,-50 6,-50 6,-58', 'none', NUC_ACID, 1.6)
    b += rect(-3.5, -45, 7, 4, VIR_D, 'none', 1, 0)                           # 목
    b += rect(-5, -41, 10, 33, VIR, VIR_D, 1.5, 1.3)                         # 꼬리 집
    for k in range(5):
        b += line(-5, -36 + k * 6, 5, -36 + k * 6, VIR_D, 0.8)
    b += rect(-9, -8, 18, 5, VIR_D, 'none', 1, 0)                            # 기판
    for sx in (-1, 1):
        b += path(f'M{sx * 7},-5 L{sx * 20},-18 L{sx * 25},4', 'none', VIR_D, 1.4)
        b += path(f'M{sx * 4},-4 L{sx * 13},-14 L{sx * 15},6', 'none', VIR_D, 1.2)
    return group(b, x, y, s, rot)


def _corona(cx, cy, r=34):
    b = ''
    for k in range(16):
        a = 2 * math.pi * k / 16
        x1, y1 = cx + r * math.cos(a), cy + r * math.sin(a)
        x2, y2 = cx + (r + 9) * math.cos(a), cy + (r + 9) * math.sin(a)
        b += line(x1, y1, x2, y2, VIR_D, 1.6)
        b += circle(x2 + 2 * math.cos(a), y2 + 2 * math.sin(a), 3.2, '#e88a7f', VIR_D, 0.9)
    b += circle(cx, cy, r, '#fdecea', VIR_D, 1.6)
    b += circle(cx, cy, r - 4, 'none', '#e6a59c', 1, '3 2')
    b += path(f'M{cx - 18},{cy + 4} C{cx - 12},{cy - 16} {cx - 2},{cy + 18} {cx + 6},{cy - 2} '
              f'C{cx + 12},{cy - 16} {cx + 20},{cy + 6} {cx + 14},{cy + 14}', 'none', NUC_ACID, 1.8)
    return b


def _tmv(x, y, L=150, h=22):
    """담배 모자이크 바이러스: 막대 모양 (가운데 일부를 잘라 RNA를 보인다)"""
    b = rect(x, y, L, h, VIR, VIR_D, 4, 1.4)
    for k in range(1, int(L / 7)):
        xx = x + k * 7
        if x + L * 0.42 < xx < x + L * 0.62:
            continue
        b += line(xx, y + 1.5, xx - 3, y + h - 1.5, VIR_D, 0.7)
    b += rect(x + L * 0.42, y + 2, L * 0.2, h - 4, '#fff', 'none', 0, 0)
    d = f'M{x + L * 0.42:.1f},{y + h / 2:.1f}'
    for k in range(6):
        xx = x + L * 0.42 + (k + 0.5) * L * 0.2 / 6
        d += f' Q{xx:.1f},{y + (3 if k % 2 == 0 else h - 3):.1f} {x + L * 0.42 + (k + 1) * L * 0.2 / 6:.1f},{y + h / 2:.1f}'
    b += path(d, 'none', NUC_ACID, 1.8)
    return b


def _ecoli(cx, cy, L=120, H=56, flag=True):
    """대장균(세균): 세포벽, 세포막, DNA, 리보솜, 편모"""
    b = ''
    if flag:
        b += path(f'M{cx + L / 2},{cy} C{cx + L / 2 + 14},{cy - 14} {cx + L / 2 + 24},{cy + 12} {cx + L / 2 + 38},{cy - 2} '
                  f'C{cx + L / 2 + 48},{cy - 12} {cx + L / 2 + 56},{cy + 8} {cx + L / 2 + 62},{cy}', 'none', BACT_D, 1.3)
    b += rect(cx - L / 2, cy - H / 2, L, H, BACT, BACT_D, H / 2, 2.2)
    b += rect(cx - L / 2 + 5, cy - H / 2 + 5, L - 10, H - 10, '#f4faef', '#8fb46d', H / 2 - 5, 1)
    b += path(f'M{cx - 26},{cy - 4} C{cx - 18},{cy - 18} {cx},{cy + 14} {cx + 8},{cy - 6} C{cx + 14},{cy - 18} '
              f'{cx + 30},{cy} {cx + 18},{cy + 10} C{cx + 6},{cy + 18} {cx - 20},{cy + 14} {cx - 26},{cy - 4}Z',
              'none', NUC_ACID, 1.5)
    for dx, dy in ((-40, -10), (-34, 12), (-14, 16), (34, -12), (40, 8), (24, 16), (-4, -16), (14, -18)):
        b += circle(cx + dx, cy + dy, 1.8, '#7a8f63', 'none', 0)
    return b


def fig_virus():
    """여러 가지 바이러스의 구조와 세균(대장균) 비교"""
    b = ''
    b += _phage(70, 168, 1.35)
    b += callout(78, 85, 120, 60, '단백질 껍질', 10.5)
    b += callout(72, 76, 120, 82, '유전 물질(DNA)', 10.5)
    b += callout(76, 130, 120, 128, '꼬리', 10.5)
    b += callout(96, 168, 120, 168, '꼬리 섬유', 10.5)
    b += T(70, 204, '박테리오파지', 11.5, INK, weight=700)
    b += _corona(262, 108)
    b += callout(296, 80, 318, 56, '돌기 단백질', 10.5)
    b += callout(280, 112, 318, 132, '유전 물질(RNA)', 10.5)
    b += T(262, 204, '코로나19 바이러스', 11.5, INK, weight=700)
    b += _tmv(342, 98, 118, 22)
    b += callout(360, 98, 372, 76, '단백질 껍질', 10.5)
    b += callout(412, 110, 422, 140, '유전 물질(RNA)', 10.5)
    b += T(401, 204, '담배 모자이크 바이러스', 11.5, INK, weight=700)
    b += line(486, 16, 486, 210, GRAY, 1, '4 3')
    b += _ecoli(548, 108, 96, 50)
    b += callout(510, 90, 506, 60, '세포벽·세포막', 10.5, anchor='start')
    b += callout(560, 112, 560, 150, '유전 물질(DNA)', 10.5, anchor='middle')
    b += T(570, 204, '대장균(세균)', 11.5, GREEN, weight=700)
    b += T(244, 18, '바이러스: 세포가 아니다 (약 20~300 nm)', 11.5, VIR_D, weight=700)
    b += T(570, 18, '세균: 세포로 된 생물 (약 2 μm)', 11.5, GREEN, weight=700)
    return svg(650, 214, b)


def _host(x, y, w=104, h=58, broken=False):
    b = rect(x, y, w, h, BACT, BACT_D, 22, 1.8)
    if broken:   # 세포벽이 찢어진 자리 (위쪽 V자 틈)
        for x1, x2 in ((x + 30, x + 50), (x + 62, x + 80)):
            m = (x1 + x2) / 2
            b += poly([(x1, y - 2), (x2, y - 2), (m, y + 12)], '#fff', 'none', 0)
            b += line(x1, y, m, y + 12, BACT_D, 1.6) + line(m, y + 12, x2, y, BACT_D, 1.6)
    return b


def _squig(x, y, c=NUC_ACID):
    return path(f'M{x - 7},{y} C{x - 4},{y - 6} {x - 1},{y + 6} {x + 2},{y} C{x + 4},{y - 5} {x + 7},{y + 4} {x + 8},{y}',
                'none', c, 1.5)


def _cycle_panel(k, hx, hy):
    """증식 과정의 k번째 단계(0~4). (hx, hy) = 숙주 세포의 왼쪽 위"""
    b = _host(hx, hy, 104, 60, broken=(k == 4))
    if k == 0:
        b += _phage(hx + 52, hy - 1, 0.62)
    elif k == 1:
        b += _phage(hx + 52, hy - 1, 0.62, empty=True)
        b += path(f'M{hx + 52},{hy + 2} C{hx + 44},{hy + 16} {hx + 62},{hy + 22} {hx + 50},{hy + 36}', 'none', NUC_ACID, 1.8)
    elif k == 2:
        for dx, dy in ((26, 18), (52, 30), (78, 20), (36, 44), (70, 44)):
            b += _squig(hx + dx, hy + dy)
        for dx, dy in ((18, 34), (84, 34), (56, 14)):
            hexa = [(hx + dx + 6 * math.cos(math.radians(90 + 60 * j)), hy + dy + 6 * math.sin(math.radians(90 + 60 * j)))
                    for j in range(6)]
            b += poly(hexa, VIR, VIR_D, 1)
        b += rect(hx + 44, hy + 46, 3, 9, VIR, VIR_D, 1, 0.8) + rect(hx + 58, hy + 8, 3, 9, VIR, VIR_D, 1, 0.8)
    elif k == 3:
        for dx, dy, r in ((28, 50, -10), (52, 52, 6), (76, 50, 14), (40, 30, 0), (66, 30, -6)):
            b += _phage(hx + dx, hy + dy, 0.34, r)
    else:
        for dx, dy, r in ((26, 50, -20), (84, 52, 15), (38, -8, -30), (74, -12, 25), (54, 34, 0)):
            b += _phage(hx + dx, hy + dy, 0.34, r)
    return b


def fig_virus_cycle():
    """박테리오파지가 대장균 안에서 증식하는 과정"""
    W = 128
    b = ''
    cap = [('① 붙기', '숙주 세포 표면에 붙는다'), ('② 유전 물질 넣기', 'DNA만 세포 안으로'),
           ('③ 복제와 합성', '숙주의 효소로 DNA와 단백질'),
           ('④ 조립', '새 바이러스가 만들어진다'), ('⑤ 방출', '세포를 터뜨리고 나온다')]
    for k in range(5):
        x0 = 4 + k * W
        b += _cycle_panel(k, x0 + 10, 92)
        b += T(x0 + 62, 178, cap[k][0], 11.5, INK, weight=700)
        b += T(x0 + 62, 194, cap[k][1], 10, MUTED)
        if k < 4:
            b += arrow(x0 + 117, 122, x0 + 136, 122, MUTED, 1.5, 6)
    b += T(325, 16, '바이러스는 숙주 세포 밖에서는 아무 변화가 없고, 숙주 세포 안에서만 증식한다.', 11, VIR_D, weight=700)
    return svg(650, 202, b)


def fig_q_cycle():
    """문제: 바이러스 증식 과정의 일부 (가)~(다)"""
    b = ''
    for n, (k, lab) in enumerate(((1, '(가)'), (2, '(나)'), (4, '(다)'))):
        x0 = 6 + n * 150
        b += _cycle_panel(k, x0 + 14, 60)
        b += T(x0 + 66, 146, lab, 12, INK, weight=700)
        if n < 2:
            b += arrow(x0 + 124, 90, x0 + 158, 90, MUTED, 1.5, 6)
    return svg(462, 152, b).replace('width="462" height="152"', 'width="393" height="129"', 1)


# ── 3. 휴머노이드 ────────────────────────────────────────
def _robot(cx, top, s=1.0):
    m, md = METAL, METAL_D
    b = ''
    b += rect(-26, 0, 52, 44, m, md, 10, 1.6)                                 # 머리
    b += circle(-11, 20, 6, '#fff', md, 1.3) + circle(-11, 20, 2.6, BLUE, 'none', 0)
    b += circle(11, 20, 6, '#fff', md, 1.3) + circle(11, 20, 2.6, BLUE, 'none', 0)
    b += rect(-34, 14, 8, 14, md, 'none', 3, 0) + rect(26, 14, 8, 14, md, 'none', 3, 0)   # 마이크
    b += rect(-9, 33, 18, 4, '#9aa3b5', 'none', 2, 0)
    b += rect(-6, 44, 12, 8, m, md, 2, 1.2)                                   # 목
    b += rect(-40, 52, 80, 92, m, md, 12, 1.6)                                # 몸통
    b += rect(-26, 62, 52, 26, '#eef3ff', BLUE, 4, 1.2)                       # 컴퓨터
    for k in range(4):
        b += line(-20 + k * 13, 68, -20 + k * 13, 82, BLUE, 1)
    b += rect(-16, 98, 32, 36, '#fff4cc', '#c58a00', 4, 1.2)                  # 전지
    b += rect(-6, 94, 12, 5, '#c58a00', 'none', 1, 0)
    b += T(0, 121, '+', 14, '#c58a00', weight=700)
    for sx in (-1, 1):                                                        # 팔
        b += circle(sx * 46, 62, 7, '#cfd5df', md, 1.3)
        b += rect(-6 + sx * 54, 64, 12, 44, m, md, 5, 1.4)
        b += circle(sx * 54, 112, 6, '#cfd5df', md, 1.3)
        b += rect(-5 + sx * 54, 116, 10, 32, m, md, 5, 1.4)
        b += rect(-7 + sx * 54, 148, 14, 10, '#cfd5df', md, 3, 1.2)
    for sx in (-1, 1):                                                        # 다리
        b += circle(sx * 20, 150, 7, '#cfd5df', md, 1.3)
        b += rect(-8 + sx * 20, 154, 16, 40, m, md, 5, 1.4)
        b += circle(sx * 20, 198, 7, '#cfd5df', md, 1.3)
        b += rect(-7 + sx * 20, 202, 14, 34, m, md, 5, 1.4)
        b += rect(-12 + sx * 20, 236, 26, 9, md, 'none', 3, 0)
    return group(b, cx, top, s)


def fig_humanoid():
    """휴머노이드의 구조와 기능 (사람의 기관과 비교)"""
    cx, top, s = 132, 8, 0.86
    b = _robot(cx, top, s)

    def P(x, y):
        return cx + x * s, top + y * s
    items = [((-11, 20), '카메라', '눈처럼 빛을 받아들인다'),
             ((30, 21), '마이크', '귀처럼 소리를 받아들인다'),
             ((10, 75), '컴퓨터(인공 지능)', '뇌처럼 정보를 처리한다'),
             ((10, 118), '전지', '전기 에너지를 공급한다(충전)'),
             ((54, 112), '관절과 모터', '근육과 뼈처럼 몸을 움직인다'),
             ((56, 152), '압력 센서', '피부처럼 닿는 것을 느낀다')]
    for k, ((x, y), name, desc) in enumerate(items):
        px, py = P(x, y)
        ty = 22 + k * 33
        b += callout(px, py, 236, ty, '', 10, dot=True)
        b += T(240, ty + 4, name, 11, INK, 'start', 700) + T(240, ty + 18, desc, 10, MUTED, 'start')
    bx = 440
    b += rect(bx, 20, 200, 186, '#fff', '#c9d2e3', 8, 1.1)
    b += T(bx + 100, 42, '생물과 다른 점', 12, RED, weight=700)
    for k, t in enumerate(['세포로 되어 있지 않다.', '물질대사를 하지 않는다.', '스스로 자라지 않는다.',
                           '자손을 만들지 못한다.', '세대를 거쳐 진화하지 않는다.']):
        b += T(bx + 16, 70 + k * 27, '✗ ' + t, 11, INK, 'start')
    return svg(650, 222, b)


# ── 4. 생명과학의 특성 ──────────────────────────────────
def fig_fields():
    """생명과학과 다른 학문의 연계"""
    cx, cy = 325, 112
    b = ''
    boxes = [(-218, -76, '화학', '효소, DNA의 화학 구조', ORANGE),
             (0, -88, '물리학', '현미경, X선 사진, MRI', BLUE),
             (218, -76, '정보 과학', '유전체 분석, 인공 지능', PURPLE),
             (-218, 76, '공학', '유전자 재조합, 인공 장기', TEAL),
             (0, 88, '의학·약학', '백신, 새로운 약', RED),
             (218, 76, '지구과학·환경', '생태계 보전, 기후 변화', GREEN)]
    for dx, dy, name, ex, c in boxes:
        b += line(cx, cy, cx + dx * 0.8, cy + dy * 0.8, '#c9d2e3', 1.6)
    b += ellipse(cx, cy, 70, 30, '#eef7f1', GREEN, 2)
    b += T(cx, cy + 6, '생명과학', 15, GREEN, weight=700)
    for dx, dy, name, ex, c in boxes:
        x, y = cx + dx - 92, cy + dy - 22
        b += rect(x, y, 184, 44, '#fff', c, 7, 1.5)
        b += T(x + 92, y + 18, name, 12, c, weight=700) + T(x + 92, y + 35, ex, 10, MUTED)
    return svg(650, 226, b)


def fig_timeline():
    """생명과학의 주요 성과"""
    ev = [('1665', '훅', '세포 발견', ''), ('1859', '다윈', '『종의 기원』', ''),
          ('1865', '멘델', '유전 법칙', ''), ('1928', '플레밍', '페니실린 발견', ''),
          ('1953', '왓슨·크릭', 'DNA 이중 나선', '+ 물리학(X선)'), ('1973', '코언·보이어', '유전자 재조합', '+ 공학'),
          ('2003', '인간 유전체', '사업 완성', '+ 정보 과학'), ('2012', '유전자 가위', '크리스퍼', '+ 화학'),
          ('2020', 'mRNA 백신,', '알파폴드', '+ 의학, 인공 지능')]
    b = arrow(8, 98, 644, 98, MUTED, 2, 9)
    for k, (yr, a, c, tag) in enumerate(ev):
        x = 40 + k * 71
        up = k % 2 == 0
        b += circle(x, 98, 5.5, '#fff', BLUE if not tag else PURPLE, 2)
        b += T(x, 98 + (-12 if not up else 22), yr, 10.5, INK, weight=700)
        y0 = 46 if up else 132
        b += line(x, 98 + (-6 if up else 6), x, y0 + (14 if up else -14), '#c9d2e3', 1)
        b += T(x, y0 - 6 if up else y0 + 6, a, 10.5, INK, weight=700)
        b += T(x, y0 + 8 if up else y0 + 20, c, 10, INK)
        if tag:
            b += T(x, y0 + 22 if up else y0 + 34, tag, 9.5, PURPLE, weight=700)
    return svg(650, 176, b)
