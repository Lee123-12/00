"""Ⅰ-3 물질대사와 에너지: 그림

색 약속: 에너지의 흐름 = 주황(ORANGE) 화살표, 물질의 이동 = 파랑(BLUE) 화살표 (책 전체 약속).
동화 작용 = 초록 계열(ANA), 이화 작용 = 빨강 계열(CATA)로 이름과 테두리를 나눈다.
ATP의 인산 = 노란 원 Ⓟ, 아데노신 = 연보라 둥근 상자 A.
작은 분자(구슬)와 큰 분자(구슬 사슬): 아미노산·포도당 등 단위체 = 연파랑 구슬(BEAD).
"""
import math

from draw import *  # noqa: F401,F403

ANA, CATA = '#2f8a4c', '#c0453b'          # 동화, 이화 (글자·테두리)
ANA_F, CATA_F = '#e4f4e8', '#fbe5e2'
BEAD = ('#cfe0fb', '#3d6fb0')
PH = ('#fff1b8', '#c99a12')               # 인산
ADN = ('#e7def5', PURPLE)                 # 아데노신
FLAME = ('#ffd27a', '#e0731b')
HEAT = '#d9534f'


# ── 작은 그림 조각 ───────────────────────────────────────
def _beads(x, y, n, r=6, gap=2, chain=True, fill=BEAD[0], stroke=BEAD[1]):
    """구슬 n개. chain=True면 이어진 사슬(큰 분자), False면 떨어진 구슬(작은 분자). (x, y) = 첫 구슬 중심"""
    b = ''
    step = 2 * r + (gap if chain else r * 1.2)
    if chain:
        b += line(x, y, x + (n - 1) * step, y, stroke, 2)
    for k in range(n):
        yy = y + (0 if chain else (k % 2) * r * 0.9 - r * 0.45)
        b += circle(x + k * step, yy, r, fill, stroke, 1.2)
    return b


def _phos(x, y, r=8.5):
    return circle(x, y, r, PH[0], PH[1], 1.4) + T(x, y + 3.8, 'P', 10, '#8a6a00', weight=700)


def _atp(x, y, n=3, s=1.0):
    """ATP(n=3), ADP(n=2) 모형: 아데노신(A) + 인산 n개. (x, y) = A 상자의 왼쪽 가운데"""
    b = rect(0, -11, 26, 22, ADN[0], ADN[1], 7, 1.4) + T(13, 4.5, 'A', 12, PURPLE, weight=700)
    for k in range(n):
        cx = 38 + k * 21
        b += line(cx - 12.5, 0, cx - 8.5, 0, PH[1], 2) + _phos(cx, 0)
    return group(b, x, y, s)


def _chloro_big(cx, cy, l=112, w=56):
    """크게 그린 엽록체: 바깥막·안쪽막 + 그라나(틸라코이드 더미) 5개와 이를 잇는 막"""
    b = ellipse(cx, cy, l / 2, w / 2, CHLO[0], CHLO[1], 1.6) + ellipse(cx, cy, l / 2 - 4, w / 2 - 4, 'none', '#7fbf86', 1)
    xs = [cx - l * 0.3 + k * l * 0.15 for k in range(5)]
    for k, x in enumerate(xs):
        y0 = cy + (5 if k % 2 else -5)
        for j in range(4):
            b += rect(f'{x - 6:.1f}', f'{y0 - 8 + j * 4.2:.1f}', 12, 3.2, '#5fae6a', '#3f8a4a', 1.2, 0.5)
        if k < 4:
            y1 = cy + (-5 if k % 2 else 5)
            b += line(x + 6, y0, xs[k + 1] - 6, y1, '#5fae6a', 1)
    return b


def _flame(x, y, s=1.0):
    b = path('M0,0 C-14,-6 -12,-22 -4,-32 C-4,-22 2,-22 4,-30 C14,-18 14,-6 0,0Z', FLAME[0], FLAME[1], 1.4)
    b += path('M0,-3 C-6,-6 -5,-14 -1,-19 C0,-13 3,-13 4,-17 C8,-10 6,-5 0,-3Z', '#fff1c2', 'none', 0)
    return group(b, x, y, s)


def _sun(x, y, r=12):
    b = ''
    for k in range(10):
        a = math.radians(k * 36)
        b += line(x + (r + 3) * math.cos(a), y + (r + 3) * math.sin(a), x + (r + 9) * math.cos(a), y + (r + 9) * math.sin(a),
                  '#e0a21a', 1.6)
    return b + circle(x, y, r, '#ffd65c', '#e0a21a', 1.4)


def _thermo(x, y, h=40, level=0.6, c=HEAT):
    """온도계 (x, y) = 구부 중심"""
    b = rect(x - 4, y - h, 8, h, '#fff', MUTED, 4, 1.2) + circle(x, y, 7, c, MUTED, 1.2)
    b += rect(x - 1.8, y - h * level, 3.6, h * level, c, 'none', 1.5, 0)
    for k in range(1, 5):
        b += line(x + 4, y - h * k / 5, x + 7, y - h * k / 5, MUTED, 0.8)
    return b


