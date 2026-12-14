"""Ⅱ-1 화학 결합의 전기적 성질: 그림

색 약속: (+)극 = 빨강, (−)극 = 파랑, 전자 = 짙은 파랑 점(e⁻), 양이온 = 연한 빨강, 음이온 = 연한 파랑(draw.ion).
전자 껍질 그림(통합과학 복습)은 shell_atom: 원자핵 = 회색 원 안의 +전하, 안쪽 전자 = 회색 점,
가장 바깥 껍질의 전자 = 파랑 점, 다른 원자에서 옮겨 온 전자 = 주황 점.
"""
import math

from draw import *  # noqa: F401,F403

E_COL = '#2c4f9c'
INNER_E = '#9aa3b5'
MOVED_E = ORANGE
SHELL = '#c3cad7'
NUC_FILL, NUC_STROKE = '#eef0f4', '#8a94a6'
WATER, WATER_D = '#dcebfb', '#8fb4e3'
MELT, MELT_D = '#fde7cf', '#e0a868'
GAS = '#ffffff'
NA_METAL = '#c9ced8'
CL2_GAS = '#cfe9a8'


def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 10, 118, 56, '#fff', color, 9, 2)
                + T(x + 59, 34, title, 12.5, color, weight=700) + T(x + 59, 53, subt, 10, MUTED))
    b = node_(4, '① 옥텟 규칙', '통합과학 복습', INK)
    b += node_(134, '② 물의 전기 분해', '공유 결합과 전자', BLUE)
    b += node_(264, '③ 염화 나트륨', '이온 결합과 전자', RED)
    b += node_(394, '④ 이온 결합 물질', '상태와 전기 전도성', ORANGE)
    b += node_(524, '⑤ 결합 구별하기', '전기 전도성으로', GREEN)
    for x in (122, 252, 382, 512):
        b += arrow(x + 1, 38, x + 11, 38, MUTED, 1.6, 6)
    b += line(138, 76, 382, 76, INK, 1.2)
    b += T(260, 92, '전기 에너지로 결합이 끊어진다 → 결합에 전자가 관여한다', 10.5, INK, weight=700)
    return svg(648, 100, b)


# ── 전자 껍질 모형 ─────────────────────────────────────────
def _e_positions(n, R, start=-90, first=False):
    """껍질 하나에 놓일 전자 n개의 위치. 위·오른쪽·아래·왼쪽(start에서 시계 방향)에 하나씩 놓은 뒤 짝을 짓는다.
    첫째 껍질(first)의 전자 2개는 마주 보게 놓는다. 돌려주는 순서 = 채워지는 순서."""
    if first:
        angs = [start, start + 180][:n]
        return [(R * math.cos(math.radians(a)), R * math.sin(math.radians(a))) for a in angs]
    da = 13
    pts = []
    for i in range(n):
        d = i % 4
        a = start + 90 * d
        paired = (d < n - 4)
        if i < 4:
            a = a - da if paired else a
        else:
            a = a + da
        pts.append((R * math.cos(math.radians(a)), R * math.sin(math.radians(a))))
    return pts


def shell_atom(cx, cy, z, shells, r0=8, dr=10, e_r=2.5, start=-90, moved=0):
    """전자 껍질 모형. shells = 껍질별 전자 수(예: [2, 8, 1]). moved = 가장 바깥 껍질에서 옮겨 온 전자 수(주황)"""
    b = ''
    last = len(shells) - 1
    for k, n in enumerate(shells):
        R = r0 + dr * (k + 1)
        b += circle(cx, cy, R, 'none', SHELL, 1)
        pts = _e_positions(n, R, start if k == last else -90, k == 0)
        for i, (ex, ey) in enumerate(pts):
            col = INNER_E if k < last else (MOVED_E if i >= n - moved else E_COL)
            b += circle(cx + ex, cy + ey, e_r, col, 'none', 0)
    b += circle(cx, cy, r0, NUC_FILL, NUC_STROKE, 1)
    b += T(cx, cy + 3, f'+{z}', 8 if z >= 10 else 8.5, MUTED, weight=700)
    return b


