"""Ⅱ-2 전기 음성도와 결합의 극성: 그림

색 약속: 부분적인 양전하(δ+) = 빨강, 부분적인 음전하(δ−) = 파랑(Ⅱ-1의 (+)극·(−)극, 양이온·음이온과 같다).
공유 전자쌍 = 짙은 파랑 점, 다른 원자에서 옮겨 온 전자 = 주황 점(Ⅱ-1과 같다).
쌍극자 모멘트 = 보라 화살표(꼬리에 + 표시). 원자핵이 공유 전자쌍을 끌어당기는 힘 = 주황 화살표(굵을수록 세다).
전기 음성도의 크기 = 한 가지 파랑의 짙기(클수록 짙다). 전자 구름 = 파랑(짙을수록 전자가 많이 머문다).
"""
import math
import random

from draw import *  # noqa: F401,F403
from draw import _gid
from units.fig_u2_1 import E_COL, NUC_FILL, NUC_STROKE, SHELL

DIP = PURPLE                      # 쌍극자 모멘트 화살표
PULL = ORANGE                     # 끌어당기는 힘
EN_LO, EN_HI = '#f3f6fc', '#2b4f9e'
CLOUD_LO, CLOUD_HI = '#eef3fc', '#6f8fd3'

# 폴링의 전기 음성도(소수 첫째 자리)
EN = {'H': 2.1, 'Li': 1.0, 'Be': 1.5, 'B': 2.0, 'C': 2.5, 'N': 3.0, 'O': 3.5, 'F': 4.0,
      'Na': 0.9, 'Mg': 1.2, 'Al': 1.5, 'Si': 1.8, 'P': 2.1, 'S': 2.5, 'Cl': 3.0,
      'K': 0.8, 'Ca': 1.0, 'Br': 2.8, 'I': 2.5}

LIGHT = {'H': ('#f4f5f8', '#9aa3b5'), 'Cl': ('#d5eedb', '#3c8f52'), 'F': ('#e6f4d8', '#6a9c40'),
         'X': ('#eef0f4', '#8a94a6')}


def dl(sign, size=12):
    """그림 속 δ+ / δ− 글자 내용. 뒤에 글자가 이어져도 기준선이 돌아오도록 한다."""
    s = '+' if sign == '+' else '−'
    k = size * 0.38
    return f'δ<tspan dy="{-k:.1f}" font-size="{size * 0.74:.1f}">{s}</tspan><tspan dy="{k:.1f}">\u200b</tspan>'


def dtext(x, y, sign, size=12):
    color = RED if sign == '+' else BLUE
    return T(x, y, dl(sign, size), size, color, weight=700)


def pair(x, y, gap=5, r=2.6, colors=(E_COL, E_COL), vertical=True):
    """공유 전자쌍(점 두 개). 흰 테두리를 둘러 바탕과 구별한다."""
    if vertical:
        pts = [(x, y - gap), (x, y + gap)]
    else:
        pts = [(x - gap, y), (x + gap, y)]
    return ''.join(circle(px, py, r, c, '#fff', 1) for (px, py), c in zip(pts, colors))


def dipole_arrow(x1, y, x2, color=DIP, w=2.2, head=9):
    """쌍극자 모멘트 화살표: x1(δ+ 쪽, 꼬리에 + 표시) → x2(δ− 쪽)"""
    s = 1 if x2 > x1 else -1
    b = arrow(x1, y, x2, y, color, w, head)
    b += line(x1 + 7 * s, y - 6, x1 + 7 * s, y + 6, color, w)
    return b


