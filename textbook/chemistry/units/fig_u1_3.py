"""Ⅰ-3 화학 반응식과 양적 관계: 그림

색 약속(Ⅰ-2와 같음): 몰(mol) = 초록, 입자 수 = 파랑, 질량 = 주황, 기체의 부피 = 보라.
반응식의 계수도 초록으로 칠한다(계수비 = 몰수비). 분자 모형은 채움 모형(draw.model).
"""
import math

from draw import *  # noqa: F401,F403
from draw import _gid

MOLE, COUNT, MASS, VOL = GREEN, BLUE, ORANGE, PURPLE
GAS_BOX = '#f4f8fe'
LEFT = TEAL          # 남는 반응물


def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 10, 118, 56, '#fff', color, 9, 2)
                + T(x + 59, 34, title, 12.5, color, weight=700) + T(x + 59, 53, subt, 10, MUTED))
    b = node_(4, '① 화학 반응식', '반응물 → 생성물', INK)
    b += node_(134, '② 계수 맞추기', '원자 수가 같게', COUNT)
    b += node_(264, '③ 계수비', '= 몰수비', MOLE)
    b += node_(394, '④ 양적 관계', '질량·부피 계산', MASS)
    b += node_(524, '⑤ 남는 반응물', '반응 전·반응·반응 후', LEFT)
    for x in (122, 252, 382, 512):
        b += arrow(x + 1, 38, x + 11, 38, MUTED, 1.6, 6)
    b += line(268, 76, 640, 76, MOLE, 1.2)
    b += T(454, 92, '계산의 열쇠: 계수비 = 몰수비', 10.5, MOLE, weight=700)
    return svg(648, 100, b)


def _plus(x, y, size=18):
    return T(x, y + size * 0.35, '+', size, MUTED, weight=700)


# ── 1. 화학 반응식 ────────────────────────────────────────
def fig_rearrange():
    """2H₂ + O₂ → 2H₂O: 원자는 그대로, 짝만 바뀐다"""
    b = ''
    for x, head in ((20, '반응 전'), (360, '반응 후')):
        b += rect(x, 26, 260, 100, GAS_BOX, GRAY, 8, 1.2)
        b += T(x + 130, 18, head, 11.5, INK, weight=700)
    b += model('H2', 74, 56, 24) + model('H2', 74, 100, 24) + model('O2', 200, 78, 24)
    b += T(132, 84, '+', 16, MUTED, weight=700)
    b += model('H2O', 440, 82, 24) + model('H2O', 560, 82, 24)
    b += arrow(290, 76, 350, 76, MUTED, 2.2, 10)
    b += T(150, 146, 'H 원자 4개, O 원자 2개', 11, COUNT, weight=700)
    b += T(490, 146, 'H 원자 4개, O 원자 2개', 11, COUNT, weight=700)
    b += T(150, 163, '분자 3개', 10.5, MUTED) + T(490, 163, '분자 2개', 10.5, MUTED)
    b += T(320, 188, '원자의 종류와 수는 그대로이고, 원자끼리 결합하는 짝만 바뀐다.', 11, INK, weight=700)
    return svg(640, 196, b)


def _brace(x1, x2, y, color=MUTED):
    """아래로 향하는 중괄호 (x1~x2, 위쪽 끝 y)"""
    m = (x1 + x2) / 2
    return (f'<path d="M{x1},{y} q0,7 7,7 L{m - 7},{y + 7} q7,0 7,7 q0,-7 7,-7 L{x2 - 7},{y + 7} q7,0 7,-7" '
            f'fill="none" stroke="{color}" stroke-width="1.4"/>')