def _arm(x, y, s=1.0):
    """굽힌 팔 (근육 운동): 위팔 + 아래팔 + 주먹, 위팔의 근육이 부풀어 있다."""
    b = path('M-22,12 L8,12 Q16,12 16,4 L16,-12', 'none', '#b98a68', 11) + path('M-22,12 L8,12 Q16,12 16,4 L16,-12', 'none', '#f6dcc8', 8.4)
    b += ellipse(-5, 7, 11, 7, '#f2b8ad', '#b5524a', 1.3)
    b += circle(16, -17, 7, '#f6dcc8', '#b98a68', 1.3)
    return group(b, x, y, s)


def _firefly(x, y, s=1.0):
    b = circle(0, 0, 13, '#fff7c2', 'none', 0) + ellipse(0, 0, 9, 5, '#f5e35a', '#b9a21d', 1.1)
    b += ellipse(-10, -1, 6, 4.4, '#5b4a3a', '#3b2f25', 1) + circle(-15, -2, 3, '#3b2f25', 'none', 0)
    b += ellipse(-6, -7, 7, 3, '#e8eef8', '#8fa9cf', 0.8, -25) + ellipse(-6, 5, 7, 3, '#e8eef8', '#8fa9cf', 0.8, 25)
    return group(b, x, y, s)


def _pump(x, y, s=1.0):
    """세포막의 운반 단백질 (물질 운반)"""
    b = rect(-34, -8, 68, 16, '#f3ebdd', MEMB, 3, 1.2)
    b += rect(-8, -14, 16, 28, '#d8e7f7', BLUE, 4, 1.3)
    b += arrow(0, 22, 0, -24, BLUE, 1.8, 6) + circle(0, 26, 3, BLUE, 'none', 0)
    return group(b, x, y, s)


def _wave(x, y, s=1.0):
    """소리 (발성)"""
    b = path('M0,-8 L8,-8 L16,-16 L16,16 L8,8 L0,8Z', '#e7def5', PURPLE, 1.3)
    for k, r in enumerate((10, 16, 22)):
        b += path(f'M{18 + r * 0.5:.1f},{-r * 0.8:.1f} Q{20 + r:.1f},0 {18 + r * 0.5:.1f},{r * 0.8:.1f}', 'none', PURPLE, 1.3)
    return group(b, x, y, s)


# ── 개념 지도 ────────────────────────────────────────────
def concept_map():
    b = _sun(22, 40, 13)
    steps = [(50, '광합성', '엽록체', '빛에너지 → 화학 에너지', ANA, ANA_F),
             (212, '포도당', '', '화학 에너지 저장', INK, '#fff'),
             (334, '세포 호흡', '미토콘드리아', '화학 에너지 → ATP, 열', CATA, CATA_F),
             (496, 'ATP', '', '생명 활동에 쓰임', PURPLE, ADN[0])]
    for x, nm, where, sub, c, fc in steps:
        w = 136 if where else 96
        b += rect(x, 14, w, 52, fc, c, 8, 1.5)
        b += T(x + w / 2, 34, nm + (f' <tspan font-size="10" fill="{MUTED}" font-weight="400">({where})</tspan>' if where else ''),
               12.5, c, weight=700)
        b += T(x + w / 2, 54, sub, 10, MUTED)
    for x0, x1 in ((36, 48), (188, 210), (310, 332), (472, 494), (594, 606)):
        b += arrow(x0, 40, x1, 40, ORANGE, 2.2, 7)
    b += T(626, 36, '생명', 11.5, INK, weight=700) + T(626, 50, '활동', 11.5, INK, weight=700)
    b += line(50, 78, 186, 78, ANA, 1.2) + T(118, 94, '동화 작용 (에너지 흡수)', 10.5, ANA, weight=700)
    b += line(334, 78, 470, 78, CATA, 1.2) + T(402, 94, '이화 작용 (에너지 방출)', 10.5, CATA, weight=700)
    b += T(320, 114, '물질대사 과정에서 에너지는 형태를 바꾸어 ATP에 저장되었다가 생명 활동에 쓰인다.', 11, INK, weight=700)
    return svg(650, 122, b)