def _bracket(cx, cy, R, charge, color):
    """이온의 대괄호와 전하"""
    h = R + 6
    b = (f'<path d="M{cx - R - 2},{cy - h} h-5 v{2 * h} h5 M{cx + R + 2},{cy - h} h5 v{2 * h} h-5" '
         f'fill="none" stroke="{color}" stroke-width="1.6"/>')
    return b + T(cx + R + 14, cy - h + 8, charge, 14, color, weight=700)


def fig_noble():
    """비활성 기체의 전자 배치"""
    b = ''
    for x, z, sh, name, cfg in ((110, 2, [2], '헬륨(He)', '2'), (320, 10, [2, 8], '네온(Ne)', '2, 8'),
                                (530, 18, [2, 8, 8], '아르곤(Ar)', '2, 8, 8')):
        b += shell_atom(x, 54, z, sh)
        b += T(x, 112, name, 11, INK, weight=700) + T(x, 128, '전자 배치 ' + cfg, 10, MUTED)
    return svg(640, 134, b)


def fig_ionic():
    """나트륨 원자와 염소 원자 → 나트륨 이온과 염화 이온"""
    b = ''
    y = 96
    b += shell_atom(80, y, 11, [2, 8, 1], start=0)
    b += shell_atom(220, y, 17, [2, 8, 7], start=-90)
    b += f'<path d="M{122},{y - 8} Q{151},{y - 54} {178},{y - 10}" fill="none" stroke="{ORANGE}" stroke-width="1.8"/>'
    b += arrow(175, y - 16, 179, y - 9, ORANGE, 1.8, 8)
    b += T(151, y - 56, '전자 1개 이동', 10.5, ORANGE, weight=700)
    b += T(80, 156, '나트륨 원자(Na)', 11, INK, weight=700) + T(80, 172, '2, 8, 1', 10, MUTED)
    b += T(220, 156, '염소 원자(Cl)', 11, INK, weight=700) + T(220, 172, '2, 8, 7', 10, MUTED)
    b += arrow(276, y, 318, y, MUTED, 2.2, 10)
    b += shell_atom(390, y, 11, [2, 8], start=0)
    b += _bracket(390, y, 28, '+', RED)
    b += shell_atom(540, y, 17, [2, 8, 8], start=-90, moved=1)
    b += _bracket(540, y, 38, '−', BLUE)
    b += f'<line x1="430" y1="{y}" x2="490" y2="{y}" stroke="{INK}" stroke-width="1.6"/>'
    b += arrow(452, y, 431, y, INK, 1.6, 7) + arrow(468, y, 489, y, INK, 1.6, 7)
    b += T(460, y + 18, '정전기적', 9.5, INK, weight=700) + T(460, y + 30, '인력', 9.5, INK, weight=700)
    b += T(390, 156, '나트륨 이온(' + chs('Na+', 11) + ')', 11, RED, weight=700) + T(390, 172, '2, 8 (Ne과 같다)', 10, MUTED)
    b += T(540, 156, '염화 이온(' + chs('Cl-', 11) + ')', 11, BLUE, weight=700) + T(540, 172, '2, 8, 8 (Ar과 같다)', 10, MUTED)
    return svg(640, 180, b)


def _h_shell(cx, cy, R=18):
    return circle(cx, cy, R, 'none', SHELL, 1) + circle(cx, cy, 8, NUC_FILL, NUC_STROKE, 1) + T(cx, cy + 3, '+1', 8.5, MUTED, weight=700)