def fig_equation_parts():
    """CH₄(g) + 2O₂(g) → CO₂(g) + 2H₂O(l)의 각 부분"""
    b = ''
    y, S, dx = 100, 21, 12
    b += T(100 + dx, y, eq_t('CH4', 'g', S), S, INK)
    b += _plus(166 + dx, y - 7, S)
    b += T(204 + dx, y, f'<tspan fill="{GREEN}" font-weight="700">2</tspan>', S, INK, 'end')
    b += T(206 + dx, y, eq_t('O2', 'g', S), S, INK, 'start')
    b += arrow(268 + dx, y - 7, 326 + dx, y - 7, INK, 2, 11)
    b += T(392 + dx, y, eq_t('CO2', 'g', S), S, INK)
    b += _plus(458 + dx, y - 7, S)
    b += T(496 + dx, y, f'<tspan fill="{GREEN}" font-weight="700">2</tspan>', S, INK, 'end')
    b += T(498 + dx, y, eq_t('H2O', 'l', S), S, INK, 'start')
    # 위쪽 이름표
    for lx, tx, ty, t1, t2, col in ((198, 198, 78, '계수', '입자 수의 비', GREEN),
                                    (297, 297, 84, '화살표', '반응의 방향', INK),
                                    (392, 380, 78, '화학식', '물질의 종류', INK),
                                    (548, 544, 80, '물질의 상태', '(l) = 액체', MUTED)):
        b += T(lx + dx, 24, t1, 11.5, col, weight=700) + T(lx + dx, 39, t2, 10, MUTED)
        b += line(lx + dx, 45, tx + dx, ty - 2, GRAY, 1)
    # 아래쪽 중괄호
    b += _brace(72 + dx, 248 + dx, 112) + _brace(364 + dx, 552 + dx, 112)
    b += T(160 + dx, 140, '반응물', 11.5, INK, weight=700) + T(160 + dx, 155, '반응하기 전의 물질', 10, MUTED)
    b += T(458 + dx, 140, '생성물', 11.5, INK, weight=700) + T(458 + dx, 155, '반응으로 새로 생긴 물질', 10, MUTED)
    b += T(320, 180, '상태 기호  (s) 고체   (l) 액체   (g) 기체   (aq) 수용액(물에 녹아 있는 상태)', 10.5, MUTED)
    return svg(640, 188, b)


# ── 2. 계수 맞추기 ────────────────────────────────────────
def _tally(x, y, rows):
    """원자 수 세기 표. rows = [(원소, 왼쪽, 오른쪽)]"""
    b = rect(x, y, 168, 22 + 19 * len(rows), '#fff', GRAY, 6, 1)
    b += T(x + 28, y + 15, '원자', 10, MUTED, weight=700) + T(x + 76, y + 15, '왼쪽', 10, MUTED, weight=700)
    b += T(x + 126, y + 15, '오른쪽', 10, MUTED, weight=700)
    b += line(x + 6, y + 21, x + 162, y + 21, GRAY, 0.8)
    for k, (el, lv, rv) in enumerate(rows):
        yy = y + 37 + 19 * k
        ok = lv == rv
        col = GREEN if ok else RED
        b += T(x + 28, yy, el, 11, INK, weight=700) + T(x + 76, yy, str(lv), 11, col, weight=700)
        b += T(x + 126, yy, str(rv), 11, col, weight=700)
        b += T(x + 154, yy, '✓' if ok else '✗', 11, col, weight=700)
    return b


