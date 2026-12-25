"""통합과학1 Ⅱ-2-02 화학 결합과 물질의 성질: 그림

색 약속(draw.py의 전자 껍질 모형): 원자가 전자 = 파랑 점, 안쪽 껍질 전자 = 회색 점, 옮겨 온 전자 = 주황 점,
공유 결합에서 상대 원자가 내놓은 전자 = 초록 점, 공유 전자쌍 = 노란 바탕. 양이온 = 연한 빨강, 음이온 = 연한 파랑.
이온 결합 = 주황 계열 띠, 공유 결합 = 초록 계열 띠.
"""
import math

from draw import *  # noqa: F401,F403
from draw import _gid

COV_BG, COV_LN, COV_TX = '#e3f4e8', '#7fbf95', '#1d6b3d'     # 공유 결합 띠
ION_BG, ION_LN, ION_TX = '#fdebd9', '#e3a466', '#a85a12'     # 이온 결합 띠
WATER, WATER_D = '#e0edfb', '#8fb4e3'
MELT, MELT_D = '#fde7cf', '#e0a868'
SUGAR, SUGAR_LN = '#f6efdc', '#b79a5b'
ELEC = '#4b5262'


def _plus(x, y, s='+', size=17):
    return T(x, y + size * 0.36, s, size, MUTED, weight=700)


# ── 들머리 ────────────────────────────────────────────────
def _crystal(cx, cy, n=(4, 3, 3), a=17.0, yaw=28, pitch=22, r_na=0.36, r_cl=0.60):
    """염화 나트륨 결정 모형. n = (가로, 세로, 깊이) 이온 수, a = 이웃한 이온 중심 사이의 거리(px).
    Na⁺ = 작은 연빨강 공, Cl⁻ = 큰 연파랑 공. 먼 이온부터 그린다."""
    g1, g2 = _gid(), _gid()
    defs = ''
    for gid, (fill, stroke) in ((g1, ('#f0a9a4', CATION[1])), (g2, ('#a9c4f3', ANION[1]))):
        defs += (f'<radialGradient id="{gid}" cx="0.4" cy="0.36" r="0.68" fx="0.32" fy="0.27">'
                 f'<stop offset="0" stop-color="#ffffff"/><stop offset="0.55" stop-color="{fill}"/>'
                 f'<stop offset="1" stop-color="{mix(fill, stroke, 0.35)}"/></radialGradient>')
    items = []
    for i in range(n[0]):
        for j in range(n[1]):
            for k in range(n[2]):
                x, y, z = proj((i - (n[0] - 1) / 2, j - (n[1] - 1) / 2, k - (n[2] - 1) / 2), yaw, pitch)
                items.append((z, cx + a * x, cy - a * y, (i + j + k) % 2))
    b = f'<defs>{defs}</defs>'
    for z, x, y, cl in sorted(items):
        r, gid, st = (r_cl * a, g2, ANION[1]) if cl else (r_na * a, g1, CATION[1])
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="url(#{gid})" stroke="{st}" stroke-width="0.8"/>'
    return b


def fig_three():
    """생존에 꼭 필요한 물, 산소, 소금과 결합의 종류"""
    W, w, g = 680, 211, 22
    xs = [1.5, 1.5 + w + g, 1.5 + 2 * (w + g)]
    b = ''
    cards = [('물', chs('H2O', 13), '몸무게의 절반이 넘는다'), ('산소', chs('O2', 13), '세포가 에너지를 얻는 데 쓴다'),
             ('소금(염화 나트륨)', chs('NaCl', 13), '신경과 근육이 일하는 데 필요하다')]
    for x, (name, f, why) in zip(xs, cards):
        b += rect(x + 1, 1, w - 2, 128, '#fff', '#c9d2e3', 8, 1.3)
        b += T(x + w / 2, 20, f'{name} <tspan fill="{MUTED}" font-weight="400">{f}</tspan>', 13, INK, weight=700)
        b += T(x + w / 2, 120, why, 11, MUTED)
    # 물 분자 세 개, 산소 분자 세 개, 소금 결정
    for dx, dy in ((-52, 58), (4, 81), (58, 54)):
        b += model('H2O', xs[0] + w / 2 + dx, dy, 26)
    for dx, dy in ((-54, 54), (2, 83), (58, 58)):
        b += model('O2', xs[1] + w / 2 + dx, dy, 25)
    b += _crystal(xs[2] + w / 2, 67, (5, 3, 3), 18)
    # 결합의 종류
    b += rect(xs[0] + 1, 137, 2 * w + g - 2, 29, COV_BG, COV_LN, 6, 1.2)
    b += T(xs[0] + w + g / 2, 156, '공유 결합: 원자들이 전자를 함께 가진다', 12.5, COV_TX, weight=700)
    b += rect(xs[2] + 1, 137, w - 2, 29, ION_BG, ION_LN, 6, 1.2)
    b += T(xs[2] + w / 2, 156, '이온 결합: 전자를 주고받는다', 12.5, ION_TX, weight=700)
    return svg(W, 168, b)