def fig_covalent():
    """수소 분자와 물 분자의 공유 결합(전자 껍질 모형)"""
    b = ''
    y = 62
    # (가) H + H → H2
    b += _h_shell(40, y) + circle(58, y, 2.5, E_COL, 'none', 0)
    b += T(80, y + 5, '+', 15, MUTED, weight=700)
    b += _h_shell(120, y) + circle(102, y, 2.5, E_COL, 'none', 0)
    b += arrow(146, y, 176, y, MUTED, 2, 9)
    b += _h_shell(214, y) + _h_shell(242, y)
    b += circle(228, y - 5, 2.5, E_COL, 'none', 0) + circle(228, y + 5, 2.5, E_COL, 'none', 0)
    b += line(228, y + 9, 236, y + 40, GRAY, 1) + T(238, y + 52, '공유 전자쌍', 10, E_COL, weight=700)
    b += T(150, 140, '(가) 수소 분자(' + chs('H2', 11) + '): 각 H가 He과 같은 전자 배치', 10.5, INK, weight=700)
    # (나) 물 분자
    ox, oy, d = 470, 60, 38
    b += circle(ox, oy, 18, 'none', SHELL, 1) + circle(ox, oy, 28, 'none', SHELL, 1)
    for a in (135, 45):
        hx, hy = ox + d * math.cos(math.radians(a)), oy + d * math.sin(math.radians(a))
        b += _h_shell(hx, hy)
        px, py = ox + 24 * math.cos(math.radians(a)), oy + 24 * math.sin(math.radians(a))
        nx, ny = -math.sin(math.radians(a)), math.cos(math.radians(a))
        b += circle(px + 4.5 * nx, py + 4.5 * ny, 2.5, E_COL, 'none', 0) + circle(px - 4.5 * nx, py - 4.5 * ny, 2.5, E_COL, 'none', 0)
    for a in (225, 315):
        for s in (-13, 13):
            aa = math.radians(a + s)
            b += circle(ox + 28 * math.cos(aa), oy + 28 * math.sin(aa), 2.5, E_COL, 'none', 0)
    for a in (0, 180):
        b += circle(ox + 18 * math.cos(math.radians(a)), oy, 2.5, INNER_E, 'none', 0)
    b += circle(ox, oy, 8, NUC_FILL, NUC_STROKE, 1) + T(ox, oy + 3, '+8', 8.5, MUTED, weight=700)
    b += line(ox + 22, oy + 22, ox + 62, oy + 30, GRAY, 1) + T(ox + 64, oy + 34, '공유 전자쌍', 10, E_COL, 'start', 700)
    b += T(470, 140, '(나) 물 분자(' + chs('H2O', 11) + '): O가 Ne과 같은 전자 배치', 10.5, INK, weight=700)
    return svg(640, 148, b)


# ── 2. 물의 전기 분해 ─────────────────────────────────────
def _battery_h(cx, y, w=34):
    """가로로 놓인 전원 장치 기호. 왼쪽 = (−), 오른쪽 = (+)"""
    b = line(cx - 6, y - 7, cx - 6, y + 7, INK, 2.6) + line(cx + 6, y - 13, cx + 6, y + 13, INK, 1.6)
    b += T(cx - 16, y - 10, '−', 13, BLUE, weight=700) + T(cx + 18, y - 12, '+', 13, RED, weight=700)
    return b


def _bubbles(x, y1, y2, n, r=2.2, color=GRAY):
    b = ''
    for i in range(n):
        yy = y2 - (y2 - y1) * (i + 0.5) / n
        xx = x + (4 if i % 2 else -4)
        b += circle(xx, yy, r, '#fff', color, 0.9)
    return b


def _tube(x, top, bottom, gas_h, w=36):
    """물을 채워 거꾸로 세운 시험관. gas_h = 위쪽에 모인 기체의 높이"""
    b = (f'<path d="M{x - w / 2},{bottom} L{x - w / 2},{top + w / 2} A{w / 2},{w / 2} 0 0 1 {x + w / 2},{top + w / 2} '
         f'L{x + w / 2},{bottom}" fill="{WATER}" stroke="none"/>')
    b += (f'<path d="M{x - w / 2 + 1},{top + gas_h} L{x - w / 2 + 1},{top + w / 2} A{w / 2 - 1},{w / 2 - 1} 0 0 1 {x + w / 2 - 1},{top + w / 2} '
          f'L{x + w / 2 - 1},{top + gas_h} Z" fill="{GAS}" stroke="none"/>')
    b += line(x - w / 2 + 1, top + gas_h, x + w / 2 - 1, top + gas_h, WATER_D, 1)
    b += (f'<path d="M{x - w / 2},{bottom} L{x - w / 2},{top + w / 2} A{w / 2},{w / 2} 0 0 1 {x + w / 2},{top + w / 2} '
          f'L{x + w / 2},{bottom}" fill="none" stroke="{INK}" stroke-width="1.4"/>')
    return b