def fig_balance_models():
    """메테인의 연소: 화학식만 쓴 식 (가)와 계수를 맞춘 식 (나)"""
    b = ''
    s = 19
    for k, (title, n_o2, n_h2o, eq, rows) in enumerate((
            ('(가) 화학식만 쓴 식', 1, 1, eq_t('CH4', size=13) + ' + ' + eq_t('O2', size=13) + ' → '
             + eq_t('CO2', size=13) + ' + ' + eq_t('H2O', size=13), [('C', 1, 1), ('H', 4, 2), ('O', 2, 3)]),
            ('(나) 계수를 맞춘 식', 2, 2, eq_t('CH4', size=13) + ' + ' + eq_t('O2', size=13, coef='2') + ' → '
             + eq_t('CO2', size=13) + ' + ' + eq_t('H2O', size=13, coef='2'), [('C', 1, 1), ('H', 4, 4), ('O', 4, 4)]))):
        top = 6 + k * 116
        b += T(14, top + 14, title, 11.5, INK, 'start', 700)
        cy = top + 54
        b += model('CH4', 62, cy, s)
        b += _plus(106, cy)
        ys = [cy] if n_o2 == 1 else [cy - 15, cy + 15]
        b += ''.join(model('O2', 150, y, s) for y in ys)
        b += arrow(202, cy, 240, cy, MUTED, 2, 9)
        b += model('CO2', 285, cy, s)
        b += _plus(330, cy)
        ys = [cy + 4] if n_h2o == 1 else [cy - 12, cy + 22]
        b += ''.join(model('H2O', 392, y, s) for y in ys)
        b += T(232, top + 100, eq, 13, INK)
        b += _tally(462, top + 8, rows)
        if k == 0:
            b += T(546, top + 106, 'H와 O의 수가 맞지 않는다.', 10, RED, weight=700)
            b += line(10, top + 114, 630, top + 114, GRAY, 0.8, '4 3')
        else:
            b += T(546, top + 106, '모든 원자의 수가 같다.', 10, GREEN, weight=700)
    return svg(640, 236, b)


# ── 3. 계수비 = 몰수비 ────────────────────────────────────
def fig_ratio():
    """N₂(g) + 3H₂(g) → 2NH₃(g)에서 알 수 있는 양"""
    b = ''
    cols = {'N2': 170, 'H2': 300, 'NH3': 480}
    rc = 586
    b += T(330, 18, eq_t('N2', 'g', 14) + ' + ' + eq_t('H2', 'g', 14, '3') + ' → ' + eq_t('NH3', 'g', 14, '2'), 14, INK)
    # 분자 모형
    cy = 58
    b += model('N2', cols['N2'], cy, 18)
    b += _plus(222, cy)
    b += ''.join(model('H2', x, cy, 17) for x in (254, 300, 346))
    b += arrow(380, cy, 418, cy, MUTED, 2, 9)
    b += ''.join(model('NH3', x, cy + 2, 18) for x in (454, 510))
    b += T(rc, 52, '비', 11, MUTED, weight=700) + T(rc, 67, '(계수비 1 : 3 : 2)', 9.5, MOLE, weight=700)
    rows = [('분자 수', COUNT, ('1개', '3개', '2개'), '1 : 3 : 2', True),
            ('몰수', MOLE, ('1 mol', '3 mol', '2 mol'), '1 : 3 : 2', True),
            ('기체의 부피', VOL, ('22.4 L', '67.2 L', '44.8 L'), '1 : 3 : 2', True),
            ('질량', MASS, ('28 g', '6 g', '34 g'), '14 : 3 : 17', False)]
    for k, (name, col, vals, ratio, ok) in enumerate(rows):
        y = 104 + 30 * k
        if k % 2 == 0:
            b += rect(8, y - 19, 624, 28, '#f5f7fb', 'none', 4, 0)
        b += T(16, y, name, 11.5, col, 'start', 700)
        for x, v in zip(cols.values(), vals):
            b += T(x, y, v, 12, col, weight=700)
        b += T(rc, y, ratio + (' ✓' if ok else ' ✗'), 12, GREEN if ok else RED, weight=700)
    b += T(16, 212, '기체의 부피는 0 °C, 1 atm일 때의 값이다.  질량: 28 g + 6 g = 34 g (반응 전후 전체 질량이 같다.)', 10, MUTED, 'start')
    return svg(640, 220, b)


