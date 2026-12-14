"""Ⅱ-3 루이스 전자점식과 분자의 구조: 그림

색 약속: 공유 전자쌍 = 짙은 파랑 점(E_COL, Ⅱ-1·Ⅱ-2와 같다), 비공유 전자쌍 = 주황 점.
구조식의 결합선 = 검정. 원자 공 모형은 CPK 색(draw.ATOM).
전자쌍이 차지하는 자리(풍선 모형) = 연파랑 풍선, 그중 비공유 전자쌍의 자리 = 연주황 풍선.
결합각 = 보라 호와 글자.
"""
import math

from draw import *  # noqa: F401,F403
from draw import proj
from units.fig_u2_1 import E_COL, INNER_E, shell_atom

LP = ORANGE
LP_FILL = '#fbe0c2'
DOM_FILL = '#dce7fb'
DOM_LINE = '#8fb0e6'
ANG = PURPLE
RAD = {'H': 0.2, 'Be': 0.3, 'B': 0.3, 'C': 0.3, 'N': 0.3, 'O': 0.3, 'F': 0.28, 'Cl': 0.36, 'S': 0.36, 'P': 0.34, 'X': 0.3}


# ── 루이스 전자점식 도구 ───────────────────────────────────
def _pair2(x, y, ang, gap=3.0, r=2.2, color=E_COL):
    """전자 두 개. ang = 두 점을 잇는 방향(도)"""
    a = math.radians(ang)
    dx, dy = gap * math.cos(a), gap * math.sin(a)
    return circle(x - dx, y - dy, r, color, 'none', 0) + circle(x + dx, y + dy, r, color, 'none', 0)


def _ell_r(sym, size, ang):
    """원소 기호 둘레의 타원 반지름(ang 방향). 점을 기호에서 이만큼 떨어뜨려 찍는다."""
    rx = size * 0.33 * len(sym) + 5
    ry = size * 0.5 + 3
    c, s_ = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    return 1 / math.sqrt((c / rx) ** 2 + (s_ / ry) ** 2)


def lewis(atoms, bonds=(), lone=(), singles=(), size=18, bond_col=E_COL, lone_col=LP, r=2.2, gap=3.0, sym_col=INK):
    """루이스 전자점식. atoms = [(기호, x, y)], bonds = [(i, j, 차수)], lone = [(i, 방향각)], singles = [(i, 방향각)]
    방향각: 0 = 오른쪽, 90 = 아래, 180 = 왼쪽, 270 = 위. 공유 전자쌍은 두 기호 사이 빈 곳의 가운데에
    결합과 수직으로 놓고, 2중·3중 결합이면 결합 방향으로 나란히 놓는다."""
    b = ''.join(T(x, y + size * 0.36, sym, size, sym_col, weight=700) for sym, x, y in atoms)
    for i, j, order in bonds:
        (s1, x1, y1), (s2, x2, y2) = atoms[i], atoms[j]
        ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
        ux, uy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        r1, r2 = _ell_r(s1, size, ang), _ell_r(s2, size, ang)
        L = math.hypot(x2 - x1, y2 - y1)
        mid = (r1 + L - r2) / 2
        mx, my = x1 + ux * mid, y1 + uy * mid
        sp = 2 * r + 3.6
        for k in range(order):
            off = (k - (order - 1) / 2) * sp
            b += _pair2(mx + ux * off, my + uy * off, ang + 90, gap, r, bond_col)
    for i, ang in lone:
        sym, x, y = atoms[i]
        R = _ell_r(sym, size, ang)
        b += _pair2(x + R * math.cos(math.radians(ang)), y + R * math.sin(math.radians(ang)), ang + 90, gap, r, lone_col)
    for i, ang in singles:
        sym, x, y = atoms[i]
        R = _ell_r(sym, size, ang)
        b += circle(x + R * math.cos(math.radians(ang)), y + R * math.sin(math.radians(ang)), r, lone_col, 'none', 0)
    return b


