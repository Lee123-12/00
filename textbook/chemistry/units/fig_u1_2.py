"""Ⅰ-2 물질의 양과 몰: 그림

색 약속: 몰(mol) = 초록, 입자 수 = 파랑, 질량 = 주황, 기체의 부피 = 보라. 분자 모형은 채움 모형(draw.model).
"""
import math

from draw import *  # noqa: F401,F403

MOLE, COUNT, MASS, VOL = GREEN, BLUE, ORANGE, PURPLE
GAS_BOX = '#f4f8fe'


def sci_t(m, e, size=11):
    """그림 글자 속 m×10^e"""
    e = str(e).replace('-', '−')
    return f'{m}×10<tspan dy="-{size * 0.4:.1f}" font-size="{size * 0.72:.1f}">{e}</tspan><tspan dy="{size * 0.4:.1f}">​</tspan>'


def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 10, 118, 56, '#fff', color, 9, 2)
                + T(x + 59, 34, title, 12.5, color, weight=700) + T(x + 59, 53, subt, 10, MUTED))
    b = node_(4, '① 원자량', '상대적인 질량', INK)
    b += node_(134, '② 몰', sci_t('6.02', 23, 10) + '개 묶음', MOLE)
    b += node_(264, '③ 몰 질량', '1몰의 질량(g/mol)', MASS)
    b += node_(394, '④ 기체의 부피', '같은 온도·압력', VOL)
    b += node_(524, '⑤ 환산', '몰을 중심으로', MOLE)
    for x in (122, 252, 382, 512):
        b += arrow(x + 1, 38, x + 11, 38, MUTED, 1.6, 6)
    b += line(138, 76, 640, 76, MOLE, 1.2)
    b += T(389, 92, '몰은 입자 수, 질량, 기체의 부피를 잇는 다리', 10.5, MOLE, weight=700)
    return svg(648, 100, b)


# ── 1. 원자량 ────────────────────────────────────────────
def _balance(cx, y, left, right, w=230):
    """양팔 저울(평형). left/right = 접시 위에 놓을 SVG"""
    b = poly([(cx, y + 6), (cx - 14, y + 60), (cx + 14, y + 60)], '#c9ced8', INK, 1.2)
    b += rect(cx - 40, y + 60, 80, 7, '#9aa3b5', INK, 2, 1)
    b += rect(cx - w / 2, y, w, 6, '#9aa3b5', INK, 3, 1.2)
    b += circle(cx, y + 3, 3, INK, 'none', 0)
    for px in (cx - w / 2 + 34, cx + w / 2 - 34):
        b += line(px, y + 6, px, y + 24, INK, 1.2)
        b += f'<path d="M{px - 44},{y + 24} L{px + 44},{y + 24} Q{px},{y + 40} {px - 44},{y + 24} Z" fill="#e5e8ee" stroke="{INK}" stroke-width="1.2"/>'
    return b + left + right


def _pile(cx, base, el, n, r, per_row):
    """접시 위에 원자 공을 층층이 쌓는다"""
    b = ''
    rows = [per_row - (k % 2) for k in range(10)]
    k = 0
    row = 0
    while k < n:
        m = min(rows[row], n - k)
        y = base - r - row * (r * 1.7)
        x0 = cx - (m - 1) * r
        b += ''.join(ball(x0 + i * 2 * r, y, r, el, r >= 8) for i in range(m))
        k += m
        row += 1
    return b


def fig_balance():
    b = ''
    # (가) C 1개 = H 12개
    cx, y = 160, 70
    b += _balance(cx, y, _pile(cx - 81, y + 24, 'C', 1, 15, 1), _pile(cx + 81, y + 24, 'H', 12, 6.5, 5))
    b += T(cx - 81, y - 30, '탄소 원자 1개', 10.5, INK, weight=700) + T(cx + 81, y - 52, '수소 원자 12개', 10.5, INK, weight=700)
    b += T(cx, 162, '(가) 탄소 원자 1개의 질량 = 수소 원자 12개의 질량', 10.5, INK, weight=700)
    # (나) O 3개 = C 4개
    cx = 480
    b += _balance(cx, y, _pile(cx - 81, y + 24, 'O', 3, 12, 2), _pile(cx + 81, y + 24, 'C', 4, 11.5, 3))
    b += T(cx - 81, y - 44, '산소 원자 3개', 10.5, INK, weight=700) + T(cx + 81, y - 44, '탄소 원자 4개', 10.5, INK, weight=700)
    b += T(cx, 162, '(나) 산소 원자 3개의 질량 = 탄소 원자 4개의 질량', 10.5, INK, weight=700)
    return svg(640, 170, b)


