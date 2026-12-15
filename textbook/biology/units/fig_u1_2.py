"""Ⅰ-2 생명 시스템의 구성 단계: 그림

색 약속: 세포 소기관은 책 전체 약속(핵 연보라, 미토콘드리아 연주황, 엽록체 연초록, 세포벽 연두, 액포 연파랑)을 따른다.
식물의 조직계: 표피 조직계 = 연한 하늘, 기본 조직계 = 초록, 관다발 조직계 = 물관 파랑·체관 주황.
구성 단계 사다리의 단계 이름은 개체까지(몸 안) = 파랑, 개체군부터(몸 밖) = 초록으로 나눈다.
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u1_1 import _frog

SKIN, SKIN_D = '#f6dcc8', '#b98a68'
EPI = ('#e6f0fb', '#7f9cc4')           # 표피 조직계
GROUND = ('#d7efcf', '#4f8f45')        # 기본 조직계
XYL, PHL = ('#cfe0fb', BLUE), ('#fde3c8', ORANGE)   # 물관, 체관
MUSC = ('#f6c9c4', '#b5524a')          # 근육
BLOOD = '#d9534f'
WATER, WATER_D = '#dcecf8', '#8db4d6'
IN_C, OUT_C = BLUE, GREEN              # 개체까지 / 개체군부터


# ── 작은 그림 조각 ───────────────────────────────────────
def _human(x, y, s=1.0):
    """사람 (서 있는 모습). (x, y) = 발 아래 가운데"""
    b = circle(0, -112, 13, SKIN, SKIN_D, 1.4)
    b += path('M-20,-92 Q0,-100 20,-92 L24,-48 L14,-46 L13,-6 L3,-6 L0,-40 L-3,-6 L-13,-6 L-14,-46 L-24,-48Z',
              SKIN, SKIN_D, 1.4)
    b += path('M-22,-90 L-30,-52 L-25,-50 L-16,-80', SKIN, SKIN_D, 1.3)
    b += path('M22,-90 L30,-52 L25,-50 L16,-80', SKIN, SKIN_D, 1.3)
    return group(b, x, y, s)


def _stomach(x, y, s=1.0, fill=MUSC[0], stroke=MUSC[1]):
    """위 (J자 주머니). (x, y) = 가운데"""
    d = ('M-6,-34 L-4,-20 C-14,-14 -16,4 -8,16 C2,30 24,30 32,16 C40,2 36,-18 22,-24 '
         'C14,-27 6,-24 4,-20 L2,-34Z')
    b = path(d, fill, stroke, 1.5)
    b += path('M-8,16 C-14,22 -22,22 -28,16 L-30,10', 'none', stroke, 4)
    b += path('M2,-6 C8,6 20,8 26,0', 'none', stroke, 0.9)
    return group(b, x, y, s)


def _digestive(x, y, s=1.0):
    """몸통 윤곽 안의 소화계 (식도, 간, 위, 소장, 대장). (x, y) = 가운데"""
    b = path('M-34,-62 Q0,-72 34,-62 L36,52 Q0,64 -36,52Z', '#fbf3ec', '#d4b8a2', 1.2)
    b += line(0, -72, 0, -36, '#c97b5d', 3)                                       # 식도
    b += path('M-30,-40 C-20,-50 6,-48 8,-36 C4,-26 -18,-22 -30,-26Z', '#b0544a', '#7d3329', 1.1)   # 간
    b += _stomach(10, -24, 0.55, '#f2b8ad', '#b5524a')
    b += path('M-22,4 C-24,40 22,40 22,4', 'none', '#c98b3d', 6)                 # 대장 (아래로 열린 U자 테두리)
    b += path('M-22,4 C-22,-6 22,-6 22,4', 'none', '#c98b3d', 6)
    d = 'M-12,2 '
    for k in range(6):
        d += f'C{-14 + k * 5},{10 + (k % 2) * 12} {-6 + k * 5},{24 - (k % 2) * 12} {-4 + k * 5},{14}'
    b += path(d, 'none', '#e3a27a', 3.2)                                         # 소장
    return group(b, x, y, s)


def _cell_icon(x, y, r=16):
    return (ellipse(x, y, r, r * 0.78, CYTO, MEMB, 1.5) + ellipse(x - r * 0.1, y, r * 0.38, r * 0.32, NUC[0], NUC[1], 1)
            + mito(x + r * 0.5, y - r * 0.32, r * 0.5, r * 0.26, 25))


def _muscle_cells(x, y, w=64, n=3, gap=13):
    """근육 조직: 가로무늬가 있는 긴 근육 세포들"""
    b = ''
    for k in range(n):
        yy = y + k * gap
        b += rect(x, yy, w, 10, MUSC[0], MUSC[1], 5, 1.1)
        for j in range(1, int(w / 5)):
            b += line(x + j * 5, yy + 1.5, x + j * 5, yy + 8.5, '#d9867d', 0.7)
        b += ellipse(x + w * (0.3 + 0.2 * k), yy + 5, 4, 2.4, NUC[0], NUC[1], 0.8)
    return b


def _epithelium(x, y, n=6, cw=12, ch=12):
    """상피 조직: 촘촘히 붙은 세포들 (한 층) + 아래 바닥막"""
    b = ''
    for k in range(n):
        b += rect(x + k * cw, y, cw, ch, '#fdf6e3', MEMB, 1, 1)
        b += circle(x + k * cw + cw / 2, y + ch / 2, 2.6, NUC[0], NUC[1], 0.7)
    b += line(x - 2, y + ch + 2, x + n * cw + 2, y + ch + 2, MUTED, 1.6)
    return b


def _blood(x, y):
    """결합 조직의 예: 혈액 (적혈구, 백혈구, 혈장)"""
    b = rect(x, y, 66, 40, '#fff6d9', '#d7b85a', 6, 1)
    for dx, dy in ((10, 10), (28, 8), (48, 12), (16, 28), (38, 26), (56, 30)):
        b += ellipse(x + dx, y + dy, 7, 5, '#f08a84', '#b03a35', 0.9)
        b += ellipse(x + dx, y + dy, 3, 2, '#e0605a', 'none', 0)
    b += circle(x + 30, y + 18, 5.5, '#eef0f8', '#7a7fa6', 0.9) + circle(x + 30, y + 18, 2.4, NUC[1], 'none', 0)
    return b


def _neuron_small(x, y, s=0.42):
    return neuron_icon(x, y, s)


def _leaf_shape(x, y, s=1.0, rot=0, fill='#a9d98f', stroke='#4f8f45'):
    b = path('M0,0 C10,-12 34,-14 46,0 C34,12 10,12 0,0Z', fill, stroke, 1.2) + line(0, 0, 44, 0, stroke, 0.9)
    return group(b, x, y, s, rot)


def _plant(x, y, s=1.0, flower=True, fruit=True):
    """식물 한 포기 (뿌리, 줄기, 잎, 꽃, 열매). (x, y) = 땅과 줄기가 만나는 점"""
    g, gd = '#7cbf63', '#3f7a33'
    b = ''
    for a in (100, 80, 125, 60, 140, 90):                         # 뿌리
        r = math.radians(a)
        L = 30 if a in (100, 80) else 20
        b += path(f'M0,0 Q{L * 0.4 * math.cos(r):.1f},{L * 0.6:.1f} {L * math.cos(r):.1f},{L * math.sin(r):.1f}', 'none', '#a37b4f', 1.5)
    b += line(0, 0, 0, -96, gd, 3)                                # 줄기
    b += _leaf_shape(0, -30, 0.7, -25) + _leaf_shape(0, -52, 0.62, 205) + _leaf_shape(0, -70, 0.55, -35)
    if flower:
        for k in range(6):
            a = math.radians(k * 60)
            b += ellipse(10 * math.cos(a), -104 + 10 * math.sin(a), 7, 4.5, '#f7b7cf', '#c2577f', 1, k * 60)
        b += circle(0, -104, 4.5, '#f5d04a', '#b9921d', 1)
    if fruit:
        b += line(0, -82, 16, -86, gd, 1.6) + circle(20, -84, 6, '#e8613c', '#a23d20', 1.2)
    return group(b, x, y, s)


def _fish(x, y, s=1.0, c='#f2b36b', d='#b0742c', flip=False):
    b = ellipse(0, 0, 14, 7, c, d, 1.2) + poly([(12, 0), (22, -7), (22, 7)], c, d, 1.2)
    b += circle(-8, -1.5, 1.4, INK, 'none', 0)
    if flip:
        return f'<g transform="translate({x:.1f} {y:.1f}) scale({-s} {s})">{b}</g>'
    return group(b, x, y, s)


def _reed(x, y, h=56):
    return (line(x, y, x, y - h, '#5f8f3d', 1.8) + ellipse(x, y - h - 6, 2.8, 8, '#8a5a32', '#5e3b1e', 0.8)
            + path(f'M{x},{y - 10} Q{x - 10},{y - 26} {x - 14},{y - 40}', 'none', '#7cae55', 1.6))


def _dragonfly(x, y, s=1.0):
    b = line(-14, 0, 16, 0, '#3d6fb0', 2.2) + circle(17, 0, 2.6, '#3d6fb0', 'none', 0)
    for dx, a in ((4, -60), (4, 60), (-2, -110), (-2, 110)):
        b += ellipse(dx + 8 * math.cos(math.radians(a)), 8 * math.sin(math.radians(a)), 9, 3, '#e3eefc', '#8fa9cf', 0.8, a)
    return group(b, x, y, s)


def _sun(x, y, r=12):
    b = ''
    for k in range(10):
        a = math.radians(k * 36)
        b += line(x + (r + 3) * math.cos(a), y + (r + 3) * math.sin(a), x + (r + 9) * math.cos(a), y + (r + 9) * math.sin(a), '#e0a21a', 1.6)
    return b + circle(x, y, r, '#ffd65c', '#e0a21a', 1.4)


# ── 개념 지도 ────────────────────────────────────────────
def concept_map():
    lv = [('세포', IN_C), ('조직', IN_C), ('기관', IN_C), ('기관계', IN_C), ('개체', IN_C),
          ('개체군', OUT_C), ('군집', OUT_C), ('생태계', OUT_C)]
    b = ''
    for k, (name, c) in enumerate(lv):
        x = 4 + k * 80
        b += rect(x, 12, 66, 34, mix(c, '#ffffff', 0.88), c, 7, 1.5) + T(x + 33, 34, name, 12.5, c, weight=700)
        if k < 7:
            b += arrow(x + 67, 29, x + 79, 29, MUTED, 1.4, 5)
    b += line(4, 58, 394, 58, IN_C, 1.2) + T(198, 74, '한 생물의 몸 안 (식물은 조직계가 있고 기관계가 없다)', 10.5, IN_C, weight=700)
    b += line(404, 58, 634, 58, OUT_C, 1.2) + T(519, 74, '여러 생물과 환경의 관계', 10.5, OUT_C, weight=700)
    b += T(320, 98, '단계마다 구성 요소가 상호 작용하여 하나의 시스템으로 기능한다.', 11, INK, weight=700)
    return svg(640, 106, b)


# ── 1. 생명 시스템 ───────────────────────────────────────
def fig_ladder():
    """생명 시스템의 구성 단계 (동물의 예)"""
    W, H = 150, 120
    xs = [4 + k * 162 for k in range(4)]
    b = ''
    cards = []
    # 1행: 세포, 조직, 기관, 기관계
    cards.append((xs[0], 4, '세포', '생명 활동의 기본 단위', IN_C, _cell_icon(xs[0] + 75, 56, 24)))
    cards.append((xs[1], 4, '조직', '모양과 기능이 비슷한 세포의 모임', IN_C, _muscle_cells(xs[1] + 40, 38, 70, 3, 14)))
    cards.append((xs[2], 4, '기관', '여러 조직이 모여 일정한 기능', IN_C, _stomach(xs[2] + 72, 58, 0.95)))
    cards.append((xs[3], 4, '기관계', '관련된 기관의 모임', IN_C, _digestive(xs[3] + 75, 50, 0.6)))
    # 2행: 개체, 개체군, 군집, 생태계 (오른쪽에서 왼쪽이 아니라 왼쪽부터)
    y2 = 4 + H + 30
    cards.append((xs[0], y2, '개체', '독립하여 살아가는 하나의 생물', IN_C, _frog(xs[0] + 80, y2 + 52, 1.1)))
    pop = ''.join(_frog(xs[1] + dx, y2 + dy, 0.72) for dx, dy in ((40, 40), (100, 36), (66, 66), (120, 66)))
    cards.append((xs[1], y2, '개체군', '같은 지역에 사는 같은 종의 무리', OUT_C, pop))
    com = (_frog(xs[2] + 44, y2 + 66, 0.7) + _fish(xs[2] + 110, y2 + 68, 0.8) + _reed(xs[2] + 18, y2 + 92, 54)
           + _reed(xs[2] + 136, y2 + 92, 48) + _dragonfly(xs[2] + 80, y2 + 42, 0.8))
    cards.append((xs[2], y2, '군집', '같은 지역의 여러 개체군', OUT_C, com))
    eco = (rect(xs[3] + 8, y2 + 54, 134, 30, WATER, WATER_D, 3, 1) + _fish(xs[3] + 100, y2 + 70, 0.7)
           + _frog(xs[3] + 50, y2 + 52, 0.6) + _reed(xs[3] + 22, y2 + 84, 46) + _sun(xs[3] + 128, y2 + 24, 8)
           + T(xs[3] + 34, y2 + 22, '+ 빛, 물, 공기, 흙', 9.5, MUTED, 'start', 700))
    cards.append((xs[3], y2, '생태계', '군집 + 비생물적 환경', OUT_C, eco))
    for k, (x, y, name, desc, c, icon) in enumerate(cards):
        b += rect(x, y, W, H, '#fff', mix(c, '#ffffff', 0.55), 8, 1.3)
        b += icon
        b += rect(x, y + H - 34, W, 34, mix(c, '#ffffff', 0.9), 'none', 0, 0)
        b += T(x + W / 2, y + H - 19, name, 12, c, weight=700) + T(x + W / 2, y + H - 5, desc, 9, MUTED)
    for k in range(3):
        b += arrow(xs[k] + W + 1, 4 + H / 2, xs[k + 1] - 1, 4 + H / 2, MUTED, 1.6, 7)
        b += arrow(xs[k] + W + 1, y2 + H / 2, xs[k + 1] - 1, y2 + H / 2, MUTED, 1.6, 7)
    b += path(f'M{xs[3] + W / 2},{4 + H + 2} C{xs[3] + W / 2},{4 + H + 18} {xs[0] + W / 2},{4 + H + 10} {xs[0] + W / 2},{y2 - 8}',
              'none', MUTED, 1.4, '4 3')
    b += arrow(xs[0] + W / 2, y2 - 14, xs[0] + W / 2, y2 - 1, MUTED, 1.4, 6)
    return svg(650, y2 + H + 6, b)


# ── 2. 세포 ──────────────────────────────────────────────
def _wcell(cx, cy, rx, ry, seed=2):
    """살짝 울퉁불퉁한 세포막 윤곽과, 각도 a(도)에서의 막 위 한 점을 돌려주는 함수"""
    def pt(a):
        r = math.radians(a)
        k = 1 + 0.035 * math.sin(3 * r + seed)
        return cx + rx * k * math.cos(r), cy + ry * k * math.sin(r)
    return smooth([pt(360 * i / 40) for i in range(40)], CYTO, MEMB, 2.0), pt


def _lw(text, size):
    """이름표 글자 폭(대략)"""
    return sum(size * (0.98 if ord(ch) > 0x2000 else 0.55) for ch in text)


def fig_cells(letters=None):
    """동물 세포와 식물 세포. letters를 주면 이름 대신 그 글자로 표시한다(문제용)."""
    b = T(150, 16, '동물 세포', 12.5, INK, weight=700) + T(487, 16, '식물 세포', 12.5, INK, weight=700)
    # 동물 세포
    acell, apt = _wcell(150, 140, 122, 100)
    b += acell
    b += er(116, 146, [42, 50, 58], 12, 108)
    b += nucleus(116, 146, 32, 29)
    b += golgi(202, 96, 40, 12)
    b += mito(230, 140, 34, 15, 72) + mito(96, 74, 36, 16, 12) + mito(56, 168, 32, 14, 78) + mito(134, 214, 30, 14, -8)
    b += ribosomes([(222, 196), (229, 202), (221, 206), (246, 172), (186, 52), (162, 76), (64, 118), (52, 140), (72, 206),
                    (196, 226), (250, 110), (40, 186)])
    # 식물 세포
    X, Y, Wd, Ht = 382, 30, 210, 214
    b += rect(X, Y, Wd, Ht, WALL[0], WALL[1], 7, 1.6)
    b += rect(X + 7, Y + 7, Wd - 14, Ht - 14, CYTO, MEMB, 5, 1.6)
    b += rect(478, 58, 90, 148, VAC[0], VAC[1], 18, 1.3)
    b += er(447, 160, [30, 37], 118, 208)
    b += nucleus(447, 160, 22, 20)
    b += golgi(424, 88, 32, 8)
    b += mito(410, 114, 28, 13, 62)
    b += chloro(532, 47, 34, 13, 0) + chloro(578, 132, 32, 12, 90) + chloro(526, 224, 34, 13, 4) + chloro(462, 60, 28, 12, -12)
    b += ribosomes([(402, 206), (409, 212), (401, 216), (440, 206), (464, 226), (398, 150), (452, 110)])
    # 가운데 이름표 (두 세포에 모두 있는 구조)
    names = [('세포막', 44, apt(-56), (389, 52)),
             ('골지체', 82, (206, 89), (420, 84)),
             ('미토콘드리아', 116, (228, 128), (406, 110)),
             ('핵', 150, (142, 152), (427, 164)),
             ('소포체', 182, (157, 170), (415, 178)),
             ('리보솜', 208, (224, 201), (403, 211)),
             ('세포질', 234, (190, 222), (440, 228))]
    xc = 318
    for k, (nm, y, pa, pp) in enumerate(names):
        txt = letters[k] if letters else nm
        hw = _lw(txt, 11) / 2 + 3
        b += line(xc - hw, y, pa[0], pa[1], GRAY, 0.8) + circle(pa[0], pa[1], 1.6, GRAY, 'none', 0)
        b += line(xc + hw, y, pp[0], pp[1], GRAY, 0.8) + circle(pp[0], pp[1], 1.6, GRAY, 'none', 0)
        b += T(xc, y + 3.9, txt, 11, INK, weight=700 if letters else 400)
    # 오른쪽 이름표 (식물 세포의 특징)
    right = [('엽록체', 46, (546, 47)), ('세포벽', 104, (588, 104)), ('액포', 168, (556, 168))]
    for k, (nm, y, p) in enumerate(right):
        txt = letters[len(names) + k] if letters else nm
        b += line(p[0], p[1], 604, y, GRAY, 0.8) + circle(p[0], p[1], 1.6, GRAY, 'none', 0)
        b += T(607, y + 3.9, txt, 11, GREEN if not letters else INK, 'start', 700)
    return svg(650, 250, b)


def fig_team():
    """세포 소기관의 협력: 단백질이 만들어져 세포 밖으로 나가기까지"""
    steps = [('핵', 'DNA의 유전 정보', NUC), ('리보솜', '단백질 합성', ('#e8e2f0', RIBO)), ('소포체', '단백질 운반', ER),
             ('골지체', '가공하여 포장', GOLGI), ('세포막', '세포 밖으로 내보냄', ('#f3ebdd', MEMB))]
    b = ''
    x0, w, gap = 13, 104, 26
    for k, (nm, sub, (fc, sc)) in enumerate(steps):
        x = x0 + k * (w + gap)
        b += node(x, 8, w, 50, nm, fc, sc, INK, 12, 700, 8, 1.4, sub, 10, MUTED)
        if k < 4:
            c = MUTED if k == 0 else BLUE
            b += arrow(x + w + 2, 33, x + w + gap - 2, 33, c, 2.2, 7)
    b += T(x0 + w + gap / 2, 24, '정보', 9, MUTED)
    xm0, xm1 = x0, x0 + 4 * (w + gap) + w
    b += rect(xm0, 84, xm1 - xm0, 26, MITO[0], MITO[1], 7, 1.4)
    b += mito(x0 + 30, 97, 34, 14, 0)
    b += T((xm0 + 60 + xm1) / 2, 101, '미토콘드리아: 세포 호흡으로 얻은 에너지를 각 과정에 공급', 11, INK, weight=700)
    for k in range(1, 5):
        x = x0 + k * (w + gap) + w / 2
        b += arrow(x, 83, x, 61, ORANGE, 2.2, 7)
    return svg(650, 114, b)


# ── 3. 동물의 구성 단계 ──────────────────────────────────
def _bone(x, y, s=1.0):
    b = path('M-22,-5 C-30,-14 -38,-4 -31,0 C-38,4 -30,14 -22,5 L22,5 C30,14 38,4 31,0 C38,-4 30,-14 22,-5Z',
             '#f7f1e1', '#a8946b', 1.3)
    return group(b, x, y, s)


def _card_box(x, y, w, h, c, band=24):
    """윗부분에 색 띠가 있는 카드 (띠 → 테두리 순서로 그려 테두리가 가려지지 않게 한다)"""
    lc = mix(c, '#ffffff', 0.9)
    b = rect(x + 0.7, y + 0.7, w - 1.4, h - 1.4, '#fff', 'none', 8, 0)
    b += path(f'M{x + 0.7:.1f},{y + band:.1f} L{x + 0.7:.1f},{y + 8.7:.1f} Q{x + 0.7:.1f},{y + 0.7:.1f} {x + 8.7:.1f},{y + 0.7:.1f} '
              f'L{x + w - 8.7:.1f},{y + 0.7:.1f} Q{x + w - 0.7:.1f},{y + 0.7:.1f} {x + w - 0.7:.1f},{y + 8.7:.1f} L{x + w - 0.7:.1f},{y + band:.1f}Z',
              lc, 'none', 0)
    return b + rect(x + 0.7, y + 0.7, w - 1.4, h - 1.4, 'none', mix(c, '#ffffff', 0.55), 8, 1.3)


def fig_tissues():
    """동물의 네 가지 조직"""
    W, H, gap = 155, 150, 10
    cards = [
        ('상피 조직', '몸의 표면과 기관의 안쪽 면을|덮는다. (보호, 흡수, 분비)', '예: 피부의 표피, 소장의 안쪽 벽'),
        ('결합 조직', '조직과 기관을 연결하고|몸을 지지한다.', '예: 혈액, 뼈, 연골, 힘줄'),
        ('근육 조직', '수축하고 이완하여|몸과 기관을 움직인다.', '예: 골격근, 심장근, 내장근'),
        ('신경 조직', '자극을 받아들이고|신호를 전달한다.', '예: 뇌, 척수, 신경'),
    ]
    b = ''
    for k, (nm, desc, ex) in enumerate(cards):
        x = k * (W + gap)
        b += _card_box(x, 0, W, H, IN_C)
        b += T(x + W / 2, 17, nm, 12, IN_C, weight=700)
        l1, l2 = desc.split('|')
        b += T(x + W / 2, 108, l1, 10, INK) + T(x + W / 2, 122, l2, 10, INK) + T(x + W / 2, 140, ex, 9.5, MUTED)
    # 그림
    b += _epithelium(18, 40, 8, 15, 22)
    b += _blood(W + gap + 12, 34) + _bone(W + gap + 120, 54, 0.72)
    b += T(W + gap + 45, 88, '혈액', 9, MUTED) + T(W + gap + 120, 88, '뼈', 9, MUTED)
    b += _muscle_cells(2 * (W + gap) + 26, 36, 104, 3, 16)
    b += neuron_icon(3 * (W + gap) + 40, 58, 0.52) + T(3 * (W + gap) + W / 2, 88, '신경 세포(뉴런)', 9, MUTED)
    return svg(650, H, b)


def fig_stomach():
    """위벽을 이루는 여러 조직 (위벽 일부를 확대한 모식도)"""
    b = _stomach(92, 104, 2.0)
    b += T(92, 190, '위 (기관)', 11.5, INK, weight=700)
    zx, zy, zs = 148, 124, 18                      # 확대할 곳
    b += rect(zx - zs / 2, zy - zs / 2, zs, zs, 'none', INK, 2, 1.4)
    X0, X1, Y0, Y1 = 236, 476, 26, 192
    b += line(zx + zs / 2, zy - zs / 2, X0, Y0, GRAY, 0.9, '3 3') + line(zx + zs / 2, zy + zs / 2, X0, Y1, GRAY, 0.9, '3 3')
    # 상피 조직 (안쪽 면)
    yE0, yE1 = Y0, Y0 + 30
    n = 16
    cw = (X1 - X0) / n
    for k in range(n):
        x = X0 + k * cw
        b += rect(f'{x:.1f}', yE0, f'{cw:.1f}', yE1 - yE0, '#fdf6e3', MEMB, 1, 0.9)
        b += ellipse(x + cw / 2, yE1 - 8, 3.2, 4.2, NUC[0], NUC[1], 0.8)
    # 결합 조직
    yC0, yC1 = yE1, yE1 + 36
    b += rect(X0, yC0, X1 - X0, yC1 - yC0, '#fff6d9', 'none', 0, 0)
    for k in range(7):
        x = X0 + 10 + k * 33
        b += path(f'M{x},{yC0 + 8} q8,-6 16,0 t16,0', 'none', '#d7b85a', 1.1)
        b += path(f'M{x + 8},{yC0 + 26} q8,-6 16,0 t16,0', 'none', '#d7b85a', 1.1)
    b += circle(X0 + 70, yC0 + 18, 7, '#f6b3ae', '#b03a35', 1.3) + circle(X0 + 160, yC0 + 18, 6.5, '#c7d6f2', '#3d5fa8', 1.3)
    # 근육 조직 (두 층) + 사이의 신경 조직
    yM0, yM1 = yC1, yC1 + 84
    b += rect(X0, yM0, X1 - X0, yM1 - yM0, '#fbe7e4', 'none', 0, 0)
    for yy, xa, xb in ((yM0 + 6, 4, 124), (yM0 + 19, 22, 136), (yM0 + 53, 10, 128), (yM0 + 66, 4, 122)):
        b += _muscle_cells(X0 + xa, yy, 104, 1, 0) + _muscle_cells(X0 + xb, yy, 104, 1, 0)
    yN = yM0 + 41
    b += path(f'M{X0},{yN} C{X0 + 40},{yN - 6} {X0 + 80},{yN + 6} {X0 + 120},{yN} S{X0 + 200},{yN - 6} {X1},{yN}',
              'none', PURPLE, 2.0)
    for x in (X0 + 70, X0 + 170):
        b += circle(x, yN + 0.5, 4.6, '#e9e0f6', PURPLE, 1.3)
    # 바깥 결합 조직
    yO0 = yM1
    b += rect(X0, yO0, X1 - X0, Y1 - yO0, '#fff6d9', 'none', 0, 0)
    b += path(f'M{X0 + 6},{yO0 + 4} ' + ''.join('q6,-3 12,0 ' for _ in range(19)), 'none', '#d7b85a', 1)
    b += rect(X0, Y0, X1 - X0, Y1 - Y0, 'none', GRAY, 2, 1.2)
    b += T(X0, Y0 - 8, '위의 안쪽 (음식물이 닿는 면)', 9.5, MUTED, 'start') + T(X1, Y1 + 13, '위의 바깥쪽', 9.5, MUTED, 'end')
    # 이름표
    LX = 492
    labs = [('상피 조직', (yE0 + yE1) / 2, (yE0 + yE1) / 2, '안쪽 면을 덮어 보호하고 소화액 분비'),
            ('결합 조직', (yC0 + yC1) / 2, (yC0 + yC1) / 2, '혈관이 지나가며 조직을 연결'),
            ('신경 조직', yN, yN - 6, '근육의 운동을 조절'),
            ('근육 조직', yM0 + 70, yM0 + 74, '수축하여 음식물을 섞고 이동')]
    for nm, py, y, d in labs:
        b += line(X1 - 3, py, LX - 4, y, GRAY, 0.9) + circle(X1 - 3, py, 1.8, GRAY, 'none', 0)
        b += T(LX, y - 1, nm, 11, INK, 'start', 700) + T(LX, y + 12, d, 9, MUTED, 'start')
    return svg(650, 208, b)


def fig_compare():
    """동물과 식물의 구성 단계 비교 (같은 단계끼리 세로로 맞춘다)"""
    cw, gap, x0 = 88, 12, 56
    cx = [x0 + k * (cw + gap) for k in range(6)]
    rows = [('동물', 8, ['세포', '조직', None, '기관', '기관계', '개체'],
             ['상피 세포', '상피 조직', '', '위', '소화계', '사람'], 4, '조직계 없음', SKIN, SKIN_D),
            ('식물', 76, ['세포', '조직', '조직계', '기관', None, '개체'],
             ['표피 세포', '표피 조직', '표피 조직계', '잎', '', '해바라기'], 2, '기관계 없음', GROUND[0], GROUND[1])]
    b = ''
    for tag, y, names, exs, hi, gapnote, fc, sc in rows:
        b += rect(2, y + 4, 44, 28, fc, sc, 14, 1.3) + T(24, y + 22.5, tag, 12, INK, weight=700)
        prev = None
        for k, nm in enumerate(names):
            if nm is None:
                b += T(cx[k] + cw / 2, y + 12, gapnote, 9.5, MUTED)
                continue
            if k == hi:
                b += node(cx[k], y, cw, 36, nm, LYELLOW, ORANGE, INK, 12, 700, 7, 1.8)
            else:
                b += node(cx[k], y, cw, 36, nm, '#fff', MUTED, INK, 12, 700, 7, 1.2)
            b += T(cx[k] + cw / 2, y + 52, exs[k], 9.5, MUTED)
            if prev is not None:
                b += arrow(cx[prev] + cw + 2, y + 18, cx[k] - 2, y + 18, MUTED, 1.6, 6)
            prev = k
    return svg(650, 136, b)


# ── 4. 식물의 구성 단계 ──────────────────────────────────
VEG_C, REP_C = '#3f7a33', '#c2577f'     # 영양 기관, 생식 기관 이름 색
CAMB = '#b5524a'                        # 형성층


def _bud(x, y, s=1.0, rot=0):
    b = path('M0,0 C-5,-6 -4,-14 0,-20 C4,-14 5,-6 0,0Z', '#9ed17f', '#3f7a33', 1.1)
    return group(b, x, y, s, rot)


def _plant2(x, y, s=1.0):
    """기관 이름표용 식물: _plant + 왼쪽 곁가지 끝의 눈(생장점)"""
    gd = '#3f7a33'
    b = path('M0,-60 Q-10,-70 -20,-84', 'none', gd, 2.2)
    b += _leaf_shape(-12, -72, 0.42, 200) + _bud(-20, -84, 0.8, -30)
    return _plant(x, y, s) + group(b, x, y, s)


def _ts_legend(x, y, dy=15):
    """조직계 색 범례 (세 줄)"""
    b = rect(x, y, 12, 10, EPI[0], EPI[1], 2, 1.1) + T(x + 17, y + 9, '표피 조직계', 9.5, MUTED, 'start')
    b += rect(x, y + dy, 12, 10, '#e9f6e3', GROUND[1], 2, 1.1) + T(x + 17, y + dy + 9, '기본 조직계', 9.5, MUTED, 'start')
    b += rect(x, y + 2 * dy, 6, 10, XYL[0], XYL[1], 1, 1) + rect(x + 6, y + 2 * dy, 6, 10, PHL[0], PHL[1], 1, 1)
    return b + T(x + 17, y + 2 * dy + 9, '관다발 조직계', 9.5, MUTED, 'start')


def fig_plant():
    """식물의 기관과 분열 조직, 줄기의 단면"""
    b = ''
    gx, gy, s = 120, 178, 1.42
    b += rect(14, gy, 230, 52, '#f3e6d3', 'none', 0, 0) + line(14, gy, 244, gy, '#a37b4f', 1.4)
    b += _plant2(gx, gy, s)
    P = lambda lx, ly: (gx + lx * s, gy + ly * s)          # noqa: E731  식물 좌표 → 그림 좌표
    labs = [('꽃', P(6, -110), (180, 22), REP_C), ('열매', P(24, -86), (180, 56), REP_C),
            ('잎', P(22, -40), (180, 120), VEG_C), ('줄기', P(0, -40), (60, 132), VEG_C),
            ('뿌리', P(-12, 16), (60, 200), VEG_C)]
    for nm, (px, py), (tx, ty), c in labs:
        b += callout(px, py, tx, ty, nm, 11.5, c, weight=700)
    tip1 = P(-20 - 20 * 0.8 * math.sin(math.radians(-30)), -84 - 20 * 0.8 * math.cos(math.radians(-30)))
    tip2 = P(30 * math.cos(math.radians(100)), 30 * math.sin(math.radians(100)))
    for (px, py), (tx, ty) in ((tip1, (60, 40)), (tip2, (60, 222))):
        b += circle(px, py, 3.4, 'none', CAMB, 1.6)
        b += callout(px, py, tx, ty, '생장점', 10.5, CAMB, weight=700, lc=CAMB)
    b += rect(186, 152, 10, 10, '#e8f3e2', VEG_C, 2, 1.2) + T(200, 161, '영양 기관', 9.5, VEG_C, 'start', 700)
    b += rect(186, 168, 10, 10, '#fbe3ec', REP_C, 2, 1.2) + T(200, 177, '생식 기관', 9.5, REP_C, 'start', 700)
    # 줄기의 단면
    cx, cy, R = 418, 122, 92
    b += T(cx, 16, '줄기의 단면 (쌍떡잎식물)', 11.5, INK, weight=700)
    b += circle(cx, cy, R, EPI[0], EPI[1], 1.4) + circle(cx, cy, R - 6, '#e9f6e3', GROUND[1], 0.8)
    for k in range(26):                                  # 기본 조직의 세포 무늬
        a = math.radians(k * 360 / 26 + 6)
        b += circle(cx + 75 * math.cos(a), cy + 75 * math.sin(a), 5.4, 'none', '#b5d8a8', 0.8)
    for k in range(9):
        a = math.radians(k * 40 + 20)
        b += circle(cx + 22 * math.cos(a), cy + 22 * math.sin(a), 6, 'none', '#b5d8a8', 0.8)
    b += circle(cx, cy, 6, 'none', '#b5d8a8', 0.8)
    for k in range(8):                                   # 관다발 8개
        a = k * 45 + 22.5
        bx = lambda r, da=0: cx + r * math.cos(math.radians(a + da))   # noqa: E731
        by = lambda r, da=0: cy + r * math.sin(math.radians(a + da))   # noqa: E731
        b += path(f'M{bx(58, -11):.1f},{by(58, -11):.1f} A58,58 0 0 1 {bx(58, 11):.1f},{by(58, 11):.1f} '
                  f'L{bx(66, 7):.1f},{by(66, 7):.1f} A66,66 0 0 0 {bx(66, -7):.1f},{by(66, -7):.1f}Z', PHL[0], PHL[1], 1.1)
        b += path(f'M{bx(54, -11):.1f},{by(54, -11):.1f} A54,54 0 0 1 {bx(54, 11):.1f},{by(54, 11):.1f} '
                  f'L{bx(38, 5):.1f},{by(38, 5):.1f} A38,38 0 0 0 {bx(38, -5):.1f},{by(38, -5):.1f}Z', XYL[0], XYL[1], 1.1)
        for r, da in ((48, -5), (48, 5), (42, 0)):
            b += circle(bx(r, da), by(r, da), 2.6, '#fff', XYL[1], 0.8)
    b += circle(cx, cy, 56, 'none', CAMB, 1.6, '4 2.5')
    labs = [('표피', -38, R - 3, 34), ('체관', -12, 62, 76), ('형성층 (분열 조직)', 3, 56, 104), ('물관', 18, 46, 132),
            ('기본 조직', 42, 74, 160)]
    for nm, a, r, ty in labs:
        px, py = cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))
        c = CAMB if '형성층' in nm else INK
        b += callout(px, py, 528, ty, nm, 11, c, 'start', weight=700)
    b += _ts_legend(522, 186)
    return svg(650, 232, b)


def fig_leaf(letters=None):
    """잎의 단면과 세 조직계. letters를 주면 조직계 대신 글자(A, B, C)로 표시한다(문제용)."""
    b = ''
    X0, X1 = 176, 456
    yU0, yU1, yP1, yS1, yL1 = 24, 38, 86, 142, 156
    # 큐티클층과 위 표피
    b += line(X0, yU0 - 1.5, X1, yU0 - 1.5, '#9bb3d1', 2.4)
    n = 18
    cw = (X1 - X0) / n
    for k in range(n):
        b += rect(f'{X0 + k * cw:.1f}', yU0, f'{cw:.1f}', yU1 - yU0, EPI[0], EPI[1], 2, 0.9)
    # 울타리 조직
    m = 20
    pw = (X1 - X0) / m
    for k in range(m):
        x = X0 + k * pw
        b += rect(f'{x + 0.8:.1f}', yU1 + 1, f'{pw - 1.6:.1f}', yP1 - yU1 - 2, '#d7efcf', GROUND[1], 5, 0.9)
        for j in range(4):
            b += ellipse(x + pw / 2 + (1.6 if j % 2 else -1.6), yU1 + 9 + j * 10, 2.2, 3, '#6cb85f', 'none', 0)
    # 해면 조직 (세포 사이 공간이 많다)
    b += rect(X0, yP1, X1 - X0, yS1 - yP1, '#fbfdf8', 'none', 0, 0)
    spots = [(188, 100), (212, 118), (190, 132), (236, 96), (258, 124), (232, 134), (286, 100), (300, 130),
             (376, 98), (398, 122), (420, 98), (444, 120), (424, 136), (352, 128), (342, 96), (466 - 18, 96)]
    for k, (x, y) in enumerate(spots):
        b += blob(x, y, 9.5, 5, 0.07, k, '#e2f3da', GROUND[1], 0.9)
        b += ellipse(x - 2, y + 1, 2, 2.6, '#6cb85f', 'none', 0)
    # 관다발 (잎맥)
    vx, vy = 322, 114
    b += circle(vx, vy, 24, '#f4f9ef', GROUND[1], 1)
    b += path(f'M{vx - 20},{vy} A20,20 0 0 1 {vx + 20},{vy}Z', XYL[0], XYL[1], 1.1)
    b += path(f'M{vx - 20},{vy} A20,20 0 0 0 {vx + 20},{vy}Z', PHL[0], PHL[1], 1.1)
    for dx, dy in ((-9, -6), (0, -12), (9, -6), (0, -4)):
        b += circle(vx + dx, vy + dy, 3, '#fff', XYL[1], 0.8)
    # 아래 표피와 공변세포(기공)
    gx = 396
    for k in range(n):
        x = X0 + k * cw
        if gx - 14 < x + cw / 2 < gx + 14:
            continue
        b += rect(f'{x:.1f}', yS1, f'{cw:.1f}', yL1 - yS1, EPI[0], EPI[1], 2, 0.9)
    b += ellipse(gx - 7, yS1 + 7, 7, 6.5, '#cfe9c4', '#4f8f45', 1.2) + ellipse(gx + 7, yS1 + 7, 7, 6.5, '#cfe9c4', '#4f8f45', 1.2)
    b += ellipse(gx, yS1 + 7, 1.6, 4.4, '#fff', 'none', 0)
    b += line(X0, yL1 + 1.5, X1, yL1 + 1.5, '#9bb3d1', 2.4)
    # 오른쪽: 조직 이름
    LX = 478
    labs = [('표피', (440, (yU0 + yU1) / 2), 22), ('울타리 조직', (446, 62), 50), ('물관', (vx + 10, vy - 8), 78),
            ('체관', (vx + 12, vy + 8), 100), ('해면 조직', (444, 120), 122), ('공변세포 (기공)', (gx + 10, yS1 + 9), 146)]
    for nm, (px, py), ty in labs:
        if not letters:
            b += callout(px, py, LX, ty, nm, 11, INK, 'start', weight=700)
    # 왼쪽: 조직계 이름 (색 = 조직계 색)
    EPI_T, GR_T, VB_T = ('#4f6f9c', GROUND[1], '#8a5a2b') if not letters else (INK, INK, INK)
    if letters:
        groups = [(letters[0], yU0, yU1, EPI_T), (letters[1], yU1, yS1, GR_T), (letters[0], yS1, yL1, EPI_T)]
    else:
        groups = [('표피 조직계', yU0, yU1, EPI_T), ('기본 조직계', yU1, yS1, GR_T), ('표피 조직계', yS1, yL1, EPI_T)]
    for k, (nm, y0, y1, c) in enumerate(groups):
        b += path(f'M{X0 - 6},{y0 + 1} L{X0 - 10},{y0 + 1} L{X0 - 10},{y1 - 1} L{X0 - 6},{y1 - 1}', 'none', c, 1.3)
        ty = (y0 + y1) / 2 + 4 if k != 1 else (yU1 + yP1) / 2 + 4
        b += T(X0 - 15, ty, nm, 10.5 if not letters else 12, c, 'end', 700)
    vlab = letters[2] if letters else '관다발 조직계'
    b += path(f'M{vx - 24},{vy + 2} C{vx - 70},{vy + 2} {X0 + 40},{vy + 8} {X0 - 14},{vy + 8}', 'none', VB_T, 1, '3 2')
    b += circle(vx - 24, vy + 2, 1.8, VB_T, 'none', 0)
    b += T(X0 - 15, vy + 12, vlab, 10.5 if not letters else 12, VB_T, 'end', 700)
    if letters:                                    # 문제용: 오른쪽 이름표가 없으므로 왼쪽으로 당겨 폭을 줄인다
        return svg(300, yL1 + 8, group(b, -X0 + 30, 0))
    return svg(650, yL1 + 8, b)


# ── 5. 개체에서 생태계까지 ───────────────────────────────
FISH = ('#efb25e', '#a8692a')      # 붕어
MINNOW = ('#b9c9dc', '#5f7896')    # 송사리


def _lily(x, y, rx=22, ry=6):
    return (ellipse(x, y, rx, ry, '#a9d98f', '#4f8f45', 1.2)
            + path(f'M{x},{y} L{x + rx * 0.9:.1f},{y - ry * 0.5:.1f}', 'none', '#4f8f45', 1.2))


def _weed(x, y, h=50):
    b = ''
    for k, dx in enumerate((-6, 0, 6)):
        pts = [(x + dx + 4 * math.sin(j * 1.3 + k), y - h * j / 6) for j in range(7)]
        b += smooth(pts, 'none', '#5a9a4a', 1.6, closed=False)
        for j in range(1, 6):
            px, py = pts[j]
            b += path(f'M{px:.1f},{py:.1f} l{5 if j % 2 else -5},-4', 'none', '#5a9a4a', 1.2)
    return b


def fig_pond(highlight=True):
    """연못에서 본 개체, 개체군, 군집, 생태계"""
    b = ''
    # 하늘, 둑, 물, 진흙
    b += path('M0,96 L22,96 Q60,232 210,232 Q360,232 404,96 L430,96 L430,240 L0,240Z', '#e8d6bb', 'none', 0)
    b += path('M22,96 Q60,232 210,232 Q360,232 404,96Z', WATER, WATER_D, 1.3)
    b += path('M70,196 Q210,246 350,196 Q300,226 210,227 Q120,226 70,196Z', '#c9b48f', 'none', 0)
    b += _sun(118, 32, 13) + T(146, 36, '빛', 10, MUTED, weight=700)
    b += T(272, 30, '공기', 10, MUTED, weight=700) + T(372, 222, '흙', 10, MUTED, weight=700) + T(392, 120, '물', 10, MUTED, weight=700)
    # 생물
    b += _reed(30, 100, 62) + _reed(46, 104, 52) + _reed(396, 100, 58)
    b += _lily(292, 98) + _lily(338, 100, 18, 5) + _frog(296, 88, 0.62)
    b += _dragonfly(210, 44, 0.9)
    b += _weed(322, 214, 52) + _weed(212, 228, 42)
    for x, y in ((236, 124), (246, 132), (256, 121), (262, 140), (228, 140)):
        b += circle(x, y, 1.6, '#7a6a52', 'none', 0)
    b += T(248, 156, '물벼룩', 8.5, MUTED)
    for x, y in ((276, 172), (300, 184), (282, 196)):
        b += _fish(x, y, 0.42, MINNOW[0], MINNOW[1])
    school = [(104, 142), (140, 134), (128, 164), (166, 156), (98, 176)]
    for k, (x, y) in enumerate(school):
        b += _fish(x, y, 0.62, FISH[0], FISH[1], flip=(k == 2))
    if highlight:
        b += ellipse(132, 156, 66, 38, 'none', ORANGE, 1.6, 0, '5 3')
        b += circle(166, 156, 16, 'none', RED, 1.8)
        b += callout(174, 142, 168, 80, '개체: 붕어 한 마리', 10, RED, 'start', False, RED, 700)
        b += callout(84, 186, 40, 222, '개체군: 붕어 무리', 10, ORANGE, 'start', False, ORANGE, 700)
    b += T(332, 160, '송사리', 8.5, MUTED) + T(312, 72, '개구리', 8.5, MUTED) + T(196, 66, '잠자리', 8.5, MUTED)
    # 오른쪽: 포함 관계
    lv = [('생태계', '군집 + 비생물적 환경(빛, 물, 공기, 흙)', '#eef3f8', MUTED),
          ('군집', '이 연못에 사는 모든 개체군', '#e7f4ec', GREEN),
          ('개체군', '같은 종(붕어)의 무리', '#fdeedd', ORANGE),
          ('개체', '붕어 한 마리', '#fde4e3', RED)]
    x0, y0, x1, y1, st = 442, 4, 648, 236, 12
    for k, (nm, d, fc, c) in enumerate(lv):
        xa, ya, xb, yb = x0 + k * st, y0 + k * 48, x1 - k * st, y1 - k * 8
        b += rect(xa, ya, xb - xa, yb - ya, fc, c, 9, 1.4)
        b += T(xa + 8, ya + 17, nm, 11.5, c if c != MUTED else INK, 'start', 700) + T(xa + 8, ya + 32, d, 9, MUTED, 'start')
    b += _fish(x0 + 3 * st + 100, y0 + 3 * 48 + 50, 0.9, FISH[0], FISH[1])
    return svg(650, 240, b)


# ── 단원 마무리 문제용 그림 ─────────────────────────────
def _heart(x, y, s=1.0):
    b = path('M-18,-20 L-18,-38', 'none', '#4f74bd', 6) + path('M4,-20 C4,-36 18,-40 24,-30', 'none', '#c84a42', 6.5)
    b += path('M-6,-22 L-10,-36', 'none', '#6b8fd0', 4.5)
    b += path('M0,-18 C-6,-30 -30,-28 -28,-6 C-26,10 -8,22 4,30 C14,20 30,8 30,-8 C30,-26 8,-30 0,-18Z', '#e47b73', '#9e2f2a', 1.5)
    b += path('M-2,-14 C-6,0 -2,14 4,26', 'none', '#b5453e', 1)
    return group(b, x, y, s)


def _circulatory(x, y, s=1.0):
    """순환계: 사람 윤곽 + 심장 + 동맥(빨강)·정맥(파랑)"""
    b = _human(0, 0, 1.0).replace(SKIN, '#fbf1e8').replace(SKIN_D, '#d9c2ae')
    hx, hy = 3, -78
    for c, o in (('#c84a42', 1.6), ('#4f74bd', -1.6)):
        for ex, ey in ((0, -110), (-27, -52), (27, -52), (-8, -8), (8, -8)):
            mx, my = (hx + ex) / 2, (hy + ey) / 2
            b += path(f'M{hx + o:.1f},{hy:.1f} Q{mx + o * 2:.1f},{my:.1f} {ex + o:.1f},{ey:.1f}', 'none', c, 1.4)
    b += _heart(hx, hy, 0.3)
    return group(b, x, y, s)


def fig_q_levels():
    """문제: 사람의 구성 단계 A~D (심장, 근육 세포, 순환계, 근육 조직). 2×2 배치"""
    b = ''
    w, h = 104, 84
    cells = [(0, 0, _heart(w / 2 + 4, 46, 0.72)), (1, 0, _muscle_cells(w + 22, 38, 72, 1, 0)),
             (0, 1, _circulatory(w / 2 + 2, h + 76, 0.54)), (1, 1, _muscle_cells(w + 22, h + 26, 72, 3, 14))]
    for k, (cx, cy, icon) in enumerate(cells):
        x, y = cx * w, cy * h
        b += rect(x + 3, y + 2, w - 6, h - 6, 'none', '#c9cfd9', 6, 1) + icon
        b += T(x + 14, y + 18, 'ABCD'[k], 12.5, INK, weight=700)
    return svg(2 * w, 2 * h, b)


def fig_q_cell():
    """문제: 식물 세포 A~D (세포벽, 엽록체, 핵, 미토콘드리아)"""
    X, Y, Wd, Ht = 6, 8, 190, 130
    b = rect(X, Y, Wd, Ht, WALL[0], WALL[1], 7, 1.6) + rect(X + 6, Y + 6, Wd - 12, Ht - 12, CYTO, MEMB, 5, 1.5)
    b += rect(X + 82, Y + 20, 90, 88, VAC[0], VAC[1], 14, 1.2)
    b += nucleus(X + 46, Y + 46, 20, 18)
    b += chloro(X + 38, Y + 104, 30, 13, -8) + chloro(X + 130, Y + 120, 30, 11, 0) + chloro(X + 140, Y + 14, 28, 9, 0)
    b += mito(X + 64, Y + 82, 24, 11, 50)
    b += ribosomes([(X + 20, Y + 76), (X + 26, Y + 80), (X + 74, Y + 30)])
    labs = [('A', (X + 56, Y + 40), 22), ('B', (X + Wd - 3, Y + 60), 60), ('C', (X + 68, Y + 88), 98), ('D', (X + 150, Y + 120), 134)]
    for L, (px, py), ty in labs:
        b += callout(px, py, 228, ty, L, 12, INK, 'start', weight=700)
    return svg(250, 146, b)