def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 10, 148, 56, '#fff', color, 9, 2)
                + T(x + 74, 34, title, 12.5, color, weight=700) + T(x + 74, 53, subt, 10, MUTED))
    b = node_(2, '① 전기 음성도', '공유 전자쌍을 당기는 정도', INK)
    b += node_(168, '② 주기적 변화', '오른쪽 위로 갈수록 크다', BLUE)
    b += node_(334, '③ 결합의 극성', '무극성·극성, ' + dl('+', 10) + '와 ' + dl('−', 10), RED)
    b += node_(500, '④ 쌍극자 모멘트', '화살표로 극성 나타내기', PURPLE)
    for x in (150, 316, 482):
        b += arrow(x + 1, 38, x + 17, 38, MUTED, 1.6, 6)
    b += line(4, 76, 646, 76, INK, 1.2)
    b += T(325, 93, '결합한 두 원자의 전기 음성도 차이가 클수록 결합의 극성이 크다', 10.5, INK, weight=700)
    return svg(650, 100, b)


# ── 1. 전기 음성도 ─────────────────────────────────────────
def _atom_disc(x, y, r, el, size=14):
    fill, stroke = LIGHT.get(el, LIGHT['X'])
    return circle(x, y, r, fill, stroke, 1.3), T(x, y + size * 0.36, el, size, INK, weight=700)


def _diatomic(x1, r1, el1, x2, r2, el2, y, pair_x, size=14, mid=None, dx2=0):
    """두 원자가 겹친 그림. 바탕을 먼저 모두 칠하고 테두리를 나중에 그려 겹친 곳의 테두리도 보이게 한다.
    mid가 있으면 두 원자핵의 가운데에 점선을 원자 위로 긋는다."""
    f1, s1 = LIGHT.get(el1, LIGHT['X'])
    f2, s2 = LIGHT.get(el2, LIGHT['X'])
    b = circle(x1, y, r1, f1, 'none', 0) + circle(x2, y, r2, f2, 'none', 0)
    b += circle(x1, y, r1, 'none', s1, 1.3) + circle(x2, y, r2, 'none', s2, 1.3)
    if mid:
        b += line((x1 + x2) / 2, y - mid, (x1 + x2) / 2, y + mid, MUTED, 1.1, '4 3')
    b += T(x1, y + size * 0.36, el1, size, INK, weight=700) + T(x2 + dx2, y + size * 0.36, el2, size, INK, weight=700)
    b += pair(pair_x, y)
    return b


def fig_pull():
    """수소 분자와 염화 수소에서 공유 전자쌍의 위치"""
    b = ''
    y = 70
    # (가) H2
    b += _diatomic(138, 26, 'H', 182, 26, 'H', y, 160, mid=40)
    b += arrow(156, 22, 126, 22, PULL, 2.2, 9) + arrow(164, 22, 194, 22, PULL, 2.2, 9)
    b += T(160, 12, '당기는 정도가 같다', 10, MUTED)
    b += T(138, y + 44, '2.1', 11, BLUE, weight=700) + T(182, y + 44, '2.1', 11, BLUE, weight=700)
    b += T(160, 144, '(가) 수소 분자(' + chs('H2', 11) + '): 공유 전자쌍이 가운데에 있다', 10.5, INK, weight=700)
    # (나) HCl
    hx, cx = 420, 480
    mid = (hx + cx) / 2
    b += _diatomic(hx, 24, 'H', cx, 36, 'Cl', y, mid + 11, mid=44)
    b += arrow(mid - 4, 22, mid - 24, 22, PULL, 1.4, 7) + arrow(mid + 4, 22, mid + 52, 22, PULL, 3.4, 12)
    b += T(mid + 16, 12, '염소가 더 세게 당긴다', 10, MUTED)
    b += T(hx, y + 44, '2.1', 11, BLUE, weight=700) + T(cx, y + 50, '3.0', 11, BLUE, weight=700)
    b += T(mid, 144, '(나) 염화 수소(' + chs('HCl', 11) + '): 공유 전자쌍이 염소 쪽으로 치우친다', 10.5, INK, weight=700)
    b += T(626, y + 44, '파란 수: 전기 음성도', 9.5, MUTED, 'end')
    return svg(640, 152, b)


# ── 2. 전기 음성도의 주기적 변화 ─────────────────────────────
def en_fill(v):
    t = (v - 0.7) / (4.0 - 0.7)
    return mix(EN_LO, EN_HI, t), ('#ffffff' if t > 0.55 else INK)