# ── 1. 원소들이 결합하는 까닭 ─────────────────────────────
def fig_noble():
    """비활성 기체의 전자 배치"""
    b = ''
    for x, el, n, name in ((110, 'He', 2, '헬륨(He)'), (330, 'Ne', 8, '네온(Ne)'), (560, 'Ar', 8, '아르곤(Ar)')):
        b += shell_atom(x, 56, el, ring=True)
        b += T(x, 128, name, 12.5, INK, weight=700)
        b += T(x, 145, f'가장 바깥 전자 껍질에 <tspan fill="{E_COL}" font-weight="700">{n}개</tspan>', 11, MUTED)
    return svg(680, 150, b)


def _hop(x1, y1, x2, y2, h, color, text):
    """전자 수 직선 위를 넘어가는 화살표. 양 끝에서 곧게 올라갔다가 내려온다. h = 솟는 높이"""
    top = min(y1, y2) - h
    b = path(f'M{x1:.1f},{y1:.1f} C{x1:.1f},{top - h / 3:.1f} {x2:.1f},{top - h / 3:.1f} {x2:.1f},{y2 - 7:.1f}', 'none', color, 2)
    b += arrow(x2, y2 - 9, x2, y2, color, 2, 9)
    return b + T((x1 + x2) / 2, top + 4, text, 11, color, weight=700, halo=True)


def fig_number_line():
    """3주기 원소의 전자 수 직선: 네온과 아르곤 가운데 어느 쪽이 가까운가"""
    step, x0, y = 73, 48, 132
    X = lambda n: x0 + (n - 10) * step
    b = rect(X(11) - 27, 4, 2 * step + 54, 218, '#fdf1f0', 'none', 10, 0)
    b += rect(X(16) - 27, 4, step + 54, 218, '#eef3fd', 'none', 10, 0)
    b += line(X(10), y, X(18), y, GRAY, 1.6)
    for n, el in zip(range(10, 19), ('Ne', 'Na', 'Mg', 'Al', 'Si', 'P', 'S', 'Cl', 'Ar')):
        x = X(n)
        if n in (10, 18):
            b += circle(x, y, 23, ATOM[el][0], ATOM[el][1], 2) + T(x, y + 6, el, 16, INK, weight=700)
        else:
            kind = METAL if n < 14 else METALLOID if n == 14 else NONMETAL
            b += circle(x, y, 17, kind, '#9aa7c2', 1.4) + T(x, y + 5, el, 14, INK, weight=700)
        b += T(x, y + 40, f'{n}개', 10.5, MUTED)
    for n, dx, h in ((11, 13, 20), (12, 1, 44), (13, -12, 68)):
        b += _hop(X(n), y - 19, X(10) + dx, y - (20 if abs(dx) > 6 else 24), h, RED, f'{n - 10}개')
    for n, dx, h in ((17, -13, 20), (16, 1, 44)):
        b += _hop(X(n), y - 19, X(18) + dx, y - (20 if abs(dx) > 6 else 24), h, BLUE, f'{18 - n}개')
    b += T(X(12), 22, '전자를 잃는 쪽이 쉽다', 12, RED, weight=700) + T(X(16.5), 22, '전자를 얻는 쪽이 쉽다', 12, BLUE, weight=700)
    for n, f, c in ((11, 'Na+', RED), (12, 'Mg^2+', RED), (13, 'Al^3+', RED), (16, 'S^2-', BLUE), (17, 'Cl-', BLUE)):
        b += arrow(X(n), y + 46, X(n), y + 60, c, 1.6, 7) + T(X(n), y + 79, chs(f, 14), 14, c, weight=700)
    b += T(X(10), y + 58, '안정', 11.5, ATOM['Ne'][1], weight=700) + T(X(18), y + 58, '안정', 11.5, ATOM['Ar'][1], weight=700)
    b += T(X(14.5), y + 62, '비금속 원소끼리는', 10.5, MUTED) + T(X(14.5), y + 77, '전자를 함께 가진다', 10.5, MUTED)
    b += T(X(10) + 4, 22, '원자의 전자 수', 10.5, MUTED)
    return svg(680, 224, b)