# ── 2. 몰 ────────────────────────────────────────────────
def _pencil(x, y, h=46, color='#f2c84b'):
    return (rect(x, y + 8, 6, h - 8, color, '#a8841c', 0, 0.8)
            + poly([(x, y + 8), (x + 6, y + 8), (x + 3, y)], '#efd9b0', '#a8841c', 0.8)
            + poly([(x + 2, y + 2.7), (x + 4, y + 2.7), (x + 3, y)], INK))


def fig_bundle():
    b = ''
    boxes = [(6, '연필 1다스', '12자루'), (166, '달걀 1판', '30개'), (326, '종이 1연', '500장'), (486, '물질 1몰', sci_t('6.02', 23, 11) + '개')]
    for x, t1, t2 in boxes:
        col = MOLE if '몰' in t1 else INK
        b += rect(x, 6, 148, 96, '#fff', '#c9d2e3' if col == INK else MOLE, 8, 1.4 if col == INK else 2)
        b += T(x + 74, 120, t1, 11, col, weight=700) + T(x + 74, 136, t2, 11, col, weight=700)
    # 연필 12자루
    for i in range(12):
        b += _pencil(26 + i * 9, 30, 52, ['#f2c84b', '#e2463f', '#4a78d8'][i % 3])
    # 달걀 30개 (6×5 판)
    b += rect(182, 22, 116, 64, '#e9dcc6', '#b8a07a', 4, 1)
    for i in range(6):
        for j in range(5):
            b += f'<ellipse cx="{193 + i * 19}" cy="{30 + j * 12.2:.1f}" rx="7.5" ry="5.6" fill="#fbf3e4" stroke="#c9b79a" stroke-width="0.8"/>'
    # 종이 500장 묶음
    for k in range(9):
        b += f'<path d="M{356 + k * 0.8:.1f},{82 - k * 6} l60,-10 l30,12 l-60,10 Z" fill="#ffffff" stroke="#9aa3b5" stroke-width="0.8"/>'
    b += rect(352, 82, 92, 6, '#e5e8ee', 'none', 0, 0)
    # 1몰: 셀 수 없이 많은 분자
    import random
    rnd = random.Random(3)
    for _ in range(70):
        x, y = 494 + rnd.random() * 132, 14 + rnd.random() * 80
        b += circle(x, y, 2.6, mix(BLUE, '#ffffff', rnd.random() * 0.5), 'none', 0)
    b += T(560, 60, '…', 16, MUTED)
    return svg(640, 142, b)


def _dish(cx, base, w=86):
    return (f'<path d="M{cx - w / 2},{base - 10} Q{cx},{base + 8} {cx + w / 2},{base - 10}" fill="#eef1f6" stroke="{INK}" stroke-width="1.2"/>')


def fig_mol_samples():
    """여러 물질 1몰의 질량"""
    b = ''
    items = [(80, 'C', '탄소', '12 g'), (240, 'H2O', '물', '18 g'), (400, 'NaCl', '염화 나트륨', '58.5 g'), (560, 'C12H22O11', '설탕', '342 g')]
    base = 90
    # 탄소: 검은 덩어리
    b += _dish(80, base) + poly([(66, base - 8), (72, base - 22), (88, base - 25), (96, base - 12), (92, base - 6), (70, base - 5)], '#3b3f48', '#202329', 1)
    # 물 18 mL: 작은 눈금실린더
    cx = 240
    b += rect(cx - 13, base - 74, 26, 74, '#ffffff', INK, 2, 1.2)
    b += rect(cx - 12, base - 26, 24, 25, '#cfe4f7', 'none', 0, 0)
    for k in range(7):
        b += line(cx + 4, base - 10 - k * 9, cx + 12, base - 10 - k * 9, MUTED, 0.8)
    b += T(cx + 18, base - 22, '18 mL', 9.5, BLUE, 'start', 700)
    # 염화 나트륨: 흰 결정 더미
    cx = 400
    b += _dish(cx, base)
    import random
    rnd = random.Random(5)
    for k in range(28):
        x = cx - 26 + rnd.random() * 52
        h = 22 * (1 - abs(x - cx) / 30)
        y = base - 8 - rnd.random() * max(h, 3)
        b += rect(x - 3, y - 3, 6, 6, '#ffffff', '#9aa3b5', 0.5, 0.8)
    # 설탕: 큰 더미
    cx = 560
    b += _dish(cx, base, 110)
    b += f'<path d="M{cx - 46},{base - 6} Q{cx},{base - 70} {cx + 46},{base - 6} Z" fill="#fbf7ee" stroke="#c9b79a" stroke-width="1"/>'
    for k in range(40):
        x = cx - 34 + rnd.random() * 68
        top = base - 6 - 30 * (1 - ((x - cx) / 46) ** 2)
        y = base - 9 - rnd.random() * (base - 9 - top)
        b += rect(x - 1.6, y - 1.6, 3.2, 3.2, '#ffffff', '#d6c8a8', 0.3, 0.5)
    for cx, f, name, m in items:
        b += T(cx, base + 22, name + '(' + chs(f, 11) + ')', 11, INK, weight=700)
        b += T(cx, base + 40, '1몰 = ' + m, 11, MASS, weight=700)
    b += T(320, base + 60, '모두 입자가 ' + sci_t('6.02', 23, 10.5) + '개씩 들어 있지만, 질량은 서로 다르다.', 10.5, MUTED)
    return svg(640, base + 66, b)