_PT = [(1, 'H', 1, 1), (2, 'He', 18, 1), (3, 'Li', 1, 2), (4, 'Be', 2, 2), (5, 'B', 13, 2), (6, 'C', 14, 2),
       (7, 'N', 15, 2), (8, 'O', 16, 2), (9, 'F', 17, 2), (10, 'Ne', 18, 2), (11, 'Na', 1, 3), (12, 'Mg', 2, 3),
       (13, 'Al', 13, 3), (14, 'Si', 14, 3), (15, 'P', 15, 3), (16, 'S', 16, 3), (17, 'Cl', 17, 3), (18, 'Ar', 18, 3),
       (19, 'K', 1, 4), (20, 'Ca', 2, 4), (35, 'Br', 17, 4)]
_COLS = {1: 0, 2: 1, 13: 2, 14: 3, 15: 4, 16: 5, 17: 6, 18: 7}


def fig_en_table():
    """1~4주기 원소의 전기 음성도(주기율표). 3~12족과 4주기의 13~16족은 이 책에서 다루지 않아 비워 둔다."""
    w, h, g, x0, y0, gap = 56, 46, 3, 58, 52, 14

    def X(grp):
        c = _COLS[grp]
        return x0 + c * (w + g) + (gap if c >= 2 else 0)

    def Y(per):
        return y0 + (per - 1) * (h + g)

    b = ''
    for grp in _COLS:
        b += T(X(grp) + w / 2, y0 - 6, f'{grp}족', 9.5, MUTED)
    for per in range(1, 5):
        b += T(x0 - 8, Y(per) + h / 2 + 4, f'{per}주기', 9.5, MUTED, 'end')
    for z, sym, grp, per in _PT:
        x, y = X(grp), Y(per)
        if sym in EN:
            fill, tc = en_fill(EN[sym])
            sw, st = (2.4, INK) if sym == 'F' else (1, '#9aa7c2')
            b += rect(x, y, w, h, fill, st, 2, sw)
            b += T(x + 4, y + 10, str(z), 8, tc, 'start')
            b += T(w / 2 + x, y + 24, sym, 14, tc, weight=700) + T(w / 2 + x, y + 40, f'{EN[sym]:.1f}', 12, tc, weight=700)
        else:
            b += rect(x, y, w, h, '#f1f2f5', '#c9ced8', 2, 1)
            b += T(x + 4, y + 10, str(z), 8, GRAY, 'start')
            b += T(w / 2 + x, y + 24, sym, 14, GRAY, weight=700) + T(w / 2 + x, y + 40, '—', 12, GRAY)
    right = X(18) + w
    # 커지는 방향
    b += arrow(X(1), 16, X(17) + w, 16, BLUE, 2.2, 10)
    b += T((X(1) + X(17) + w) / 2, 11, '같은 주기: 오른쪽으로 갈수록 커진다', 10.5, BLUE, weight=700)
    b += arrow(right + 16, Y(4) + h, right + 16, Y(1), BLUE, 2.2, 10)
    for i, s in enumerate(['같은 족:', '위로 갈수록', '커진다']):
        b += T(right + 26, Y(2) + 14 + 15 * i, s, 10.5, BLUE, 'start', 700)
    # 읽는 법
    ly = Y(4) + h + 18
    for i in range(8):
        v = 0.8 + i * (3.2 / 7)
        b += rect(x0 + i * 18, ly, 18, 10, en_fill(v)[0], 'none', 0, 0)
    b += rect(x0, ly, 144, 10, 'none', '#9aa7c2', 0, 1)
    b += T(x0, ly + 24, '작다', 9.5, MUTED, 'start') + T(x0 + 144, ly + 24, '크다', 9.5, MUTED, 'end')
    b += T(x0 + 156, ly + 9, '색이 짙을수록 전기 음성도가 크다. 굵은 테두리: 가장 큰 F(4.0).  18족(회색)은 값을 정하지 않는다.', 9.5, MUTED, 'start')
    return svg(650, ly + 30, b)