def _ion_model(cx, cy, el, e, charge, show=True, dr=12, moved=None, spec=None, r0=9, plain=False):
    R = shell_R(e, r0, dr)
    color = RED if '+' in charge else BLUE
    return (shell_atom(cx, cy, el, e, r0=r0, dr=dr, show=show, moved=moved, spec=spec, plain=plain)
            + ion_bracket(cx, cy, R, charge, color, 14))


# ── 2. 이온 결합 ──────────────────────────────────────────
def fig_nacl():
    """나트륨 원자와 염소 원자 → 나트륨 이온과 염화 이온"""
    y = 78
    b = ''
    na, cl, nai, cli = 50, 192, 382, 588
    # 염소: 왼쪽 자리 하나가 비어 있다
    b += shell_atom(na, y, 'Na', spec=[(0, 1)])
    b += shell_atom(cl, y, 'Cl', spec=[(-90, 2), (0, 2), (90, 2), (186, 1)])
    hx, hy = cl + 45 * math.cos(math.radians(172)), y - 45 * math.sin(math.radians(172)) - 12.5
    b += circle(cl + 45 * math.cos(math.radians(174)), y + 45 * math.sin(math.radians(-174 + 180)) - 9.4, 3, '#fff', MOVED_E, 1.2, '2 1.5')
    b += path(f'M{na + 47},{y - 6} Q{(na + cl) / 2},{y - 46} {hx - 6:.1f},{hy - 2:.1f}', 'none', MOVED_E, 2.2)
    b += arrow(hx - 9, hy - 4.5, hx - 1.5, hy + 2, MOVED_E, 2.2, 8)
    b += T((na + cl) / 2, y - 37, '전자 1개', 11.5, MOVED_E, weight=700)
    b += T(na, 144, '나트륨 원자(Na)', 12, INK, weight=700) + T(na, 160, '원자가 전자 1개', 10.5, MUTED)
    b += T(cl, 144, '염소 원자(Cl)', 12, INK, weight=700) + T(cl, 160, '원자가 전자 7개', 10.5, MUTED)
    b += arrow(262, y, 312, y, MUTED, 2.4, 11)
    b += _ion_model(nai, y, 'Na', 10, '+')
    b += _ion_model(cli, y, 'Cl', 18, '−', spec=[(-90, 2), (0, 2), (90, 2), (186, 1)], moved=[174])
    m1, m2 = nai + 58, cli - 58
    mid = (m1 + m2) / 2
    b += arrow(m1, y, mid - 4, y, INK, 2.2, 9) + arrow(m2, y, mid + 4, y, INK, 2.2, 9)
    b += T(mid, y - 12, '서로', 11, INK, weight=700) + T(mid, y + 21, '끌어당긴다', 11, INK, weight=700)
    b += T(nai, 144, '나트륨 이온(' + chs('Na+', 12) + ')', 12, RED, weight=700) + T(nai, 160, '네온과 같은 전자 배치', 10.5, MUTED)
    b += T(cli, 144, '염화 이온(' + chs('Cl-', 12) + ')', 12, BLUE, weight=700) + T(cli, 160, '아르곤과 같은 전자 배치', 10.5, MUTED)
    return svg(680, 166, b)