def electrolysis_setup(left='(−)극', right='(+)극', lgas='', rgas='', note=True, w=640, hw=150, off=84):
    """물의 전기 분해 장치: 수조에 물을 채운 시험관 두 개를 거꾸로 세우고, 아래에서 전극을 넣었다.
    hw = 수조 폭의 절반, off = 가운데에서 시험관까지의 거리"""
    b = ''
    cx = w / 2
    lx, rx = cx - off, cx + off
    # 수조
    b += rect(cx - hw, 128, 2 * hw, 92, WATER, 'none', 0, 0)
    b += f'<path d="M{cx - hw},{112} L{cx - hw},{220} L{cx + hw},{220} L{cx + hw},{112}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    b += line(cx - hw, 128, cx + hw, 128, WATER_D, 1)
    # 시험관 (왼쪽 기체가 오른쪽의 2배)
    b += _tube(lx, 34, 196, 70) + _tube(rx, 34, 196, 35)
    # 전극과 기포
    for x in (lx, rx):
        b += rect(x - 3, 168, 6, 52, '#4b5262', 'none', 1, 0)
    b += _bubbles(lx, 110, 164, 6) + _bubbles(rx, 75, 164, 3)
    # 전선과 전원
    b += line(lx, 220, lx, 252, INK, 1.4) + line(lx, 252, cx - 6, 252, INK, 1.4)
    b += line(rx, 220, rx, 252, INK, 1.4) + line(rx, 252, cx + 6, 252, INK, 1.4)
    b += rect(cx - 7, 240, 14, 24, '#fff', 'none', 0, 0) + _battery_h(cx, 252)
    b += T(cx + 34, 245, '전원 장치', 10, MUTED, 'start')
    # 이름표
    b += T(lx - 12, 210, left, 11, BLUE, 'end', 700) + T(rx + 12, 210, right, 11, RED, 'start', 700)
    if note:
        b += line(lx - 18, 66, lx - 52, 60, GRAY, 1) + T(lx - 56, 64, lgas, 11, INK, 'end', 700)
        b += line(rx + 18, 50, rx + 52, 46, GRAY, 1) + T(rx + 56, 50, rgas, 11, INK, 'start', 700)
        b += line(cx + hw, 168, cx + hw + 26, 168, GRAY, 1) + T(cx + hw + 30, 164, '황산 나트륨을', 10, MUTED, 'start')
        b += T(cx + hw + 30, 178, '조금 녹인 물', 10, MUTED, 'start')
    else:
        b += T(lx, 24, lgas, 11, INK, weight=700) + T(rx, 24, rgas, 11, INK, weight=700)
    return b


def fig_electrolysis():
    b = electrolysis_setup(lgas='수소 기체(' + chs('H2', 11) + ')', rgas='산소 기체(' + chs('O2', 11) + ')')
    b += T(150, 196, '모인 기체의 부피비', 11, INK, 'end', 700) + T(150, 214, '수소 : 산소 = 2 : 1', 11, INK, 'end', 700)
    return svg(640, 248, f'<g transform="translate(0,-20)">{b}</g>')


def fig_water_split():
    """2H₂O → 2H₂ + O₂ 분자 모형"""
    b = ''
    y = 52
    b += T(320, 16, eq_t('H2O', 'l', 13, '2') + ' → ' + eq_t('H2', 'g', 13, '2') + ' + ' + eq_t('O2', 'g', 13), 13, INK)
    b += model('H2O', 120, y, 22) + model('H2O', 196, y, 22)
    b += arrow(250, y, 330, y, MUTED, 2.2, 10) + T(290, y - 10, '전기 에너지', 10.5, ORANGE, weight=700)
    b += model('H2', 380, y, 22) + model('H2', 440, y, 22) + T(476, y + 5, '+', 15, MUTED, weight=700)
    b += model('O2', 522, y, 22)
    b += T(158, 96, '물 분자 2개', 10.5, MUTED) + T(410, 96, '수소 분자 2개', 10.5, MUTED) + T(522, 96, '산소 분자 1개', 10.5, MUTED)
    return svg(640, 104, b)


# ── 3. 염화 나트륨의 전기 분해 ─────────────────────────────
def _e_dot(x, y):
    return circle(x, y, 4.2, '#fff', E_COL, 1.2) + T(x, y + 2.6, 'e', 7, E_COL, weight=700)