def fig_en_graph():
    """원자 번호에 따른 전기 음성도(1~20번). 18족은 값이 없어 끊어 그린다."""
    g = Graph(640, 236, (0, 21), (0, 4.6), '원자 번호', '전기 음성도', L=46, R=34, Tm=26, B=30)
    bands = [(0.5, 2.5, '1주기'), (2.5, 10.5, '2주기'), (10.5, 18.5, '3주기'), (18.5, 20.5, '4주기')]
    for i, (a, c, name) in enumerate(bands):
        if i % 2 == 1:
            g.fill([(a, 0), (c, 0), (c, 4.6), (a, 4.6)], '#f2f5fb')
        g.note((a + c) / 2, 4.38, name, 10, MUTED)
    syms = {z: s for z, s, _, _ in _PT}
    pts = {z: EN[syms[z]] for z in range(1, 21) if syms[z] in EN}
    for run in ([1], range(3, 10), range(11, 18), range(19, 21)):
        run = list(run)
        if len(run) > 1:
            g.plot([(z, pts[z]) for z in run], BLUE, 2)
    for z, v in pts.items():
        x, y = g.X(z), g.Y(v)
        g.front.append(circle(x, y, 4.2, BLUE, '#fff', 1.6))
        g.front.append(T(x - 5, y - 8, syms[z], 9.5, INK, 'end', 700))
    for z in (2, 10, 18):
        g.front.append(T(g.X(z), g.Y(0) - 8, '×', 10, GRAY))
    g.note(11, 3.95, '×: 18족 원소(값을 정하지 않는다)', 9.5, MUTED, 'start')
    for y in (1, 2, 3, 4):
        g.ytick(y)
    for z in range(1, 21):
        g.xtick(z)
    return svg(640, 236, g.render())


def _core_atom(cx, cy, z, radii, pull_w, label, sub, side=1):
    """원자핵과 전자 껍질(원)만 그린 원자. 가장 바깥 껍질 오른쪽(side=1)에 공유 전자쌍,
    공유 전자쌍에서 원자핵 쪽으로 끌어당기는 힘(주황 화살표, 굵을수록 세다)"""
    b = ''
    for R in radii:
        b += circle(cx, cy, R, 'none', SHELL, 1.2)
    R = radii[-1]
    px = cx + side * R
    b += arrow(px - side * 6, cy, cx + side * 13, cy, PULL, pull_w, 6 + 2.4 * pull_w)
    b += circle(cx, cy, 9, NUC_FILL, NUC_STROKE, 1) + T(cx, cy + 3, f'+{z}', 8, MUTED, weight=700)
    b += pair(px, cy)
    b += T(cx, cy + radii[-1] + 20, label, 11, INK, weight=700) + T(cx, cy + radii[-1] + 34, sub, 9.5, MUTED)
    return b


def fig_en_reason():
    """전기 음성도가 변하는 까닭: (가) 같은 주기 C와 F, (나) 같은 족 F와 Cl"""
    y = 76
    b = T(320, 14, '주황 화살표: 원자핵이 공유 전자쌍을 끌어당기는 힘(굵을수록 세다)', 10, MUTED)
    b += _core_atom(92, y, 6, [17, 33], 1.4, '탄소(C)', '원자핵 +6, 전자 껍질 2개')
    b += _core_atom(236, y, 9, [14, 26], 3.2, '플루오린(F)', '원자핵 +9, 전자 껍질 2개')
    b += line(322, 34, 322, 176, '#d5dae3', 1.2)
    b += _core_atom(404, y, 9, [14, 26], 3.2, '플루오린(F)', '원자핵 +9, 전자 껍질 2개')
    b += _core_atom(550, y, 17, [13, 25, 39], 1.8, '염소(Cl)', '원자핵 +17, 전자 껍질 3개')
    b += pair_label(262, y - 26, 268, y - 8)
    b += T(164, 172, '(가) 같은 주기: 원자핵의 전하가 큰 F가 더 세게 당긴다', 10.5, INK, weight=700)
    b += T(480, 172, '(나) 같은 족: 껍질이 많은 Cl은 멀어서 약하게 당긴다', 10.5, INK, weight=700)
    return svg(640, 180, b)