def _grain(x, y, s, rot=0):
    """소금 알갱이(정육면체) 하나"""
    h = s * 0.5
    top = poly([(0, -h * 1.15), (s * 0.87, -h * 0.65), (0, -h * 0.15), (-s * 0.87, -h * 0.65)], '#ffffff', '#9fb0cc', 1)
    left = poly([(-s * 0.87, -h * 0.65), (0, -h * 0.15), (0, h * 1.75), (-s * 0.87, h * 1.25)], '#e3eaf5', '#9fb0cc', 1)
    right = poly([(s * 0.87, -h * 0.65), (0, -h * 0.15), (0, h * 1.75), (s * 0.87, h * 1.25)], '#cfdaeb', '#9fb0cc', 1)
    return group(left + right + top, x, y, 1, rot)


def fig_crystal():
    """소금 알갱이를 확대하면 이온들이 번갈아 쌓여 있다"""
    b = ''
    for x, y, s, r in ((52, 104, 17, -8), (92, 110, 15, 12), (128, 104, 16, -4), (70, 80, 15, 16), (108, 82, 17, -10), (90, 56, 14, 6),
                       (152, 114, 11, 20), (28, 116, 11, -16)):
        b += _grain(x, y, s, r)
    b += T(90, 146, '소금 알갱이(정육면체 모양)', 11, INK, weight=700)
    b += path('M112,46 L270,10 M112,88 L270,126', 'none', GRAY, 1.1, '4 3') + circle(108, 67, 22, 'none', GRAY, 1.3)
    b += _crystal(352, 68, (6, 4, 3), 23.5, 26, 20)
    b += T(352, 146, '이온이 번갈아 쌓인 모습(모형)', 11, INK, weight=700)
    b += ion(486, 42, 9, '+') + T(502, 46, chs('Na+', 12) + ': 염화 이온에 둘러싸여 있다', 11.5, INK, 'start')
    b += ion(486, 72, 13, '-') + T(506, 76, chs('Cl-', 12) + ': 나트륨 이온에 둘러싸여 있다', 11.5, INK, 'start')
    b += T(478, 104, '나트륨 이온과 염화 이온의 수는 같다', 11.5, INK, 'start', 700)
    return svg(680, 151, b)


def fig_charge():
    """전하 맞추기: 양이온 조각과 음이온 조각의 길이가 같아야 한다"""
    u, h, y1, y2 = 58, 30, 24, 58
    specs = [([('Na+', 1)], [('Cl-', 1)], 'NaCl', '염화 나트륨', '1 : 1'),
             ([('Ca^2+', 2)], [('Cl-', 1), ('Cl-', 1)], 'CaCl2', '염화 칼슘', '1 : 2'),
             ([('Na+', 1), ('Na+', 1)], [('O^2-', 2)], 'Na2O', '산화 나트륨', '2 : 1'),
             ([('Mg^2+', 2)], [('O^2-', 2)], 'MgO', '산화 마그네슘', '1 : 1')]
    b = T(340, 12, '조각의 길이 = 이온이 띤 전하의 크기. 위(양이온)와 아래(음이온)의 길이가 같아야 한다.', 11, MUTED)
    for k, (cat, ani, f, name, ratio) in enumerate(specs):
        tot = sum(q for _, q in cat) * u
        x0 = 85 + 170 * k - tot / 2
        for y, row, sign in ((y1, cat, '+'), (y2, ani, '-')):
            x = x0
            fill, st = CATION if sign == '+' else ANION
            for lab, q in row:
                b += rect(x + 1, y, q * u - 2, h, fill, st, 4, 1.4)
                b += T(x + q * u / 2, y + 20, chs(lab, 13), 13, st, weight=700)
                x += q * u
        cx = x0 + tot / 2
        b += T(cx, 108, chs(f, 16), 16, INK, weight=700) + T(cx, 125, name, 11, INK) + T(cx, 141, f'개수비 {ratio}', 10.5, MUTED)
    return svg(680, 146, b)