def struct(atoms, bonds, lone=(), size=18, lone_col=LP, r=2.2, gap=3.0):
    """구조식: 공유 전자쌍 1개를 결합선 하나로 나타낸다. lone이 있으면 비공유 전자쌍도 점으로 찍는다."""
    b = ''
    for i, j, order in bonds:
        (s1, x1, y1), (s2, x2, y2) = atoms[i], atoms[j]
        ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
        ux, uy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        px, py = -uy, ux
        r1, r2 = _ell_r(s1, size, ang) - 1, _ell_r(s2, size, ang) - 1
        offs = {1: [0], 2: [-3.2, 3.2], 3: [-4.6, 0, 4.6]}[order]
        for o in offs:
            b += line(x1 + ux * r1 + px * o, y1 + uy * r1 + py * o, x2 - ux * r2 + px * o, y2 - uy * r2 + py * o, INK, 1.8)
    b += ''.join(T(x, y + size * 0.36, sym, size, INK, weight=700) for sym, x, y in atoms)
    for i, ang in lone:
        sym, x, y = atoms[i]
        R = _ell_r(sym, size, ang)
        b += _pair2(x + R * math.cos(math.radians(ang)), y + R * math.sin(math.radians(ang)), ang + 90, gap, r, lone_col)
    return b


# 원자의 루이스 전자점식: 4개까지는 오른쪽·왼쪽·위·아래에 하나씩, 5개부터 위·오른쪽·아래·왼쪽 차례로 짝을 짓는다
_SIDE = {'right': 0, 'bottom': 90, 'left': 180, 'top': 270}


def lewis_atom(x, y, sym, n, size=18, color=E_COL, r=2.1):
    if n == 2 and sym == 'He':
        return lewis([(sym, x, y)], lone=[(0, 0)], size=size, lone_col=color, r=r)
    first = ['right', 'left', 'top', 'bottom'][:min(n, 4)]
    pairs = ['top', 'right', 'bottom', 'left'][:max(n - 4, 0)]
    lone = [(0, _SIDE[s]) for s in pairs]
    singles = [(0, _SIDE[s]) for s in first if s not in pairs]
    return lewis([(sym, x, y)], lone=lone, singles=singles, size=size, lone_col=color, r=r)


def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 10, 148, 56, '#fff', color, 9, 2)
                + T(x + 74, 34, title, 12.5, color, weight=700) + T(x + 74, 53, subt, 10, MUTED))
    b = node_(2, '① 루이스 전자점식', '원자가 전자를 점으로', INK)
    b += node_(168, '② 분자의 전자점식', '공유·비공유 전자쌍', BLUE)
    b += node_(334, '③ 전자쌍 반발 이론', '전자쌍은 멀리 떨어진다', ORANGE)
    b += node_(500, '④ 분자의 구조', '모양·결합각·모형', PURPLE)
    for x in (150, 316, 482):
        b += arrow(x + 1, 38, x + 17, 38, MUTED, 1.6, 6)
    b += line(4, 76, 646, 76, INK, 1.2)
    b += T(325, 93, '중심 원자의 전자쌍 수와 비공유 전자쌍 수를 알면 분자의 모양을 예상할 수 있다', 10.5, INK, weight=700)
    return svg(650, 100, b)


# ── 1. 원자의 루이스 전자점식 ─────────────────────────────────
_ATOMS = [('H', 1, 1, 1), ('He', 18, 1, 2), ('Li', 1, 2, 1), ('Be', 2, 2, 2), ('B', 13, 2, 3), ('C', 14, 2, 4),
          ('N', 15, 2, 5), ('O', 16, 2, 6), ('F', 17, 2, 7), ('Ne', 18, 2, 8), ('Na', 1, 3, 1), ('Mg', 2, 3, 2),
          ('Al', 13, 3, 3), ('Si', 14, 3, 4), ('P', 15, 3, 5), ('S', 16, 3, 6), ('Cl', 17, 3, 7), ('Ar', 18, 3, 8)]


def fig_lewis_atoms():
    """1~3주기 원소 원자의 루이스 전자점식"""
    cols = [1, 2, 13, 14, 15, 16, 17, 18]
    w, h, x0, y0 = 66, 52, 100, 26
    b = ''
    for i, g in enumerate(cols):
        b += T(x0 + i * w + w / 2, y0 - 8, f'{g}족', 10, MUTED)
    for per in (1, 2, 3):
        b += T(x0 - 10, y0 + (per - 1) * h + h / 2 + 4, f'{per}주기', 10, MUTED, 'end')
    for sym, g, per, n in _ATOMS:
        i = cols.index(g)
        x, y = x0 + i * w, y0 + (per - 1) * h
        fill = '#f1f2f5' if g == 18 else '#ffffff'
        b += rect(x + 2, y + 2, w - 4, h - 4, fill, '#c9d2e3', 4, 1)
        b += lewis_atom(x + w / 2, y + h / 2, sym, n, 17)
    yb = y0 + 3 * h + 6
    b += rect(x0 + 2, yb, 8 * w - 4, 24, '#eef3fc', 'none', 4, 0)
    b += T(x0 - 10, yb + 16, '원자가 전자 수', 10, BLUE, 'end', 700)
    for i, v in enumerate([1, 2, 3, 4, 5, 6, 7, 0]):
        b += T(x0 + i * w + w / 2, yb + 17, str(v), 12, BLUE, weight=700)
    return svg(650, yb + 30, b)