def fig_molten_nacl():
    """용융 염화 나트륨의 전기 분해: 이온의 이동과 전극에서 생기는 물질"""
    b = ''
    cx = 320
    lx, rx = 232, 408
    # 용기와 녹은 염화 나트륨
    b += rect(cx - 140, 112, 280, 100, MELT, 'none', 0, 0)
    b += f'<path d="M{cx - 140},{96} L{cx - 140},{212} L{cx + 140},{212} L{cx + 140},{96}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    b += line(cx - 140, 112, cx + 140, 112, MELT_D, 1)
    # 전극
    b += rect(lx - 4, 70, 8, 118, '#4b5262', 'none', 1, 0) + rect(rx - 4, 70, 8, 118, '#4b5262', 'none', 1, 0)
    # 전선과 전원 (위)
    b += line(lx, 70, lx, 34, INK, 1.4) + line(lx, 34, cx - 6, 34, INK, 1.4)
    b += line(rx, 70, rx, 34, INK, 1.4) + line(rx, 34, cx + 6, 34, INK, 1.4)
    b += rect(cx - 7, 22, 14, 24, '#fff', 'none', 0, 0) + _battery_h(cx, 34)
    # 전자의 흐름
    b += _e_dot(284, 34) + arrow(274, 34, 256, 34, E_COL, 1.4, 6)
    b += _e_dot(372, 34) + arrow(362, 34, 344, 34, E_COL, 1.4, 6)
    b += _e_dot(lx, 52) + arrow(lx + 8, 46, lx + 8, 60, E_COL, 1.4, 6)
    b += _e_dot(rx, 52) + arrow(rx - 8, 60, rx - 8, 46, E_COL, 1.4, 6)
    # 이온
    for x, y in ((300, 134), (344, 176), (276, 186), (366, 140)):
        b += ion(x, y, 9, '+', chs('Na+', 7.5), 7.5)
        b += arrow(x - 12, y, x - 24, y, RED, 1.4, 6)
    for x, y in ((330, 156), (290, 160), (352, 120), (318, 196)):
        b += ion(x, y, 9, '-', chs('Cl-', 7.5), 7.5)
        b += arrow(x + 12, y, x + 24, y, BLUE, 1.4, 6)
    # 전극에서 생기는 물질
    for y in (128, 150, 172):
        b += circle(lx - 10, y, 4.5, NA_METAL, '#7d8596', 1)
    for y, r in ((90, 4.5), (118, 4), (146, 3.5), (172, 3)):
        b += circle(rx + 10, y, r, CL2_GAS, '#6d9a3a', 1)
    b += T(lx - 10, 64, '(−)극', 11, BLUE, 'end', 700) + T(rx + 10, 64, '(+)극', 11, RED, 'start', 700)
    b += line(lx - 15, 150, cx - 146, 150, GRAY, 1)
    b += T(cx - 150, 146, '나트륨(Na)', 10.5, INK, 'end', 700) + T(cx - 150, 160, '생성', 10, MUTED, 'end')
    b += line(rx + 14, 146, cx + 146, 146, GRAY, 1)
    b += T(cx + 150, 142, '염소 기체(' + chs('Cl2', 10.5) + ')', 10.5, INK, 'start', 700) + T(cx + 150, 156, '발생', 10, MUTED, 'start')
    b += T(cx, 230, '가열하여 녹인 염화 나트륨(녹는점 801 °C)', 10.5, MUTED)
    b += T(cx, 250, chs('Na+', 10.5) + '은 (−)극으로, ' + chs('Cl-', 10.5) + '은 (+)극으로 이동한다.', 10.5, INK, weight=700)
    return svg(640, 258, b)


# ── 4. 이온 결합 물질의 성질 ──────────────────────────────
def _bulb(cx, cy, on):
    b = ''
    if on:
        for a in range(0, 360, 45):
            ra = math.radians(a)
            b += line(cx + 12 * math.cos(ra), cy + 12 * math.sin(ra), cx + 17 * math.cos(ra), cy + 17 * math.sin(ra), '#e8b923', 1.4)
    b += circle(cx, cy, 8.5, '#ffe680' if on else '#eef0f4', '#a8861a' if on else GRAY, 1.3)
    return b