def fig_ex_ionic():
    """예제: 원자 A(Na), B(O)의 전자 배치"""
    b = shell_atom(56, 52, 'Na', dr=12, r0=8, show=False, start=0) + shell_atom(176, 52, 'O', dr=12, r0=8, show=False)
    b += T(56, 112, 'A', 13, INK, weight=700) + T(176, 112, 'B', 13, INK, weight=700)
    return svg(222, 118, b)


# ── 3. 공유 결합 ──────────────────────────────────────────
H2 = ([('H', None, 0, [], E_COL), ('H', 0, 0, [], E2_COL)], {1: 1})
WATER_MOL = ([('O', None, 0, [-128, -52], E_COL), ('H', 0, 142, [], E2_COL), ('H', 0, 38, [], E2_COL)], {1: 1, 2: 1})
O2 = ([('O', None, 0, [-125, 125], E_COL), ('O', 0, 0, [-55, 55], E2_COL)], {1: 2})
N2 = ([('N', None, 0, [180], E_COL), ('N', 0, 0, [0], E2_COL)], {1: 3})
CO2 = ([('C', None, 0, [], E_COL), ('O', 0, 180, [-125, 125], E2_COL), ('O', 0, 0, [-55, 55], E2_COL)], {1: 2, 2: 2})
CH4 = ([('C', None, 0, [], E_COL)] + [('H', 0, a, [], E2_COL) for a in (-90, 0, 90, 180)], {k: 1 for k in (1, 2, 3, 4)})


def fig_water():
    """수소 분자와 물 분자가 만들어지는 과정"""
    y = 62
    b = ''
    # (가) 수소 분자
    b += shell_atom(24, y, 'H', spec=[(0, 1)]) + _plus(58, y) + shell_atom(92, y, 'H', spec=[(180, 1)], color=E2_COL)
    b += arrow(122, y, 148, y, MUTED, 2.2, 9)
    b += shell_mol(177, y, *H2)
    b += T(116, 134, '(가) 수소 분자(' + chs('H2', 12) + ')', 12, INK, weight=700)
    b += line(252, 14, 252, 128, '#d5dbe7', 1.2)
    # (나) 물 분자
    b += shell_atom(286, y, 'H', spec=[(0, 1)], color=E2_COL) + _plus(319, y)
    b += shell_atom(365, y, 'O', spec=[(-90, 2), (90, 2), (0, 1), (180, 1)]) + _plus(411, y)
    b += shell_atom(444, y, 'H', spec=[(180, 1)], color=E2_COL)
    b += arrow(476, y, 506, y, MUTED, 2.2, 9)
    b += shell_mol(570, 48, *WATER_MOL)
    b += T(430, 134, '(나) 물 분자(' + chs('H2O', 12) + ')', 12, INK, weight=700)
    b += line(595, 67, 625, 47, GRAY, 1) + T(629, 45, '공유', 11, '#8a6a00', 'start', 700) + T(629, 59, '전자쌍', 11, '#8a6a00', 'start', 700)
    return svg(680, 140, b)


def fig_oxygen():
    """산소 분자(2중 결합)와 질소 분자(3중 결합)"""
    y = 44
    b = ''
    b += shell_atom(40, y, 'O', spec=[(-125, 2), (125, 2), (-22, 1), (22, 1)]) + _plus(85, y)
    b += shell_atom(130, y, 'O', spec=[(-55, 2), (55, 2), (158, 1), (202, 1)], color=E2_COL)
    b += arrow(172, y, 200, y, MUTED, 2.2, 9) + shell_mol(243, y, *O2)
    b += T(170, 102, '(가) 산소 분자(' + chs('O2', 12) + '): 전자쌍 2개를 공유', 12, INK, weight=700)
    b += line(341, 6, 341, 98, '#d5dbe7', 1.2)
    b += shell_atom(386, y, 'N', spec=[(180, 2), (-36, 1), (0, 1), (36, 1)]) + _plus(431, y)
    b += shell_atom(476, y, 'N', spec=[(0, 2), (144, 1), (180, 1), (216, 1)], color=E2_COL)
    b += arrow(518, y, 546, y, MUTED, 2.2, 9) + shell_mol(590, y, *N2)
    b += T(512, 102, '(나) 질소 분자(' + chs('N2', 12) + '): 전자쌍 3개를 공유', 12, INK, weight=700)
    return svg(680, 108, b)