def fig_valence():
    """전자 껍질 모형에서 루이스 전자점식으로: 가장 바깥 껍질의 전자만 점으로 나타낸다"""
    b = ''
    y = 58
    b += shell_atom(90, y, 8, [2, 6])
    b += arrow(126, y, 160, y, MUTED, 1.6, 7)
    b += lewis_atom(196, y, 'O', 6, 22)
    # 전자쌍·홀전자 이름표
    b += line(201, y - 17, 226, y - 32, MUTED, 0.9) + T(230, y - 30, '전자쌍', 10, MUTED, 'start')
    b += line(199, y + 17, 226, y + 32, MUTED, 0.9) + T(230, y + 36, '홀전자', 10, MUTED, 'start')
    b += T(140, 122, '산소(O): 전자 배치 2, 6 → 원자가 전자 6개', 10.5, INK, weight=700)
    b += line(325, 14, 325, 130, '#d5dae3', 1.2)
    b += shell_atom(420, y, 17, [2, 8, 7])
    b += arrow(466, y, 500, y, MUTED, 1.6, 7)
    b += lewis_atom(536, y, 'Cl', 7, 22)
    b += T(480, 122, '염소(Cl): 전자 배치 2, 8, 7 → 원자가 전자 7개', 10.5, INK, weight=700)
    b += circle(196, 146, 2.6, INNER_E, 'none', 0) + T(204, 150, '안쪽 껍질의 전자', 10, MUTED, 'start')
    b += circle(320, 146, 2.6, E_COL, 'none', 0) + T(328, 150, '가장 바깥 껍질의 전자(원자가 전자) = 점', 10, E_COL, 'start', 700)
    return svg(640, 158, b)


def fig_ex_shells():
    """예제: 원자 A~C의 전자 껍질 모형"""
    b = ''
    for x, z, sh, name in ((48, 7, [2, 5], 'A'), (150, 14, [2, 8, 4], 'B'), (252, 16, [2, 8, 6], 'C')):
        b += shell_atom(x, 46, z, sh) + T(x, 104, name, 11.5, INK, weight=700)
    return svg(300, 110, b)


# ── 2. 분자의 루이스 전자점식 ─────────────────────────────────
def _legend_pairs(x, y):
    b = _pair2(x, y - 4, 90, 3, 2.2, E_COL) + T(x + 9, y, '공유 전자쌍', 10, E_COL, 'start', 700)
    b += _pair2(x + 96, y - 4, 90, 3, 2.2, LP) + T(x + 105, y, '비공유 전자쌍', 10, LP, 'start', 700)
    return b


def fig_lewis_molecules():
    """물, 암모니아, 메테인의 루이스 전자점식과 전자쌍 수"""
    b = ''
    y = 64
    # H2O
    cx = 110
    b += lewis([('O', cx, y), ('H', cx - 40, y), ('H', cx + 40, y)], [(0, 1, 1), (0, 2, 1)], [(0, 270), (0, 90)])
    # NH3
    cx = 320
    b += lewis([('N', cx, y), ('H', cx - 40, y), ('H', cx + 40, y), ('H', cx, y + 40)],
               [(0, 1, 1), (0, 2, 1), (0, 3, 1)], [(0, 270)])
    # CH4
    cx = 530
    b += lewis([('C', cx, y), ('H', cx - 40, y), ('H', cx + 40, y), ('H', cx, y - 40), ('H', cx, y + 40)],
               [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1)])
    for cx, name, f, s, l in ((110, '물', 'H2O', 2, 2), (320, '암모니아', 'NH3', 3, 1), (530, '메테인', 'CH4', 4, 0)):
        b += T(cx, 128, name + '(' + chs(f, 11) + ')', 11, INK, weight=700)
        b += T(cx, 146, f'공유 전자쌍 {s}개', 10, E_COL, weight=700) + T(cx, 161, f'중심 원자의 비공유 전자쌍 {l}개', 10, LP, weight=700)
    b += _legend_pairs(250, 14)
    return svg(640, 168, b)