def _cell(x0, kind):
    """전기 전도성 측정: 전극 두 개 + 전구 + 전지. kind = 'solid', 'melt', 'aq'"""
    b = ''
    y0 = 60
    fill = {'solid': '#f6f7fa', 'melt': MELT, 'aq': WATER}[kind]
    b += rect(x0 + 18, y0, 164, 84, fill, 'none', 0, 0)
    b += f'<path d="M{x0 + 18},{y0 - 12} L{x0 + 18},{y0 + 84} L{x0 + 182},{y0 + 84} L{x0 + 182},{y0 - 12}" fill="none" stroke="{INK}" stroke-width="1.4"/>'
    lx, rx = x0 + 42, x0 + 158
    b += rect(lx - 3, y0 - 30, 6, 100, '#4b5262', 'none', 1, 0) + rect(rx - 3, y0 - 30, 6, 100, '#4b5262', 'none', 1, 0)
    b += line(lx, y0 - 30, lx, 14, INK, 1.2) + line(rx, y0 - 30, rx, 14, INK, 1.2)
    b += line(lx, 14, x0 + 82, 14, INK, 1.2) + line(x0 + 118, 14, rx, 14, INK, 1.2)
    b += line(x0 + 82, 14, x0 + 91, 14, INK, 1.2)
    b += _bulb(x0 + 100, 14, kind != 'solid')
    b += line(x0 + 109, 14, x0 + 118, 14, INK, 1.2)
    if kind == 'solid':
        for i in range(5):
            for j in range(3):
                s = '+' if (i + j) % 2 == 0 else '-'
                b += ion(x0 + 64 + i * 18, y0 + 24 + j * 18, 8.5, s)
    else:
        pts = [(70, 22, '+'), (104, 30, '-'), (134, 20, '+'), (82, 56, '-'), (118, 62, '+'), (146, 52, '-')]
        for px, py, s in pts:
            b += ion(x0 + px, y0 + py, 8.5, s)
            if kind == 'aq':
                for a in (30, 150, 270):
                    ra = math.radians(a)
                    b += circle(x0 + px + 13 * math.cos(ra), y0 + py + 13 * math.sin(ra), 2.6, '#9cc0e8', 'none', 0)
            dx = -10 if s == '+' else 10
            b += arrow(x0 + px + dx * 1.1, y0 + py, x0 + px + dx * 2.1, y0 + py, RED if s == '+' else BLUE, 1.2, 5)
    return b


def fig_states():
    b = ''
    specs = [(0, 'solid', '(가) 고체', '이온이 제자리에 고정 → 전류 ×'),
             (220, 'melt', '(나) 액체(용융액)', '이온이 움직인다 → 전류 ○'),
             (440, 'aq', '(다) 수용액', '이온이 움직인다 → 전류 ○')]
    for x0, kind, t1, t2 in specs:
        b += _cell(x0, kind)
        b += T(x0 + 100, 166, t1, 11, INK, weight=700) + T(x0 + 100, 182, t2, 10, MUTED)
    b += T(560, 196, '작은 파랑 점 = 물 분자', 9, MUTED)
    return svg(640, 200, b)


def _row(x0, y, n, start, r=11, dx=0):
    b = ''
    for i in range(n):
        s = '+' if (i + start) % 2 == 0 else '-'
        b += ion(x0 + i * 2 * r + dx, y, r, s)
    return b


def fig_cleave():
    """이온 결정에 힘을 가하면 같은 전하끼리 마주 보게 되어 쪼개진다"""
    b = ''
    r = 11
    # (가)
    x0, y0 = 40, 40
    for j in range(3):
        b += _row(x0, y0 + j * 2 * r, 6, j)
    b += arrow(x0 - 30, y0, x0 - 14, y0, ORANGE, 2.6, 9)
    b += T(x0 - 34, y0 - 16, '힘', 11, ORANGE, 'start', 700)
    b += T(150, 130, '(가) 층을 밀면', 11, INK, weight=700)
    b += arrow(290, 62, 330, 62, MUTED, 2.2, 10)
    # (나) 맨 위층이 한 칸 밀림
    x0 = 380
    b += _row(x0, y0 - 14, 6, 0, dx=2 * r)
    for j in (1, 2):
        b += _row(x0, y0 + j * 2 * r, 6, j)
    for i in range(1, 6):
        x = x0 + i * 2 * r
        b += arrow(x, y0 + 4, x, y0 - 4, RED, 1.3, 5) + arrow(x, y0 + 4, x, y0 + 12, RED, 1.3, 5)
    b += T(512, y0 - 32, '같은 전하끼리 마주 보아 반발한다', 10, RED, weight=700)
    b += T(500, 130, '(나) 반발력으로 쪼개진다', 11, INK, weight=700)
    return svg(640, 138, b)