def fig_count():
    """공유 전자쌍 세기: 메테인(단일 결합 4개)과 이산화 탄소(2중 결합 2개)"""
    b = ''
    for x, tx, spec, name, f, n in ((92, 172, CH4, '(가) 메테인', 'CH4', '단일 결합 4개'), (434, 526, CO2, '(나) 이산화 탄소', 'CO2', '2중 결합 2개')):
        b += shell_mol(x, 66, *spec)
        b += T(tx, 54, f'{name}({chs(f, 12)})', 12, INK, 'start', 700)
        b += T(tx, 74, n, 11, MUTED, 'start') + T(tx, 90, '= 공유 전자쌍 4개', 11, MUTED, 'start')
    return svg(680, 134, b)


def fig_ex_mol():
    """예제: 분자 XY₄(메테인)의 화학 결합 모형"""
    b = shell_mol(80, 74, *CH4, r0=8, dr=11, show=False)
    b += callout(80, 74, 132, 24, 'X', 13, INK, 'start', False, GRAY, 700) + callout(127, 74, 146, 108, 'Y', 13, INK, 'start', False, GRAY, 700)
    return svg(164, 148, b)


# ── 4. 전기 전도성 ────────────────────────────────────────
def _hexagon(cx, cy, r):
    return poly([(cx + r * math.cos(math.radians(60 * k)), cy + r * math.sin(math.radians(60 * k))) for k in range(6)], SUGAR, SUGAR_LN, 1.1)


def _sugar(x, y, rot=0, s=1.0):
    """설탕 분자(전하를 띠지 않는 큰 분자)"""
    return group(line(-4, 0, 4, 0, SUGAR_LN, 2) + _hexagon(-7, 0, 6.6) + _hexagon(7, 0, 6.6), x, y, s, rot)


def _w(x, y, rot=0):
    """작은 물 분자"""
    return group(circle(-2.6, 2.4, 1.9, '#ffffff', '#8b97ad', 0.8) + circle(2.6, 2.4, 1.9, '#ffffff', '#8b97ad', 0.8)
                 + circle(0, 0, 2.9, '#ef9a95', '#c65a54', 0.8), x, y, 1, rot)


def _circuit(x, on):
    """전극 두 개, 전지, 발광 다이오드(LED). (−)극은 왼쪽, (+)극은 오른쪽"""
    lx, rx, y = x + 34, x + 176, 22
    b = line(lx, y, lx, 44, INK, 1.3) + line(rx, y, rx, 44, INK, 1.3)
    b += line(lx, y, x + 70, y, INK, 1.3) + line(x + 78, y, x + 132, y, INK, 1.3) + line(x + 148, y, rx, y, INK, 1.3)
    b += line(x + 70, y - 5, x + 70, y + 5, INK, 2.6) + line(x + 78, y - 9, x + 78, y + 9, INK, 1.5)
    b += T(x + 62, y - 4, '−', 12, BLUE, weight=700) + T(x + 87, y - 4, '+', 12, RED, weight=700)
    if on:
        for a in range(200, 341, 28):
            t = math.radians(a)
            b += line(x + 140 + 12 * math.cos(t), y + 12 * math.sin(t), x + 140 + 17 * math.cos(t), y + 17 * math.sin(t), '#e6a700', 1.6)
    b += circle(x + 140, y, 8.5, '#ffe066' if on else '#eceff4', '#b88900' if on else GRAY, 1.3)
    b += rect(lx - 3.5, 44, 7, 66, ELEC, 'none', 1, 0) + rect(rx - 3.5, 44, 7, 66, ELEC, 'none', 1, 0)
    return b