# ── 1. 물질대사 ──────────────────────────────────────────
def fig_beads():
    """동화 작용과 이화 작용: 작은 분자(구슬)와 큰 분자(구슬 사슬)"""
    b = ''
    for small, big, y in (('아미노산', '단백질', 30), ('포도당', '글라이코젠', 108)):
        b += _beads(24, y, 4, 7, chain=False) + T(54, y + 26, small, 10.5, INK, weight=700)
        b += _beads(466, y, 8, 7, 2) + T(536, y + 26, big, 10.5, INK, weight=700)
    b += arrow(150, 62, 440, 62, ANA, 3, 10) + T(295, 53, '동화 작용 (합성)', 11.5, ANA, 'middle', 700)
    b += arrow(440, 84, 150, 84, CATA, 3, 10) + T(295, 103, '이화 작용 (분해)', 11.5, CATA, 'middle', 700)
    b += arrow(190, 34, 210, 58, ORANGE, 2.2, 7) + T(186, 34, '에너지 흡수', 9.5, ORANGE, 'end', 700)
    b += arrow(330, 88, 350, 112, ORANGE, 2.2, 7) + T(354, 116, '에너지 방출', 9.5, ORANGE, 'start', 700)
    b += T(24, 156, '작은 분자', 10, MUTED, 'start') + T(626, 156, '큰 분자', 10, MUTED, 'end')
    return svg(650, 162, b)


def _egraph(ox, title, up, c, ex_lo, ex_hi, note):
    """에너지 그래프 한 칸. up=True면 생성물의 에너지가 더 높다(동화)."""
    b = T(ox + 150, 14, title, 12, c, weight=700)
    x0, y0, w, h = ox + 30, 26, 250, 130
    b += arrow(x0, y0 + h, x0, y0 - 2, INK, 1.4, 7) + arrow(x0, y0 + h, x0 + w, y0 + h, INK, 1.4, 7)
    b += T(x0 - 8, y0 + 14, '에', 10, MUTED, 'end') + T(x0 - 8, y0 + 27, '너', 10, MUTED, 'end') + T(x0 - 8, y0 + 40, '지', 10, MUTED, 'end')
    b += T(x0 + w - 4, y0 + h + 16, '반응 진행 →', 9.5, MUTED, 'end')
    hi, lo = y0 + 26, y0 + h - 30
    ya, yb = (lo, hi) if up else (hi, lo)
    b += line(x0 + 14, ya, x0 + 86, ya, INK, 2.4) + line(x0 + 164, yb, x0 + 236, yb, INK, 2.4)
    b += T(x0 + 50, ya - 7, '반응물', 10, INK, weight=700) + T(x0 + 200, yb - 7, '생성물', 10, INK, weight=700)
    b += T(x0 + 50, ya + 15, ex_lo, 9.5, MUTED) + T(x0 + 200, yb + 15, ex_hi, 9.5, MUTED)
    b += line(x0 + 125, ya, x0 + 160, ya, GRAY, 0.8, '2 2')
    b += arrow(x0 + 146, ya, x0 + 146, yb + (3 if up else -3), ORANGE, 2.6, 8)
    b += T(x0 + 140, (ya + yb) / 2 + 4, note, 10.5, ORANGE, 'end', 700)
    return b


def fig_energy():
    """동화 작용과 이화 작용의 에너지 출입"""
    b = _egraph(0, '동화 작용', True, ANA, '아미노산', '단백질', '에너지 흡수')
    b += _egraph(330, '이화 작용', False, CATA, '포도당 + 산소', '이산화 탄소 + 물', '에너지 방출')
    return svg(650, 178, b)


# ── 2. 광합성과 세포 호흡 ─────────────────────────────────
def fig_cycle():
    """엽록체의 광합성과 미토콘드리아의 세포 호흡"""
    b = _sun(40, 36, 15)
    b += arrow(60, 48, 112, 82, ORANGE, 2.6, 9) + T(94, 52, '빛에너지', 10.5, ORANGE, 'start', 700)
    b += _chloro_big(170, 112, 116, 60)
    b += mito(480, 112, 120, 60, 0)
    b += T(170, 164, '엽록체', 12, ANA, weight=700) + T(480, 164, '미토콘드리아', 12, CATA, weight=700)
    b += T(170, 180, '광합성 (동화 작용)', 10.5, MUTED) + T(480, 180, '세포 호흡 (이화 작용)', 10.5, MUTED)
    # 물질 이동 (파랑)
    b += path('M232,92 C290,64 360,64 418,92', 'none', BLUE, 2.4) + arrow(410, 88, 420, 93, BLUE, 2.4, 9)
    b += path('M418,132 C360,160 290,160 232,132', 'none', BLUE, 2.4) + arrow(240, 136, 230, 131, BLUE, 2.4, 9)
    b += T(325, 62, '포도당, 산소', 11.5, BLUE, weight=700) + T(325, 170, '이산화 탄소, 물', 11.5, BLUE, weight=700)
    # 에너지 (주황)
    b += arrow(544, 96, 600, 70, ORANGE, 2.6, 9) + T(604, 70, 'ATP', 12, PURPLE, 'start', 700)
    b += arrow(544, 128, 600, 152, ORANGE, 2.6, 9) + T(604, 158, '열', 12, HEAT, 'start', 700)
    b += T(604, 86, '(생명 활동)', 9.5, MUTED, 'start') + T(624, 158, '(체온)', 9.5, MUTED, 'start')
    return svg(650, 188, b)