def pair_label(tx, ty, px, py):
    return line(px, py, tx + 4, ty + 3, GRAY, 1) + T(tx + 6, ty, '공유 전자쌍', 9.5, E_COL, 'start', 700)


# ── 3. 결합의 극성 ─────────────────────────────────────────
def _lens(x1, r1, x2, r2, y):
    """겹친 두 원의 바깥 윤곽(합집합) 경로"""
    d = x2 - x1
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(max(r1 * r1 - a * a, 0))
    ix = x1 + a
    big1 = 1 if a > 0 else 0
    big2 = 1 if (x2 - ix) > 0 else 0
    return (f'M{ix:.1f},{y - h:.1f} A{r1},{r1} 0 {big1} 0 {ix:.1f},{y + h:.1f} '
            f'A{r2},{r2} 0 {big2} 0 {ix:.1f},{y - h:.1f} Z')


def _cloud(x1, r1, x2, r2, y, cx, R):
    """전자 구름: 두 원의 합집합을 (cx, y)를 중심으로 짙어지는 방사형 그러데이션으로 칠한다."""
    gid = _gid('u22c')
    g = (f'<defs><radialGradient id="{gid}" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{y}" r="{R}">'
         f'<stop offset="0" stop-color="{CLOUD_HI}"/><stop offset="0.55" stop-color="{mix(CLOUD_HI, CLOUD_LO, 0.55)}"/>'
         f'<stop offset="1" stop-color="{CLOUD_LO}"/></radialGradient></defs>')
    return g + f'<path d="{_lens(x1, r1, x2, r2, y)}" fill="url(#{gid})" stroke="#9fb5e3" stroke-width="1"/>'


def fig_cloud():
    """수소 분자와 염화 수소의 전자 분포(전자 구름)"""
    y = 62
    b = _cloud(132, 32, 188, 32, y, 160, 62)
    b += T(132, y + 5, 'H', 14, INK, weight=700) + T(188, y + 5, 'H', 14, INK, weight=700)
    b += T(160, 126, '(가) 수소 분자(' + chs('H2', 11) + '): 전자가 고르게 퍼져 있다', 10.5, INK, weight=700)
    hx, cx = 420, 484
    b += _cloud(hx, 26, cx, 40, y, cx + 4, 72)
    b += T(hx, y + 5, 'H', 14, INK, weight=700) + T(cx, y + 5, 'Cl', 14, '#fff', weight=700)
    b += dtext(hx - 8, y - 32, '+', 14) + dtext(cx + 4, y - 46, '−', 14)
    b += T(452, 126, '(나) 염화 수소(' + chs('HCl', 11) + '): 염소 쪽에 전자가 몰려 있다', 10.5, INK, weight=700)
    # 읽는 법
    gid = _gid('u22c')
    b += (f'<defs><linearGradient id="{gid}"><stop offset="0" stop-color="{CLOUD_LO}"/>'
          f'<stop offset="1" stop-color="{CLOUD_HI}"/></linearGradient></defs>')
    b += rect(268, 14, 70, 9, f'url(#{gid})', '#9fb5e3', 0, 1)
    b += T(264, 22, '전자가 적다', 9, MUTED, 'end') + T(342, 22, '많다', 9, MUTED, 'start')
    return svg(640, 134, b)