def _vessel(x, fill, edge, level=56):
    b = rect(x + 14, level, 182, 118 - level, fill, 'none', 0, 0) + line(x + 14, level, x + 196, level, edge, 1.1)
    return b + path(f'M{x + 14},46 V118 H{x + 196} V46', 'none', INK, 1.4)


def _seg_dist(px, py, x1, y1, x2, y2):
    """점과 선분 사이의 거리"""
    dx, dy = x2 - x1, y2 - y1
    t = max(0, min(1, ((px - x1) * dx + (py - y1) * dy) / (dx * dx + dy * dy or 1)))
    return math.hypot(px - x1 - t * dx, py - y1 - t * dy)


# 액체·수용액 칸에 놓는 입자: 이온 (x, y, 부호), 설탕 분자 (x, y, 기울기)
MELT_IONS = [(58, 69, '-'), (112, 69, '+'), (138, 69, '-'), (78, 88, '+'), (100, 88, '-'), (158, 88, '+'),
             (62, 107, '-'), (116, 107, '+'), (142, 107, '-')]
AQ_IONS = [(72, 71, '+'), (106, 69, '-'), (156, 83, '+'), (60, 104, '-'), (118, 99, '+'), (140, 106, '-')]
AQ_SUGAR = [(70, 74, 15), (128, 70, -20), (96, 98, 0), (148, 100, 30)]


def _water_around(x, seed, blocks):
    """빈자리에 물 분자를 고르게 뿌린다. blocks = [(x1, y1, x2, y2, 비울 거리)]"""
    import random
    rnd, b = random.Random(seed), ''
    for gx in range(9):
        for gy in range(4):
            px, py = 48 + gx * 14.3 + rnd.uniform(-2.2, 2.2), 66 + gy * 14 + rnd.uniform(-1.8, 1.8)
            if all(_seg_dist(px, py, *seg) > r for *seg, r in blocks):
                b += _w(x + px, py, rnd.randrange(0, 360, 30))
    return b


def _conduct_cell(x, kind):
    """한 칸: 그릇, 전극, 입자. kind = 물질-상태 (salt-s, salt-l, salt-aq, sugar-s, water, sugar-aq)"""
    b = ''
    if kind in ('salt-s', 'sugar-s'):
        b += path(f'M{x + 14},46 V118 H{x + 196} V46', 'none', INK, 1.4) + _circuit(x, False)
        if kind == 'salt-s':
            for i in range(7):
                for j in range(3):
                    b += ion(x + 48 + i * 19, 69 + j * 19, 9.2, '+' if (i + j) % 2 == 0 else '-', size=11)
        else:
            for i in range(4):
                for j in range(3):
                    b += _sugar(x + 58 + i * 31.5, 68 + j * 19, 0)
        return b
    ions = {'salt-l': MELT_IONS, 'salt-aq': AQ_IONS}.get(kind, [])
    sugars = AQ_SUGAR if kind == 'sugar-aq' else []
    b += _vessel(x, *((MELT, MELT_D) if kind == 'salt-l' else (WATER, WATER_D))) + _circuit(x, bool(ions))
    if kind != 'salt-l':
        blocks = [(px, py, px, py, 15.5) for px, py, _ in ions]
        blocks += [(px, py, px + (-22 if s == '+' else 22), py, 8.5) for px, py, s in ions]
        for px, py, rot in sugars:
            dx, dy = 7 * math.cos(math.radians(rot)), 7 * math.sin(math.radians(rot))
            blocks.append((px - dx, py - dy, px + dx, py + dy, 13.5))
        b += _water_around(x, sum(map(ord, kind)), blocks)
    for px, py, s in ions:
        d = -1 if s == '+' else 1            # 양이온은 왼쪽 (−)극으로, 음이온은 오른쪽 (+)극으로
        b += arrow(x + px + d * 9, py, x + px + d * 21, py, RED if s == '+' else BLUE, 1.7, 6.5) + ion(x + px, py, 8.6, s, size=11)
    for px, py, rot in sugars:
        b += _sugar(x + px, py, rot)
    return b