def _steps_graph(ox, title, c, stairs):
    b = T(ox + 150, 14, title, 12, c, weight=700)
    x0, y0, w, h = ox + 30, 26, 260, 140
    b += arrow(x0, y0 + h, x0, y0 - 2, INK, 1.4, 7) + arrow(x0, y0 + h, x0 + w, y0 + h, INK, 1.4, 7)
    b += T(x0 - 8, y0 + 14, '에', 10, MUTED, 'end') + T(x0 - 8, y0 + 27, '너', 10, MUTED, 'end') + T(x0 - 8, y0 + 40, '지', 10, MUTED, 'end')
    b += T(x0 + w - 4, y0 + h + 16, '반응 진행 →', 9.5, MUTED, 'end')
    top, bot = y0 + 18, y0 + h - 18
    b += T(x0 + 34, top - 6, '포도당', 10, INK, weight=700) + T(x0 + w - 40, bot + 14, '이산화 탄소 + 물', 9.5, INK, 'middle', 700)
    if not stairs:
        b += line(x0 + 10, top, x0 + 70, top, INK, 2.4) + line(x0 + 70, top, x0 + 90, bot, INK, 2.4)
        b += line(x0 + 90, bot, x0 + w - 14, bot, INK, 2.4)
        b += _flame(x0 + 132, top + 70, 1.5)
        for k, a in enumerate((-60, -30, 0, 30, 60)):
            r = math.radians(a - 90)
            b += line(x0 + 132 + 30 * math.cos(r), top + 40 + 30 * math.sin(r), x0 + 132 + 42 * math.cos(r), top + 40 + 42 * math.sin(r),
                      ORANGE, 2)
        b += T(x0 + 176, top + 22, '빛과 열이', 10.5, ORANGE, 'start', 700) + T(x0 + 176, top + 36, '한꺼번에 방출', 10.5, ORANGE, 'start', 700)
        b += T(x0 + 176, top + 58, '높은 온도', 10, MUTED, 'start')
    else:
        n = 6
        sx, sy = (w - 40) / n, (bot - top) / n
        d = f'M{x0 + 10},{top}'
        for k in range(n):
            xa = x0 + 30 + k * sx
            d += f' L{xa:.1f},{top + k * sy:.1f} L{xa + 6:.1f},{top + (k + 1) * sy:.1f}'
        d += f' L{x0 + w - 14},{bot}'
        b += path(d, 'none', INK, 2.4)
        for k in range(n):
            xa = x0 + 33 + k * sx
            yy = top + (k + 0.5) * sy
            if k % 2 == 0:
                b += arrow(xa + 6, yy, xa + 24, yy - 10, ORANGE, 1.8, 6) + T(xa + 26, yy - 10, 'ATP', 9, PURPLE, 'start', 700)
            else:
                b += arrow(xa + 6, yy, xa + 22, yy - 8, HEAT, 1.6, 6) + T(xa + 24, yy - 8, '열', 9, HEAT, 'start', 700)
        b += T(x0 + w - 8, top + 4, '효소가 관여하여', 10, MUTED, 'end') + T(x0 + w - 8, top + 18, '여러 단계로 조금씩', 10, MUTED, 'end')
        b += T(x0 + w - 8, top + 32, '체온 정도의 온도', 10, MUTED, 'end')
    return b


def fig_burn():
    """연소와 세포 호흡의 비교"""
    b = _steps_graph(0, '연소 (포도당을 태울 때)', INK, False)
    b += _steps_graph(330, '세포 호흡', CATA, True)
    return svg(650, 190, b)


def _leaf(x, y, s, rot):
    b = path('M0,0 C10,-12 34,-14 46,0 C34,12 10,12 0,0Z', '#a9d98f', '#4f8f45', 1.2) + line(0, 0, 44, 0, '#4f8f45', 0.9)
    return group(b, x, y, s, rot)


def _moon(x, y, r=10, bg='#e6e6f2'):
    return circle(x, y, r, '#f6e7a1', '#c9ad4a', 1.2) + circle(x + r * 0.5, y - r * 0.3, r * 0.85, bg, 'none', 0)