def fig_multiple():
    """2중 결합(산소)과 3중 결합(질소): 루이스 전자점식과 구조식"""
    b = ''
    y = 46
    b += lewis([('O', 80, y), ('O', 136, y)], [(0, 1, 2)], [(0, 270), (0, 90), (1, 270), (1, 90)])
    b += T(108, 98, '루이스 전자점식', 10, MUTED)
    b += struct([('O', 214, y), ('O', 262, y)], [(0, 1, 2)])
    b += T(238, 98, '구조식', 10, MUTED)
    b += T(170, 122, '(가) 산소(' + chs('O2', 11) + '): 2중 결합', 10.5, INK, weight=700)
    b += line(320, 18, 320, 128, '#d5dae3', 1.2)
    b += lewis([('N', 392, y), ('N', 454, y)], [(0, 1, 3)], [(0, 180), (1, 0)])
    b += T(423, 98, '루이스 전자점식', 10, MUTED)
    b += struct([('N', 534, y), ('N', 584, y)], [(0, 1, 3)])
    b += T(559, 98, '구조식', 10, MUTED)
    b += T(480, 122, '(나) 질소(' + chs('N2', 11) + '): 3중 결합', 10.5, INK, weight=700)
    return svg(640, 130, b)


def fig_co2_steps():
    """이산화 탄소의 루이스 전자점식 그리기"""
    b = ''
    y = 58
    # ① 원자가 전자 수
    b += T(80, 20, '① 원자가 전자 세기', 10.5, INK, weight=700)
    b += T(80, y - 6, 'C 4개 + O 6개 × 2', 11, INK) + T(80, y + 14, '= 16개(8쌍)', 11, BLUE, weight=700)
    # ② 뼈대
    b += T(240, 20, '② 뼈대에 공유 전자쌍', 10.5, INK, weight=700)
    b += lewis([('C', 240, y), ('O', 202, y), ('O', 278, y)], [(0, 1, 1), (0, 2, 1)], size=16)
    b += T(240, y + 34, '2쌍 사용, 6쌍 남음', 10, MUTED)
    # ③ 바깥 원자부터 옥텟
    b += T(410, 20, '③ 남은 전자쌍을 O에', 10.5, INK, weight=700)
    b += lewis([('C', 410, y), ('O', 372, y), ('O', 448, y)], [(0, 1, 1), (0, 2, 1)],
               [(1, 270), (1, 90), (1, 180), (2, 270), (2, 90), (2, 0)], size=16)
    b += T(410, y + 34, 'C 둘레에는 4개뿐(부족)', 10, RED, weight=700)
    # ④ 다중 결합
    b += T(570, 20, '④ 비공유 전자쌍을 결합으로', 10.5, INK, weight=700)
    b += lewis([('C', 570, y), ('O', 528, y), ('O', 612, y)], [(0, 1, 2), (0, 2, 2)],
               [(1, 270), (1, 90), (2, 270), (2, 90)], size=16)
    b += T(570, y + 34, '모든 원자가 옥텟', 10, GREEN, weight=700)
    for x in (150, 324, 490):
        b += arrow(x - 8, y, x + 8, y, MUTED, 1.6, 7)
    return svg(640, y + 44, b)


def fig_exceptions():
    """옥텟 규칙을 따르지 않는 중심 원자: 플루오린화 베릴륨과 플루오린화 붕소"""
    b = ''
    y = 56
    b += lewis([('Be', 150, y), ('F', 96, y), ('F', 204, y)], [(0, 1, 1), (0, 2, 1)],
               [(1, 270), (1, 90), (1, 180), (2, 270), (2, 90), (2, 0)])
    b += circle(150, y, 25, 'none', RED, 1.2, '3 3')
    b += T(150, 108, '(가) ' + chs('BeF2', 11) + ': Be 둘레 전자 4개(2쌍)', 10.5, INK, weight=700)
    cx = 470
    b += lewis([('B', cx, y), ('F', cx - 54, y), ('F', cx + 54, y), ('F', cx, y + 42)], [(0, 1, 1), (0, 2, 1), (0, 3, 1)],
               [(1, 270), (1, 90), (1, 180), (2, 270), (2, 90), (2, 0), (3, 180), (3, 0), (3, 90)])
    b += circle(cx, y + 4, 27, 'none', RED, 1.2, '3 3')
    b += T(cx, 134, '(나) ' + chs('BF3', 11) + ': B 둘레 전자 6개(3쌍)', 10.5, INK, weight=700)
    b += T(150, 126, 'Be의 원자가 전자 2개', 10, MUTED) + T(cx, 152, 'B의 원자가 전자 3개', 10, MUTED)
    return svg(640, 158, b)