def fig_conduct():
    """이온 결합 물질과 공유 결합 물질의 상태에 따른 전기 전도성 (2행 3열)"""
    b = ''
    x0, w, hh = 36, 215, 149
    for i, s in enumerate(('고체', '액체', '수용액(물에 녹인 것)')):
        b += T(x0 + i * w + 105, 13, s, 12.5, INK, weight=700)
    rows = [('이온 결합 물질', ION_BG, ION_LN, ION_TX,
             [('salt-s', '(가) 소금 결정', '이온이 제자리에 붙잡혀 있다'), ('salt-l', '(나) 가열하여 녹인 소금', '이온이 자유롭게 움직인다'),
              ('salt-aq', '(다) 소금물', '이온이 자유롭게 움직인다')]),
            ('공유 결합 물질', COV_BG, COV_LN, COV_TX,
             [('sugar-s', '(라) 설탕 결정', '전하를 띤 입자가 없다'), ('water', '(마) 증류수(물)', '전하를 띤 입자가 거의 없다'),
              ('sugar-aq', '(바) 설탕물', '설탕은 분자 그대로 흩어진다')])]
    for r, (name, bg, ln, tx, cells) in enumerate(rows):
        y = 22 + r * (hh + 6)
        b += rect(1, y, 26, hh, bg, ln, 6, 1.2)
        b += f'<g transform="translate(18.5 {y + hh / 2}) rotate(-90)">{T(0, 0, name, 12.5, tx, weight=700)}</g>'
        for c, (kind, t1, t2) in enumerate(cells):
            on = kind in ('salt-l', 'salt-aq')
            cell = _conduct_cell(0, kind)
            b += group(cell, x0 + c * w, y - 5)
            b += T(x0 + c * w + 105, y + 128, f'{t1}: ' + ('<tspan fill="#a87600">전류 ○</tspan>' if on else f'<tspan fill="{MUTED}">전류 ×</tspan>'), 12, INK, weight=700)
            b += T(x0 + c * w + 105, y + 143, t2, 10.8, MUTED)
        if r == 0:
            b += line(34, y + hh + 1, 680, y + hh + 1, '#d5dbe7', 1.1)
    return svg(682, 22 + 2 * hh + 7, b)


# ── 마무리 문제 그림 (시험지처럼 모든 전자를 같은 색으로) ──────
def fig_q_atoms():
    """문제 1: 원자 A(H), B(O), C(Mg)"""
    b = shell_atom(24, 46, 'H', r0=8, dr=10, e_r=2.8, show=False, plain=True) + shell_atom(94, 46, 'O', r0=8, dr=10, e_r=2.8, show=False, plain=True)
    b += shell_atom(184, 46, 'Mg', r0=8, dr=10, e_r=2.8, show=False, plain=True)
    for x, s in ((24, 'A'), (94, 'B'), (184, 'C')):
        b += T(x, 102, s, 13, INK, weight=700)
    return svg(228, 107, b)


def fig_q_ionic():
    """문제 2: 화합물 AB(KF)의 화학 결합 모형"""
    b = _ion_model(56, 52, 'K', 18, '+', False, 10, r0=8, plain=True) + _ion_model(174, 52, 'F', 10, '−', False, 10, r0=8, plain=True)
    b += T(56, 114, 'A' + '<tspan dy="-5" font-size="0.72em">+</tspan>', 13, INK, weight=700)
    b += T(174, 114, 'B' + '<tspan dy="-5" font-size="0.72em">−</tspan>', 13, INK, weight=700)
    return svg(230, 120, b)


def fig_q_mols():
    """문제 4: 분자 (가) X₂(N₂), (나) Y₂Z(H₂O)"""
    b = shell_mol(34, 44, *N2, r0=8, dr=10, e_r=2.8, show=False, plain=True)
    b += shell_mol(170, 36, *WATER_MOL, r0=8, dr=10, e_r=2.8, show=False, plain=True)
    b += T(52, 100, '(가)', 12.5, INK, weight=700) + T(170, 100, '(나)', 12.5, INK, weight=700)
    return svg(222, 106, b)