def fig_bond_spectrum():
    """전기 음성도 차이에 따른 결합의 종류: 무극성 공유 결합 → 극성 공유 결합 → 이온 결합"""
    y = 54
    b = ''
    # (가) Cl–Cl
    b += _diatomic(88, 26, 'Cl', 132, 26, 'Cl', y, 110, 13)
    b += T(110, 104, '3.0 − 3.0 = 0', 10.5, BLUE, weight=700)
    b += T(110, 122, '무극성 공유 결합', 11.5, INK, weight=700) + T(110, 138, '전자쌍이 가운데', 10, MUTED)
    # (나) H–Cl
    b += _diatomic(294, 18, 'H', 342, 28, 'Cl', y, 329, 13, dx2=5)
    b += dtext(292, y - 26, '+', 12) + dtext(346, y - 36, '−', 12)
    b += T(320, 104, '3.0 − 2.1 = 0.9', 10.5, BLUE, weight=700)
    b += T(320, 122, '극성 공유 결합', 11.5, INK, weight=700) + T(320, 138, '전자쌍이 Cl 쪽으로 치우침', 10, MUTED)
    # (다) Na+ Cl−
    b += ion(502, y, 20, '+', chs('Na+', 12), 12) + ion(556, y, 28, '−', chs('Cl-', 12), 12)
    b += pair(536, y, 5, 2.6, (E_COL, ORANGE))
    b += T(530, 104, '3.0 − 0.9 = 2.1', 10.5, BLUE, weight=700)
    b += T(530, 122, '이온 결합', 11.5, INK, weight=700) + T(530, 138, '전자가 Cl로 완전히 옮겨 감', 10, MUTED)
    # 아래 띠
    gid = _gid('u22c')
    b += (f'<defs><linearGradient id="{gid}"><stop offset="0" stop-color="#eef0f4"/>'
          f'<stop offset="1" stop-color="#5b6578"/></linearGradient></defs>')
    b += rect(40, 152, 552, 8, f'url(#{gid})', 'none', 0, 0) + poly([(604, 156), (590, 149), (590, 163)], '#5b6578')
    b += T(40, 178, '전기 음성도 차이 작다', 10, MUTED, 'start') + T(604, 178, '크다', 10, MUTED, 'end')
    b += T(322, 178, '전기 음성도 차이가 클수록 결합의 극성이 커진다', 10.5, INK, weight=700)
    b += T(626, y - 30, '파란 식: 전기 음성도 차이', 9.5, MUTED, 'end')
    return svg(640, 186, b)


# ── 4. 쌍극자 모멘트 ───────────────────────────────────────
def fig_dipole():
    """쌍극자 모멘트 화살표: 염화 수소에서 나타내는 법, 결합에 따른 크기 비교"""
    b = ''
    y = 100
    hx, cx = 150, 206
    b += ball(hx, y, 20, 'H', size=14) + ball(cx, y, 30, 'Cl', size=15)
    b += dtext(hx - 2, y - 30, '+', 14) + dtext(cx + 2, y - 40, '−', 14)
    b += dipole_arrow(hx - 10, 40, cx + 26, DIP, 2.6, 12)
    b += line(hx - 4, 32, hx - 20, 20, GRAY, 1) + T(hx - 22, 20, '꼬리의 + 표시: ' + dl('+', 10) + ' 쪽', 10, INK, 'end')
    b += line(cx + 28, 36, cx + 38, 22, GRAY, 1) + T(cx + 40, 20, '화살촉: ' + dl('−', 10) + ' 쪽', 10, INK, 'start')
    b += T(cx + 40, 34, '(전기 음성도가 큰 원자)', 9.5, MUTED, 'start')
    b += T(176, 152, '(가) 염화 수소의 쌍극자 모멘트', 10.5, INK, weight=700)
    # (나) 크기 비교
    b += line(356, 18, 356, 158, '#d5dae3', 1.2)
    rows = [('HF', 1.9, 1.82), ('HCl', 0.9, 1.08), (None, 0, 0)]
    x0 = 430
    for i, (f, dEN, mu) in enumerate(rows):
        yy = 42 + 36 * i
        if f:
            b += T(x0 - 16, yy + 5, chs(f, 13), 13, INK, 'end', 700)
            b += dipole_arrow(x0, yy, x0 + mu * 70, DIP, 2.4, 10)
            b += T(x0 + mu * 70 + 10, yy + 4, f'차이 {dEN}', 10, BLUE, 'start', 700)
        else:
            b += T(x0 - 16, yy + 5, chs('H2', 13), 13, INK, 'end', 700)
            b += T(x0, yy + 4, '화살표 없음(쌍극자 모멘트 0)', 10, MUTED, 'start')
            b += T(x0 + 160, yy + 4, '차이 0', 10, BLUE, 'start', 700)
    b += T(498, 152, '(나) 극성이 클수록 화살표를 길게 그린다', 10.5, INK, weight=700)
    return svg(640, 160, b)