# ── 3. 전자쌍 반발 이론과 분자 구조 (입체 그림) ──────────────────
def _unit(v):
    L = math.sqrt(sum(c * c for c in v))
    return tuple(c / L for c in v)


def dirs(kind, start=90):
    """전자쌍(또는 결합) 방향 단위 벡터. (x 오른쪽, y 위, z 보는 사람 쪽)"""
    if kind == 2:
        return [(-1, 0, 0), (1, 0, 0)]
    if kind == 3:
        return [(math.cos(math.radians(a)), math.sin(math.radians(a)), 0) for a in (90, 210, 330)]
    if kind == 4:
        r = math.sqrt(8) / 3
        return [(0, 1, 0)] + [(r * math.cos(math.radians(start + 120 * k)), -1 / 3, r * math.sin(math.radians(start + 120 * k)))
                              for k in range(3)]
    raise KeyError(kind)


def _lobe(cx, cy, v, s, yaw, pitch, fill, stroke, dots=None, L=1.0):
    """전자쌍 풍선: 중심에서 v 방향으로 뻗은 타원. dots가 있으면 끝 쪽에 전자 두 개를 찍는다."""
    x, y, z = proj(tuple(c * 0.5 * L for c in v), yaw, pitch)
    px, py = cx + s * x, cy - s * y
    l2 = math.hypot(x, y) / (0.5 * L)
    ang = math.degrees(math.atan2(-y, x))
    rx = s * L * (0.16 + 0.36 * l2)
    ry = s * L * 0.25
    b = (f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" transform="rotate({ang:.1f} {px:.1f} {py:.1f})" '
         f'fill="{fill}" fill-opacity="0.88" stroke="{stroke}" stroke-width="1.1"/>')
    if dots:
        ex, ey = cx + s * x * 1.35, cy - s * y * 1.35
        b += _pair2(ex, ey, ang + 90, 3.2, 2.3, dots)
    return z, b


def vsepr(cx, cy, s, center, ligs, lones=(), yaw=20, pitch=15, orders=None, lobe_col=(LP_FILL, LP), w=None, show_e=True):
    """분자 입체 그림. ligs = [(원소, 방향 벡터)], lones = 비공유 전자쌍 방향 벡터들.
    결합 막대를 먼저 그리고, 원자 공과 비공유 전자쌍 풍선은 먼 것부터 그린다."""
    w = w or max(2.4, s * 0.075)
    P = []
    for el, v in ligs:
        x, y, z = proj(v, yaw, pitch)
        P.append((el, cx + s * x, cy - s * y, z))
    out = ''
    orders = orders or [1] * len(ligs)
    for (el, x, y, z), o in zip(P, orders):
        out += bond(cx, cy, x, y, o, w)
    back, front = [], []
    for el, x, y, z in P:
        r = round(RAD.get(el, 0.3) * s, 1)
        (front if z >= 0 else back).append((z, ball(x, y, r, el, label=r >= 7, size=round(r * 0.85, 1))))
    for v in lones:
        back.append(_lobe(cx, cy, v, s, yaw, pitch, lobe_col[0], lobe_col[1], LP if show_e else None))
    rc = round(RAD.get(center, 0.3) * s, 1)
    out += ''.join(b for _, b in sorted(back, key=lambda t: t[0]))
    out += ball(cx, cy, rc, center, size=round(rc * 0.85, 1))
    out += ''.join(b for _, b in sorted(front, key=lambda t: t[0]))
    return out, P


def angle_arc(cx, cy, r, p1, p2, label, lx=None, ly=None, size=11):
    """화면 위 두 점 방향 사이의 호와 결합각 글자"""
    a1 = math.atan2(p1[1] - cy, p1[0] - cx)
    a2 = math.atan2(p2[1] - cy, p2[0] - cx)
    d = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi
    if abs(abs(d) - math.pi) < 0.06 and math.sin(a1 + d / 2) > 0:
        d = -d          # 일직선이면 위쪽 호를 그린다
    x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
    x2, y2 = cx + r * math.cos(a1 + d), cy + r * math.sin(a1 + d)
    sweep = 1 if d > 0 else 0
    b = f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 0 {sweep} {x2:.1f},{y2:.1f}" fill="none" stroke="{ANG}" stroke-width="1.6"/>'
    am = a1 + d / 2
    if lx is None:
        lx, ly = cx + (r + 16) * math.cos(am), cy + (r + 16) * math.sin(am) + 4
    return b + T(lx, ly, label, size, ANG, weight=700)


