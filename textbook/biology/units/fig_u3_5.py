"""Ⅲ-5 동물과 식물의 분류: 그림

색 약속
- 식물 무리: 이끼류(관다발 없음) BRY 황록, 양치식물 FERN 청록, 겉씨식물 GYM 짙은 초록, 속씨식물 ANG 분홍.
- 관다발: 물관 XYL 파랑, 체관 PHL 주황(Ⅰ-2와 같음). 종자: 종피 COAT 갈색, 배 EMB 초록, 양분 FOOD 노랑.
  밑씨 OVULE 연노랑, 씨방 OVARY 분홍.
- 배엽: 외배엽 ECTO 파랑, 중배엽 MESO 빨강, 내배엽 ENDO 노랑, 원구 BLASTO 보라.
- 동물 무리: 촉수담륜동물 LOPHO 청록, 탈피동물 ECDY 주황갈, 후구동물 DEUT 보라.
- 계통수에서 새로 생긴 형질은 주황 눈금 TICK(Ⅲ-4와 같음), 분기점 번호는 보라 원(_tree).
그림 도구: _liverwort·_hornwort·_moss_cap·_flower(식물), _sponge·_planaria·_snail·_earthworm·_nematode·_starfish(동물),
_ring(낭배의 세포층), _tk(형질 눈금 + 글자), _bands(계통수 뒤 무리 띠).
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u1_2 import _fish, _lw, XYL, PHL
from units.fig_u1_7 import _bee, _pine
from units.fig_u3_1 import THEME
from units.fig_u3_4 import _fern, _ginkgo_leaf, _jelly, _moss, _tree, TICK, PANEL, OK_C, NO_C

BRY = ('#eef4d6', '#6b7f1e')
FERN = ('#dcf1e6', '#2e7d5b')
GYM = ('#e1eedb', '#3d6b35')
ANG = ('#fbe1ec', '#b0477a')
THALLUS = '#bcd78e'
COAT = ('#e6cba0', '#8a5f32')
EMB = ('#a9d98f', '#3f7a33')
FOOD = ('#fbefc0', '#c9a227')
OVULE = ('#fbeaa6', '#b8901c')
OVARY = ('#f8d0de', '#b0477a')
ECTO = ('#d6e6f8', '#2f6db0')
MESO = ('#f8d6d0', '#c0503a')
ENDO = ('#fbeaa6', '#b8901c')
BLASTO = PURPLE
LOPHO = ('#ddf2ee', '#1f7f73')
ECDY = ('#fdebd6', '#b8691a')
DEUT = ('#efe8f8', '#6a4ca3')


def _it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def _tk(x, y, lab, size=8.5, dy=-9, c=TICK):
    """새 형질이 생긴 가지: 짧은 세로 막대 + 글자(dy < 0이면 위, > 0이면 아래)"""
    return line(x, y - 6, x, y + 6, c, 2.6) + T(x, y + dy, lab, size, c, weight=700)


def _panel(x0, w, h, title, size=11):
    return rect(x0, 0, w, h, PANEL, '#dfe4ec', 8, 1) + T(x0 + 12, 18, title, size, PURPLE, 'start', 700)


# ── 식물 아이콘 ───────────────────────────────────────────
def _liverwort(x, y, s=1.0):
    """우산이끼: 납작한 몸(엽상체) + 우산 모양 구조. (x, y) = 땅"""
    d = BRY[1]
    b = line(3, -4, 3, -17, d, 1.2)
    b += path('M-5,-17 Q3,-26 11,-17Z', THALLUS, d, 1.0)
    for dx in (-3.5, 0.5, 5.5, 9.5):
        b += line(dx, -17.5, dx * 1.2 - 0.6, -13.5, d, 1.0)
    b += path('M-18,0 C-16,-7 -6,-8 -1,-3 C4,-8 15,-8 18,0Z', THALLUS, d, 1.0)
    return group(b, x, y, s)


def _hornwort(x, y, s=1.0):
    """뿔이끼: 납작한 몸 + 가늘고 긴 뿔 모양 포자체"""
    d = BRY[1]
    b = ''
    for dx, h, lean in ((-7, 17, -3), (-2, 22, -1), (3, 20, 2), (8, 15, 4)):
        b += path(f'M{dx},-3 Q{dx + lean * 0.3:.1f},{-h / 2:.1f} {dx + lean},{-h}', 'none', '#7d8f2a', 1.5)
    b += path('M-16,0 C-14,-6 -5,-6 0,-4 C5,-6 14,-6 16,0Z', THALLUS, d, 1.0)
    return group(b, x, y, s)


def _moss_cap(x, y, s=1.0):
    """솔이끼: 잎 모양 구조가 달린 무더기 + 자루 끝 포자낭"""
    b = _moss(0, 0, 1.0)
    b += path('M2,-13 Q3,-24 6,-31', 'none', '#9a6a2a', 1.0)
    b += ellipse(7.2, -33.5, 2.2, 4.4, '#d8b26a', '#8a5f32', 0.8, 25)
    return group(b, x, y, s)


def _flower(x, y, s=1.0, c=ANG):
    """꽃이 핀 풀(속씨식물). (x, y) = 밑동"""
    b = path('M0,0 Q1.5,-12 0,-22', 'none', '#3f7a33', 1.6)
    b += ellipse(-5, -8, 5.5, 2.2, '#a9d98f', '#4f8f45', 0.8, -30) + ellipse(5, -13, 5.5, 2.2, '#a9d98f', '#4f8f45', 0.8, 30)
    for k in range(5):
        a = k * 72 - 90
        r = math.radians(a)
        b += ellipse(5.2 * math.cos(r), -27 + 5.2 * math.sin(r), 4.4, 2.9, c[0], c[1], 0.8, a)
    b += circle(0, -27, 2.4, '#f5c542', '#b8901c', 0.6)
    return group(b, x, y, s)


# ── 동물 아이콘 ───────────────────────────────────────────
def _sponge(x, y, s=1.0):
    """해면: 크기가 다른 항아리 모양 두 개가 붙은 몸(대칭이 없다). (x, y) = 밑"""
    c, d = '#f6d38a', '#b8861c'
    b = path('M-12,0 C-15,-10 -13,-22 -9,-30 L1,-30 C3,-22 4,-10 2,0Z', c, d, 1.1)
    b += ellipse(-4, -30, 5, 1.8, '#e2b04e', d, 0.9)
    b += path('M1,0 C2,-6 4,-14 8,-18 L14,-18 C15,-12 14,-5 12,0Z', c, d, 1.1)
    b += ellipse(11, -18, 3.2, 1.3, '#e2b04e', d, 0.8)
    for px, py in ((-8, -8), (-3, -13), (-9, -19), (-4, -23), (-6, -4), (7, -8), (10, -12)):
        b += circle(px, py, 1.0, '#c99a3c', 'none', 0)
    b += path('M-16,0 Q0,-3 16,0', 'none', '#8a7a66', 1.6)
    return group(b, x, y, s)


def _planaria(x, y, s=1.0, rot=0):
    """플라나리아(위에서 본 모습, 머리가 오른쪽)"""
    c, d = '#cdb9a5', '#6d5a48'
    b = path('M-20,0 Q-18,-3.5 -8,-4 Q6,-4.5 12,-4 Q15,-7 18,-7 Q19,-3 21,0 Q19,3 18,7 Q15,7 12,4 '
             'Q6,4.5 -8,4 Q-18,3.5 -20,0Z', c, d, 1.0)
    b += circle(14.5, -1.8, 1.0, INK, 'none', 0) + circle(14.5, 1.8, 1.0, INK, 'none', 0)
    return group(b, x, y, s, rot)


def _snail(x, y, s=1.0):
    """달팽이(연체동물)"""
    bc, bd = '#e7d3b8', '#8a6a48'
    b = path('M-18,2 Q-4,-2 11,-1 Q17,-1 17,2Z', bc, bd, 1.0)
    b += line(13, -1, 16, -9, bd, 1.0) + line(10.5, -1, 11, -8, bd, 1.0)
    b += circle(16, -9, 1.1, bd, 'none', 0) + circle(11, -8, 1.1, bd, 'none', 0)
    b += circle(-3, -8, 9, '#dca36b', '#8a5f32', 1.1)
    b += path('M-9,-8 A6,6 0 0,1 3,-8 A4,4 0 0,1 -5,-8 A2,2 0 0,1 -1,-8', 'none', '#8a5f32', 0.9)
    return group(b, x, y, s)


def _earthworm(x, y, s=1.0):
    """지렁이(체절이 있다)"""
    c, d = '#e9aaa2', '#a0504a'
    pts = [(-20 + i * 4.4, 2.2 * math.sin(i * 0.8)) for i in range(10)]
    b = smooth(pts, 'none', d, 6.6, closed=False) + smooth(pts, 'none', c, 4.8, closed=False)
    for px, py in pts[1:-1]:
        b += line(px, py - 2.3, px, py + 2.3, d, 0.6)
    b += ellipse(pts[3][0] + 2, pts[3][1], 3.6, 3.4, '#d98b83', d, 0.6)
    return group(b, x, y, s)


def _nematode(x, y, s=1.0):
    """선충(가늘고 매끈한 원통형, 체절 없음)"""
    c, d = '#efe6d2', '#9a8660'
    pts = [(-20 + i * 5, 3 * math.sin(i * 0.9 + 0.5)) for i in range(9)]
    return group(smooth(pts, 'none', d, 4.0, closed=False) + smooth(pts, 'none', c, 2.6, closed=False), x, y, s)


def _starfish(x, y, s=1.0):
    """불가사리(성체는 방사 대칭)"""
    c, d = '#f4a65f', '#b5652a'
    pts = []
    for k in range(10):
        a = math.radians(-90 + k * 36)
        r = 14 if k % 2 == 0 else 5.6
        pts.append((r * math.cos(a), r * math.sin(a)))
    return group(poly(pts, c, d, 1.1) + circle(0, 0, 2.2, '#e08a43', 'none', 0), x, y, s)


# ── 개념 지도 ────────────────────────────────────────────
CMAP = [
    ('식물의 분류', [['관다발', '종자', '씨방'], ['이끼류 3문', '양치', '겉씨', '속씨']]),
    ('동물의 분류', [['배엽', '대칭', '원구'], ['해면 · 자포', '선구동물', '후구동물']]),
    ('계통수로 나타내기', [['공통 형질', '분자 자료'], ['유연관계']]),
]


def concept_map():
    b = ''
    for k, (title, rows) in enumerate(CMAP):
        x, w = k * 224, 202
        b += rect(x, 0, w, 100, '#fff', THEME[1], 8, 1.4)
        b += path(f'M{x},26 L{x},8 Q{x},0 {x + 8},0 L{x + w - 8},0 Q{x + w},0 {x + w},8 L{x + w},26Z',
                  THEME[0], THEME[1], 1.4)
        b += T(x + w / 2, 18, title, 12, THEME[1], weight=700)
        for j, items in enumerate(rows):
            y = 36 + j * 32
            widths = [_lw(s, 9.5) + 12 for s in items]
            cx = x + (w - sum(widths) - 4 * (len(items) - 1)) / 2
            for s, cw in zip(items, widths):
                b += rect(f'{cx:.1f}', y, f'{cw:.1f}', 22, THEME[0], THEME[1], 11, 0.9) + T(cx + cw / 2, y + 15, s, 9.5, INK)
                cx += cw + 4
    b += path('M101,100 L101,111 L549,111', 'none', THEME[1], 1.6) + line(325, 100, 325, 111, THEME[1], 1.6)
    b += arrow(549, 111, 549, 101, THEME[1], 1.6, 7)
    return svg(650, 114, b)


# ── 그림 1: 식물을 나누는 세 가지 기준 ──────────────────────
def fig_plant_criteria():
    W, H = 210, 196
    b = ''
    # (가) 관다발
    x0 = 0
    b += _panel(x0, W, H, '(가) 관다발')
    b += _moss_cap(x0 + 48, 112, 1.6)
    b += T(x0 + 48, 138, '솔이끼', 9.5, INK, weight=700) + T(x0 + 48, 151, '관다발 없음', 8.5, NO_C, weight=700)
    b += line(x0 + 94, 32, x0 + 94, 156, '#c9d3e3', 1, '3 3')
    sx, gy = x0 + 132, 100
    b += line(x0 + 104, gy, x0 + 164, gy, '#a8865a', 1.6)
    for dx, dy in ((-12, 22), (0, 27), (11, 21)):
        b += path(f'M{sx},{gy} Q{sx + dx * 0.4:.1f},{gy + dy * 0.6:.1f} {sx + dx},{gy + dy}', 'none', '#a8865a', 1.3)
    b += ellipse(sx - 14, 40, 14, 5, '#a9d98f', '#4f8f45', 1, -25) + ellipse(sx + 14, 34, 14, 5, '#a9d98f', '#4f8f45', 1, 25)
    b += rect(sx - 4, 32, 8, gy - 32, '#d9efcf', '#4f8f45', 3, 1)
    b += arrow(sx - 1.6, gy + 22, sx - 1.6, 38, XYL[1], 1.6, 6) + arrow(sx + 1.6, 38, sx + 1.6, gy + 22, PHL[1], 1.6, 6)
    b += T(sx + 12, 62, '물관: 물 ↑', 8.5, XYL[1], 'start', 700) + T(sx + 12, 78, '체관: 양분 ↓', 8.5, PHL[1], 'start', 700)
    b += T(sx + 18, 138, '고사리, 소나무, 벼', 9.5, INK, weight=700) + T(sx + 18, 151, '관다발 있음', 8.5, OK_C, weight=700)
    b += T(x0 + W / 2, 172, '관다발은 물과 양분을 나르고 몸을 받쳐 주어', 8.5, MUTED)
    b += T(x0 + W / 2, 185, '식물이 크게 자랄 수 있게 한다.', 8.5, MUTED)
    # (나) 포자와 종자
    x0 = 220
    b += _panel(x0, W, H, '(나) 포자와 종자')
    px = x0 + 44
    b += circle(px, 74, 10, '#e8d7b0', '#8a6a3a', 1.2) + circle(px + 2, 72, 3.2, NUC[0], NUC[1], 0.8)
    b += T(px, 117, '포자', 10, INK, weight=700) + T(px, 130, '세포 하나', 8.5, MUTED) + T(px, 143, '이끼 · 고사리', 8.5, INK)
    b += line(x0 + 88, 32, x0 + 88, 156, '#c9d3e3', 1, '3 3')
    cx, cy = x0 + 150, 70
    b += ellipse(cx, cy, 30, 21, COAT[0], COAT[1], 1.8)
    b += ellipse(cx + 4, cy, 24.5, 16, FOOD[0], FOOD[1], 0.9)
    b += ellipse(cx - 13, cy + 1, 8.5, 4.6, EMB[0], EMB[1], 1.0, -28)
    b += callout(cx + 23, cy - 13.5, x0 + 184, 40, '종피', 8.5)
    b += callout(cx + 14, cy + 4, x0 + 184, cy + 20, '양분', 8.5)
    b += callout(cx - 15, cy + 3, cx - 24, cy + 30, '배', 8.5)
    b += T(cx, 117, '종자', 10, INK, weight=700) + T(cx, 130, '배 + 양분 + 종피', 8.5, MUTED) + T(cx, 143, '소나무 · 벼', 8.5, INK)
    b += T(x0 + W / 2, 172, '종자는 양분을 지니고 껍질에 싸여 있어', 8.5, MUTED)
    b += T(x0 + W / 2, 185, '마른 땅에서도 오래 견디다가 싹이 튼다.', 8.5, MUTED)
    # (다) 밑씨와 씨방
    x0 = 440
    b += _panel(x0, W, H, '(다) 밑씨와 씨방')
    gx, gy2 = x0 + 50, 76
    b += path(f'M{gx - 6},{gy2 + 24} L{gx - 24},{gy2 - 8} Q{gx},{gy2 - 26} {gx + 24},{gy2 - 8} L{gx + 6},{gy2 + 24}Z',
              '#dcbd92', '#8a5f32', 1.2)
    b += ellipse(gx - 9, gy2 - 5, 5, 7.5, OVULE[0], OVULE[1], 1) + ellipse(gx + 9, gy2 - 5, 5, 7.5, OVULE[0], OVULE[1], 1)
    b += callout(gx + 9, gy2 - 12, gx + 18, gy2 - 34, '밑씨', 8.5)
    b += T(gx, 117, '겉씨식물', 10, INK, weight=700) + T(gx, 130, '밑씨가 드러나 있다', 8.5, MUTED)
    b += T(gx, 143, '(소나무 솔방울의 비늘)', 8, MUTED)
    b += line(x0 + 102, 32, x0 + 102, 156, '#c9d3e3', 1, '3 3')
    ax, top = x0 + 154, 38
    b += ellipse(ax, top + 4, 8, 3.2, OVARY[0], OVARY[1], 1)
    b += rect(ax - 3, top + 7, 6, 26, OVARY[0], OVARY[1], 2, 1)
    b += ellipse(ax, top + 48, 19, 16, OVARY[0], OVARY[1], 1.3)
    b += ellipse(ax - 7, top + 48, 4.2, 6, OVULE[0], OVULE[1], 0.9) + ellipse(ax + 7, top + 48, 4.2, 6, OVULE[0], OVULE[1], 0.9)
    b += callout(ax + 17, top + 40, x0 + 182, top + 24, '씨방', 8.5)
    b += callout(ax + 8, top + 52, x0 + 182, top + 68, '밑씨', 8.5)
    b += T(ax, 117, '속씨식물', 10, INK, weight=700) + T(ax, 130, '밑씨가 씨방 속에 있다', 8.5, MUTED)
    b += T(ax, 143, '(암술의 단면)', 8, MUTED)
    b += T(x0 + W / 2, 172, '수정되면 밑씨는 종자가 되고,', 8.5, MUTED)
    b += T(x0 + W / 2, 185, '씨방은 자라서 열매가 된다.', 8.5, MUTED)
    return svg(650, H, b)


# ── 그림 2: 식물의 계통수 ──────────────────────────────────
PLANT_ROWS = [('태류식물문', '우산이끼', BRY[1]), ('각태류식물문', '뿔이끼', BRY[1]), ('선태식물문', '솔이끼, 물이끼', BRY[1]),
              ('양치식물문', '고사리, 쇠뜨기, 석송', FERN[1]), ('겉씨식물문', '소나무, 은행나무, 소철', GYM[1]),
              ('속씨식물문', '벼, 백합, 장미, 무궁화', ANG[1])]


def fig_plant_tree():
    ys = [24, 54, 84, 120, 154, 188]
    xt = 300
    b = rect(310, 8, 336, 92, '#f3f7e3', 'none', 8, 0)
    b += rect(310, 105, 336, 100, '#edf6e8', 'none', 8, 0) + rect(316, 138, 324, 63, '#dcefd2', 'none', 6, 0)
    b += T(640, ys[1] + 4, '관다발 없음(이끼류)', 9, BRY[1], 'end', 700)
    b += T(640, ys[3] + 4, '관다발 식물', 9, GYM[1], 'end', 700)
    b += T(634, (ys[4] + ys[5]) / 2 + 4, '종자식물', 9, GYM[1], 'end', 700)
    c, w = INK, 1.8
    b += line(20, 104, 44, 104, c, w) + line(44, ys[0], 44, 145, c, w)
    for y in ys[:3]:
        b += line(44, y, xt, y, c, w)
    b += line(44, 145, 160, 145, c, w) + line(160, ys[3], 160, 171, c, w) + line(160, ys[3], xt, ys[3], c, w)
    b += line(160, 171, 236, 171, c, w) + line(236, ys[4], 236, ys[5], c, w)
    b += line(236, ys[4], xt, ys[4], c, w) + line(236, ys[5], xt, ys[5], c, w)
    b += _tk(100, 145, '관다발', 9) + _tk(198, 171, '종자', 9) + _tk(268, ys[5], '씨방', 9)
    icons = [_liverwort(326, ys[0] + 9, 0.9), _hornwort(326, ys[1] + 9, 0.9), _moss_cap(326, ys[2] + 11, 0.72),
             _fern(326, ys[3] + 13, 0.52), _pine(326, ys[4] + 13, 26), _flower(326, ys[5] + 12, 0.72)]
    for (nm, ex, col), ic, y in zip(PLANT_ROWS, icons, ys):
        b += ic + T(346, y + 4, nm, 10.5, col, 'start', 700) + T(436, y + 4, ex, 9, INK, 'start')
    b += T(14, 224, '주황 눈금: 그 가지에서 새로 생긴 형질. 눈금보다 오른쪽에서 갈라진 식물은 모두 이 형질을 가진다.', 8.5, MUTED, 'start')
    b += T(14, 237, '이끼류 세 문(태류·각태류·선태식물문)이 서로 갈라진 순서는 이 그림에서 다루지 않는다.', 8.5, MUTED, 'start')
    return svg(650, 242, b)


# ── 그림 3: 낭배의 배엽과 원구의 운명 ───────────────────────
def _ring(cx, cy, ro, ri, gap, fill, stroke, sw=1.0):
    """아래쪽이 gap(도)씩 열린 고리 조각 = 낭배의 세포층(단면)"""
    a0, a1 = math.radians(90 + gap), math.radians(90 - gap)

    def p(r, a):
        return cx + r * math.cos(a), cy + r * math.sin(a)
    (x0o, y0o), (x1o, y1o) = p(ro, a0), p(ro, a1)
    (x1i, y1i), (x0i, y0i) = p(ri, a1), p(ri, a0)
    d = (f'M{x0o:.1f},{y0o:.1f} A{ro},{ro} 0 1,1 {x1o:.1f},{y1o:.1f} '
         f'L{x1i:.1f},{y1i:.1f} A{ri},{ri} 0 1,0 {x0i:.1f},{y0i:.1f}Z')
    return path(d, fill, stroke, sw)


def _polar(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def fig_germ():
    H = 188
    b = _panel(0, 384, H, '(가) 낭배와 배엽')
    R = 36
    # 2배엽성
    cx, cy = 104, 80
    b += _ring(cx, cy, R, R - 8, 16, ECTO[0], ECTO[1]) + _ring(cx, cy, R - 8, R - 16, 16, ENDO[0], ENDO[1])
    b += T(cx, cy + 4, '원장', 8.5, MUTED)
    px, py = _polar(cx, cy, R - 4, 205)
    b += callout(px, py, 48, 44, '외배엽', 8.5, ECTO[1], weight=700)
    px, py = _polar(cx, cy, R - 12, -35)
    b += callout(px, py, 158, 44, '내배엽', 8.5, ENDO[1], weight=700)
    # 3배엽성
    cx2 = 284
    b += _ring(cx2, cy, R, R - 7, 16, ECTO[0], ECTO[1]) + _ring(cx2, cy, R - 7, R - 13, 16, MESO[0], MESO[1])
    b += _ring(cx2, cy, R - 13, R - 20, 16, ENDO[0], ENDO[1])
    b += T(cx2, cy + 4, '원장', 8.5, MUTED)
    px, py = _polar(cx2, cy, R - 3.5, 205)
    b += callout(px, py, 228, 44, '외배엽', 8.5, ECTO[1], weight=700)
    px, py = _polar(cx2, cy, R - 10, -40)
    b += callout(px, py, 336, 42, '중배엽', 8.5, MESO[1], weight=700)
    px, py = _polar(cx2, cy, R - 16.5, 20)
    b += callout(px, py, 336, 106, '내배엽', 8.5, ENDO[1], weight=700)
    for x in (cx, cx2):
        b += arrow(x, cy + R + 11, x, cy + R - 3, BLASTO, 1.4, 5) + T(x, cy + R + 23, '원구', 9, BLASTO, weight=700)
    b += T(cx, 155, '2배엽성 동물', 10, INK, weight=700) + T(cx, 168, '자포동물', 8.5, MUTED)
    b += T(cx2, 155, '3배엽성 동물', 10, INK, weight=700) + T(cx2, 168, '편형동물 ~ 척삭동물', 8.5, MUTED)
    b += T(192, 182, '해면동물은 배엽을 만들지 않는다(무배엽).', 8.5, MUTED)
    # (나) 원구의 운명
    x0 = 394
    b += _panel(x0, 256, H, '(나) 원구의 운명')
    for k, (nm, ex, first, second) in enumerate([('선구동물', '편형·연체·환형·선형·절지동물', '입', '항문'),
                                                 ('후구동물', '극피동물, 척삭동물', '항문', '입')]):
        y = 72 + k * 72
        b += T(x0 + 12, y - 30, nm, 10, INK, 'start', 700) + T(x0 + 66, y - 30, ex, 8.5, MUTED, 'start')
        ex_ = x0 + 140
        b += ellipse(ex_, y, 50, 19, ECTO[0], ECTO[1], 1.2)
        b += rect(ex_ - 46, y - 4.5, 92, 9, ENDO[0], ENDO[1], 4.5, 1)
        b += circle(ex_ - 48, y, 5, 'none', BLASTO, 1.8)
        b += T(ex_ - 58, y + 4, f'원구 → {first}', 9, BLASTO, 'end', 700)
        b += T(ex_ + 57, y + 2, second, 9, INK, 'start', 700) + T(ex_ + 57, y + 14, '(나중에 생김)', 7.5, MUTED, 'start')
    return svg(650, H, b)


# ── 그림 4: 몸의 대칭 ────────────────────────────────────
def fig_symmetry():
    W, H = 210, 118
    b = ''
    items = [('무대칭', ['어느 면으로 잘라도 같은 모양으로', '나뉘지 않는다. 예) 해면동물']),
             ('방사 대칭', ['중심을 지나는 여러 면으로 나누어도', '같은 모양이다. 예) 자포동물']),
             ('좌우 대칭', ['한 면으로만 같은 모양으로 나뉘고', '머리 쪽이 생긴다. 예) 편형동물 등'])]
    for k, (nm, lines) in enumerate(items):
        x0 = k * 220
        b += _panel(x0, W, H, nm, 10.5)
        cx = x0 + 110
        if k == 0:
            b += _sponge(cx, 80, 1.65)
        elif k == 1:
            for j in range(12):
                tx, ty = _polar(cx, 52, 25, j * 30 + 15)
                b += circle(tx, ty, 3.2, '#f1e4fb', '#8a5fb0', 0.8)
            b += circle(cx, 52, 22, '#e7d4f5', '#8a5fb0', 1.2) + circle(cx, 52, 6, '#cdb0e6', '#8a5fb0', 0.9)
            for a in (0, 60, 120):
                x1, y1 = _polar(cx, 52, 33, a)
                x2, y2 = _polar(cx, 52, 33, a + 180)
                b += line(x1, y1, x2, y2, PURPLE, 1.1, '4 3')
        else:
            b += _planaria(cx, 53, 1.6, -90)
            b += line(cx, 16, cx, 88, PURPLE, 1.1, '4 3')
            b += T(cx + 14, 28, '머리', 8, MUTED, 'start')
        b += T(cx, 98, lines[0], 8.5, INK) + T(cx, 111, lines[1], 8.5, INK)
    return svg(650, H, b)


# ── 그림 5: 동물의 계통수 ──────────────────────────────────
ANIMAL_ROWS = [('해면동물문', '해면'), ('자포동물문', '해파리, 말미잘, 산호, 히드라'), ('편형동물문', '플라나리아, 촌충'),
               ('연체동물문', '오징어, 달팽이, 조개'), ('환형동물문', '지렁이, 거머리, 갯지렁이'),
               ('선형동물문', '회충, 요충, 예쁜꼬마선충'), ('절지동물문', '메뚜기, 거미, 게, 새우'),
               ('극피동물문', '불가사리, 성게, 해삼'), ('척삭동물문', '우렁쉥이, 창고기, 고등어, 사람')]


def fig_animal_tree():
    ys = [20, 46, 76, 100, 124, 154, 178, 208, 232]
    xt = 300
    b = rect(306, ys[2] - 13, 300, ys[4] - ys[2] + 26, LOPHO[0], 'none', 6, 0)
    b += rect(306, ys[5] - 13, 300, ys[6] - ys[5] + 26, ECDY[0], 'none', 6, 0)
    b += rect(306, ys[7] - 13, 300, ys[8] - ys[7] + 26, DEUT[0], 'none', 6, 0)
    b += T(600, ys[3] + 4, '촉수담륜동물', 9, LOPHO[1], 'end', 700)
    b += T(600, (ys[5] + ys[6]) / 2 + 4, '탈피동물', 9, ECDY[1], 'end', 700)
    for y1, y2, lab, col in ((ys[2] - 11, ys[6] + 11, ('선구', '동물'), INK), (ys[7] - 11, ys[8] + 11, ('후구', '동물'), DEUT[1])):
        b += path(f'M612,{y1} h5 V{y2} h-5', 'none', col, 1.3)
        m = (y1 + y2) / 2
        b += T(634, m - 2, lab[0], 9, col, weight=700) + T(634, m + 10, lab[1], 9, col, weight=700)
    c, w = INK, 1.8
    b += line(36, ys[0], xt, ys[0], c, w) + line(84, ys[1], xt, ys[1], c, w)
    for y in ys[2:]:
        b += line(258, y, xt, y, c, w)
    yl, ye, yd = ys[3], (ys[5] + ys[6]) / 2, (ys[7] + ys[8]) / 2
    b += line(258, ys[2], 258, ys[4], c, w) + line(258, ys[5], 258, ys[6], c, w) + line(258, ys[7], 258, ys[8], c, w)
    yp = (yl + ye) / 2
    b += line(200, yl, 258, yl, c, w) + line(200, ye, 258, ye, c, w) + line(200, yl, 200, ye, c, w)
    yb = (yp + yd) / 2
    b += line(140, yp, 200, yp, c, w) + line(140, yd, 258, yd, c, w) + line(140, yp, 140, yd, c, w)
    ym = (ys[1] + yb) / 2
    b += line(84, ys[1], 84, yb, c, w) + line(84, yb, 140, yb, c, w)
    yr = (ys[0] + ym) / 2
    b += line(36, ys[0], 36, ym, c, w) + line(36, ym, 84, ym, c, w) + line(16, yr, 36, yr, c, w)
    b += _tk(60, ym, '배엽 형성')
    b += line(112, yb - 6, 112, yb + 6, TICK, 2.6) + T(112, yb + 16, '3배엽,', 8.5, TICK, weight=700)
    b += T(112, yb + 27, '좌우 대칭', 8.5, TICK, weight=700)
    b += line(152, yp - 6, 152, yp + 6, TICK, 2.6) + T(172, yp - 9, '원구 → 입', 8.5, TICK, weight=700)
    b += line(166, yd - 6, 166, yd + 6, TICK, 2.6) + T(196, yd - 9, '원구 → 항문', 8.5, TICK, weight=700)
    b += line(212, yl - 6, 212, yl + 6, TICK, 2.6) + T(230, yl - 9, '촉수관·담륜자', 8, TICK, weight=700)
    b += _tk(218, ye, '탈피')
    icons = [_sponge(320, ys[0] + 9, 0.55), _jelly(320, ys[1] - 5, 0.7), _planaria(320, ys[2], 0.7),
             _snail(320, ys[3] + 5, 0.72), _earthworm(320, ys[4], 0.7), _nematode(320, ys[5], 0.7),
             _bee(320, ys[6], 0.9), _starfish(320, ys[7], 0.72), _fish(320, ys[8], 0.6)]
    for (nm, ex), ic, y in zip(ANIMAL_ROWS, icons, ys):
        b += ic + T(338, y + 4, nm, 10, INK, 'start', 700) + T(406, y + 4, ex, 8.5, MUTED, 'start')
    b += T(14, 258, '주황 눈금: 그 가지에서 새로 생긴 특징. 극피동물은 유생 때 좌우 대칭이고, 자라면서 방사 대칭이 된다.',
           8.5, MUTED, 'start')
    return svg(650, 262, b)


# ── 그림 6: 척삭동물의 척삭 ───────────────────────────────
def fig_chordate():
    W, H = 210, 126
    b = ''
    # (가) 창고기
    x0 = 0
    b += _panel(x0, W, H, '(가) 창고기', 10.5)
    b += path(f'M{x0 + 20},62 Q{x0 + 60},46 {x0 + 160},53 Q{x0 + 186},56 {x0 + 194},62 '
              f'Q{x0 + 186},67 {x0 + 160},70 Q{x0 + 60},77 {x0 + 20},62Z', '#f3e6da', '#9a7a62', 1.1)
    b += line(x0 + 32, 56, x0 + 172, 55, ECTO[1], 1.4) + line(x0 + 26, 61, x0 + 188, 61, MESO[1], 2.6)
    b += T(x0 + 60, 44, '신경관', 8, ECTO[1], weight=700) + T(x0 + 92, 88, '척삭(평생 있음)', 8.5, MESO[1], weight=700)
    b += T(x0 + 105, 107, '척추 없이 척삭이 일생 동안', 8.5, INK) + T(x0 + 105, 119, '몸을 받친다.', 8.5, INK)
    # (나) 우렁쉥이
    x0 = 220
    b += _panel(x0, W, H, '(나) 우렁쉥이(멍게)', 10.5)
    lx = x0 + 40
    b += ellipse(lx, 60, 12, 9, '#f6d3c0', '#b5652a', 1.1)
    b += path(f'M{lx + 10},56 Q{lx + 30},54 {lx + 48},60 Q{lx + 30},66 {lx + 10},64Z', '#f6d3c0', '#b5652a', 1.0)
    b += line(lx + 8, 60, lx + 44, 60, MESO[1], 2.2)
    b += T(lx + 10, 96, '유생: 척삭 있음', 8.5, MESO[1], weight=700)
    b += arrow(x0 + 100, 60, x0 + 128, 60, MUTED, 1.4, 6)
    ax = x0 + 160
    b += path(f'M{ax - 18},82 Q{ax - 24},52 {ax - 8},38 L{ax - 8},31 L{ax - 2},31 L{ax - 2},38 Q{ax + 4},40 {ax + 8},36 '
              f'L{ax + 10},30 L{ax + 16},31 L{ax + 14},39 Q{ax + 24},56 {ax + 18},82Z', '#f2a07a', '#b5652a', 1.1)
    for px, py in ((ax - 8, 52), (ax + 6, 58), (ax - 4, 68), (ax + 10, 72)):
        b += circle(px, py, 1.8, '#e07e57', 'none', 0)
    b += T(ax, 96, '성체: 척삭 없음', 8.5, INK, weight=700)
    b += T(x0 + 105, 113, '유생 때만 꼬리에 척삭이 있다.', 8.5, INK)
    # (다) 척추동물
    x0 = 440
    b += _panel(x0, W, H, '(다) 척추동물', 10.5)
    b += _fish(x0 + 92, 60, 2.6, '#cfe0f0', '#5f7896')
    for k in range(8):
        b += rect(x0 + 78 + k * 6, 58, 4.6, 6, '#fff', '#8a95a5', 1, 0.8)
    b += T(x0 + 138, 34, '척추', 8.5, '#5f7896', 'start', weight=700)
    b += line(x0 + 136, 32, x0 + 112, 58, GRAY, 0.9)
    b += T(x0 + 105, 107, '발생 중 생긴 척삭 자리에', 8.5, INK) + T(x0 + 105, 119, '척추가 만들어진다.', 8.5, INK)
    return svg(650, H, b)


# ── 그림 7: 차이 표로 계통수 그리기 ─────────────────────────
DIST = {('A', 'B'): 2, ('A', 'C'): 9, ('B', 'C'): 10, ('A', 'D'): 17, ('B', 'D'): 18, ('C', 'D'): 16}


def fig_distance():
    H = 150
    b = _panel(0, 206, H, '(가) 서열의 차이(가상)', 10.5)
    names = ['A', 'B', 'C', 'D']
    x0, y0, cw, rh = 18, 30, 36, 21
    b += rect(x0, y0, 30 + cw * 4, rh, '#e8edf5', 'none', 0, 0)
    for j, n in enumerate(names):
        b += T(x0 + 30 + cw * j + cw / 2, y0 + 15, n, 10, INK, weight=700)
    for i, rn in enumerate(names):
        y = y0 + rh * (i + 1)
        b += T(x0 + 15, y + 15, rn, 10, INK, weight=700)
        b += line(x0, y, x0 + 30 + cw * 4, y, '#d5dbe5', 0.8)
        for j, cn in enumerate(names):
            cx = x0 + 30 + cw * j
            if j < i:
                v = DIST[(cn, rn)]
                if v == 2:
                    b += rect(cx + 3, y + 3, cw - 6, rh - 6, '#fde2c4', TICK, 4, 1)
                b += T(cx + cw / 2, y + 15, str(v), 10, INK, weight=700 if v == 2 else 400)
            elif j == i:
                b += T(cx + cw / 2, y + 15, '−', 10, MUTED)
    b += T(103, 144, '두 생물의 서열이 서로 다른 자리의 수', 8, MUTED)
    # (나) 묶는 순서
    x1 = 214
    b += _panel(x1, 226, H, '(나) 묶는 순서', 10.5)
    steps = [('①', '차이가 가장 작은 A와 B를', '먼저 묶는다(2).'),
             ('②', 'A·B 묶음과 차이가 작은 C를', '묶는다(A와 9, B와 10).'),
             ('③', '차이가 가장 큰 D는 가장', '먼저 갈라진 것으로 그린다.')]
    for k, (n, l1, l2) in enumerate(steps):
        y = 46 + k * 36
        b += T(x1 + 14, y, n, 10, NODE_C, 'start', 700) + T(x1 + 30, y, l1, 9, INK, 'start')
        b += T(x1 + 30, y + 13, l2, 9, INK, 'start')
    # (다) 계통수
    x2 = 448
    b += _panel(x2, 202, H, '(다) 완성한 계통수', 10.5)
    ys = [40, 68, 96, 124]
    t, _ = _tree(x2 + 14, x2 + 160, ys, [(x2 + 130, (0, 1), 1), (x2 + 96, (0, 2), 2), (x2 + 56, (0, 3), 3)],
                 names, size=11)
    b += t
    return svg(650, H, b)


NODE_C = PURPLE


# ── 탐구: 식물도감 카드 ────────────────────────────────────
def fig_card():
    H = 140
    b = rect(0, 0, 316, H, '#fff', GYM[1], 8, 1.4)
    b += path('M0,24 L0,8 Q0,0 8,0 L308,0 Q316,0 316,8 L316,24Z', GYM[0], GYM[1], 1.4)
    b += T(12, 17, '우리 동네 식물도감 · 카드 예시', 10, GYM[1], 'start', 700)
    b += rect(12, 34, 74, 92, '#f6f9f2', '#c9d8bf', 6, 1)
    b += _ginkgo_leaf(49, 86, 1.25)
    b += T(49, 120, '(사진 붙이는 곳)', 7.5, MUTED)
    rows = [('이름', '은행나무'), ('학명', _it('Ginkgo biloba')), ('문', '겉씨식물문'),
            ('기준', '관다발 ○ · 종자 ○ · 씨방 ×'), ('특징', '부채꼴 잎, 밑씨가 드러나 있다.'), ('관찰', '학교 정문 옆, 10월')]
    for k, (h, v) in enumerate(rows):
        y = 44 + k * 16
        b += T(98, y, h, 9, GYM[1], 'start', 700) + T(130, y, v, 9, INK, 'start')
    # 오른쪽: 카드를 계통수에 붙이기
    x0 = 330
    b += rect(x0, 0, 320, H, PANEL, '#dfe4ec', 8, 1)
    b += T(x0 + 12, 17, '카드를 계통수의 알맞은 가지에 붙인다', 10, PURPLE, 'start', 700)
    ys = [38, 62, 86, 110]
    c, w = INK, 1.6
    xt = x0 + 176
    b += line(x0 + 16, 59, x0 + 30, 59, c, w) + line(x0 + 30, ys[0], x0 + 30, 80, c, w)
    b += line(x0 + 30, ys[0], xt, ys[0], c, w) + line(x0 + 30, 80, x0 + 80, 80, c, w)
    b += line(x0 + 80, ys[1], x0 + 80, 98, c, w) + line(x0 + 80, ys[1], xt, ys[1], c, w)
    b += line(x0 + 80, 98, x0 + 124, 98, c, w) + line(x0 + 124, ys[2], x0 + 124, ys[3], c, w)
    b += line(x0 + 124, ys[2], xt, ys[2], c, w) + line(x0 + 124, ys[3], xt, ys[3], c, w)
    names = ['이끼류', '양치식물문', '겉씨식물문', '속씨식물문']
    for k, (y, nm) in enumerate(zip(ys, names)):
        hl = k == 2
        b += rect(xt + 6, y - 9, 30, 18, '#fff' if not hl else GYM[0], GYM[1] if hl else '#9aa3b0', 3, 1.2 if hl else 0.8,
                  '' if hl else ' stroke-dasharray="3 2"')
        b += T(xt + 21, y + 4, '은행' if hl else '?', 8, GYM[1] if hl else MUTED, weight=700 if hl else 400)
        b += T(xt + 42, y + 4, nm, 9, INK, 'start', 700 if hl else 400)
    b += T(x0 + 160, 132, '모둠의 카드를 모으면 학급 온라인 식물도감이 된다.', 8.5, MUTED)
    return svg(650, H, b)


# ── 예제·문제 그림 ─────────────────────────────────────────
def fig_ex_plant_tree():
    """예제 2: 식물 4종의 계통수와 새 형질 ㉠~㉢"""
    ys = [18, 50, 82, 114]
    t, pos = _tree(8, 150, ys, [(118, (2, 3), 's'), (72, (1, 3), 'v'), (26, (0, 3), 'r')],
                   ['우산이끼', '쇠뜨기', '은행나무', '개나리'], num=False, size=10)
    b = t
    b += _tk((pos['r'][0] + pos['v'][0]) / 2, pos['v'][1], '㉡', 10)
    b += _tk((pos['v'][0] + pos['s'][0]) / 2, pos['s'][1], '㉢', 10)
    b += _tk(136, ys[3], '㉠', 10)
    return svg(214, 128, b)


def fig_ex_animal_tree():
    """예제 5: 동물 A~E의 계통수와 새 형질 ㉠~㉣"""
    ys = [16, 44, 72, 100, 128]
    t, pos = _tree(8, 172, ys, [(140, (3, 4), 'de'), (100, (2, 4), 'cde'), (60, (1, 4), 'b'), (24, (0, 4), 'r')],
                   ['A', 'B', 'C', 'D', 'E'], num=False, size=11)
    b = t
    b += _tk((pos['r'][0] + pos['b'][0]) / 2, pos['b'][1], '㉠', 10)
    b += _tk((pos['b'][0] + pos['cde'][0]) / 2, pos['cde'][1], '㉡', 10)
    b += _tk(136, ys[2], '㉢', 10)
    b += _tk((pos['cde'][0] + pos['de'][0]) / 2, pos['de'][1], '㉣', 10)
    return svg(196, 142, b)


def fig_q_plant_tree():
    """마무리 문제: 식물 A~D의 계통수와 새 형질 ㉠~㉢"""
    ys = [16, 46, 76, 106]
    t, pos = _tree(8, 150, ys, [(118, (2, 3), 's'), (72, (1, 3), 'v'), (26, (0, 3), 'r')],
                   ['A', 'B', 'C', 'D'], num=False, size=11)
    b = t
    b += _tk((pos['r'][0] + pos['v'][0]) / 2, pos['v'][1], '㉠', 10)
    b += _tk((pos['v'][0] + pos['s'][0]) / 2, pos['s'][1], '㉡', 10)
    b += _tk(136, ys[3], '㉢', 10)
    return svg(176, 120, b)


def fig_q_animal_tree():
    """마무리 문제: 동물 5종의 계통수와 새 형질 ㉠~㉢"""
    ys = [16, 44, 72, 100, 128]
    t, pos = _tree(8, 180, ys, [(150, (1, 2), 'ow'), (110, (1, 3), 'p'), (66, (1, 4), 'bi'), (26, (0, 4), 'r')],
                   ['히드라', '오징어', '지렁이', '거미', '해삼'], num=False, size=10)
    b = t
    b += _tk((pos['r'][0] + pos['bi'][0]) / 2, pos['bi'][1], '㉠', 10)
    b += _tk(150, ys[3], '㉡', 10)
    b += _tk(120, ys[4], '㉢', 10)
    return svg(226, 140, b)
