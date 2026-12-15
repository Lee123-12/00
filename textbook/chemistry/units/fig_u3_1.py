"""Ⅲ-1 가역 반응과 화학 평형: 그림

색 약속(대단원 Ⅲ에서 계속 쓴다): 정반응 = 초록, 역반응 = 보라, 반응물의 농도 = 파랑, 생성물의 농도 = 주황,
평형 상태 구간 = 연회색 바탕과 회색 점선. 이산화 질소(NO2) 기체 = 적갈색(많을수록 진하게), 사산화 이질소(N2O4) = 무색.
물·수용액 = 연파랑(Ⅱ-1과 같다).
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u2_1 import WATER, WATER_D

FWD, REV = GREEN, PURPLE          # 정반응, 역반응
REACT, PROD = BLUE, ORANGE        # 반응물의 농도, 생성물의 농도
EQ_BG = '#eef0f5'                 # 평형 상태 구간 바탕
NO2_GAS = '#b4532a'               # 이산화 질소의 적갈색
CU_BLUE, CU_EDGE = '#2f78d0', '#1d55a0'   # 황산 구리(II) 오수화물의 푸른색
LIME, LIME_D = '#ece4cf', '#d3c7a7'       # 석회암
GLASS = '#6b7385'


# ── 공용 도구 ─────────────────────────────────────────────
def eqarrow(x, y, w=34, gap=3.2, head=7):
    """가역 반응 화살표 ⇌ : 위쪽 = 정반응(초록, 오른쪽), 아래쪽 = 역반응(보라, 왼쪽)"""
    y1, y2 = y - gap, y + gap
    return (line(x, y1, x + w - 1, y1, FWD, 1.8)
            + poly([(x + w, y1), (x + w - head, y1 - head * 0.6), (x + w - head, y1)], FWD)
            + line(x + 1, y2, x + w, y2, REV, 1.8)
            + poly([(x, y2), (x + head, y2 + head * 0.6), (x + head, y2)], REV))


def eqline(x, y, left, right, size=13, w=34):
    """그림 속 가역 반응식 한 줄: left ⇌ right. x = 화살표 가운데"""
    return (T(x - w / 2 - 6, y, left, size, INK, 'end') + eqarrow(x - w / 2, y - size * 0.36, w)
            + T(x + w / 2 + 6, y, right, size, INK, 'start'))


def ease(t, te):
    """0에서 출발해 te에서 1에 닿고 그 뒤로는 1인 매끄러운 곡선 (평형에 다가가는 모양)"""
    u = min(max(t / te, 0), 1)
    return 1 - (1 - u) ** 2


def curve(f, x0=0, x1=10, n=80):
    return [(x0 + (x1 - x0) * k / n, f(x0 + (x1 - x0) * k / n)) for k in range(n + 1)]


def eq_band(g, te, label=True):
    """그래프의 평형 상태 구간: 연회색 바탕 + 회색 점선 + '평형 상태'"""
    x0, x1 = g.X(te), g.X(g.x1)
    y0, y1 = g.Y(g.y1), g.Y(0)
    g.back.append(rect(round(x0, 1), round(y0, 1), round(x1 - x0, 1), round(y1 - y0, 1), EQ_BG, 'none', 0, 0))
    g.back.append(line(x0, y0, x0, y1, GRAY, 1.1, '4 3'))
    if label:
        g.front.append(T((x0 + x1) / 2, y0 + 14, '평형 상태', 10.5, MUTED, weight=700))
    return g


def tt(n):
    """그래프 속 시각 t₁, t₂ …"""
    return sb('t', n)


def _drop(x, y, r=3.2, fill=WATER_D):
    """물방울 (x, y = 둥근 아랫부분의 중심)"""
    return (f'<path d="M{x:.1f},{y - r * 2.4:.1f} C{x + r * 0.5:.1f},{y - r * 1.2:.1f} {x + r:.1f},{y - r * 0.6:.1f} '
            f'{x + r:.1f},{y:.1f} A{r},{r} 0 0 1 {x - r:.1f},{y:.1f} C{x - r:.1f},{y - r * 0.6:.1f} '
            f'{x - r * 0.5:.1f},{y - r * 1.2:.1f} {x:.1f},{y - r * 2.4:.1f} Z" fill="{fill}"/>')


def _flame(x, y, s=1.0, outer='#f4a340', edge=ORANGE, inner='#fde29a'):
    """작은 불꽃 (x, y = 불꽃 아래 가운데)"""
    o = (f'<path d="M{x},{y} C{x - 9 * s},{y - 4 * s} {x - 6 * s},{y - 14 * s} {x},{y - 22 * s} '
         f'C{x + 6 * s},{y - 14 * s} {x + 9 * s},{y - 4 * s} {x},{y} Z" fill="{outer}" stroke="{edge}" stroke-width="1"/>')
    i = (f'<path d="M{x},{y - 1} C{x - 4 * s},{y - 3 * s} {x - 3 * s},{y - 9 * s} {x},{y - 13 * s} '
         f'C{x + 3 * s},{y - 9 * s} {x + 4 * s},{y - 3 * s} {x},{y - 1} Z" fill="{inner}"/>')
    return o + i


def _dropper(x, y, s=1.0):
    """스포이트 (x, y = 끝, s = 크기)"""
    return (rect(x - 4 * s, y - 34 * s, 8 * s, 26 * s, '#eef3fb', GLASS, 2, 1.1)
            + poly([(x - 4 * s, y - 8 * s), (x + 4 * s, y - 8 * s), (x + 1.5 * s, y), (x - 1.5 * s, y)], '#eef3fb', GLASS, 1.1)
            + rect(x - 5.5 * s, y - 46 * s, 11 * s, 13 * s, '#e0736b', '#a04a43', 4 * s, 1))


def _testtube(x, top, h=92, w=28, liquid=WATER, level=0.55):
    """위가 열린 시험관과 액체. 액체 윗면의 높이를 돌려준다."""
    r = w / 2
    bot = top + h - r
    ys = top + h * (1 - level)
    b = (f'<path d="M{x - r + 1},{ys:.1f} V{bot} A{r - 1},{r - 1} 0 0 0 {x + r - 1},{bot} V{ys:.1f} Z" fill="{liquid}"/>'
         + line(x - r + 1, ys, x + r - 1, ys, WATER_D, 0.9)
         + f'<path d="M{x - r},{top} V{bot} A{r},{r} 0 0 0 {x + r},{bot} V{top}" fill="none" stroke="{GLASS}" stroke-width="1.4"/>'
         + line(x - r - 3, top, x + r + 3, top, GLASS, 1.4))
    return b, ys


# 분자 모형 아이콘 (작아서 원소 기호는 쓰지 않는다)
def no2(x, y, s=1.0):
    """이산화 질소: 굽은 형 (O–N–O 약 134°)"""
    d, ro, rn = 6.2 * s, round(4.3 * s, 1), round(4.6 * s, 1)
    a = math.radians(67)
    dx, dy = d * math.sin(a), d * math.cos(a)
    return ball(x - dx, y + dy, ro, 'O', False) + ball(x + dx, y + dy, ro, 'O', False) + ball(x, y - 1, rn, 'N', False)


def n2o4(x, y, s=1.0):
    """사산화 이질소: 두 NO2가 N–N 결합으로 이어진 평면 분자"""
    dn, d = 4.2 * s, 6.2 * s
    ro, rn = round(4.3 * s, 1), round(4.6 * s, 1)
    ox, oy = d * 0.391, d * 0.921
    b = ''
    for sx in (-1, 1):
        for sy in (-1, 1):
            b += ball(x + sx * (dn + ox), y + sy * oy, ro, 'O', False)
    return b + ball(x - dn, y, rn, 'N', False) + ball(x + dn, y, rn, 'N', False)


def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 10, 148, 56, '#fff', color, 9, 2)
                + T(x + 74, 34, title, 12.5, color, weight=700) + T(x + 74, 53, subt, 10, MUTED))
    b = node_(2, '① 가역 반응', '정반응·역반응이 모두 일어남', BLUE)
    b += node_(168, '② 속도의 변화', '정반응 감소·역반응 증가', GREEN)
    b += node_(334, '③ 화학 평형 상태', '정반응 속도 = 역반응 속도', PURPLE)
    b += node_(500, '④ 동적 평형', '멈춘 듯 보여도 계속 반응', ORANGE)
    for x in (150, 316, 482):
        b += arrow(x + 1, 38, x + 17, 38, MUTED, 1.6, 6)
    b += line(4, 76, 646, 76, INK, 1.2)
    b += T(325, 93, '밀폐된 용기 속 가역 반응은 결국 정반응 속도와 역반응 속도가 같아져, 겉으로는 변화가 없는 평형 상태에 이른다',
           10.5, INK, weight=700)
    return svg(650, 100, b)


# ── 1. 가역 반응과 비가역 반응 ────────────────────────────
def _dish(cx, cy, powder, edge, w=96):
    """증발 접시와 가루 더미. cy = 접시 윗면"""
    h = w * 0.3
    b = (f'<path d="M{cx - w / 2},{cy} Q{cx},{cy + h * 1.7:.1f} {cx + w / 2},{cy} Z" fill="#fbfbfd" '
         f'stroke="{GRAY}" stroke-width="1.4"/>')
    b += (f'<path d="M{cx - w * 0.36:.1f},{cy + 1} Q{cx},{cy - h * 0.95:.1f} {cx + w * 0.36:.1f},{cy + 1} Z" '
          f'fill="{powder}" stroke="{edge}" stroke-width="1"/>')
    b += line(cx - w / 2 - 2, cy, cx + w / 2 + 2, cy, GRAY, 1.8)
    return b


def fig_cuso4():
    """황산 구리(II) 오수화물을 가열하면 흰색 무수물이 되고, 물을 떨어뜨리면 다시 푸른색이 된다."""
    b = ''
    y = 66
    xs = (90, 320, 550)
    for x, (pw, ed) in zip(xs, [(CU_BLUE, CU_EDGE), ('#efeee8', '#959ba6'), (CU_BLUE, CU_EDGE)]):
        b += _dish(x, y, pw, ed)
        if pw == CU_BLUE:
            for dx, dy in ((-12, -6), (6, -12), (16, -4), (-2, -3)):
                b += poly([(x + dx, y + dy - 2.5), (x + dx + 2, y + dy), (x + dx, y + dy + 2.5), (x + dx - 2, y + dy)], '#cfe2fb')
    # 가열(정반응)
    b += arrow(156, y - 4, 254, y - 4, FWD, 2.6)
    b += _flame(205, y - 14, 0.95)
    b += T(205, y + 16, '가열한다', 11.5, FWD, weight=700) + T(205, y + 31, '(정반응)', 10.5, FWD)
    # 물을 떨어뜨림(역반응)
    b += arrow(386, y - 4, 484, y - 4, REV, 2.6)
    b += _dropper(435, y - 16) + _drop(435, y - 8.5, 2.2)
    b += T(435, y + 16, '물을 떨어뜨린다', 11.5, REV, weight=700) + T(435, y + 31, '(역반응)', 10.5, REV)
    names = [('푸른색', '황산 구리(II) 오수화물', 'CuSO4·5H2O'), ('흰색', '황산 구리(II) 무수물', 'CuSO4'),
             ('다시 푸른색', '황산 구리(II) 오수화물', 'CuSO4·5H2O')]
    for x, (c, n, f) in zip(xs, names):
        col = CU_EDGE if '푸른' in c else MUTED
        b += T(x, y + 40, c, 11.5, col, weight=700) + T(x, y + 56, n, 10.5, INK) + T(x, y + 71, chs(f, 11), 11, MUTED)
    b += line(150, 154, 490, 154, '#d5dae4', 1)
    b += eqline(320, 175, eq_t('CuSO4·5H2O', 's', 13), eq_t('CuSO4', 's', 13) + ' + 5' + eq_t('H2O', 'l', 13))
    return svg(640, 184, b)


def fig_cave():
    """석회 동굴(정반응)과 종유석·석순(역반응)"""
    b = ''
    # 땅과 석회암
    b += rect(0, 30, 352, 7, '#8cbf73', 'none', 0, 0) + rect(0, 37, 352, 12, '#c9a57a', 'none', 0, 0)
    b += rect(0, 49, 352, 161, LIME, 'none', 0, 0)
    for yy in (72, 104, 136, 168, 198):
        b += line(0, yy, 352, yy, LIME_D, 1, '10 6')
    # 빗물
    for k, x in enumerate(range(18, 200, 26)):
        b += _drop(x, 12 + (k % 2) * 9, 2.4)
    b += T(206, 22, '이산화 탄소가 녹은 빗물', 10.5, BLUE, 'start')
    # 틈을 따라 스며드는 물
    b += f'<polyline points="62,49 70,62 66,74 84,90" fill="none" stroke="#b9ab86" stroke-width="1.6"/>'
    b += f'<polyline points="300,49 292,63 298,76 284,96" fill="none" stroke="#b9ab86" stroke-width="1.6"/>'
    b += T(10, 66, '석회암', 10.5, INK, 'start', 700) + T(10, 80, chs('CaCO3', 10.5), 10.5, MUTED, 'start')
    # 동굴
    b += ('<path d="M40,124 C40,98 80,88 140,90 C200,92 250,84 300,98 C332,108 336,152 322,176 '
          'C304,200 92,202 52,188 C30,178 30,146 40,124 Z" fill="#59524a" stroke="#3e3832" stroke-width="1.2"/>')
    stal = '#f3ead6'
    for x, top, L in ((92, 86, 34), (136, 86, 20), (186, 87, 44), (238, 84, 24), (288, 92, 30)):
        b += poly([(x - 7, top), (x + 7, top), (x + 1, top + L), (x - 1, top + L)], stal, '#cbbf9f', 0.8)
    for x, bot, L in ((92, 193, 22), (186, 198, 30), (288, 186, 18)):
        b += poly([(x - 9, bot), (x + 9, bot), (x + 1.5, bot - L), (x - 1.5, bot - L)], stal, '#cbbf9f', 0.8)
    b += _drop(186, 137, 2.6, '#9cc3f0')
    b += T(196, 118, '종유석', 10.5, '#fff', 'start', 700) + T(196, 180, '석순', 10.5, '#fff', 'start', 700)
    # 반응식과 두 방향
    cx = 474
    b += T(cx, 46, eq_t('CaCO3', 's', 13) + ' + ' + eq_t('H2O', 'l', 13) + ' + ' + eq_t('CO2', 'g', 13), 13, INK)
    b += T(cx, 64, '석회암 + 이산화 탄소가 녹은 빗물', 10, MUTED)
    b += arrow(cx - 9, 78, cx - 9, 146, FWD, 2.6) + arrow(cx + 9, 146, cx + 9, 78, REV, 2.6)
    b += T(cx - 22, 100, '정반응', 11.5, FWD, 'end', 700)
    b += T(cx - 22, 116, '석회암이 녹아', 10.5, INK, 'end') + T(cx - 22, 131, '동굴이 생긴다', 10.5, INK, 'end')
    b += T(cx + 22, 100, '역반응', 11.5, REV, 'start', 700)
    b += T(cx + 22, 116, '종유석과 석순이', 10.5, INK, 'start') + T(cx + 22, 131, '자란다', 10.5, INK, 'start')
    b += T(cx, 170, eq_t('Ca(HCO3)2', 'aq', 13), 13, INK)
    b += T(cx, 188, '탄산수소 칼슘 수용액', 10, MUTED)
    return svg(640, 212, b)


def fig_irrev():
    """역반응이 거의 일어나지 않는 비가역 반응의 예"""
    b = ''
    # (가) 연소: 가스레인지 불꽃
    x = 107
    b += rect(x - 42, 104, 84, 12, '#9aa3b5', '#6b7385', 3, 1.2) + rect(x - 30, 96, 60, 8, '#c3c9d4', '#6b7385', 2, 1)
    for dx in (-24, -12, 0, 12, 24):
        b += _flame(x + dx, 96, 0.75, '#7fa6f2', '#3d63b8', '#dbe6fb')
    for dx in (-18, 0, 18):
        b += arrow(x + dx, 66, x + dx + (dx / 3), 34, GRAY, 1.6, 7)
    b += T(x, 26, chs('CO2', 11) + ', ' + chs('H2O', 11) + ' 기체가 흩어짐', 10.5, MUTED)
    # (나) 기체 발생: 마그네슘 + 묽은 염산
    x = 320
    tb, ys = _testtube(x, 30, 88, 30, '#e8f1fc', 0.62)
    b += tb + rect(x - 3, ys + 10, 6, 34, '#b8bec9', '#7d8799', 1, 0.8)
    for dx, dy, r in ((-7, 12, 2.2), (6, 18, 2.6), (-5, 28, 2), (7, 34, 2.2), (0, 6, 2.4), (-8, 40, 1.8)):
        b += circle(x + dx, ys + dy - 4, r, '#fff', WATER_D, 0.9)
    b += arrow(x, 26, x, 6, GRAY, 1.6, 7) + T(x + 10, 14, chs('H2', 11) + ' 기체가 빠져나감', 10.5, MUTED, 'start')
    b += T(x - 22, ys + 30, 'Mg', 10.5, MUTED, 'end')
    # (다) 앙금 생성
    x = 533
    tb, ys = _testtube(x, 44, 74, 30, '#eef4fc', 0.6)
    b += tb
    for dx, dy in ((-8, 0), (-3, -2), (3, 0), (8, -1), (-5, -5), (1, -6), (6, -5), (-1, -10), (4, -10)):
        b += circle(x + dx, 44 + 74 - 6 + dy, 2.6, '#f8f8f8', '#a9adb6', 0.8)
    b += _dropper(x + 2, 38, 0.72) + _drop(x + 2, 46, 1.8)
    b += T(x + 22, 16, '두 수용액을 섞는다', 10.5, MUTED, 'start')
    b += T(x - 22, 98, '흰색', 10.5, MUTED, 'end') + T(x - 22, 112, '앙금', 10.5, MUTED, 'end')
    for x, t, s in ((107, '(가) 연소', '생성된 기체가 공기 중으로 흩어진다'),
                    (320, '(나) 기체 발생', '발생한 기체가 용기 밖으로 빠져나간다'),
                    (533, '(다) 앙금 생성', '물에 잘 녹지 않는 앙금이 가라앉는다')):
        b += T(x, 142, t, 11.5, INK, weight=700) + T(x, 158, s, 10.5, MUTED)
    return svg(640, 166, b)


# ── 2. 화학 평형 상태 ─────────────────────────────────────
_SLOTS = [(-22, -24), (2, -30), (27, -22), (-33, -2), (-9, -6), (14, -4), (35, 4), (-22, 20), (2, 13), (24, 22), (2, 35)]


def _flask(cx, cy, r, gas_op):
    """마개로 막은 둥근 플라스크. (cx, cy) = 몸통의 중심, gas_op = 적갈색의 진하기"""
    nw = r * 0.3
    ny = cy - math.sqrt(r * r - nw * nw)
    top = cy - r - 28
    path = f'M{cx - nw:.1f},{top:.1f} V{ny:.1f} A{r},{r} 0 1 0 {cx + nw:.1f},{ny:.1f} V{top:.1f}'
    b = f'<path d="{path} Z" fill="{NO2_GAS}" fill-opacity="{gas_op}"/>'
    b += f'<path d="{path}" fill="none" stroke="{GLASS}" stroke-width="1.5"/>'
    b += rect(round(cx - nw - 3, 1), round(top - 12, 1), round(2 * nw + 6, 1), 16, '#d9a173', '#8c5a32', 3, 1.1)
    return b


def fig_no2():
    """밀폐된 플라스크 속 이산화 질소가 평형 상태에 이르는 과정"""
    b = ''
    cy, r = 92, 46
    panels = [  # (이산화 질소 자리, 사산화 이질소 자리, 시점, 분자 수, 색)
        ([0, 1, 2, 3, 5, 6, 7, 9], [], '처음', '', '적갈색'),
        ([1, 3, 6, 9], [4, 7], '시간이 조금 지남', '', '색이 옅어진다'),
        ([2, 10], [0, 5, 7], '평형 상태', '', '색이 일정하다'),
        ([0, 6], [2, 7, 8], '시간이 더 지남', '', '색이 일정하다'),
    ]
    for k, (a, n, when, cnt, col) in enumerate(panels):
        cx = 80 + 160 * k
        b += _flask(cx, cy, r, round(0.07 * len(a), 2))
        for s in a:
            b += no2(cx + _SLOTS[s][0], cy + _SLOTS[s][1])
        for s in n:
            b += n2o4(cx + _SLOTS[s][0], cy + _SLOTS[s][1])
        b += T(cx, cy + r + 20, when, 11.5, PURPLE if k >= 2 else INK, weight=700)
        cnt = chs('NO2', 10.5) + f' {len(a)}개' + (', ' + chs('N2O4', 10.5) + f' {len(n)}개' if n else '')
        b += T(cx, cy + r + 36, cnt, 10.5, INK)
        b += T(cx, cy + r + 51, col, 10.5, MUTED)
        if k < 3:
            b += arrow(cx + 54, cy, cx + 106, cy, GRAY, 1.6, 7)
    b += line(20, 203, 620, 203, '#d5dae4', 1)
    b += no2(150, 220) + T(166, 224, chs('NO2', 11) + '(적갈색)', 11, INK, 'start')
    b += n2o4(268, 219) + T(284, 224, chs('N2O4', 11) + '(무색)', 11, INK, 'start')
    b += eqline(500, 224, '2' + eq_t('NO2', 'g', 12.5), eq_t('N2O4', 'g', 12.5), 12.5)
    return svg(640, 234, b)


def _conc_graph(ox, title, no2_0, n2o4_0, te=5.0, w=316, h=190):
    """NO2 ⇌ N2O4 (2NO2 ⇌ N2O4)의 시간에 따른 농도. 평형 농도는 출발점과 관계없이 NO2 0.45, N2O4 0.275"""
    g = Graph(w, h, (0, 10), (0, 1.12), '시간', '농도', ox=ox, oy=0, L=28, R=48, Tm=24, B=26)
    eq_band(g, te)
    a_eq, b_eq = 0.45, 0.275
    g.back.append(line(g.X(0), g.Y(a_eq), g.X(10), g.Y(a_eq), '#c4cad6', 1, '2 3'))
    g.back.append(line(g.X(0), g.Y(b_eq), g.X(10), g.Y(b_eq), '#c4cad6', 1, '2 3'))
    g.plot(curve(lambda t: no2_0 + (a_eq - no2_0) * ease(t, te)), REACT)
    g.plot(curve(lambda t: n2o4_0 + (b_eq - n2o4_0) * ease(t, te)), PROD)
    g.note(10.25, a_eq - 0.03, chs('NO2', 11.5), 11.5, REACT, 'start', 700)
    g.note(10.25, b_eq - 0.03, chs('N2O4', 11.5), 11.5, PROD, 'start', 700)
    return g.render() + T(ox + w / 2, h + 14, title, 11.5, INK, weight=700)


def fig_conc():
    """어느 쪽에서 출발해도 같은 평형 상태에 이른다"""
    b = _conc_graph(0, '(가) ' + chs('NO2', 11.5) + '만 넣고 출발', 1.0, 0.0)
    b += _conc_graph(324, '(나) ' + chs('N2O4', 11.5) + '만 넣고 출발', 0.0, 0.5)
    return svg(640, 210, b)


def fig_rate():
    """정반응 속도와 역반응 속도의 변화"""
    te = 5.0
    g = Graph(330, 196, (0, 10), (0, 1.12), '시간', '반응 속도', L=28, R=16, Tm=24, B=26)
    eq_band(g, te)
    vf = curve(lambda t: 0.95 - 0.6 * ease(t, te), 0, te, 50)
    vr = curve(lambda t: 0.35 * ease(t, te), 0, te, 50)
    g.plot(vf, FWD).plot(vr, REV)
    g.plot([(te, 0.35), (10, 0.35)], FWD, 2.6).plot([(te, 0.35), (10, 0.35)], REV, 2.6, '7 7')
    g.note(0.5, 1.0, '정반응 속도', 11, FWD, 'start', 700)
    g.note(2.0, 0.08, '역반응 속도', 11, REV, 'start', 700)
    g.note(7.55, 0.42, '정반응 속도 = 역반응 속도', 10, INK, weight=700)
    return svg(330, 200, g.render())


# ── 3. 여러 가지 동적 평형 ────────────────────────────────
def _jar(cx, top, w=62, h=92, water=24):
    """뚜껑을 닫은 유리병과 물. 물 윗면의 높이를 돌려준다."""
    ys = top + h - water
    b = rect(cx - w / 2, ys, w, water, WATER, 'none', 0, 0) + line(cx - w / 2, ys, cx + w / 2, ys, WATER_D, 1)
    b += rect(cx - w / 2, top, w, h, 'none', GLASS, 4, 1.5)
    b += rect(cx - w / 2 - 3, top - 9, w + 6, 10, '#8a94a6', '#5b6578', 2, 1)
    return b, ys


def fig_phase():
    """밀폐 용기 속 물의 증발과 응축, 설탕의 용해와 석출"""
    b = T(195, 16, '(가) 밀폐 용기 속 물의 증발과 응축', 11.5, INK, weight=700)
    vap = [(-18, -44), (14, -54), (-4, -30), (20, -34), (-20, -60), (4, -62), (-8, -50), (18, -16)]
    for k, (n, Lc, when, rel) in enumerate(((1, 0, '처음', '증발 > 응축'), (4, 12, '시간이 지남', '증발 > 응축'),
                                             (7, 24, '동적 평형', '증발 = 응축'))):
        cx = 70 + 125 * k
        jb, ys = _jar(cx, 38)
        b += jb
        for dx, dy in vap[:n]:
            b += circle(cx + dx, ys + dy, 3.2, WATER_D, '#5b86c4', 0.8)
        b += arrow(cx - 10, ys - 2, cx - 10, ys - 26, FWD, 2.4, 8)
        if Lc:
            b += arrow(cx + 10, ys - 2 - Lc, cx + 10, ys - 2, REV, 2.4, 8)
        b += T(cx, 150, when, 11.5, PURPLE if k == 2 else INK, weight=700) + T(cx, 166, rel, 10.5, INK)
    b += T(195, 188, '증발 속도는 일정하고, 응축 속도는 점점 커진다', 10.5, MUTED)
    b += line(392, 20, 392, 190, '#d5dae4', 1, '4 3')
    # (나) 용해 평형
    cx = 520
    b += T(cx, 16, '(나) 설탕의 용해와 석출', 11.5, INK, weight=700)
    b += rect(cx - 50, 58, 100, 72, '#f3f6fb', 'none', 0, 0) + line(cx - 50, 58, cx + 50, 58, WATER_D, 1)
    b += f'<path d="M{cx - 50},34 V128 Q{cx - 50},132 {cx - 46},132 H{cx + 46} Q{cx + 50},132 {cx + 50},128 V34" fill="none" stroke="{GLASS}" stroke-width="1.5"/>'
    for dx in range(-40, 44, 11):
        b += rect(cx + dx, 120 - (abs(dx) % 3), 9, 9, '#fbf3dc', '#c9b98a', 1, 0.8)
    for dx in range(-35, 40, 14):
        b += rect(cx + dx + 4, 111 - (dx % 4), 8, 8, '#fbf3dc', '#c9b98a', 1, 0.8)
    for dx, dy in ((-40, 66), (-16, 70), (8, 64), (38, 68), (-10, 88), (14, 96), (0, 76), (-20, 100)):
        b += circle(cx + dx, dy, 3, '#e9d9a6', '#b5a46c', 0.8)
    b += arrow(cx - 34, 110, cx - 34, 80, FWD, 2.4, 8) + arrow(cx + 32, 80, cx + 32, 110, REV, 2.4, 8)
    b += T(cx - 56, 99, '용해', 10.5, FWD, 'end', 700) + T(cx + 56, 99, '석출', 10.5, REV, 'start', 700)
    b += T(cx, 150, '포화 용액', 11.5, PURPLE, weight=700) + T(cx, 166, '용해 = 석출', 10.5, INK)
    b += T(cx, 188, '녹지 않은 설탕이 남아 있어도 계속 녹고 석출된다', 10.5, MUTED)
    return svg(640, 196, b)


def _bottle(cx, top, w=58, h=124, liq=70):
    """탄산음료 병. liq = 병 위 끝에서 음료 윗면까지의 거리. 음료 윗면의 높이를 돌려준다."""
    nw = w * 0.2
    L, R, B = cx - w / 2, cx + w / 2, top + h
    path = (f'M{cx - nw:.1f},{top} V{top + 20} C{cx - nw:.1f},{top + 30} {L},{top + 28} {L},{top + 44} V{B - 6} '
            f'Q{L},{B} {L + 6},{B} H{R - 6} Q{R},{B} {R},{B - 6} V{top + 44} C{R},{top + 28} {cx + nw:.1f},{top + 30} '
            f'{cx + nw:.1f},{top + 20} V{top}')
    ys = top + liq
    b = rect(L + 1.2, ys, w - 2.4, B - ys - 1.2, '#e6f0fb', 'none', 5, 0) + line(L + 1, ys, R - 1, ys, WATER_D, 1)
    b += f'<path d="{path}" fill="none" stroke="{GLASS}" stroke-width="1.5"/>'
    return b, ys


def _co2(x, y):
    return model('CO2', x, y, 6.2, 'fill', label=False)


def fig_soda():
    """탄산음료 속 이산화 탄소의 용해 평형"""
    b = ''
    # (가) 마개를 닫았을 때
    cx, top = 72, 22
    bb, ys = _bottle(cx, top)
    b += bb + rect(cx - 15, top - 9, 30, 11, '#d9534f', '#a33a36', 2, 1)
    for dx, dy in ((-10, 36), (12, 48), (-2, 58)):
        b += _co2(cx + dx, top + dy)
    for dx, dy in ((-12, 86), (10, 96), (-8, 108), (14, 114)):
        b += _co2(cx + dx, top + dy)
    b += arrow(cx - 36, ys - 16, cx - 36, ys + 12, FWD, 2.2, 7) + arrow(cx + 36, ys + 12, cx + 36, ys - 16, REV, 2.2, 7)
    b += T(cx - 41, ys + 2, '녹음', 10, FWD, 'end', 700) + T(cx + 41, ys + 2, '빠져나옴', 10, REV, 'start', 700)
    b += T(cx, 172, '(가) 마개를 닫았을 때', 11, INK, weight=700) + T(cx, 187, '녹는 속도 = 빠져나오는 속도', 10, MUTED)
    # (나) 마개를 열었을 때
    cx = 238
    bb, ys = _bottle(cx, top)
    b += bb
    b += f'<g transform="rotate(-28 {cx + 38} {top - 12})">{rect(cx + 24, top - 17, 30, 11, "#d9534f", "#a33a36", 2, 1)}</g>'
    for dx, dy in ((-16, -6), (6, -15)):
        b += _co2(cx + dx, top + dy)
    b += arrow(cx - 4, top + 14, cx - 12, top - 2, GRAY, 1.5, 6) + arrow(cx + 4, top + 14, cx + 12, top - 6, GRAY, 1.5, 6)
    for dx, dy, r in ((-14, 84, 3), (-6, 100, 2.4), (6, 90, 3.2), (14, 108, 2.6), (-12, 114, 2.2), (2, 78, 2.6), (10, 120, 2)):
        b += circle(cx + dx, top + dy, r, '#fff', '#7fa1d6', 1)
    b += _co2(cx - 2, top + 104)
    b += T(cx, 172, '(나) 마개를 열었을 때', 11, INK, weight=700) + T(cx, 187, '기체가 빠져나가 기포가 생긴다', 10, MUTED)
    return svg(320, 194, b)


def _cylinder(x, base, h=126, w=40, level=0.0):
    """눈금실린더와 물. 물 윗면의 높이를 돌려준다."""
    top = base - h
    ys = base - h * level
    b = ''
    if level:
        b += rect(x - w / 2 + 1, round(ys, 1), w - 2, round(base - ys, 1), WATER, 'none', 0, 0)
        b += line(x - w / 2 + 1, ys, x + w / 2 - 1, ys, WATER_D, 1)
    b += f'<path d="M{x - w / 2},{top} V{base} H{x + w / 2} V{top}" fill="none" stroke="{GLASS}" stroke-width="1.5"/>'
    for k in range(1, 9):
        yy = base - h * k / 9
        b += line(x - w / 2, yy, x - w / 2 + (8 if k % 2 == 0 else 5), yy, GLASS, 0.9)
    b += rect(x - w / 2 - 12, base, w + 24, 7, '#c3c9d4', GLASS, 2, 1)
    return b, ys


def fig_model():
    """동적 평형 모형 실험: 굵은 관과 가는 관으로 물을 옮긴다."""
    b = ''
    base = 172
    ca, ya = _cylinder(70, base, level=0.8)
    cb, yb = _cylinder(250, base, level=0.0)
    b += ca + cb
    # 굵은 관(A에 꽂음), 가는 관(B에 꽂음)
    b += rect(64, 30, 12, base - 34, '#ffffff', GLASS, 2, 1.2, ' fill-opacity="0.35"')
    b += rect(64 + 1.2, round(ya, 1), 9.6, round(base - 4 - ya, 1), WATER_D, 'none', 0, 0)
    b += rect(247, 30, 6, base - 34, '#ffffff', GLASS, 1.5, 1.1, ' fill-opacity="0.35"')
    b += T(70, base + 22, '눈금실린더 A', 10.5, INK, weight=700) + T(250, base + 22, '눈금실린더 B', 10.5, INK, weight=700)
    b += T(70, 24, '굵은 관', 10.5, FWD, weight=700) + T(250, 24, '가는 관', 10.5, REV, weight=700)
    b += f'<path d="M92,48 Q160,6 226,46" fill="none" stroke="{FWD}" stroke-width="2.2"/>' + arrow(222, 42, 230, 50, FWD, 2.2, 8)
    b += T(160, 40, 'A → B', 10.5, FWD, weight=700)
    b += f'<path d="M228,92 Q160,58 94,90" fill="none" stroke="{REV}" stroke-width="2.2"/>' + arrow(98, 87, 90, 94, REV, 2.2, 8)
    b += T(160, 90, 'B → A', 10.5, REV, weight=700)
    b += T(160, 120, '관을 바닥까지 넣고', 10, MUTED) + T(160, 134, '위 끝을 손가락으로', 10, MUTED) + T(160, 148, '막은 채 옮긴다', 10, MUTED)
    return svg(320, 200, b)


# ── 문제·풀이 그림 ────────────────────────────────────────
def fig_q_conc():
    """A(g) ⇌ 2B(g): A만 넣고 출발. t1 = 두 농도가 같은 때, t2 = 평형 도달, t3 = 그 뒤"""
    te = 6.0
    g = Graph(300, 150, (0, 10), (0, 1.15), '시간', '농도', L=28, R=26, Tm=22, B=24)
    t1 = te * (1 - math.sqrt(1 - 1 / 1.2 * 1.0))
    for t in (t1, te, 8.5):
        g.back.append(line(g.X(t), g.Y(0), g.X(t), g.Y(1.1), GRAY, 1, '4 3'))
    g.plot(curve(lambda t: 1.0 - 0.4 * ease(t, te)), REACT).plot(curve(lambda t: 0.8 * ease(t, te)), PROD)
    g.xtick(round(t1, 2), tt('1')).xtick(te, tt('2')).xtick(8.5, tt('3'))
    g.note(10.2, 0.57, 'A', 11.5, REACT, 'start', 700).note(10.2, 0.77, 'B', 11.5, PROD, 'start', 700)
    return svg(300, 154, g.render())


def fig_q_rate():
    """정반응 속도와 역반응 속도 (가), (나)"""
    te = 5.0
    g = Graph(300, 150, (0, 10), (0, 1.12), '시간', '반응 속도', L=28, R=16, Tm=22, B=24)
    for t in (2.5, 7.5):
        g.back.append(line(g.X(t), g.Y(0), g.X(t), g.Y(1.06), GRAY, 1, '4 3'))
    g.plot(curve(lambda t: 0.95 - 0.55 * ease(t, te), 0, te, 50), BLUE)
    g.plot(curve(lambda t: 0.4 * ease(t, te), 0, te, 50), RED, 2.6, '6 4')
    g.plot([(te, 0.4), (10, 0.4)], BLUE).plot([(te, 0.4), (10, 0.4)], RED, 2.6, '6 4')
    g.note(0.9, 0.98, '(가)', 11, BLUE, 'start', 700).note(3.0, 0.1, '(나)', 11, RED, 'start', 700)
    g.xtick(2.5, tt('1')).xtick(7.5, tt('2'))
    return svg(300, 154, g.render())


def fig_q_vapor():
    """밀폐된 진공 용기 속 물: 응축 속도/증발 속도"""
    te = 5.0
    g = Graph(300, 150, (0, 10), (0, 1.25), '시간', '응축 속도 / 증발 속도', L=28, R=16, Tm=22, B=24)
    for t in (2.5, te, 8.0):
        g.back.append(line(g.X(t), g.Y(0), g.X(t), g.Y(1.12), GRAY, 1, '4 3'))
    g.plot(curve(lambda t: ease(t, te)), INK)
    g.ytick(1, '1').xtick(2.5, tt('1')).xtick(te, tt('2')).xtick(8.0, tt('3'))
    return svg(300, 154, g.render())


def fig_q_particles():
    """N2O4(g) ⇌ 2NO2(g): 처음, t1, t2일 때의 분자 모형"""
    b = ''
    sets = [('처음', [(-26, -18), (16, -20), (-6, 4), (26, 10), (-28, 22)], []),
            (tt('1'), [(-26, -18), (-4, 22), (28, 14)], [(10, -20), (-32, 8), (14, 0), (-12, 2)]),
            (tt('2'), [(-24, -16), (18, 16)], [(8, -22), (34, -10), (-32, 8), (-6, 4), (-14, 26), (36, 30)])]
    for k, (lab, n2, n1) in enumerate(sets):
        cx = 54 + 110 * k
        b += rect(cx - 50, 6, 100, 84, '#fbf6f3', GLASS, 6, 1.4)
        for dx, dy in n2:
            b += n2o4(cx + dx, 48 + dy, 0.9)
        for dx, dy in n1:
            b += no2(cx + dx, 48 + dy, 0.9)
        b += T(cx, 108, lab, 11.5, INK, weight=700)
    b += n2o4(84, 128, 0.9) + T(98, 132, chs('N2O4', 10.5), 10.5, INK, 'start')
    b += no2(196, 128, 0.9) + T(210, 132, chs('NO2', 10.5), 10.5, INK, 'start')
    return svg(326, 140, b)


def fig_sol_model():
    """탐구 결과의 예: 옮긴 횟수에 따른 A, B 속 물의 부피"""
    g = Graph(300, 172, (0, 40), (0, 90), '옮긴 횟수', '물의 부피(mL)', L=30, R=16, Tm=22, B=26)
    va = [80, 31, 20, 17, 16, 16, 16]
    ns = [0, 5, 10, 15, 20, 25, 30]
    g.plot(list(zip(ns, va)), REACT).plot(list(zip(ns, [80 - v for v in va])), PROD)
    for n, v in zip(ns, va):
        g.front.append(circle(g.X(n), g.Y(v), 3, REACT, '#fff', 1))
        g.front.append(circle(g.X(n), g.Y(80 - v), 3, PROD, '#fff', 1))
    for n in (10, 20, 30):
        g.xtick(n)
    for v in (40, 80):
        g.ytick(v)
    g.note(33, 13, 'A', 11.5, REACT, weight=700).note(33, 61, 'B', 11.5, PROD, weight=700)
    return svg(300, 176, g.render())