def fig_daynight():
    """낮과 밤에 식물 전체에서 드나드는 기체 (빛이 충분한 낮: 광합성량 > 세포 호흡량)"""
    b = ''
    for ox, day in ((0, True), (330, False)):
        bg = '#eef6ff' if day else '#e6e6f2'
        b += rect(ox, 0, 320, 164, bg, '#c9d3e3', 10, 1)
        b += T(ox + 16, 24, '빛이 충분한 낮' if day else '밤', 12.5, INK, 'start', 700)
        b += _sun(ox + 292, 24, 9) if day else _moon(ox + 292, 24, 10, bg)
        cx = ox + 160
        b += line(ox + 112, 122, ox + 208, 122, '#a37b4f', 2)
        b += line(cx, 122, cx, 46, '#3f7a33', 3)
        for dy, rot in ((-18, -28), (-34, 208), (-50, -36), (-62, 216), (-74, -88)):
            b += _leaf(cx, 122 + dy, 0.8, rot)
        gin, gout = ('이산화 탄소', '산소') if day else ('산소', '이산화 탄소')
        b += arrow(ox + 28, 84, ox + 116, 84, BLUE, 2.6, 9) + T(ox + 70, 76, gin, 10.5, BLUE, weight=700) + T(ox + 70, 100, '흡수', 10, MUTED)
        b += arrow(ox + 204, 84, ox + 292, 84, BLUE, 2.6, 9) + T(ox + 250, 76, gout, 10.5, BLUE, weight=700) + T(ox + 250, 100, '방출', 10, MUTED)
        # 두 과정의 양 비교
        b += T(ox + 16, 148, '광합성량', 10.5, ANA, 'start', 700)
        if day:
            b += rect(ox + 72, 139, 92, 12, '#9fd3ac', ANA, 2, 1.2)
        else:
            b += T(ox + 74, 148, '0 (일어나지 않음)', 10, MUTED, 'start')
        b += T(ox + 182, 148, '세포 호흡량', 10.5, CATA, 'start', 700) + rect(ox + 250, 139, 34, 12, '#eeaaa2', CATA, 2, 1.2)
    return svg(650, 166, b)


# ── 3. ATP ───────────────────────────────────────────────
def fig_atp():
    """ATP와 ADP의 전환"""
    b = _atp(30, 105, 3) + T(74, 140, 'ATP', 12.5, PURPLE, weight=700)
    b += _atp(420, 105, 2) + T(500, 110, '+', 14, INK, weight=700) + _phos(518, 105)
    b += T(454, 140, 'ADP', 12.5, PURPLE, weight=700) + T(518, 140, '인산', 11, '#8a6a00', weight=700)
    b += arrow(130, 82, 410, 82, CATA, 2.4, 10) + arrow(410, 128, 130, 128, ANA, 2.4, 10)
    b += T(200, 72, 'ATP의 분해', 11.5, CATA, weight=700) + T(200, 150, 'ATP의 합성', 11.5, ANA, weight=700)
    b += arrow(300, 80, 330, 46, ORANGE, 2.6, 9) + T(336, 46, '에너지 방출 → 생명 활동에 쓰인다.', 10.5, ORANGE, 'start', 700)
    b += arrow(330, 166, 300, 132, ORANGE, 2.6, 9) + T(336, 172, '에너지 흡수 ← 세포 호흡에서 얻는다.', 10.5, ORANGE, 'start', 700)
    return svg(560, 184, b)


# ── 4. 생명 활동에 쓰이는 에너지 ─────────────────────────
def fig_uses():
    """ATP의 에너지가 쓰이는 생명 활동"""
    cx, cy = 325, 108
    b = circle(cx, cy, 40, ADN[0], PURPLE, 2) + T(cx, cy - 2, 'ATP', 15, PURPLE, weight=700) + T(cx, cy + 15, '의 에너지', 10, PURPLE)
    cards = [(-1, 0, '근육 운동', '기계적 에너지', _arm(2, 2, 0.95)),
             (-1, 1, '체온 유지', '열에너지', _thermo(0, 10, 30, 0.7)),
             (-1, 2, '물질 합성', '화학 에너지', _beads(-16, 0, 4, 4.5, 1.5)),
             (1, 0, '물질 운반', '세포막을 통한 이동', _pump(0, 0, 0.55)),
             (1, 1, '신경 자극 전달', '전기 에너지', neuron_icon(-14, 0, 0.24)),
             (1, 2, '발성', '소리 에너지', _wave(-10, 0, 0.7)),
             (0, 3, '생물 발광 (반딧불이)', '빛에너지', _firefly(0, 0, 0.9))]
    W, Hc = 196, 50
    for side_, k, nm, en, icon in cards:
        if side_ == 0:
            x, y = cx - W / 2, 166
        else:
            x = 6 if side_ < 0 else 650 - 6 - W
            y = 6 + k * 58 + (0 if k < 2 else 0)
        b += rect(x, y, W, Hc, '#fff', '#d6dbe4', 8, 1.2)
        ix = x + 30
        b += group(icon, ix, y + Hc / 2)
        b += T(x + 62, y + 21, nm, 11.5, INK, 'start', 700) + T(x + 62, y + 37, en, 10, MUTED if '세포막' in en else ORANGE, 'start', 700)
        # 화살표
        if side_ == 0:
            b += arrow(cx, cy + 41, cx, y - 1, ORANGE, 2.2, 7)
        else:
            ex = x + W + 2 if side_ < 0 else x - 2
            sx = cx - 41 if side_ < 0 else cx + 41
            b += arrow(sx, cy + (k - 1) * 18, ex, y + Hc / 2, ORANGE, 2.2, 7)
    return svg(650, 220, b)