# ── 4. 양적 관계 계산 ─────────────────────────────────────
def fig_route():
    """주어진 양 → A의 몰수 → (× 계수비) → B의 몰수 → 구하려는 양"""
    b = ''
    ys = (58, 118, 178)
    specs = [('입자 수', '6.02', COUNT), ('질량', '몰 질량', MASS), ('기체의 부피', '22.4 L/mol', VOL)]

    def box_(x, y, title, op, col):
        return (rect(x - 62, y - 24, 124, 48, '#fff', col, 9, 2)
                + T(x, y - 3, title, 12, col, weight=700) + T(x, y + 15, op, 10.5, col, weight=700))
    for y, (title, k, col) in zip(ys, specs):
        op_in = ('÷ ' + sci_t('6.02', 23, 10.5)) if k == '6.02' else '÷ ' + k
        op_out = ('× ' + sci_t('6.02', 23, 10.5)) if k == '6.02' else '× ' + k
        b += box_(74, y, title, op_in, col) + box_(566, y, title, op_out, col)
    ca, cb, cy, r = 236, 404, 118, 40
    for x, who in ((ca, 'A'), (cb, 'B')):
        b += circle(x, cy, r, '#e3f3e9', MOLE, 2.4)
        b += T(x, cy - 2, who + '의 몰수', 13, MOLE, weight=700) + T(x, cy + 16, '(mol)', 10.5, MOLE, weight=700)
    for y in ys:
        # 입력 상자 → A, B → 출력 상자 (원의 가장자리를 향하게)
        for (x1, y1, cx, sign) in ((136, y, ca, -1), (504, y, cb, 1)):
            dy = y - cy
            ang = math.atan2(dy, sign * 100)
            ex, ey = cx + (r + 4) * math.cos(ang), cy + (r + 4) * math.sin(ang)
            if sign < 0:
                b += arrow(x1 + 2, y1, ex, ey, MUTED, 1.6, 8)
            else:
                b += arrow(ex, ey, x1 - 2, y1, MUTED, 1.6, 8)
    b += arrow(ca + r + 3, cy, cb - r - 3, cy, MOLE, 2.6, 11)
    b += T(320, cy - 12, '× 계수비', 12.5, MOLE, weight=700)
    b += T(320, cy + 30, 'B의 계수', 10, MOLE, weight=700) + line(290, cy + 35, 350, cy + 35, MOLE, 1)
    b += T(320, cy + 48, 'A의 계수', 10, MOLE, weight=700)
    b += T(74, 18, '주어진 물질 A의 양', 11.5, INK, weight=700) + T(566, 18, '구하려는 물질 B의 양', 11.5, INK, weight=700)
    b += T(566, 222, '(기체의 부피는 0 °C, 1 atm일 때)', 9.5, MUTED) + T(74, 222, '(셋 중 주어진 것 하나)', 9.5, MUTED)
    return svg(640, 228, b)


# ── 5. 남는 반응물 ────────────────────────────────────────
BREAD, CRUST = '#f2d49b', '#b98444'
CHEESE, CHEESE_D = '#f8d64e', '#c9a11a'


def _bread(x, y, w=26):
    """빵 한 장(위에서 본 모양). (x, y) = 왼쪽 위"""
    h = w * 0.95
    return (f'<path d="M{x},{y + h} L{x},{y + h * 0.42} C{x - w * 0.08},{y - h * 0.08} {x + w * 0.5},{y - h * 0.12} '
            f'{x + w * 0.5},{y + h * 0.12} C{x + w * 0.5},{y - h * 0.12} {x + w * 1.08},{y - h * 0.08} {x + w},{y + h * 0.42} '
            f'L{x + w},{y + h} Z" fill="{BREAD}" stroke="{CRUST}" stroke-width="2.2" stroke-linejoin="round"/>')


def _cheese(x, y, w=24):
    b = rect(x, y, w, w, CHEESE, CHEESE_D, 2, 1.4)
    for fx, fy, fr in ((0.3, 0.32, 0.1), (0.7, 0.55, 0.08), (0.38, 0.74, 0.07)):
        b += circle(x + fx * w, y + fy * w, fr * w, '#eabf2a', 'none', 0)
    return b


def _sandwich(cx, y, w=34):
    """옆에서 본 샌드위치. (cx, y) = 가운데 위"""
    x = cx - w / 2
    return (rect(x, y, w, 8, BREAD, CRUST, 4, 1.6) + rect(x - 2, y + 8, w + 4, 5, CHEESE, CHEESE_D, 1, 1.2)
            + rect(x, y + 13, w, 8, BREAD, CRUST, 4, 1.6))