def fig_domains():
    """전자쌍 반발 이론: 전자쌍 2개, 3개, 4개가 가장 멀리 떨어진 배치(풍선 모형)"""
    b = ''
    y = 80
    specs = [(110, 2, '전자쌍 2개: 직선형', '180°'), (320, 3, '전자쌍 3개: 평면 삼각형', '120°'),
             (530, 4, '전자쌍 4개: 사면체', '109.5°')]
    for cx, n, name, ang in specs:
        yaw, pitch = (0, 0) if n < 4 else (18, 22)
        items = []
        for v in dirs(n, 100):
            items.append(_lobe(cx, y, v, 62, yaw, pitch, DOM_FILL, DOM_LINE))
        b += ''.join(t for _, t in sorted(items, key=lambda t: t[0]))
        b += circle(cx, y, 6, '#c9ced8', '#8a94a6', 1)
        b += T(cx, 160, name, 11, INK, weight=700) + T(cx, 176, '전자쌍 사이의 각 ' + ang, 10.5, ANG, weight=700)
    return svg(640, 184, b)


def fig_shapes_basic():
    """비공유 전자쌍이 없는 분자: 직선형, 평면 삼각형, 사면체"""
    b = ''
    y = 80
    s = 52
    m, P = vsepr(110, y, s, 'Be', [('F', v) for v in dirs(2)], yaw=0, pitch=0)
    b += m + angle_arc(110, y, 22, (P[0][1], P[0][2]), (P[1][1], P[1][2]), '180°')
    m, P = vsepr(320, y + 6, s, 'B', [('F', v) for v in dirs(3)], yaw=0, pitch=0)
    b += m + angle_arc(320, y + 6, 22, (P[1][1], P[1][2]), (P[2][1], P[2][2]), '120°')
    m, P = vsepr(530, y + 4, s, 'C', [('H', v) for v in dirs(4, 100)], yaw=0, pitch=14)
    b += m + angle_arc(530, y + 4, 22, (P[0][1], P[0][2]), (P[3][1], P[3][2]), '109.5°')
    for cx, f, name in ((110, 'BeF2', '직선형'), (320, 'BF3', '평면 삼각형'), (530, 'CH4', '정사면체')):
        b += T(cx, 160, chs(f, 12) + ': ' + name, 11.5, INK, weight=700)
    b += T(110, 178, '전자쌍 2개(공유 2)', 10, MUTED) + T(320, 178, '전자쌍 3개(공유 3)', 10, MUTED) + T(530, 178, '전자쌍 4개(공유 4)', 10, MUTED)
    return svg(640, 186, b)


def _water_vectors():
    h = math.radians(104.5 / 2)
    hs = [(-math.sin(h), -math.cos(h), 0), (math.sin(h), -math.cos(h), 0)]
    lp = [_unit((0, 0.58, 0.81)), _unit((0, 0.58, -0.81))]
    return hs, lp


def _nh3_vectors(start=90):
    hgt = 0.38
    r = math.sqrt(1 - hgt * hgt)
    hs = [(r * math.cos(math.radians(start + 120 * k)), -hgt, r * math.sin(math.radians(start + 120 * k))) for k in range(3)]
    return hs, [(0, 1, 0)]


def fig_lone_shapes():
    """전자쌍 4개인 분자: 메테인, 암모니아, 물. 비공유 전자쌍이 많을수록 결합각이 작다."""
    b = ''
    y = 90
    s = 56
    m, P = vsepr(110, y, s, 'C', [('H', v) for v in dirs(4, 100)], yaw=0, pitch=14)
    b += m + angle_arc(110, y, 22, (P[0][1], P[0][2]), (P[3][1], P[3][2]), '109.5°')
    hs, lp = _nh3_vectors(100)
    m, P = vsepr(320, y, s, 'N', [('H', v) for v in hs], lp, yaw=0, pitch=14)
    b += m + angle_arc(320, y, 22, (P[0][1], P[0][2]), (P[2][1], P[2][2]), '107°', 352, y + 40)
    hs, lp = _water_vectors()
    m, P = vsepr(530, y, s, 'O', [('H', v) for v in hs], lp, yaw=45, pitch=10)
    b += m + angle_arc(530, y, 22, (P[0][1], P[0][2]), (P[1][1], P[1][2]), '104.5°', 530, y + 46)
    rows = [(110, 'CH4', '메테인', '정사면체', '공유 4, 비공유 0'), (320, 'NH3', '암모니아', '삼각뿔형', '공유 3, 비공유 1'),
            (530, 'H2O', '물', '굽은 형', '공유 2, 비공유 2')]
    for cx, f, name, shape, cnt in rows:
        b += T(cx, 172, name + '(' + chs(f, 11) + '): ' + shape, 11.5, INK, weight=700)
        b += T(cx, 189, cnt, 10, MUTED)
    b += T(320, 16, '전자쌍 4개는 모두 사면체로 배치되지만, 원자만 보면 분자 모양이 다르다', 10.5, INK, weight=700)
    b += _lobe_legend(452, 202)
    return svg(640, 210, b)