def _dmol(cx, cy, ang, rx=13, ry=7.5, size=8.5):
    """쌍극자 분자 기호: 타원의 한쪽은 δ+(연빨강), 다른 쪽은 δ−(연파랑). ang = 0이면 δ+가 왼쪽.
    타원만 돌리고 부호 글자는 똑바로 세워 둔다."""
    b = (f'<path d="M{cx},{cy - ry} A{rx},{ry} 0 0 0 {cx},{cy + ry} Z" fill="{CATION[0]}"/>'
         f'<path d="M{cx},{cy - ry} A{rx},{ry} 0 0 1 {cx},{cy + ry} Z" fill="{ANION[0]}"/>'
         f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="#8a94a6" stroke-width="1"/>')
    out = f'<g transform="rotate({ang:.0f} {cx} {cy})">{b}</g>'
    a = math.radians(ang)
    for sgn, k, col in (('+', -1, RED), ('−', 1, BLUE)):
        px, py = cx + k * rx * 0.5 * math.cos(a), cy + k * rx * 0.5 * math.sin(a)
        out += T(px, py + size * 0.36, sgn, size, col, weight=700)
    return out


def _plates(x1, x2, y1, y2, lab1, lab2, c1, c2):
    b = rect(x1 - 8, y1, 8, y2 - y1, mix(c1, '#ffffff', 0.55), c1, 1, 1.2)
    b += rect(x2, y1, 8, y2 - y1, mix(c2, '#ffffff', 0.55), c2, 1, 1.2)
    b += T(x1 - 4, y1 - 6, lab1, 13, c1, weight=700) + T(x2 + 4, y1 - 6, lab2, 13, c2, weight=700)
    return b


def fig_field():
    """전기장 속에서 염화 수소 분자의 배열"""
    rnd = random.Random(5)
    b = rect(26, 22, 268, 108, '#fbfcfe', '#c9ced8', 8, 1.2)
    for r_ in range(3):
        for c_ in range(6):
            x = 52 + c_ * 43 + rnd.uniform(-6, 6)
            y = 44 + r_ * 32 + rnd.uniform(-5, 5)
            b += _dmol(x, y, rnd.uniform(0, 360))
    b += T(160, 152, '(가) 전기장이 없을 때: 제멋대로 놓여 있다', 10.5, INK, weight=700)
    b += _plates(360, 600, 22, 130, '+', '−', RED, BLUE)
    for r_ in range(3):
        for c_ in range(6):
            x = 392 + c_ * 38 + rnd.uniform(-3, 3)
            y = 44 + r_ * 32 + rnd.uniform(-3, 3)
            b += _dmol(x, y, 180 + rnd.uniform(-10, 10))
    b += T(480, 152, '(나) 전기장 속: ' + dl('−', 10.5) + '는 (+)극, ' + dl('+', 10.5) + '는 (−)극 쪽을 향한다', 10.5, INK, weight=700)
    return svg(640, 160, b)


# ── 예제·문제 그림 ─────────────────────────────────────────
def _mini_table(marks, periods=(2, 3), w=34, h=28):
    """주기율표의 일부(1, 2, 13~18족). marks = {(족, 주기): 글자}"""
    cols = [1, 2, 13, 14, 15, 16, 17, 18]
    x0, y0 = 44, 20
    b = ''
    for i, grp in enumerate(cols):
        b += T(x0 + i * w + w / 2, y0 - 6, f'{grp}', 9.5, MUTED)
    b += T(x0 - 6, y0 - 6, '족', 9.5, MUTED, 'end')
    for j, per in enumerate(periods):
        b += T(x0 - 6, y0 + j * h + h / 2 + 4, f'{per}', 9.5, MUTED, 'end')
        for i, grp in enumerate(cols):
            b += rect(x0 + i * w, y0 + j * h, w, h, '#fff', '#9aa7c2', 0, 1)
            m = marks.get((grp, per))
            if m:
                b += T(x0 + i * w + w / 2, y0 + j * h + h / 2 + 5, m, 13, INK, weight=700)
    b += T(x0 - 26, y0 + len(periods) * h / 2 + 4, '주기', 9.5, MUTED, 'end')
    return svg(x0 + 8 * w + 4, y0 + len(periods) * h + 4, b)


def fig_ex_ptable():
    return _mini_table({(1, 2): 'A', (15, 2): 'B', (17, 2): 'C', (17, 3): 'D'}, w=30, h=26)


def fig_q_ptable():
    return _mini_table({(14, 2): 'W', (16, 2): 'X', (17, 2): 'Y', (17, 3): 'Z'}, w=30, h=26)


def fig_q_pairs():
    """문제: 이원자 분자 (가)~(다)에서 공유 전자쌍의 위치(점선 = 두 원자핵의 가운데)"""
    b = ''
    specs = [(126, 'A', 'A', 0, '(가)'), (336, 'A', 'B', 9, '(나)'), (546, 'B', 'C', -9, '(다)')]
    y = 40
    for cx, e1, e2, shift, lab in specs:
        x1, x2 = cx - 22, cx + 22
        b += circle(x1, y, 24, '#eef0f4', 'none', 0) + circle(x2, y, 24, '#eef0f4', 'none', 0)
        b += circle(x1, y, 24, 'none', '#8a94a6', 1.2) + circle(x2, y, 24, 'none', '#8a94a6', 1.2)
        b += line(cx, y - 32, cx, y + 32, MUTED, 1.1, '4 3')
        b += T(x1 - 4, y + 5, e1, 13, INK, weight=700) + T(x2 + 4, y + 5, e2, 13, INK, weight=700)
        b += pair(cx + shift, y)
        b += T(cx - 58, y + 5, lab, 11, INK, 'end', 700)
    b += pair(196, 92, 4, 2.4, vertical=False) + T(206, 96, '공유 전자쌍,', 9.5, MUTED, 'start')
    b += line(276, 92, 296, 92, MUTED, 1.1, '4 3') + T(300, 96, '두 원자핵의 가운데', 9.5, MUTED, 'start')
    return svg(640, 102, b)


def _hf(cx, cy, ang, s=1.0):
    """문제용 HF 분자(H = 작은 흰 공, F = 큰 연두 공). ang = 0이면 H가 왼쪽"""
    a = math.radians(ang)
    d = 6 * s
    hx, hy = cx - d * math.cos(a), cy - d * math.sin(a)
    fx, fy = cx + d * math.cos(a), cy + d * math.sin(a)
    return (circle(fx, fy, 9 * s, '#c5e6a5', '#6a9c40', 1) + circle(hx, hy, 6 * s, '#f4f5f8', '#9aa3b5', 1))


def fig_q_field():
    """문제: 전기장이 없을 때(가)와 전기장 속(나)에서 분자 X의 배열"""
    rnd = random.Random(11)
    b = rect(4, 18, 124, 92, '#fbfcfe', '#c9ced8', 6, 1.2)
    for r_ in range(3):
        for c_ in range(3):
            b += _hf(28 + c_ * 38 + rnd.uniform(-4, 4), 38 + r_ * 27 + rnd.uniform(-3, 3), rnd.uniform(0, 360))
    b += T(66, 128, '(가)', 11, INK, weight=700)
    b += _plates(160, 280, 18, 110, 'A', 'B', MUTED, MUTED)
    for r_ in range(3):
        for c_ in range(3):
            b += _hf(184 + c_ * 38 + rnd.uniform(-2, 2), 36 + r_ * 28 + rnd.uniform(-2, 2), 180 + rnd.uniform(-8, 8))
    b += T(220, 128, '(나)', 11, INK, weight=700)
    b += _hf(254, 128, 0, 0.8) + T(266, 132, 'H–F', 9.5, MUTED, 'start')
    return svg(300, 134, b)