# ── 4. 기체의 부피 ────────────────────────────────────────
def _gas_box(x, y, w, h, name, positions, s=16, label=''):
    b = rect(x, y, w, h, GAS_BOX, VOL, 4, 1.4)
    for px, py in positions:
        b += model(name, x + px * w, y + py * h, s)
    if label:
        b += T(x + w / 2, y + h + 18, label, 11, INK, weight=700)
    return b


POS6 = [(0.27, 0.2), (0.73, 0.26), (0.3, 0.5), (0.72, 0.55), (0.27, 0.82), (0.7, 0.84)]


def fig_avogadro():
    b = ''
    for i, (name, lab, m) in enumerate([('H2', '수소', '2 g'), ('O2', '산소', '32 g'), ('CO2', '이산화 탄소', '44 g')]):
        x = 10 + i * 128
        b += _gas_box(x, 14, 112, 104, name, POS6, 13 if name == 'CO2' else 15)
        b += T(x + 56, 138, lab + '(' + chs(name, 11) + ')', 11, INK, weight=700)
        b += T(x + 56, 156, '1몰이면 ' + m, 10.5, MASS, weight=700)
    b += T(196, 180, '같은 온도·압력·부피 → 분자 수가 같다(몰수가 같다).', 10.5, VOL, weight=700)
    # 22.4 L 정육면체
    x, y, a, d = 448, 30, 92, 32
    b += poly([(x, y), (x + a, y), (x + a + d, y - d * 0.6), (x + d, y - d * 0.6)], '#e6e0f3', VOL, 1.3)
    b += poly([(x + a, y), (x + a + d, y - d * 0.6), (x + a + d, y + a - d * 0.6), (x + a, y + a)], '#d6cdec', VOL, 1.3)
    b += rect(x, y, a, a, '#f1edf9', VOL, 0, 1.3)
    b += model('N2', x + 28, y + 26, 13) + model('O2', x + 64, y + 48, 13) + model('CO2', x + 36, y + 70, 12)
    b += dim(x, x + a, y + a + 14, '약 28.2 cm', VOL, True, 10)
    b += T(x + a / 2 + d / 2, 166, '0 °C, 1 atm에서', 10.5, INK, weight=700)
    b += T(x + a / 2 + d / 2, 182, '기체 1몰의 부피 = 22.4 L', 10.5, VOL, weight=700)
    return svg(640, 190, b)


# ── 5. 환산 ──────────────────────────────────────────────
def fig_mole_map():
    b = ''
    cx, cy = 320, 62
    b += circle(cx, cy, 44, '#e3f3e9', MOLE, 2.4)
    b += T(cx, cy - 2, '몰', 17, MOLE, weight=700) + T(cx, cy + 18, '(mol)', 11, MOLE, weight=700)

    def node_(x, y, t1, t2, col):
        return (rect(x - 70, y - 26, 140, 52, '#fff', col, 9, 2)
                + T(x, y - 4, t1, 12.5, col, weight=700) + T(x, y + 15, t2, 10, MUTED))
    b += node_(84, cy, '입자 수', '원자·분자·이온의 개수', COUNT)
    b += node_(556, cy, '질량', 'g', MASS)
    b += node_(320, 170, '기체의 부피', 'L', VOL)
    # 입자 수 ↔ 몰
    b += arrow(158, cy - 10, 272, cy - 10, COUNT, 2, 9) + T(215, cy - 18, '÷ ' + sci_t('6.02', 23, 11), 11, COUNT, weight=700)
    b += arrow(272, cy + 10, 158, cy + 10, COUNT, 2, 9) + T(215, cy + 28, '× ' + sci_t('6.02', 23, 11), 11, COUNT, weight=700)
    # 질량 ↔ 몰
    b += arrow(482, cy - 10, 368, cy - 10, MASS, 2, 9) + T(425, cy - 18, '÷ 몰 질량', 11, MASS, weight=700)
    b += arrow(368, cy + 10, 482, cy + 10, MASS, 2, 9) + T(425, cy + 28, '× 몰 질량', 11, MASS, weight=700)
    # 부피 ↔ 몰
    b += arrow(310, 142, 310, 108, VOL, 2, 9) + T(302, 130, '÷ 22.4 L/mol', 10.5, VOL, 'end', 700)
    b += arrow(330, 108, 330, 142, VOL, 2, 9) + T(338, 130, '× 22.4 L/mol', 10.5, VOL, 'start', 700)
    b += T(556, 166, '(기체의 부피는', 9.5, MUTED) + T(556, 180, '0 °C, 1 atm일 때)', 9.5, MUTED)
    return svg(640, 200, b)