# ── 5. 금속과 자유 전자 ───────────────────────────────────
def fig_metal():
    """금속 양이온과 자유 전자, 전압을 걸었을 때 자유 전자의 이동"""
    b = ''
    import random
    rnd = random.Random(7)
    for k, (x0, title, flow) in enumerate(((20, '(가) 금속 양이온과 자유 전자', False), (340, '(나) 전압을 걸면 자유 전자가 (+)극 쪽으로 이동', True))):
        b += rect(x0, 30, 280, 92, '#f3f4f7', GRAY, 6, 1)
        for i in range(7):
            for j in range(3):
                b += ion(x0 + 28 + i * 38, 52 + j * 26, 9, '+')
        for i in range(16):
            ex = x0 + 18 + rnd.random() * 244
            ey = 40 + rnd.random() * 72
            b += circle(ex, ey, 2.8, E_COL, 'none', 0)
            if flow and i % 2 == 0:
                b += arrow(ex + 4, ey, ex + 16, ey, E_COL, 1.1, 4.5)
        b += T(x0 + 140, 140, title, 10.5, INK, weight=700)
        if flow:
            b += T(x0 - 6, 80, '−', 15, BLUE, 'end', 700) + T(x0 + 288, 80, '+', 15, RED, 'start', 700)
    b += circle(30, 160, 6, CATION[0], CATION[1], 1.2) + T(40, 164, '금속 양이온', 10, MUTED, 'start')
    b += circle(120, 160, 2.8, E_COL, 'none', 0) + T(128, 164, '자유 전자', 10, MUTED, 'start')
    return svg(640, 170, b)


# ── 문제 그림 ─────────────────────────────────────────────
def fig_q_electrolysis():
    """문제: 물의 전기 분해 장치 (기체 A, B). 문제 쪽 높이를 줄이려고 본문 장치보다 낮게 그린다."""
    cx, hw, off = 120, 92, 50
    lx, rx = cx - off, cx + off
    b = rect(cx - hw, 98, 2 * hw, 60, WATER, 'none', 0, 0)
    b += f'<path d="M{cx - hw},86 L{cx - hw},158 L{cx + hw},158 L{cx + hw},86" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    b += line(cx - hw, 98, cx + hw, 98, WATER_D, 1)
    b += _tube(lx, 22, 140, 52, 30) + _tube(rx, 22, 140, 26, 30)
    for x in (lx, rx):
        b += rect(x - 3, 118, 6, 40, '#4b5262', 'none', 1, 0)
    b += _bubbles(lx, 80, 114, 4) + _bubbles(rx, 54, 114, 3)
    b += line(lx, 158, lx, 176, INK, 1.4) + line(lx, 176, cx - 6, 176, INK, 1.4)
    b += line(rx, 158, rx, 176, INK, 1.4) + line(rx, 176, cx + 6, 176, INK, 1.4)
    b += rect(cx - 7, 162, 14, 28, '#fff', 'none', 0, 0) + _battery_h(cx, 176)
    b += T(lx - 10, 150, '(가)', 11, BLUE, 'end', 700) + T(rx + 10, 150, '(나)', 11, RED, 'start', 700)
    b += T(lx, 13, '기체 A', 11, INK, weight=700) + T(rx, 13, '기체 B', 11, INK, weight=700)
    return svg(240, 192, b)


def fig_q_shells():
    """문제: 원자 X와 Y의 전자 배치"""
    b = shell_atom(55, 52, 12, [2, 8, 2]) + shell_atom(165, 52, 8, [2, 6])
    b += T(55, 108, 'X', 12, INK, weight=700) + T(165, 108, 'Y', 12, INK, weight=700)
    return svg(220, 114, b)
