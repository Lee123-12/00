"""Ⅰ-7 개체군과 군집: 그림

색 약속: 개체군 POP 청색, 군집 COMM 초록. 개체 수를 늘리는 요인 = 초록(+), 줄이는 요인 = 빨강(−)(책 전체 약속).
생장 곡선: 이론(J자형) 주황 점선, 실제(S자형) 파랑, 환경 저항 = 연빨강 칠(RESIST). 환경 수용력 = 회색 점선.
생존 곡선: Ⅰ형 파랑, Ⅱ형 초록, Ⅲ형 주황(SURV). 주기 변동: 돌말 초록, 영양염류 파랑 긴 점선, 수온 빨강 점선,
빛의 세기 주황 1점 쇄선, 피식자(눈신토끼) 주황, 포식자(스라소니) 보라.
방형구: 종 A ● 초록, B ▲ 주황, C ■ 보라. 상호 작용 부호: + 초록, − 빨강, 0 회색(SIGN).
경쟁 실험: 애기짚신벌레 파랑, 짚신벌레 주황. 분서: 솔새 A 파랑, B 주황, C 보라.
그래프 축은 _axes(y축 이름은 화살표 위, x축 이름은 오른쪽 끝 아래).
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u1_2 import _fish, _lw
from units.fig_u1_6 import parrow, _rabbit

POP = ('#e4eff8', '#2b6f96')               # 개체군
COMM = ('#e6f3e2', '#3f7f35')              # 군집
RESIST = '#f8d7d2'                         # 환경 저항
SURV = (BLUE, GREEN, ORANGE)               # 생존 곡선 Ⅰ, Ⅱ, Ⅲ형
SIGN = {'+': GREEN, '−': RED, '0': GRAY}
SP_FILL = {'A': ('#bfe3c9', GREEN), 'B': ('#fbd3a8', '#c06a16'), 'C': ('#ddd0f2', PURPLE)}
LEAF = ('#8cc96f', '#3f7a33')
DARK = ('#4f8f45', '#2d5a27')
TRUNK = ('#9b7653', '#6b4f35')


# ── 공용 도구 ─────────────────────────────────────────────
def _pl(pts, color, w=2.2, dash=None):
    """꺾은선 (끝과 꺾인 곳을 둥글게)"""
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    return path(d, 'none', color, w, dash, ' stroke-linejoin="round" stroke-linecap="round"')


def _axes(x0, y0, w, h, xl, yl, size=9.5):
    """원점 (x0, y0 + h)인 축. y축 이름은 화살표 위에, x축 이름은 x축 오른쪽 끝 아래에 쓴다."""
    oy = y0 + h
    b = arrow(x0, oy, x0, y0 - 8, INK, 1.2, 7) + arrow(x0, oy, x0 + w + 8, oy, INK, 1.2, 7)
    return b + T(x0 - 6, y0 - 13, yl, size, MUTED, 'start') + T(x0 + w + 8, oy + 15, xl, size, MUTED, 'end')


def _legend(x, y, items, size=9):
    """한 줄 범례: (이름, 색, 점선, 굵기)"""
    b = ''
    for name, c, dash, w in items:
        b += line(x, y - 3.5, x + 20, y - 3.5, c, w, dash) + T(x + 24, y, name, size, INK, 'start')
        x += 24 + _lw(name, size) + 12
    return b


def _rn(n):
    """'Ⅰ형'처럼 로마 숫자 뒤의 빈 곳을 줄인 글자 (본고딕의 로마 숫자는 전각이다)"""
    return {1: 'Ⅰ<tspan dx="-3">형</tspan>', 2: 'Ⅱ<tspan dx="-2.5">형</tspan>', 3: 'Ⅲ<tspan dx="-1">형</tspan>'}[n]


def _logistic(t, K=100, n0=4, r=7):
    return K / (1 + (K - n0) / n0 * math.exp(-r * t))


def _pine(x, ground, h, c=LEAF):
    """소나무 같은 바늘잎나무 (양수). (x, ground) = 밑동"""
    b = line(x, ground, x, ground - h * 0.3, TRUNK[1], 2.2)
    for k, (yy, ww) in enumerate(((0.25, 0.42), (0.5, 0.34), (0.75, 0.24))):
        top = ground - h * (yy + 0.28)
        b += poly([(x, top), (x - h * ww, ground - h * yy), (x + h * ww, ground - h * yy)], c[0], c[1], 1.1)
    return b


def _broad(x, ground, h, r, c=DARK, seed=3):
    """넓은 잎을 가진 나무 (음수). (x, ground) = 밑동"""
    b = rect(x - 2.5, ground - h * 0.55, 5, h * 0.55, TRUNK[0], TRUNK[1], 1, 0.9)
    return b + blob(x, ground - h + r, r, 8, 0.1, seed, c[0], c[1], 1.1)


def _bird(x, y, s=1.0, c=GRAY, flip=False):
    """앉은 작은 새 (오른쪽을 봄)"""
    b = ellipse(0, 0, 7, 4.6, c, INK, 0.8) + circle(6, -3.5, 3.2, c, INK, 0.8)
    b += poly([(9, -4), (12.5, -3), (9, -2)], '#e0a21a', 'none', 0) + poly([(-6, -1), (-12, -4), (-11, 2)], c, INK, 0.8)
    b += circle(7, -4, 0.8, INK, 'none', 0)
    if flip:
        return f'<g transform="translate({x:.1f} {y:.1f}) scale({-s} {s})">{b}</g>'
    return group(b, x, y, s)


# ── 개념 지도 ────────────────────────────────────────────
CMAP = ((POP, '개체군', '같은 종의 개체들의 무리',
         (('특성', ('밀도', '생장 곡선', '생존 곡선', '주기적 변동')),
          ('상호 작용', ('텃세', '순위제', '리더제', '사회생활', '가족생활')))),
        (COMM, '군집', '한 지역의 여러 개체군의 모임',
         (('특성', ('종 구성', '층상 구조', '천이')),
          ('상호 작용', ('종간 경쟁', '분서', '공생', '기생', '포식과 피식')))))


def concept_map():
    b = ''
    for k, (c, title, sub, rows) in enumerate(CMAP):
        x, w = k * 340, 310
        b += rect(x, 0, w, 110, '#fff', c[1], 8, 1.5)
        b += path(f'M{x},26 L{x},8 Q{x},0 {x + 8},0 L{x + w - 8},0 Q{x + w},0 {x + w},8 L{x + w},26Z', c[0], c[1], 1.5)
        b += T(x + 12, 18, title, 12.5, c[1], 'start', 700) + T(x + 18 + _lw(title, 12.5), 18, sub, 9.5, MUTED, 'start')
        for j, (lab, chips) in enumerate(rows):
            y = 38 + j * 36
            b += T(x + 10, y + 15, lab, 9.5, INK, 'start', 700)
            cx = x + 62
            for chip in chips:
                cw = _lw(chip, 9.5) + 12
                b += rect(cx, y, cw, 22, c[0], c[1], 11, 1) + T(cx + cw / 2, y + 15, chip, 9.5, c[1])
                cx += cw + 4
    b += T(548, 53, '(방형구법으로 조사)', 8.5, MUTED, 'start')
    b += arrow(312, 55, 336, 55, MUTED, 2, 8) + T(324, 47, '모여서', 8, MUTED)
    return svg(650, 112, b)


# ── 개체군 밀도 ──────────────────────────────────────────
def fig_density():
    b = rect(215, 4, 220, 86, POP[0], POP[1], 10, 1.4, ' stroke-dasharray="6 4"')
    b += T(325, 20, '개체군 (일정한 지역)', 10, POP[1], weight=700)
    for x, y in ((247, 52), (290, 50), (334, 54), (378, 50), (414, 53), (262, 84), (306, 82), (352, 85), (398, 82)):
        b += _rabbit(x, y, 0.4)
    pills = ((14, 4, '출생 (+)', '새로 태어난다', GREEN, '#eaf6ee', True),
             (14, 56, '이입 (+)', '다른 곳에서 들어온다', GREEN, '#eaf6ee', True),
             (526, 4, '사망 (−)', '죽는다', RED, '#fbeaea', False),
             (526, 56, '이출 (−)', '다른 곳으로 나간다', RED, '#fbeaea', False))
    for x, y, nm, sub, c, fill, inward in pills:
        b += rect(x, y, 110, 34, fill, c, 9, 1.3) + T(x + 55, y + 15, nm, 11, c, weight=700) + T(x + 55, y + 28.5, sub, 8.5, MUTED)
        if inward:
            b += arrow(x + 112, y + 17, 211, y + 17, c, 2.2)
        else:
            b += arrow(439, y + 17, x - 2, y + 17, c, 2.2)
    b += T(69, 106, '밀도를 높이는 요인', 9.5, GREEN, weight=700) + T(581, 106, '밀도를 낮추는 요인', 9.5, RED, weight=700)
    b += T(325, 106, '개체군 밀도 = 개체 수 ÷ 서식지의 면적', 9.5, INK, weight=700)
    return svg(650, 111, b)


# ── 생장 곡선과 생존 곡선 ─────────────────────────────────
def fig_curves():
    # (가) 생장 곡선
    x0, y0, w, h = 40, 26, 262, 138
    oy = y0 + h

    def X(t):
        return x0 + t * w

    def Y(n):
        return oy - n * h / 140

    tcut = math.log(35) / 7
    ts = [i / 200 for i in range(201)]
    J = [(t, 4 * math.exp(7 * t)) for t in ts if t < tcut] + [(tcut, 140)]
    region = [(X(t), Y(n)) for t, n in J] + [(X(t), Y(_logistic(t))) for t, _ in reversed(J)]
    b = poly(region, RESIST)
    b += line(x0, Y(100), x0 + w, Y(100), GRAY, 1.1, '5 3') + T(x0 + w, Y(100) - 5, '환경 수용력', 9, MUTED, 'end')
    b += _axes(x0, y0, w, h, '시간', '개체 수') + T(x0 - 5, oy + 14, '0', 9.5, INK, 'end')
    b += _pl([(X(t), Y(n)) for t, n in J], ORANGE, 2.2, '6 4')
    b += _pl([(X(t), Y(_logistic(t))) for t in ts], BLUE, 2.4)
    b += T(X(tcut) + 6, y0 + 8, '이론적 생장 곡선 (J자형)', 9.5, INK, 'start', 700)
    b += T(x0 + w, 116, '실제 생장 곡선 (S자형)', 9.5, INK, 'end', 700)
    b += callout(X(0.42), (Y(4 * math.exp(2.94)) + Y(_logistic(0.42))) / 2, 114, 92, '환경 저항', 9.5, RED, 'end', weight=700)
    b += T(171, 200, '(가) 개체군의 생장 곡선', 10.5, INK, weight=700)

    # (나) 생존 곡선 (세로축은 로그 눈금)
    x0, y0, w, h = 384, 26, 168, 138
    oy = y0 + h
    top = y0 + 12
    dec = (oy - top) / 3

    def XA(a):
        return x0 + a * w

    def YL(lg):
        return oy - lg * dec

    b += _axes(x0, y0, w, h, '나이 (상댓값)', '생존 개체 수 (로그 눈금)')
    for k, lab in enumerate(('1', '10', '100', '1000')):
        b += line(x0 - 3, YL(k), x0, YL(k), INK, 1.2) + T(x0 - 6, YL(k) + 3.5, lab, 9, INK, 'end')
    curves = (lambda a: 3 * (1 - a ** 6), lambda a: 3 * (1 - a), lambda a: (1 - a) + 2 * (1 - a) ** 8)
    aa = [i / 120 for i in range(121)]
    for f, c in zip(curves, SURV):
        b += _pl([(XA(a), YL(f(a))) for a in aa], c, 2.4)
    b += T(XA(0.45), top - 6, _rn(1), 10, INK, weight=700)
    b += T(XA(0.6) + 5, 107, _rn(2), 10, INK, 'start', 700)
    b += T(XA(0.2) + 4, 108, _rn(3), 10, INK, 'start', 700)
    for k, (c, nm, ex) in enumerate(zip(SURV, (_rn(1), _rn(2), _rn(3)), ('사람, 대형 포유류', '다람쥐, 조류', '굴, 어류'))):
        y = 54 + k * 40
        b += line(566, y - 4, 584, y - 4, c, 2.6) + T(588, y, nm, 10, INK, 'start', 700) + T(566, y + 15, ex, 8.5, MUTED, 'start')
    b += T(500, 200, '(나) 생존 곡선', 10.5, INK, weight=700)
    return svg(650, 206, b)


# ── 개체군의 주기적 변동 ──────────────────────────────────
DIATOM = (5, 8, 30, 85, 60, 25, 12, 12, 30, 40, 18, 6)
NUTRI = (90, 95, 85, 45, 20, 12, 10, 15, 30, 45, 65, 85)
TEMP = (17, 21, 31, 45, 60, 73, 87, 91, 77, 60, 38, 24)
LIGHT = (30, 40, 55, 70, 85, 95, 92, 85, 70, 52, 38, 28)
SEASONS = ((1, 2, '겨울', '#e6edf5'), (3, 5, '봄', '#e6f4dd'), (6, 8, '여름', '#fde6cf'), (9, 11, '가을', '#f4e8d6'), (12, 12, '겨울', '#e6edf5'))


def fig_cycles():
    # (가) 돌말
    x0, y0, w, h = 36, 40, 330, 112
    oy = y0 + h
    mw = w / 12

    def XM(m):
        return x0 + (m - 0.5) * mw

    def YV(v):
        return oy - v * (h - 10) / 100

    lines = (('돌말 개체 수', GREEN, None, 2.6, DIATOM), ('영양염류의 양', BLUE, '7 4', 1.8, NUTRI),
             ('수온', RED, '2 3', 1.8, TEMP), ('빛의 세기', ORANGE, '6 3 1.5 3', 1.8, LIGHT))
    b = _legend(x0, 12, [(n, c, d, wd) for n, c, d, wd, _ in lines])
    for a, z, nm, fill in SEASONS:
        xa, xb = x0 + (a - 1) * mw, x0 + z * mw
        b += rect(xa + 0.5, oy + 2, xb - xa - 1, 16, fill, 'none', 2, 0) + T((xa + xb) / 2, oy + 14, nm, 9, MUTED)
    b += _axes(x0, y0, w, h, '', '상댓값')
    for nm, c, d, wd, vals in reversed(lines):
        b += smooth([(XM(m + 1), YV(v)) for m, v in enumerate(vals)], 'none', c, wd, closed=False, dash=d)
    b += T(x0 + w / 2, 196, '(가) 돌말 개체군의 계절에 따른 변동', 10.5, INK, weight=700)

    # (나) 눈신토끼와 스라소니
    x0, y0, w, h = 420, 40, 200, 112
    oy = y0 + h

    def XT(t):
        return x0 + t / 30 * w

    def YN(v):
        return oy - v * (h - 10) / 100

    b += _legend(x0, 12, [('눈신토끼 (피식자)', ORANGE, None, 2.4), ('스라소니 (포식자)', PURPLE, None, 2.4)], 8.5)
    b += _axes(x0, y0, w, h, '', '개체 수 (상댓값)')
    ts = [i / 4 for i in range(121)]
    b += _pl([(XT(t), YN(50 + 35 * math.sin(2 * math.pi * t / 10))) for t in ts], ORANGE, 2.4)
    b += _pl([(XT(t), YN(33 + 18 * math.sin(2 * math.pi * (t - 2.5) / 10))) for t in ts], PURPLE, 2.4)
    for yr in (0, 10, 20, 30):
        b += line(XT(yr), oy, XT(yr), oy + 3, INK, 1.2) + T(XT(yr), oy + 14, str(yr), 9, INK)
    b += T(x0 + w + 8, oy + 28, '시간 (년)', 9.5, MUTED, 'end')
    b += dim(XT(2.5), XT(12.5), YN(85) - 9, '약 10년', MUTED, size=9)
    b += T(x0 + w / 2 + 5, 196, '(나) 눈신토끼와 스라소니의 개체 수 변동', 10.5, INK, weight=700)
    return svg(650, 202, b)


# ── 개체군 내의 상호 작용 ─────────────────────────────────
def _ic_territory(cx, cy):
    b = ''
    for dx, flip in ((-27, False), (27, True)):
        b += circle(cx + dx, cy, 23, '#f4f9fd', POP[1], 1.2, '4 3')
        b += _fish(cx + dx - 2, cy + 2, 0.78, '#a9d0e6', '#3f7f9c', flip)
    return b


def _chick(x, y, s=1.0):
    b = ellipse(0, -7, 8, 6.5, '#fff', '#8a94a6', 1) + circle(6, -15, 4.2, '#fff', '#8a94a6', 1)
    b += path('M3.5,-19 Q5,-23 6.5,-19 Q8,-23 9.5,-18.5', '#e0524a', '#c0392b', 0.8)
    b += poly([(10, -15.5), (13.5, -14.5), (10, -13.2)], '#e0a21a', 'none', 0) + circle(7, -15.5, 0.9, INK, 'none', 0)
    return group(b, x, y, s)


def _ic_rank(cx, cy):
    b = ''
    for dx, hh, n in ((-26, 20, '2'), (0, 30, '1'), (26, 13, '3')):
        b += rect(cx + dx - 12, cy + 24 - hh, 24, hh, '#f2f6fb' if n != '1' else '#dbe9f6', POP[1], 2, 1.1)
        b += T(cx + dx, cy + 24 - hh / 2 + 4, n, 10, POP[1], weight=700)
        b += _chick(cx + dx - 2, cy + 24 - hh, 1.1 if n == '1' else 0.9)
    return b


def _ic_leader(cx, cy):
    b = ''
    pos = ((22, -4, True), (2, -14, False), (2, 6, False), (-20, -24, False), (-20, 16, False))
    for dx, dy, lead in pos:
        s = 1.9 if lead else 1.5
        c = POP[1] if lead else '#7c8597'
        b += path(f'M{cx + dx - 8 * s:.1f},{cy + dy:.1f} Q{cx + dx - 4 * s:.1f},{cy + dy - 6 * s:.1f} {cx + dx:.1f},{cy + dy:.1f} '
                  f'Q{cx + dx + 4 * s:.1f},{cy + dy - 6 * s:.1f} {cx + dx + 8 * s:.1f},{cy + dy:.1f}', 'none', c, 2.4 if lead else 1.8)
    b += arrow(cx + 40, cy - 8, cx + 52, cy - 8, POP[1], 1.6, 7)
    b += T(cx + 22, cy + 12, '리더', 9, POP[1], weight=700)
    return b


def _hexagon(cx, cy, r, fill='#fbe7a6', stroke='#c99a1c'):
    pts = [(cx + r * math.cos(math.radians(60 * k + 30)), cy + r * math.sin(math.radians(60 * k + 30))) for k in range(6)]
    return poly(pts, fill, stroke, 1.1)


def _bee(x, y, s=1.0):
    b = ellipse(-3, -7, 5, 3.4, '#e9f4fb', '#8fb2c9', 0.8, -30) + ellipse(2, -7, 5, 3.4, '#e9f4fb', '#8fb2c9', 0.8, 30)
    b += ellipse(0, 0, 9, 6, '#f5c542', '#8a6a1a', 1)
    b += line(-3, -5.5, -3, 5.5, '#4a3a12', 2) + line(2, -5.8, 2, 5.8, '#4a3a12', 2)
    b += circle(10, -1, 3.8, '#4a3a12', 'none', 0)
    return group(b, x, y, s)


def _ic_society(cx, cy):
    b = ''
    for dx, dy in ((10, -9), (27.3, -9), (1.3, 6), (18.6, 6), (35.9, 6), (10, 21), (27.3, 21)):
        b += _hexagon(cx + dx, cy + dy - 4, 10)
    b += _bee(cx - 30, cy - 10, 1.1) + _bee(cx - 22, cy + 16, 0.95)
    return b


def _lion(x, y, r, mane=False):
    b = ''
    if mane:
        b += blob(x, y, r + 7, 11, 0.12, 4, '#d6913a', '#9a5f1c', 1)
    b += circle(x, y, r, '#f2cf86', '#a8742c', 1)
    b += circle(x - r * 0.62, y - r * 0.8, r * 0.3, '#f2cf86', '#a8742c', 0.9) + circle(x + r * 0.62, y - r * 0.8, r * 0.3, '#f2cf86', '#a8742c', 0.9)
    b += circle(x - r * 0.35, y - r * 0.15, 1.1, INK, 'none', 0) + circle(x + r * 0.35, y - r * 0.15, 1.1, INK, 'none', 0)
    b += poly([(x - r * 0.18, y + r * 0.18), (x + r * 0.18, y + r * 0.18), (x, y + r * 0.38)], '#6b4423', 'none', 0)
    return b


def _ic_family(cx, cy):
    return (_lion(cx - 26, cy - 2, 10, True) + _lion(cx + 6, cy + 2, 9) + _lion(cx + 27, cy + 13, 6.5)
            + _lion(cx + 43, cy + 13, 6.5))


INTRA = (('텃세', ('일정한 생활 공간을', '차지하고 지킨다.'), '은어, 까치', _ic_territory),
         ('순위제', ('힘의 세기에 따라', '순위를 정한다.'), '닭, 큰뿔양', _ic_rank),
         ('리더제', ('한 개체가 리더가 되어', '무리를 이끈다.'), '기러기, 양', _ic_leader),
         ('사회생활', ('일을 나누어 맡고', '협력한다 (분업).'), '꿀벌, 개미', _ic_society),
         ('가족생활', ('혈연관계인 개체들이', '함께 생활한다.'), '사자, 코끼리', _ic_family))


def fig_intra():
    b = ''
    for k, (nm, desc, ex, icon) in enumerate(INTRA):
        x = k * 132
        b += rect(x, 0, 122, 140, '#fff', POP[1], 8, 1.3) + rect(x + 6, 6, 110, 60, POP[0], 'none', 6, 0)
        b += icon(x + 61, 36)
        b += T(x + 61, 84, nm, 11.5, POP[1], weight=700)
        b += T(x + 61, 101, desc[0], 9, INK) + T(x + 61, 114, desc[1], 9, INK)
        b += T(x + 61, 132, '예: ' + ex, 9, MUTED)
    return svg(650, 142, b)


# ── 숲의 층상 구조 ───────────────────────────────────────
LAYERS = (('교목층', '키 큰 나무', 16, 66), ('아교목층', '중간 키의 나무', 66, 98), ('관목층', '키 작은 나무', 98, 126),
          ('초본층', '풀', 126, 146), ('지표층', '이끼, 지의류', 146, 154))


def fig_layers():
    g = 154
    b = ''
    for _, _, _, y2 in LAYERS[:-1]:
        b += line(0, y2, 440, y2, '#cdd6c4', 1, '3 3')
    for x in (52, 152, 252, 352):                                     # 교목
        b += rect(x - 4, 50, 8, g - 50, TRUNK[0], TRUNK[1], 1, 1)
        b += ellipse(x, 42, 50, 25, '#7fb86a', '#3f7a33', 1.2)
    for x in (100, 205, 300, 404):                                    # 아교목
        b += rect(x - 3, 84, 6, g - 84, TRUNK[0], TRUNK[1], 1, 0.9)
        b += ellipse(x, 82, 28, 14, '#a3d083', '#4f8a3f', 1.1)
    for k, x in enumerate((22, 70, 124, 176, 228, 280, 330, 378, 424)):   # 관목
        b += line(x, g, x, 122, TRUNK[1], 1.6)
        b += blob(x, 113, 13, 7, 0.14, k + 2, '#c0dd98', '#5d8f3c', 1)
    for k in range(32):                                               # 초본
        x = 6 + k * 13.6
        for a in (-18, 0, 18):
            r = math.radians(a)
            b += line(x, g - 2, x + 15 * math.sin(r), g - 2 - 17 * math.cos(r), '#5c9e44', 1.2)
    for k in range(40):                                               # 지표 (이끼)
        x = 4 + k * 11
        b += path(f'M{x - 4},{g} Q{x},{g - 7} {x + 4},{g}Z', '#6e9b3f', '#4d7a2a', 0.6)
    b += line(0, g, 440, g, '#8a7a55', 1.6)
    for nm, sub, y1, y2 in LAYERS:                                    # 오른쪽 이름표
        b += line(450, y1 + 1.5, 450, y2 - 1.5, COMM[1], 1.6) + line(450, y1 + 1.5, 455, y1 + 1.5, COMM[1], 1.2)
        b += line(450, y2 - 1.5, 455, y2 - 1.5, COMM[1], 1.2)
        ty = (y1 + y2) / 2 + 4
        b += T(462, ty, nm, 10.5, COMM[1], 'start', 700) + T(466 + _lw(nm, 10.5), ty, sub, 9, MUTED, 'start')
    for k, (fill, (_, _, y1, y2)) in enumerate(zip(('#ffd84d', '#ffe794', '#fff2c4', '#fff8e2', '#fffcf2'), LAYERS)):
        b += rect(600, y1, 16, y2 - y1, fill, 'none', 0, 0)
    b += rect(600, 16, 16, g - 16, 'none', '#c9a227', 2, 1)
    b += T(608, 10, '빛의 세기', 9, MUTED) + T(621, 30, '강', 9, INK, 'start', 700) + T(621, g - 2, '약', 9, INK, 'start', 700)
    return svg(650, 160, b)


# ── 탐구: 방형구법 ───────────────────────────────────────
QUAD = (('A', 18, 20), ('A', 72, 26), ('A', 40, 74), ('B', 74, 70), ('B', 26, 48)), \
       (('A', 24, 26), ('A', 70, 70), ('C', 66, 24)), \
       (('A', 20, 20), ('A', 52, 46), ('A', 22, 78), ('B', 74, 22), ('B', 78, 76), ('B', 46, 82)), \
       (('A', 72, 22), ('A', 26, 66), ('C', 70, 70)), \
       (('A', 22, 24), ('A', 70, 76), ('B', 62, 34))


def _sp(name, x, y, s=1.0):
    f, c = SP_FILL[name]
    if name == 'A':
        return circle(x, y, 6.5 * s, f, c, 1.2)
    if name == 'B':
        r = 10 * s
        return poly([(x, y - r), (x - r * 0.95, y + r * 0.65), (x + r * 0.95, y + r * 0.65)], f, c, 1.2)
    return rect(x - 5.5 * s, y - 5.5 * s, 11 * s, 11 * s, f, c, 1, 1.2)


def fig_quadrat():
    b = ''
    for k, items in enumerate(QUAD):
        x = k * 110
        b += rect(x, 4, 96, 96, '#f8f5ea', '#8a7a55', 2, 1.4)
        for q in (24, 48, 72):
            b += line(x + q, 4, x + q, 100, '#e3dac3', 0.8) + line(x, 4 + q, x + 96, 4 + q, '#e3dac3', 0.8)
        for nm, px, py in items:
            b += _sp(nm, x + px, 4 + py)
        b += T(x + 48, 117, 'ⅠⅡⅢⅣⅤ'[k], 11, INK, weight=700)
    for j, nm in enumerate('ABC'):
        y = 18 + j * 24
        b += _sp(nm, 562, y - 4) + T(576, y, f'종 {nm}', 10, INK, 'start', 700)
    b += T(552, 88, '방형구 1개의 크기', 9, MUTED, 'start') + T(552, 102, '1 m × 1 m', 9, MUTED, 'start')
    return svg(650, 122, b)


# ── 천이 ────────────────────────────────────────────────
def _ground(x, color='#d9c7a3'):
    return rect(x + 1, 66, 64, 10, color, 'none', 0, 0) + line(x + 1, 66, x + 65, 66, '#a88a5c', 1)


def _tile_icon(k, x):
    g = 66
    b = ''
    if k == 0:                                                        # 맨땅
        b += _ground(x, '#cfc6b8')
        for dx, rx in ((16, 9), (40, 12), (56, 6)):
            b += ellipse(x + dx, g - 2, rx, rx * 0.55, '#b9b3aa', '#7d766c', 1)
    elif k == 1:                                                      # 지의류
        b += _ground(x, '#cfc6b8') + path(f'M{x + 8},{g} Q{x + 14},{g - 26} {x + 33},{g - 28} Q{x + 54},{g - 26} {x + 58},{g}Z', '#c2bcb2', '#7d766c', 1.1)
        for dx, dy, r, c in ((20, -16, 4, '#d4c34a'), (32, -22, 3.5, '#9cbf5a'), (44, -15, 4.5, '#e0a33f'), (27, -8, 3, '#9cbf5a'), (48, -6, 3, '#d4c34a')):
            b += circle(x + dx, g + dy, r, c, 'none', 0)
    elif k == 2:                                                      # 이끼류
        b += _ground(x)
        for dx in range(6, 62, 7):
            b += path(f'M{x + dx - 4},{g} Q{x + dx},{g - 10} {x + dx + 4},{g}Z', '#6e9b3f', '#4d7a2a', 0.7)
    elif k == 3:                                                      # 초원
        b += _ground(x)
        for dx in (10, 24, 38, 52):
            for a in (-22, 0, 22):
                r = math.radians(a)
                b += line(x + dx, g, x + dx + 16 * math.sin(r), g - 20 * math.cos(r), '#5c9e44', 1.3)
        b += circle(x + 18, g - 22, 2.6, '#f2c14e', 'none', 0) + circle(x + 46, g - 20, 2.6, '#e88aa0', 'none', 0)
    elif k == 4:                                                      # 관목림
        b += _ground(x)
        for dx, r, s in ((18, 13, 5), (45, 15, 6)):
            b += line(x + dx, g, x + dx, g - 12, TRUNK[1], 1.5) + blob(x + dx, g - r - 6, r, 7, 0.14, s, '#c0dd98', '#5d8f3c', 1)
    elif k == 5:                                                      # 양수림
        b += _ground(x) + _pine(x + 20, g, 40) + _pine(x + 46, g, 34)
    elif k == 6:                                                      # 혼합림
        b += _ground(x) + _pine(x + 18, g, 36) + _broad(x + 46, g, 42, 13, DARK, 5)
    else:                                                             # 음수림
        b += _ground(x) + _broad(x + 20, g, 42, 14, DARK, 6) + _broad(x + 47, g, 40, 13, DARK, 7)
    return b


SUCC = ('맨땅', '지의류', '이끼류', '초원', '관목림', '양수림', '혼합림', '음수림')


def fig_succession():
    b = T(4, 13, '1차 천이 (건성 천이)', 10, INK, 'start', 700)
    for k, nm in enumerate(SUCC):
        x = 4 + k * 82
        b += rect(x, 20, 66, 78, '#f7f9f4', '#9aa79a', 6, 1.1)
        b += _tile_icon(k, x)
        b += T(x + 33, 91, nm, 10.5, INK, weight=700)
        if k < 7:
            b += arrow(x + 68, 52, x + 80, 52, GRAY, 1.6, 7)
    for k, tag, c, fill in ((1, '개척자', '#9a6d00', '#fff3d6'), (7, '극상', COMM[1], COMM[0])):
        x = 4 + k * 82
        b += rect(x + 10, 2, 46, 15, fill, c, 7, 1) + T(x + 33, 13, tag, 9, c, weight=700)
    # 2차 천이
    b += rect(4, 110, 214, 46, '#fdf3e7', ORANGE, 6, 1.2)
    b += T(14, 128, '2차 천이', 10.5, '#b8651a', 'start', 700)
    b += T(14, 145, '산불, 산사태로 숲이 사라져도 토양이 남은 곳', 9, INK, 'start')
    b += parrow([(220, 133), (291, 133), (291, 101)], ORANGE, 1.8)
    b += T(296, 128, '초원부터 시작한다', 9, '#b8651a', 'start', 700)
    # 빛의 변화
    b += line(447, 106, 611, 106, MUTED, 1.1) + line(447, 102, 447, 110, MUTED, 1) + line(611, 102, 611, 110, MUTED, 1)
    b += T(529, 124, '숲이 우거져 숲 바닥에 닿는 빛이 약해진다.', 9, INK)
    b += T(529, 139, '→ 그늘에서도 잘 자라는 음수가 많아진다.', 9, INK)
    return svg(650, 160, b)


# ── 종간 경쟁과 분서 ─────────────────────────────────────
def _mini(x0, title, curves):
    y0, w, h = 36, 140, 104
    oy = y0 + h
    b = _axes(x0, y0, w, h, '시간', '개체 수', 9)
    for f, c in curves:
        b += _pl([(x0 + t / 18 * w, oy - f(t) * (h - 8) / 100) for t in [i / 6 for i in range(109)]], c, 2.2)
    return b + T(x0 + w / 2, oy + 30, title, 10, INK, weight=700)


def fig_compete():
    def aur(t, K=95):
        return K / (1 + (K - 2) / 2 * math.exp(-0.6 * t))

    def cau(t):
        return 60 / (1 + 29 * math.exp(-0.5 * t))

    def cau_mix(t):
        return cau(t) * math.exp(-0.28 * max(0.0, t - 5))

    b = _legend(40, 12, [('애기짚신벌레', BLUE, None, 2.4), ('짚신벌레', ORANGE, None, 2.4)])
    b += _mini(34, '따로 기를 때', ((lambda t: aur(t), BLUE), (cau, ORANGE)))
    b += _mini(222, '함께 기를 때', ((lambda t: aur(t, 82), BLUE), (cau_mix, ORANGE)))
    b += T(186, 200, '(가) 짚신벌레 두 종의 경쟁 (경쟁 배타)', 10.5, INK, weight=700)

    # (나) 분서: 가문비나무 한 그루에서 먹이를 찾는 곳
    cx, ap, base = 462, 14, 168

    def hw(y):
        return (y - ap) / (base - ap) * 54

    b += rect(cx - 4, base, 8, 12, TRUNK[0], TRUNK[1], 1, 1)
    tiers = []
    for k in range(6):
        yt, yb = ap + k * 24, ap + k * 24 + 40
        yb = min(yb, base)
        tiers.append(poly([(cx, yt), (cx - hw(yb), yb), (cx + hw(yb), yb)], '#9fcf86', '#3f7a33', 1))
    b += ''.join(reversed(tiers))
    zones = (('A', [(cx, ap), (cx - hw(62), 62), (cx + hw(62), 62)]),
             ('B', [(cx - hw(68), 68), (cx - hw(114), 114), (cx - hw(114) * 0.45, 114), (cx - hw(68) * 0.45, 68)]),
             ('B', [(cx + hw(68), 68), (cx + hw(114), 114), (cx + hw(114) * 0.45, 114), (cx + hw(68) * 0.45, 68)]),
             ('C', [(cx - hw(120) * 0.5, 120), (cx - hw(164) * 0.5, 164), (cx + hw(164) * 0.5, 164), (cx + hw(120) * 0.5, 120)]))
    col = {'A': BLUE, 'B': ORANGE, 'C': PURPLE}
    light = {'A': '#d6e3f7', 'B': '#fde3c8', 'C': '#e7def5'}
    for nm, pts in zones:
        b += poly(pts, light[nm], 'none', 0).replace('/>', ' opacity="0.85"/>') + path(
            'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + 'Z', 'none', col[nm], 1.3, '3 2')
    b += _bird(cx, 48, 0.9, col['A']) + _bird(cx - 30, 98, 0.85, col['B']) + _bird(cx + 31, 92, 0.85, col['B'], True)
    b += _bird(cx - 2, 148, 0.9, col['C'])
    for k, (nm, where) in enumerate((('A', '꼭대기'), ('B', '중간의 바깥쪽'), ('C', '아래쪽의 안쪽'))):
        y = 42 + k * 34
        b += rect(530, y - 10, 14, 12, light[nm], col[nm], 2, 1.2) + T(550, y, f'솔새 {nm}: {where}', 9.5, INK, 'start')
    b += T(530, 148, '먹이를 찾는 곳을 나누어', 9, MUTED, 'start') + T(530, 162, '경쟁을 피한다.', 9, MUTED, 'start')
    b += T(540, 200, '(나) 솔새 세 종의 분서', 10.5, INK, weight=700)
    return svg(650, 206, b)


# ── 군집 내 개체군 사이의 상호 작용 ───────────────────────
RELS = (('종간 경쟁', (('−', '짚신벌레'), ('−', '애기짚신벌레')), '두 종 모두 손해를 본다.'),
        ('포식과 피식', (('+', '스라소니 (포식자)'), ('−', '눈신토끼 (피식자)')), '잡아먹고 잡아먹힌다.'),
        ('기생', (('+', '회충 (기생 생물)'), ('−', '사람 (숙주)')), '숙주의 양분을 빼앗는다.'),
        ('상리 공생', (('+', '콩과 식물'), ('+', '뿌리혹세균')), '두 종 모두 이익을 얻는다.'),
        ('편리 공생', (('+', '빨판상어'), ('0', '상어')), '한 종만 이익을 얻는다.'))


def _badge(x, y, s):
    return circle(x, y, 8.5, SIGN[s], 'none', 0) + T(x, y + 4.5, s, 12.5, '#fff', weight=700)


def fig_relations():
    b = ''
    for k, (nm, rows, note) in enumerate(RELS):
        x = k * 132
        b += rect(x, 0, 122, 114, '#fff', COMM[1], 8, 1.3)
        b += path(f'M{x},24 L{x},8 Q{x},0 {x + 8},0 L{x + 114},0 Q{x + 122},0 {x + 122},8 L{x + 122},24Z', COMM[0], COMM[1], 1.3)
        b += T(x + 61, 17, nm, 11, COMM[1], weight=700)
        for j, (s, who) in enumerate(rows):
            y = 44 + j * 24
            b += _badge(x + 16, y - 4, s) + T(x + 30, y, who, 9.5, INK, 'start')
        b += line(x + 8, 84, x + 114, 84, '#d5dae3', 1, '3 2') + T(x + 61, 103, note, 9, MUTED)
    return svg(650, 116, b)


# ── 문제용 그림 ─────────────────────────────────────────
def fig_q_growth():
    x0, y0, w, h = 34, 24, 240, 86
    oy = y0 + h

    def X(t):
        return x0 + t * w

    def Y(n):
        return oy - n * h / 140

    tcut = math.log(35) / 7
    ts = [i / 200 for i in range(201)]
    b = _axes(x0, y0, w, h, '시간', '개체 수') + T(x0 - 5, oy + 14, '0', 9.5, INK, 'end')
    for t, lab in ((0.3, 't<tspan font-size="7" dy="2">1</tspan>'), (0.85, 't<tspan font-size="7" dy="2">2</tspan>')):
        b += line(X(t), oy, X(t), y0 + 4, GRAY, 1, '3 3') + T(X(t), oy + 14, lab, 10, INK)
    b += _pl([(X(t), Y(4 * math.exp(7 * t))) for t in ts if t < tcut] + [(X(tcut), Y(140))], INK, 2, '6 4')
    b += _pl([(X(t), Y(_logistic(t))) for t in ts], INK, 2.2)
    b += T(X(tcut) + 6, y0 + 8, 'A', 11, INK, 'start', 700) + T(x0 + w - 4, Y(_logistic(1)) - 7, 'B', 11, INK, 'end', 700)
    return svg(290, 134, b)


def fig_q_survival():
    x0, y0, w, h = 44, 24, 200, 86
    oy = y0 + h
    top = y0 + 10
    dec = (oy - top) / 3

    def XA(a):
        return x0 + a * w

    def YL(lg):
        return oy - lg * dec

    b = _axes(x0, y0, w, h, '나이 (상댓값)', '생존 개체 수 (로그 눈금)')
    for k, lab in enumerate(('1', '10', '100', '1000')):
        b += line(x0 - 3, YL(k), x0, YL(k), INK, 1.2) + T(x0 - 6, YL(k) + 3.5, lab, 9, INK, 'end')
    aa = [i / 120 for i in range(121)]
    for f in (lambda a: 3 * (1 - a ** 6), lambda a: 3 * (1 - a), lambda a: (1 - a) + 2 * (1 - a) ** 8):
        b += _pl([(XA(a), YL(f(a))) for a in aa], INK, 2)
    b += T(XA(0.2) + 4, YL(1.136) - 8, 'A', 11, INK, 'start', 700)
    b += T(XA(0.45), top - 5, 'B', 11, INK, weight=700)
    b += T(XA(0.66) + 4, YL(1.02) - 2, 'C', 11, INK, 'start', 700)
    return svg(290, 134, b)