def fig_exercise():
    """운동할 때의 에너지 사용 추론"""
    b = ''
    b += node(4, 46, 84, 40, '운동', '#fff', MUTED, INK, 12.5)
    b += node(110, 40, 118, 52, '근육 세포에서|ATP 사용 증가', LPURPLE, PURPLE, INK, 11)
    b += node(250, 40, 112, 52, '세포 호흡|증가', CATA_F, CATA, INK, 11.5)
    outs = [(8, '산소 필요량 증가', '호흡·심장 박동이 빨라진다.'),
            (52, '이산화 탄소 증가', '숨을 더 자주 내쉰다.'),
            (96, '열 발생 증가', '체온이 오르고 땀이 난다.')]
    for y, a, c in outs:
        b += node(392, y, 120, 34, a, '#fff', MUTED, INK, 10.5)
        b += arrow(362, 66, 390, y + 17, MUTED, 1.4, 6)
        b += arrow(514, y + 17, 528, y + 17, MUTED, 1.4, 6) + T(531, y + 21, c, 10, INK, 'start')
    b += arrow(90, 66, 108, 66, MUTED, 1.6, 7) + arrow(230, 66, 248, 66, MUTED, 1.6, 7)
    return svg(650, 136, b)


# ── 탐구 ─────────────────────────────────────────────────
def _flask(cx, bottom, liquid=None, w=76, h=100):
    """삼각 플라스크(옆에서 본 모습). 액체는 바닥에서 16px"""
    nw = 18
    yn = bottom - h * 0.6
    d = (f'M{cx - nw / 2},{bottom - h} L{cx - nw / 2},{yn} L{cx - w / 2},{bottom - 4} '
         f'Q{cx - w / 2},{bottom} {cx - w / 2 + 6},{bottom} L{cx + w / 2 - 6},{bottom} Q{cx + w / 2},{bottom} {cx + w / 2},{bottom - 4} '
         f'L{cx + nw / 2},{yn} L{cx + nw / 2},{bottom - h}')
    b = ''
    if liquid:
        k = 16 / (h * 0.6)
        xl = w / 2 - (w - nw) / 2 * k
        b += path(f'M{cx - xl + 1},{bottom - 16} L{cx + xl - 1},{bottom - 16} L{cx + w / 2 - 1},{bottom - 3} '
                  f'Q{cx + w / 2 - 2},{bottom - 1} {cx + w / 2 - 6},{bottom - 1} L{cx - w / 2 + 6},{bottom - 1} '
                  f'Q{cx - w / 2 + 2},{bottom - 1} {cx - w / 2 + 1},{bottom - 3}Z', liquid, 'none', 0)
    b += path(d, 'none', '#7d8796', 1.6)
    b += rect(cx - nw / 2 - 3, bottom - h - 8, nw + 6, 9, '#c8a27a', '#8a6a4a', 2, 1)
    return b


def _bean(x, y, sprout=False, dry=False):
    c = ('#e9d49a', '#a88a3a') if dry else ('#f2e3b5', '#b39545')
    b = ellipse(x, y, 7, 5, c[0], c[1], 1.1)
    if sprout:
        b += path(f'M{x + 4},{y - 3} Q{x + 10},{y - 12} {x + 6},{y - 16}', 'none', '#6aa84f', 1.6)
    return b