def _lobe_legend(x, y):
    b = (f'<ellipse cx="{x}" cy="{y - 4}" rx="10" ry="6" fill="{LP_FILL}" stroke="{LP}" stroke-width="1"/>'
         + T(x + 16, y, '비공유 전자쌍이 차지하는 자리', 9.5, MUTED, 'start'))
    return b


def fig_multi_shapes():
    """다중 결합이 있는 분자: 이산화 탄소, 사이안화 수소, 폼알데하이드"""
    b = ''
    y = 70
    s = 50
    m, P = vsepr(110, y, s, 'C', [('O', v) for v in dirs(2)], yaw=0, pitch=0, orders=[2, 2])
    b += m + angle_arc(110, y, 20, (P[0][1], P[0][2]), (P[1][1], P[1][2]), '180°')
    m, P = vsepr(330, y, s, 'C', [('H', (-1, 0, 0)), ('N', (1, 0, 0))], yaw=0, pitch=0, orders=[1, 3])
    b += m + angle_arc(330, y, 20, (P[0][1], P[0][2]), (P[1][1], P[1][2]), '180°')
    v3 = [(0, 1, 0), (math.cos(math.radians(212)), math.sin(math.radians(212)), 0), (math.cos(math.radians(328)), math.sin(math.radians(328)), 0)]
    m, P = vsepr(540, y + 4, s, 'C', [('O', v3[0]), ('H', v3[1]), ('H', v3[2])], yaw=0, pitch=0, orders=[2, 1, 1])
    b += m + T(578, y - 26, '약 120°', 10.5, ANG, weight=700)
    b += angle_arc(540, y + 4, 18, (P[0][1], P[0][2]), (P[2][1], P[2][2]), '', 0, 0)
    rows = [(110, 'CO2', '이산화 탄소', '직선형', 'C=O 2개 → 전자쌍 2개처럼'),
            (330, 'HCN', '사이안화 수소', '직선형', 'C–H, C≡N → 전자쌍 2개처럼'),
            (540, 'HCHO', '폼알데하이드', '평면 삼각형', 'C=O, C–H 2개 → 3개처럼')]
    for cx, f, name, shape, note in rows:
        b += T(cx, 140, name + '(' + chs(f, 11) + '): ' + shape, 11, INK, weight=700)
        b += T(cx, 157, note, 10, MUTED)
    return svg(640, 164, b)


def fig_models():
    """같은 분자를 나타내는 두 가지 모형: 공 막대 모형과 공간 채움 모형"""
    b = ''
    b += model('CH4', 90, 70, 46, 'stick', pitch=25, yaw=15, start=70) + model('CH4', 230, 72, 40, 'fill', pitch=25, yaw=15, start=70)
    b += model('H2O', 420, 66, 50, 'stick') + model('H2O', 556, 68, 44, 'fill')
    for x in (90, 420):
        b += T(x, 132, '공 막대 모형', 10.5, INK, weight=700)
    for x in (230, 556):
        b += T(x, 132, '공간 채움 모형', 10.5, INK, weight=700)
    b += T(160, 152, '(가) 메테인(' + chs('CH4', 11) + ')', 11, INK, weight=700) + T(488, 152, '(나) 물(' + chs('H2O', 11) + ')', 11, INK, weight=700)
    b += line(325, 16, 325, 158, '#d5dae3', 1.2)
    return svg(640, 160, b)


# ── 문제 그림 ─────────────────────────────────────────────
def fig_ex_lewis():
    """예제: 가상의 원소 X~Z로 이루어진 분자 (가)~(다)의 루이스 전자점식"""
    b = ''
    y = 46
    b += lewis([('Y', 70, y), ('X', 30, y), ('X', 110, y)], [(0, 1, 1), (0, 2, 1)], [(0, 270), (0, 90)], size=17)
    b += T(70, 104, '(가)', 11, INK, weight=700)
    b += lewis([('Z', 230, y), ('Y', 180, y), ('Y', 280, y)], [(0, 1, 2), (0, 2, 2)], [(1, 270), (1, 90), (2, 270), (2, 90)], size=17)
    b += T(230, 104, '(나)', 11, INK, weight=700)
    b += lewis([('W', 380, y), ('X', 340, y), ('X', 420, y), ('X', 380, y + 38)], [(0, 1, 1), (0, 2, 1), (0, 3, 1)], [(0, 270)], size=17)
    b += T(380, 104 + 10, '(다)', 11, INK, weight=700)
    return svg(450, 120, b)