def fig_sandwich():
    b = ''
    # 만드는 법
    b += T(14, 18, '만드는 법(반응식)', 11.5, INK, 'start', 700)
    b += _bread(22, 34) + _bread(54, 34) + _plus(96, 46) + _cheese(110, 34)
    b += arrow(146, 47, 180, 47, MUTED, 2, 9) + _sandwich(208, 36)
    b += T(118, 84, '빵 2장 + 치즈 1장 → 샌드위치 1개', 10.5, MUTED)
    # 가진 재료 → 결과
    b += line(262, 10, 262, 92, GRAY, 0.8, '4 3')
    b += T(280, 18, '가진 재료: 빵 10장, 치즈 3장', 11.5, INK, 'start', 700)
    for i in range(10):
        b += _bread(282 + (i % 5) * 22, 30 + (i // 5) * 28, 18)
    for i in range(3):
        b += _cheese(400 + i * 22, 44, 18)
    b += arrow(470, 50, 502, 50, MUTED, 2, 9)
    for i in range(3):
        b += _sandwich(522, 26 + i * 24, 28)
    b += rect(548, 26, 84, 58, 'none', LEFT, 6, 1.4, ' stroke-dasharray="5 3"')
    for i in range(4):
        b += _bread(556 + (i % 2) * 36, 32 + (i // 2) * 26, 18)
    b += T(590, 108, '남은 빵 4장', 10.5, LEFT, weight=700)
    b += T(522, 108, '3개', 10.5, INK, weight=700)
    b += T(320, 134, '치즈 3장을 모두 쓰면 더 만들 수 없다. 먼저 떨어지는 치즈가 만들 수 있는 샌드위치의 수를 정한다.', 10.5, INK, weight=700)
    return svg(640, 142, b)


def fig_leftover_model():
    """2H₂ + O₂ → 2H₂O에 H₂ 4개, O₂ 3개를 넣었을 때"""
    b = ''
    for x, head in ((20, '반응 전'), (360, '반응 후')):
        b += rect(x, 26, 260, 108, GAS_BOX, GRAY, 8, 1.2)
        b += T(x + 130, 18, head, 11.5, INK, weight=700)
    s = 20
    for x, y in ((62, 54), (62, 104), (124, 54), (124, 104)):
        b += model('H2', x, y, s)
    for x, y in ((196, 50), (246, 80), (196, 110)):
        b += model('O2', x, y, s)
    b += arrow(290, 80, 350, 80, MUTED, 2.2, 10)
    for x, y in ((404, 56), (404, 106), (476, 56), (476, 106)):
        b += model('H2O', x, y + 2, s)
    b += circle(574, 80, 30, 'none', LEFT, 1.6, '5 3') + model('O2', 574, 80, s)
    b += T(574, 126, '남은 산소', 10.5, LEFT, weight=700)
    b += T(150, 154, chs('H2', 11) + ' 4분자, ' + chs('O2', 11) + ' 3분자', 11, INK, weight=700)
    b += T(490, 154, chs('H2O', 11) + ' 4분자, ' + chs('O2', 11) + ' 1분자', 11, INK, weight=700)
    b += T(320, 180, '수소 4분자는 산소 2분자와만 반응한다 → 수소가 모두 반응하고 산소 1분자가 남는다.', 10.5, INK, weight=700)
    return svg(640, 188, b)


def fig_limit_graph():
    """일정량의 묽은 염산 + 탄산 칼슘의 질량을 늘릴 때 발생한 CO₂의 질량"""
    g = Graph(330, 222, (0, 5.6), (0, 1.75), '', chs('CO2', 11.5) + ' 질량(g)', L=44, R=20, Tm=26, B=40)
    g.fill([(0, 0), (3, 1.32), (3, 0)], '#eef6f1')
    g.fill([(3, 0), (3, 1.32), (5.3, 1.32), (5.3, 0)], '#e3f1f0')
    g.guide(3, 1.32)
    g.plot([(0, 0), (3, 1.32), (5.3, 1.32)], MASS, 2.6)
    for x in (1, 2, 3, 4, 5):
        y = min(0.44 * x, 1.32)
        g.front.append(circle(g.X(x), g.Y(y), 3.6, '#fff', MASS, 2))
        g.xtick(x)
    for y in (0.44, 0.88, 1.32):
        g.ytick(y)
    g.note(2.05, 0.3, '염산이 남는다', 10.5, GREEN, weight=700)
    g.note(2.05, 0.17, '(' + chs('CaCO3', 9.5) + ' 모두 반응)', 9.5, MUTED)
    g.note(4.15, 0.95, '탄산 칼슘이 남는다', 10.5, LEFT, weight=700)
    g.note(4.15, 0.82, '(염산 모두 반응)', 9.5, MUTED)
    g.note(3, 1.5, '꺾이는 점: 남김없이 반응', 10, INK, weight=700)
    g.front.append(T(g.X(5.6), g.Y(0) + 34, chs('CaCO3', 11.5) + ' 질량(g)', 11.5, INK, 'end'))
    return svg(330, 222, g.render())


def fig_caco3_setup():
    """탄산 칼슘과 묽은 염산의 반응 전후 질량 재기"""
    b = ''

    def balance(x, reading):
        o = rect(x, 150, 220, 34, '#e9ecf2', INK, 6, 1.3)
        o += rect(x + 22, 140, 176, 10, '#cfd5df', INK, 3, 1.2)
        o += rect(x + 120, 158, 86, 19, '#1f2430', 'none', 3, 0)
        o += T(x + 200, 172, reading, 12, '#7ee6a1', 'end', 700)
        o += T(x + 46, 172, '전자저울', 9.5, MUTED)
        return o

    def flask(x, liquid=True, chips=False, bubbles=False):
        """삼각 플라스크 (x = 가운데)"""
        o = ''
        if liquid:
            o += poly([(x - 28, 120), (x + 28, 120), (x + 41, 139), (x - 41, 139)], '#d7e8fb')
        o += (f'<path d="M{x - 9},{70} L{x - 9},{92} L{x - 42},{139} L{x + 42},{139} L{x + 9},{92} L{x + 9},{70}" '
              f'fill="none" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>')
        o += line(x - 12, 70, x + 12, 70, INK, 1.6)
        if chips:
            for cx, cy in ((x - 14, 135), (x - 4, 136), (x + 8, 135), (x + 18, 136), (x + 2, 132)):
                o += circle(cx, cy, 3.2, '#f2f2f2', '#9aa3b5', 0.9)
        if bubbles:
            for cx, cy, rr in ((x - 10, 126, 2.4), (x + 6, 123, 2.2), (x + 16, 129, 2), (x - 2, 112, 2.2),
                               (x + 3, 100, 2), (x - 3, 86, 1.8)):
                o += circle(cx, cy, rr, '#fff', BLUE, 1)
        return o

    def paper(x, y, powder):
        o = poly([(x, y + 8), (x + 34, y), (x + 50, y + 8), (x + 16, y + 16)], '#fbfbfb', GRAY, 1)
        if powder:
            o += f'<path d="M{x + 12},{y + 10} Q{x + 25},{y - 4} {x + 38},{y + 8} Z" fill="#eeeeee" stroke="#9aa3b5" stroke-width="0.8"/>'
        return o
    # (가) 반응 전
    b += balance(40, '152.40 g') + flask(110, True) + paper(168, 124, True)
    b += T(150, 18, '(가) 반응 전', 11.5, INK, weight=700)
    b += line(140, 128, 176, 92, GRAY, 1) + T(178, 88, '묽은 염산', 10, MUTED, 'start')
    b += line(196, 124, 214, 104, GRAY, 1) + T(216, 100, '탄산 칼슘', 10, MUTED, 'start')
    # (나) 반응 후
    b += balance(380, '151.97 g') + flask(450, True, True, True) + paper(508, 124, False)
    b += T(490, 18, '(나) 반응 후', 11.5, INK, weight=700)
    for dx in (-8, 8):
        b += arrow(450 + dx, 64, 450 + dx * 1.8, 36, BLUE, 1.6, 7)
    b += T(470, 46, chs('CO2', 11) + ' 기체가 빠져나간다', 10.5, BLUE, 'start', 700)
    b += T(320, 206, '반응 후 줄어든 질량 = 빠져나간 이산화 탄소의 질량', 11, INK, weight=700)
    return svg(640, 214, b)


# ── 예제·문제 그림 ─────────────────────────────────────────
A_COL, B_COL = ('#4d5a78', '#2f3850'), ('#ffffff', '#8a94a6')


def _atom(cx, cy, r, col):
    gid = _gid()
    fill, stroke = col
    return (f'<defs><radialGradient id="{gid}" cx="0.4" cy="0.36" r="0.68" fx="0.32" fy="0.27">'
            f'<stop offset="0" stop-color="{mix(fill, "#ffffff", 0.55)}"/><stop offset="0.6" stop-color="{fill}"/>'
            f'<stop offset="1" stop-color="{mix(fill, "#000000", 0.12)}"/></radialGradient></defs>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="url(#{gid})" stroke="{stroke}" stroke-width="1"/>')


def _a2(cx, cy, col, r=7):
    return _atom(cx - r * 0.8, cy, r, col) + _atom(cx + r * 0.8, cy, r, col)


def _ab3(cx, cy, r=7):
    o = ''
    for ang in (90, 210, 330):
        a = math.radians(ang)
        o += _atom(cx + r * 1.25 * math.cos(a), cy - r * 1.25 * math.sin(a), r * 0.8, B_COL)
    return o + _atom(cx, cy, r, A_COL)


def fig_q_model():
    """A₂와 B₂가 반응하여 AB₃가 생기는 반응의 입자 모형 (A₂ 3개, B₂ 6개 → AB₃ 4개, A₂ 1개)"""
    b = ''
    for x, head in ((6, '반응 전'), (172, '반응 후')):
        b += rect(x, 22, 146, 100, GAS_BOX, GRAY, 6, 1.2) + T(x + 73, 15, head, 10.5, INK, weight=700)
    b += arrow(154, 72, 170, 72, MUTED, 1.6, 7)
    for x, y in ((34, 44), (84, 70), (34, 100)):
        b += _a2(x, y, A_COL)
    for x, y in ((80, 40), (126, 46), (126, 76), (80, 104), (128, 106), (40, 72)):
        b += _a2(x, y, B_COL)
    for x, y in ((204, 48), (264, 48), (204, 98), (264, 98)):
        b += _ab3(x, y)
    b += _a2(296, 73, A_COL)
    b += _atom(96, 140, 6.5, A_COL) + T(106, 144, 'A', 11, INK, 'start', 700)
    b += _atom(150, 140, 6.5, B_COL) + T(160, 144, 'B', 11, INK, 'start', 700)
    return svg(324, 152, b)


def fig_q_graph():
    """일정량의 묽은 염산 + 마그네슘의 질량을 늘릴 때 발생한 H₂의 부피(0 °C, 1 atm)"""
    g = Graph(300, 204, (0, 0.66), (0, 410), '', chs('H2', 11.5) + ' 부피(mL)', L=40, R=18, Tm=24, B=40)
    g.guide(0.36, 336)
    g.plot([(0, 0), (0.36, 336), (0.6, 336)], BLUE, 2.4)
    for x in (0.12, 0.24, 0.36, 0.48, 0.60):
        y = min(x / 0.12 * 112, 336)
        g.front.append(circle(g.X(x), g.Y(y), 3.4, '#fff', BLUE, 2))
    for x in (0.12, 0.24, 0.36, 0.48, 0.60):
        g.xtick(x, f'{x:.2f}')
    for y in (112, 224, 336):
        g.ytick(y)
    g.front.append(T(g.X(0.66), g.Y(0) + 34, 'Mg 질량(g)', 11.5, INK, 'end'))
    return svg(300, 204, g.render())