def fig_beans():
    """탐구: 발아 중인 콩의 세포 호흡 (이산화 탄소와 열)"""
    b = T(150, 14, '(가) 석회수의 변화', 11.5, INK, weight=700) + T(490, 14, '(나) 보온병 속 온도 변화', 11.5, INK, weight=700)
    for k, (cx, sprout, lab, clear) in enumerate(((80, False, 'A: 삶은 콩', True), (220, True, 'B: 발아 중인 콩', False))):
        b += _flask(cx, 156, '#eef6fb' if clear else '#e1e4e9')
        if not clear:
            for j in range(12):
                b += circle(cx - 22 + (j * 9) % 44, 151 - (j % 3) * 4, 1.4, '#aab1bc', 'none', 0)
        b += line(cx, 56, cx, 118, '#b9b29a', 1)                      # 매단 실
        b += path(f'M{cx - 15},{118} Q{cx},{146} {cx + 15},{118}Z', '#f7f4ea', '#b9b29a', 1)
        for dx, dy in ((-7, 124), (5, 126), (-1, 132), (8, 120)):
            b += _bean(cx + dx, dy, sprout, False)
        b += T(cx, 174, lab, 10.5, INK, weight=700) + T(cx + 46, 150, '석회수', 9, MUTED, 'start')
    for k, (cx, sprout, lab, level) in enumerate(((420, False, 'C: 삶은 콩', 0.35), (560, True, 'D: 발아 중인 콩', 0.75))):
        b += rect(cx - 30, 56, 60, 96, '#eef1f6', '#7d8796', 10, 1.6) + rect(cx - 22, 64, 44, 82, '#fbfbfb', '#b9c0cc', 6, 1)
        for j in range(9):
            b += _bean(cx - 12 + (j % 3) * 12, 136 - (j // 3) * 10, sprout and j % 2 == 0, False)
        b += _thermo(cx + 14, 120, 76, level)
        b += rect(cx - 16, 46, 32, 10, '#c8a27a', '#8a6a4a', 2, 1)
        b += T(cx, 174, lab, 10.5, INK, weight=700)
    return svg(650, 182, b)


FAT = ('#fff3c4', '#d9b860')               # 지방 방울


def _mt(x, y, rot=0, l=13, w=6.5):
    """작은 미토콘드리아"""
    return mito(x, y, l, w, rot)


def fig_mito_cells():
    """세포의 종류에 따른 미토콘드리아의 수 (크기 비율은 실제와 다르다)"""
    b = ''
    # 1. 심장 근육 세포: 근육 섬유 다발 사이에 미토콘드리아가 줄지어 있다
    b += rect(20, 26, 130, 72, CYTO, MEMB, 12, 1.6)
    for y in (32, 50, 68, 86):
        b += rect(26, y, 118, 7, '#f6c9c4', '#d99a93', 2, 0.6)
        for x in range(30, 144, 6):
            b += line(x, y + 1, x, y + 6, '#d99a93', 0.6)
    for k, y in enumerate((43.5, 61.5, 79.5)):
        for j in range(8):
            x = 34 + j * 14 + (k % 2) * 5
            if k == 1 and 72 <= x <= 100:
                continue
            b += _mt(x, y, 0, 11, 5.5)
    b += nucleus(86, 62, 12, 6, chromatin=False)
    # 2. 간세포: 다각형 세포에 미토콘드리아가 고루 많다
    cx, cy = 245, 62
    hexa = [(cx + 52 * math.cos(math.radians(a)), cy + 40 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
    b += poly(hexa, CYTO, MEMB, 1.6) + nucleus(cx, cy, 13)
    for x, y, r in ((-34, -6, 20), (-26, 14, -30), (-20, -22, 60), (-6, 28, 10), (16, 26, -40), (30, 10, 80), (36, -10, 20),
                    (22, -26, -20), (0, -30, 0), (-40, 8, 70), (44, 2, -60), (-14, -10, 90), (18, -8, -70), (8, 16, 40)):
        if abs(x) < 18 and abs(y) < 17:
            continue
        b += _mt(cx + x, cy + y, r)
    # 3. 정자: 꼬리가 시작되는 부분(중편)에 미토콘드리아가 감겨 있다
    b += ellipse(356, 62, 15, 10, NUC[0], NUC[1], 1.5)
    b += rect(370, 57, 40, 10, CYTO, MEMB, 4, 1.2)
    for j in range(6):
        b += _mt(375 + j * 6, 62, 60, 9, 4.5)
    b += path('M410,62 C420,50 430,74 440,62 S460,50 470,62 S488,72 496,62', 'none', MEMB, 1.6)
    b += callout(390, 66, 404, 96, '미토콘드리아', 9.5, '#c46a1c', 'middle', True, '#c46a1c', 700)
    # 4. 지방 세포: 커다란 지방 방울, 미토콘드리아는 적다
    cx, cy = 565, 62
    b += circle(cx, cy, 44, CYTO, MEMB, 1.6) + circle(cx - 3, cy + 3, 37, FAT[0], FAT[1], 1.2)
    b += T(cx - 3, cy + 7, '지방 방울', 10, '#8a6a00', weight=700)
    b += ellipse(cx + 28, cy - 30, 10, 4.5, NUC[0], NUC[1], 1.2)
    b += _mt(cx - 36, cy - 22, -50) + _mt(cx + 38, cy + 18, 70)
    # 이름과 하는 일
    for x, name, job, n in ((85, '심장 근육 세포', '쉬지 않고 수축한다.', '미토콘드리아가 매우 많다.'),
                            (245, '간세포', '여러 물질을 합성·분해한다.', '미토콘드리아가 많다.'),
                            (420, '정자', '꼬리를 움직여 헤엄친다.', '꼬리 시작 부분에 모여 있다.'),
                            (565, '지방 세포', '지방을 저장한다.', '미토콘드리아가 적다.')):
        b += T(x, 130, name, 11.5, INK, weight=700) + T(x, 147, job, 10, MUTED) + T(x, 164, n, 10, '#c46a1c', weight=700)
    return svg(650, 172, b)


def fig_koh():
    """예제: 발아 중인 콩 + 수산화 칼륨 용액 → 산소를 쓴 만큼 기체가 줄어 잉크 방울이 플라스크 쪽으로 움직인다."""
    cx, bottom = 60, 164
    b = _flask(cx, bottom, '#e6ecfa', 100, 128)
    b += line(cx, 37, cx, 104, '#b9b29a', 1)                          # 매단 실
    b += path(f'M{cx - 16},104 Q{cx},134 {cx + 16},104Z', '#f7f4ea', '#b9b29a', 1)
    for dx, dy in ((-7, 110), (5, 112), (-1, 118), (8, 107)):
        b += _bean(cx + dx, dy, True, False)
    # 유리관 (두 겹 선) 과 잉크 방울
    tube = f'M{cx},32 L{cx},20 L250,20'
    b += path(tube, 'none', '#7d8796', 6) + path(tube, 'none', '#ffffff', 3.4)
    b += rect(196, 17, 12, 6, 'none', '#d9534f', 1, 1, ' stroke-dasharray="2 2"') + rect(150, 17, 12, 6, '#d9534f', '#a33a36', 1, 0.8)
    b += arrow(196, 8, 166, 8, '#d9534f', 1.8, 7) + T(214, 11, '이동', 9.5, '#d9534f', 'start', 700)
    b += callout(156, 24, 168, 50, '잉크 방울', 10, INK, 'start')
    b += callout(cx + 12, 114, 124, 100, '발아 중인 콩', 10, INK, 'start')
    b += callout(cx + 30, 156, 124, 146, '수산화 칼륨 용액', 10, INK, 'start')
    return svg(254, 168, b)


# ── 단원 마무리 문제용 그림 (side()로 보기 옆에 놓는 작은 그림) ──
def _egraph_s(ox, title, up):
    """문제용 작은 에너지 그래프 한 칸. up=True면 생성물의 에너지가 더 높다."""
    b = T(ox + 96, 12, title, 11.5, INK, weight=700)
    x0, y0, w, h = ox + 26, 24, 142, 86
    b += arrow(x0, y0 + h, x0, y0 - 2, INK, 1.3, 6) + arrow(x0, y0 + h, x0 + w, y0 + h, INK, 1.3, 6)
    b += T(x0 - 7, y0 + 12, '에', 9.5, MUTED, 'end') + T(x0 - 7, y0 + 24, '너', 9.5, MUTED, 'end') + T(x0 - 7, y0 + 36, '지', 9.5, MUTED, 'end')
    b += T(x0 + w - 2, y0 + h + 14, '반응 진행 →', 9, MUTED, 'end')
    hi, lo = y0 + 22, y0 + h - 16
    ya, yb = (lo, hi) if up else (hi, lo)
    b += line(x0 + 8, ya, x0 + 54, ya, INK, 2.2) + line(x0 + 90, yb, x0 + 136, yb, INK, 2.2)
    b += T(x0 + 31, ya - 6, '반응물', 9.5, INK, weight=700) + T(x0 + 113, yb - 6, '생성물', 9.5, INK, weight=700)
    b += line(x0 + 54, ya, x0 + 78, ya, GRAY, 0.8, '2 2')
    b += arrow(x0 + 72, ya, x0 + 72, yb + (3 if up else -3), ORANGE, 2.2, 7)
    return b


def fig_q_energy():
    """문제: 물질대사 (가)(이화), (나)(동화)의 에너지 변화"""
    return svg(338, 130, _egraph_s(0, '(가)', False) + _egraph_s(166, '(나)', True))


def fig_q_cycle():
    """문제: 세포 소기관 A(엽록체), B(미토콘드리아)와 물질 ㉠(포도당), ㉡(이산화 탄소)"""
    b = _sun(20, 22, 11)
    b += arrow(32, 34, 56, 60, ORANGE, 2.2, 8) + T(40, 18, '빛에너지', 9.5, ORANGE, 'start', 700)
    b += _chloro_big(96, 86, 92, 48)
    b += mito(254, 86, 92, 48, 0)
    b += T(96, 126, 'A', 12, INK, weight=700) + T(254, 126, 'B', 12, INK, weight=700)
    b += path('M144,70 C164,48 186,48 206,70', 'none', BLUE, 2.2) + arrow(200, 65, 207, 71, BLUE, 2.2, 8)
    b += path('M206,102 C186,124 164,124 144,102', 'none', BLUE, 2.2) + arrow(150, 107, 143, 101, BLUE, 2.2, 8)
    b += T(175, 42, '㉠, 산소', 11, BLUE, weight=700) + T(175, 138, '㉡, 물', 11, BLUE, weight=700)
    b += arrow(302, 86, 330, 86, ORANGE, 2.4, 8) + T(316, 76, '에너지', 9.5, ORANGE, weight=700)
    return svg(340, 144, b)


def fig_q_atp():
    """문제: ATP와 ADP의 전환 (가), (나). 위아래로 놓아 보기 옆에 들어가게 한다."""
    b = _atp(66, 20, 3) + T(168, 25, 'ATP', 12, INK, 'start', 700)
    b += _atp(66, 124, 2) + T(144, 129, '+', 13, INK, weight=700) + _phos(162, 124)
    b += T(100, 150, 'ADP', 12, INK, weight=700) + T(162, 150, '인산', 11.5, INK, weight=700)
    b += arrow(92, 38, 92, 106, INK, 2.2, 9) + T(82, 77, '(가)', 12, INK, 'end', 700)
    b += arrow(132, 106, 132, 38, INK, 2.2, 9) + T(142, 77, '(나)', 12, INK, 'start', 700)
    return svg(210, 156, b)