def fig_q_atoms():
    """문제: 2주기 원소 W~Z 원자의 루이스 전자점식"""
    b = ''
    for k, (sym, n) in enumerate((('W', 4), ('X', 5), ('Y', 6), ('Z', 7))):
        b += lewis_atom(28 + k * 56, 30, sym, n, 18)
    return svg(220, 58, b)


def fig_q_lewis():
    """문제: 분자 (가)~(다)의 루이스 전자점식(가상의 원소 A~D)"""
    b = ''
    y = 46
    sz = 16
    # (가) A–B–A, B에 비공유 전자쌍 2개
    b += lewis([('B', 70, y), ('A', 28, y), ('A', 112, y)], [(0, 1, 1), (0, 2, 1)],
               [(0, 270), (0, 90), (1, 270), (1, 180), (1, 90), (2, 270), (2, 0), (2, 90)], size=sz)
    b += T(70, 112, '(가)', 11, INK, weight=700)
    # (나) A–C≡D
    b += lewis([('C', 210, y), ('A', 170, y), ('D', 258, y)], [(0, 1, 1), (0, 2, 3)],
               [(1, 270), (1, 180), (1, 90), (2, 0)], size=sz)
    b += T(214, 112, '(나)', 11, INK, weight=700)
    # (다) D에 A 3개, D에 비공유 전자쌍 1개
    cx = 360
    b += lewis([('D', cx, y - 6), ('A', cx - 44, y - 6), ('A', cx + 44, y - 6), ('A', cx, y + 34)], [(0, 1, 1), (0, 2, 1), (0, 3, 1)],
               [(0, 270), (1, 270), (1, 180), (1, 90), (2, 270), (2, 0), (2, 90), (3, 180), (3, 0), (3, 90)], size=sz)
    b += T(cx, 112, '(다)', 11, INK, weight=700)
    return svg(420, 118, b)


def fig_sol_hcn():
    """풀이: 사이안화 수소의 루이스 전자점식"""
    return svg(120, 34, lewis([('C', 52, 16), ('H', 16, 16), ('N', 96, 16)], [(0, 1, 1), (0, 2, 3)], [(2, 0)], size=15))


def fig_sol_pcl3():
    """풀이: 삼염화 인의 루이스 전자점식"""
    cx, y = 70, 28
    return svg(140, 86, lewis([('P', cx, y), ('Cl', cx - 46, y), ('Cl', cx + 46, y), ('Cl', cx, y + 38)], [(0, 1, 1), (0, 2, 1), (0, 3, 1)],
                              [(0, 270), (1, 270), (1, 180), (1, 90), (2, 270), (2, 0), (2, 90), (3, 180), (3, 0), (3, 90)], size=15))


def fig_q_models():
    """문제: 세 분자의 공 막대 모형 (가)~(다)"""
    b = ''
    y = 58
    s = 40
    b += _plain_model(52, y, s, dirs(2), (0, 0)) + T(52, 112, '(가)', 11, INK, weight=700)
    b += _plain_model(164, y + 4, s, dirs(3), (0, 0)) + T(164, 112, '(나)', 11, INK, weight=700)
    hs, _ = _nh3_vectors(100)
    b += _plain_model(272, y - 6, s, hs, (0, 22)) + T(272, 112, '(다)', 11, INK, weight=700)
    return svg(320, 120, b)


def _plain_model(cx, cy, s, vecs, view):
    """원소를 밝히지 않은 공 막대 모형(중심 원자 = 짙은 회색, 주변 원자 = 흰 공)"""
    yaw, pitch = view
    P = []
    for v in vecs:
        x, y, z = proj(v, yaw, pitch)
        P.append((cx + s * x, cy - s * y, z))
    out = ''.join(bond(cx, cy, x, y, 1, 3) for x, y, z in P)
    items = [(0, circle(cx, cy, 11, '#6b7280', '#3f4652', 1.2))]
    for x, y, z in P:
        items.append((z, circle(x, y, 8, '#f4f5f8', '#9aa3b5', 1.2)))
    return out + ''.join(t for _, t in sorted(items, key=lambda t: t[0]))