def fig_atom_count():
    """분자 1몰 속 원자의 몰수, 이온 결합 물질 1몰 속 이온의 몰수"""
    b = ''
    # 물
    b += model('H2O', 60, 46, 22)
    b += T(60, 92, '물 1몰', 11, INK, weight=700)
    b += arrow(98, 46, 128, 46, MUTED, 1.6, 7)
    b += ball(150, 32, 9, 'H') + ball(172, 32, 9, 'H') + T(196, 37, '2몰', 11, MOLE, 'start', 700)
    b += ball(150, 62, 12, 'O') + T(170, 67, '1몰', 11, MOLE, 'start', 700)
    b += T(158, 92, '원자 3몰', 11, MOLE, weight=700)
    # 암모니아
    x = 300
    b += model('NH3', x - 40, 46, 22)
    b += T(x - 40, 92, '암모니아 1몰', 11, INK, weight=700)
    b += arrow(x - 4, 46, x + 26, 46, MUTED, 1.6, 7)
    b += ball(x + 46, 30, 12, 'N') + T(x + 66, 35, '1몰', 11, MOLE, 'start', 700)
    b += ball(x + 40, 60, 8.5, 'H') + ball(x + 58, 60, 8.5, 'H') + ball(x + 76, 60, 8.5, 'H') + T(x + 92, 65, '3몰', 11, MOLE, 'start', 700)
    b += T(x + 62, 92, '원자 4몰', 11, MOLE, weight=700)
    # 염화 나트륨
    x = 520
    for i in range(3):
        for j in range(3):
            px, py = x - 70 + i * 18, 28 + j * 18
            b += ion(px, py, 8.5, '+' if (i + j) % 2 == 0 else '-', 'Na' if (i + j) % 2 == 0 else 'Cl', 6.5)
    b += T(x - 52, 92, '염화 나트륨 1몰', 11, INK, weight=700)
    b += arrow(x - 4, 46, x + 22, 46, MUTED, 1.6, 7)
    b += ion(x + 42, 30, 10, '+', chs('Na+', 7), 7) + T(x + 58, 35, '1몰', 11, MOLE, 'start', 700)
    b += ion(x + 42, 60, 10, '-', chs('Cl-', 7), 7) + T(x + 58, 65, '1몰', 11, MOLE, 'start', 700)
    b += T(x + 50, 92, '이온 2몰', 11, MOLE, weight=700)
    return svg(640, 100, b)


# ── 예제·문제 그림 ─────────────────────────────────────────
def fig_q_containers():
    """같은 온도와 압력에서 기체 (가)와 (나)가 든 용기"""
    b = ''
    pos_a = [(0.25, 0.3), (0.72, 0.28), (0.3, 0.72), (0.72, 0.72)]
    pos_b = [(0.15, 0.28), (0.4, 0.22), (0.65, 0.3), (0.88, 0.24), (0.16, 0.72), (0.4, 0.78), (0.64, 0.7), (0.87, 0.78)]
    b += _gas_box(8, 10, 100, 92, 'CH4', pos_a, 15)
    b += T(58, 122, '(가) ' + chs('CH4', 11) + ', 부피 ' + I('V'), 11, INK, weight=700)
    b += _gas_box(136, 10, 180, 92, 'O2', pos_b, 15)
    b += T(226, 122, '(나) ' + chs('O2', 11) + ', 부피 2' + I('V'), 11, INK, weight=700)
    return svg(324, 130, b)
