"""통합과학1 Ⅱ-1-01 우주 초기에 형성된 원소 그림

그림 약속: 스펙트럼은 실제 빛의 색, 양성자 빨강, 중성자 회색, 전자 파랑, 빛 노랑 물결 화살표.
"""
import math
import random

from draw import *  # noqa: F401,F403
from draw import _gid
from astro import *  # noqa: F401,F403
from astro import CA_LINES, DARK, HE_LINES, H_LINES, NA_LINES, Q_DN, Q_UP
from icons import NAVY, bulb, galaxy, p10, stars, sun, telescope

CARD_LN = '#c9d2e3'
GOLD = '#e59a1a'


def _prism(cx, cy, s=1.0):
    b = poly([(0, -20), (20, 16), (-20, 16)], '#e4effc', '#5b7fae', 1.5)
    return group(b, cx, cy, s)


def _next(x, y, color=GRAY):
    return poly([(x, y - 6.5), (x + 9.5, y), (x, y + 6.5)], color)


def fig_open():
    """별빛을 나누어 성분을 알아낸다"""
    b = rect(3, 2, 674, 118, NAVY, NAVY, 8, 1) + stars(8, 8, 400, 80, 40, 9)
    b += circle(62, 60, 26, '#ffd97a', 'none', 0) + circle(62, 60, 17, '#fff4cf', 'none', 0) + T(62, 106, '아주 먼 별', 12, '#ffffff', weight=700)
    b += ray(96, 60, 196, 60, '#ffe08a', 2, 7) + T(146, 44, '별빛', 11.5, '#ffe08a', weight=700)
    b += group(telescope(0, 0, 1.25).replace(INK, '#dfe6f5'), 232, 58) + T(232, 106, '망원경', 12, '#ffffff', weight=700)
    b += _next(276, 60, '#aab8dc') + _prism(326, 60, 1.15) + T(326, 106, '분광기(프리즘)', 12, '#ffffff', weight=700)
    for k, c in enumerate(('#e2574c', '#f0a92e', '#f2df3c', '#4fb06d', '#4f7ad1', '#8a5cc2')):
        b += line(342, 60, 398, 39 + 8.4 * k, c, 2.2)
    b += strip(404, 36, 252, 48, cont=True, dark=[q for q, _ in H_LINES] + [447.1, 501.6, 587.6]) + T(530, 106, '스펙트럼: 이 검은 선은 무엇일까?', 12, '#ffffff', weight=700)
    return svg(680, 122, b)


def _slit(x, y):
    """분광기를 나타내는 작은 상자"""
    return rect(x - 13, y - 17, 26, 34, '#33405c', INK, 3, 1.2) + poly([(x, y - 9), (x + 8, y + 7), (x - 8, y + 7)], '#e4effc', '#a9bfea', 1)


def fig_kinds():
    """세 가지 스펙트럼이 나타나는 경우"""
    b = ''
    rows = [('연속 스펙트럼', '모든 색이 이어져 나타난다', '고온의 물체(전구, 별의 표면)'), ('방출 스펙트럼', '검은 바탕에 밝은 선이 나타난다', '고온의 기체'),
            ('흡수 스펙트럼', '연속 스펙트럼에 검은 선이 나타난다', '저온의 기체를 지난 빛')]
    for i, (n, s, src) in enumerate(rows):
        y = 2 + 84 * i
        c = y + 33
        b += rect(3, y, 674, 78, '#fff', CARD_LN, 8, 1.2)
        if i == 0:
            b += bulb(60, c - 2, 14) + ray(92, c, 246, c, GOLD, 1.8, 11)
        elif i == 1:
            b += gas(60, c - 1, 40, 22, '#e2574c', 24, 4) + ray(110, c, 246, c, '#e2574c', 1.8, 10)
        else:
            b += bulb(40, c - 2, 13) + ray(64, c, 104, c, GOLD, 1.8, 3) + gas(150, c - 1, 40, 22, '#7fa9e6', 24, 5) + ray(196, c, 246, c, GOLD, 1.8, 4)
        b += T(132, y + 71, src, 11, INK, weight=700)
        b += _slit(266, c) + _next(286, c)
        b += strip(304, y + 12, 210, 42, cont=i != 1, lines=H_LINES if i == 1 else (), dark=H_LINES if i == 2 else ())
        b += T(526, y + 31, n, 13, BLUE, 'start', 700)
        a, z = s.split(' ', 1) if i == 0 else s.split('에 ', 1)
        a, z = (a, z) if i == 0 else (a + '에', z)
        b += T(526, y + 49, a, 11, INK, 'start') + T(526, y + 64, z, 11, INK, 'start') if i else T(526, y + 49, '모든 색이', 11, INK, 'start') + T(526, y + 64, '이어져 나타난다', 11, INK, 'start')
    return svg(680, 250, b)


def fig_lines():
    """원소마다 다른 선 스펙트럼"""
    x, w, h = 120, 470, 27
    b = ''
    rows = [('수소', '방출', H_LINES, 0), ('수소', '흡수', H_LINES, 1), ('헬륨', '방출', HE_LINES, 0), ('나트륨', '방출', NA_LINES, 0)]
    ys = [4, 34, 74, 108]
    for lam, _ in H_LINES:
        xx = lam_x(x, w, lam)
        b += line(xx, 0, xx, 66, '#ffffff', 0)
    for (n, k, ls, ab), y in zip(rows, ys):
        b += T(58, y + 18, n, 12.5, INK, weight=700) + T(100, y + 18, k, 11, MUTED)
        b += strip(x, y, w, h, cont=bool(ab), lines=() if ab else ls, dark=ls if ab else ())
    b += path('M600,18 h10 v30 h-10', 'none', RED, 1.3) + T(618, 28, '선의 위치가', 11, RED, 'start', 700) + T(618, 43, '같다', 11, RED, 'start', 700)
    b += nm_axis(x, 142, w)
    return svg(680, 162, b)


STAR_S = [q for q, _ in H_LINES] + [q for q, _ in HE_LINES]


def fig_star():
    """별의 대기가 빛을 흡수하는 모습과 스펙트럼 비교"""
    b = rect(3, 2, 236, 178, '#141c3f', NAVY, 8, 1) + stars(8, 6, 226, 60, 22, 6)
    cid = _gid('st')
    b += f'<defs><clipPath id="{cid}"><rect x="3" y="2" width="236" height="178" rx="8"/></clipPath></defs><g clip-path="url(#{cid})">'
    b += circle(72, 268, 190, '#5b6aa8', 'none', 0) + circle(72, 268, 146, '#ffd25e', '#e59a1a', 1.5) + '</g>'
    b += T(66, 160, '별의 표면', 12, '#6b4a00', weight=700) + T(62, 108, '별의 대기(저온의 기체)', 11, '#ffffff', weight=700)
    b += ray(128, 128, 192, 40, '#ffe08a', 2, 7) + T(176, 26, '별빛', 11.5, '#ffe08a', 'end', 700)
    b += T(190, 122, '대기의 원소가', 10.5, '#ffffff') + T(190, 137, '특정한 빛을', 10.5, '#ffffff') + T(190, 152, '흡수한다', 10.5, '#ffffff')
    x, w = 316, 352
    b += T(280, 27, '별 S', 12.5, INK, weight=700) + strip(x, 6, w, 34, cont=True, dark=STAR_S)
    for k, (n, ls, ok) in enumerate((('수소', H_LINES, 1), ('헬륨', HE_LINES, 1), ('칼슘', CA_LINES, 0))):
        y = 62 + 42 * k
        b += T(280, y + 14, n, 12.5, INK, weight=700) + T(280, y + 29, '있다' if ok else '없다', 11, GREEN if ok else RED, weight=700) + strip(x, y, w, 28, lines=ls)
    for lam, _ in H_LINES:
        xx = lam_x(x, w, lam)
        b += line(xx, 41, xx, 61, '#e2574c', 1.2, '3 2')
    return svg(680, 182, b)


def fig_ratio():
    """우주를 이루는 원소의 질량비"""
    b = ''
    x0, W = 60, 560
    a, c = W * 0.74, W * 0.24
    b += rect(x0, 10, f'{a:.1f}', 40, '#dbe6fb', BLUE, 0, 1.3) + rect(f'{x0 + a:.1f}', 10, f'{c:.1f}', 40, '#fde3c8', '#c46a1c', 0, 1.3) + rect(f'{x0 + a + c:.1f}', 10, f'{W - a - c:.1f}', 40, '#c3c9d4', '#5b6578', 0, 1.3)
    b += T(x0 + a / 2, 35, '수소 약 74 %', 14, BLUE, weight=700) + T(x0 + a + c / 2, 35, '헬륨 약 24 %', 14, '#b0610f', weight=700) + T(x0 + W + 6, 28, '나머지', 11, MUTED, 'start') + T(x0 + W + 6, 42, '약 2 %', 11, MUTED, 'start')
    b += line(x0, 56, x0, 62, BLUE, 1.3) + line(x0, 62, x0 + a - 2, 62, BLUE, 1.3) + line(x0 + a - 2, 56, x0 + a - 2, 62, BLUE, 1.3) + T(x0 + a / 2, 78, '3', 14, BLUE, weight=700)
    b += line(x0 + a + 2, 56, x0 + a + 2, 62, '#b0610f', 1.3) + line(x0 + a + 2, 62, x0 + a + c, 62, '#b0610f', 1.3) + line(x0 + a + c, 56, x0 + a + c, 62, '#b0610f', 1.3) + T(x0 + a + c / 2, 78, '1', 14, '#b0610f', weight=700) + T(x0 + a, 78, ':', 14, INK, weight=700)
    return svg(680, 84, b)


def fig_matter():
    """물질을 이루는 작은 입자"""
    b, cw = '', 157
    data = [('원자', '원자핵 + 전자'), ('원자핵', '양성자 + 중성자'), ('양성자와 중성자', '각각 쿼크 3개'), ('기본 입자', '더 나눌 수 없다')]
    for i, (n, s) in enumerate(data):
        x = 3 + 172 * i
        c = x + cw / 2
        b += rect(x, 2, cw, 126, '#fff', CARD_LN, 8, 1.3) + T(c, 21, n, 13, INK, weight=700) + T(c, 119, s, 11.5, MUTED)
        if i == 0:
            b += he_atom(c, 66, 34, 5.6)
        elif i == 1:
            b += he_nucleus(c, 66, 14)
        elif i == 2:
            b += nucleon(c - 32, 60, 21, 'p') + nucleon(c + 32, 60, 21, 'n') + T(c - 32, 97, '양성자(+)', 11, '#a83a34', weight=700) + T(c + 32, 97, '중성자(0)', 11, MUTED, weight=700)
        else:
            b += quark(c - 44, 58, 8, True) + quark(c - 20, 58, 8, False) + T(c - 32, 88, '쿼크', 11.5, PURPLE, weight=700) + electron(c + 36, 58, 7, True) + T(c + 36, 88, '전자(−)', 11.5, BLUE, weight=700)
        if i < 3:
            b += _next(x + cw + 2.8, 66)
    return svg(680, 130, b)


def fig_timeline():
    """우주 초기에 입자가 만들어진 과정"""
    b = ''
    # 팽창하는 우주
    b += path('M34,112 C100,70 180,48 300,36 S560,14 672,8 V216 C560,210 420,200 300,188 S100,154 34,112Z', '#f3f6fd', '#c3d0ee', 1.4)
    b += circle(34, 112, 5, '#ffd25e', '#e59a1a', 1.4) + ''.join(line(34 + 9 * math.cos(a), 112 + 9 * math.sin(a), 34 + 16 * math.cos(a), 112 + 16 * math.sin(a), GOLD, 1.8) for a in [math.radians(45 * k) for k in range(8)])
    xs = [96, 208, 336, 474, 606]
    data = [('기본 입자', '빅뱅 직후', '매우 뜨겁다'), ('양성자, 중성자', f'약 {p10(-6, 11)}초', '쿼크 3개가 결합'), ('헬륨 원자핵', '약 3분', '양성자 2 + 중성자 2'), ('원자', '약 38만 년', '약 3000 K'), ('별과 은하', '수억 년 뒤', '원자가 모인다')]
    # 입자
    for (x, y), k in zip(scatter(15, 66, 88, 58, 48, 11, 3), range(99)):
        b += quark(x, y, 3.6, k % 2 == 0) if k % 3 else electron(x, y, 3)
    for (x, y), k in zip(scatter(9, 176, 74, 66, 74, 17, 5), range(99)):
        b += electron(x, y, 3) if k in (3, 7) else nucleon(x, y, 8.5, 'p' if k % 3 else 'n')
    for (x, y), k in zip(scatter(12, 296, 60, 82, 102, 21, 8), range(99)):
        b += he_nucleus(x, y, 5.4, False) if k in (0, 5) else electron(x, y, 3) if k in (2, 4, 8, 10) else proton(x, y, 6)
    for (x, y), k in zip(scatter(7, 430, 56, 88, 110, 35, 4), range(99)):
        b += he_atom(x, y, 15, 3.2, sign=False) if k == 2 else h_atom(x, y, 14, 4.6, a=40 * k)
    b += galaxy(596, 88, 27, 5) + galaxy(644, 146, 17, 9) + circle(572, 150, 9, '#ffe28a', GOLD, 1) + circle(612, 172, 6, '#ffe28a', GOLD, 1) + circle(640, 60, 5, '#ffe28a', GOLD, 1)
    for x, (n, t, s) in zip(xs, data):
        b += line(x, 216, x, 226, GRAY, 1.2) + circle(x, 228, 3.4, BLUE, 'none', 0)
        b += T(x, 248, t, 12.5, BLUE, weight=700) + T(x, 266, n, 12.5, INK, weight=700) + T(x, 283, s, 10.8, MUTED)
    b += arrow(20, 228, 676, 228, BLUE, 1.6, 9) + ''.join(circle(x, 228, 3.4, BLUE, '#fff', 1) for x in xs) + T(34, 248, '빅뱅', 12.5, RED, weight=700)
    return svg(680, 288, b)


def fig_three_one():
    """양성자와 중성자의 개수비 7 : 1에서 질량비 3 : 1이 나오는 까닭"""
    b = rect(3, 2, 236, 148, '#fff', CARD_LN, 8, 1.3) + rect(441, 2, 236, 148, '#fff', CARD_LN, 8, 1.3)
    b += T(121, 21, '양성자 14개, 중성자 2개', 12.5, INK, weight=700) + T(559, 21, '원자핵이 만들어진 뒤', 12.5, INK, weight=700)
    k = 0
    for r in range(2):
        for c in range(8):
            x, y = 24 + 27.7 * c, 58 + 34 * r
            b += neutron(x, y, 10) if c == 7 else proton(x, y, 10)
            k += 1
    b += T(121, 122, '개수비  양성자 : 중성자', 11.5, MUTED) + T(121, 141, '7 : 1', 14, INK, weight=700)
    b += arrow(250, 74, 430, 74, GRAY, 2.4, 11) + T(340, 50, '양성자 2개와 중성자 2개가', 11.5, INK) + T(340, 65, '헬륨 원자핵 1개를 만든다', 11.5, INK) + T(340, 96, '남은 양성자는', 11.5, INK) + T(340, 112, '그대로 수소 원자핵이다', 11.5, INK)
    for r in range(2):
        for c in range(6):
            b += proton(462 + 22 * c, 50 + 30 * r, 9)
    b += T(517, 116, '수소 원자핵 12개', 11.5, '#a83a34', weight=700) + he_nucleus(636, 64, 12) + T(632, 116, '헬륨 원자핵 1개', 11.5, INK, weight=700)
    b += T(517, 138, '질량 12', 13, INK, weight=700) + T(578, 138, ':', 13, INK, weight=700) + T(632, 138, '질량 4', 13, INK, weight=700)
    return svg(680, 152, b)


def fig_cmb():
    """원자가 만들어지기 전과 후의 빛"""
    b = ''
    data = [('원자가 만들어지기 전', '전자와 부딪혀 빛이 곧게 나아가지 못한다', '#fff6e2', '#e8cf95'), ('원자가 만들어진 뒤(약 38만 년)', '빛이 우주 공간으로 자유롭게 퍼져 나간다', '#f3f6fd', '#c3d0ee')]
    for i, (t, s, bg, ln) in enumerate(data):
        x = 3 + 344 * i
        b += rect(x, 2, 330, 172, bg, ln, 8, 1.3) + T(x + 165, 21, t, 13, INK, weight=700) + T(x + 165, 164, s, 11.5, INK, weight=700)
        if i == 0:
            zig = [(24, 132), (70, 74), (112, 118), (160, 52), (196, 108), (246, 66), (232, 126), (300, 100)]
            cid = [(70, 74), (112, 118), (160, 52), (196, 108), (246, 66), (232, 126)]
            way = [(x + x1 + (x2 - x1) * t / 5, y1 + (y2 - y1) * t / 5, 16) for (x1, y1), (x2, y2) in zip(zig, zig[1:]) for t in range(6)]
            pts = scatter(9, x + 20, 40, 290, 104, 30, 12, way)
            for k, (px, py) in enumerate(pts):
                b += he_nucleus(px, py, 5.2, False) if k == 2 else electron(px, py, 4.4, True) if k in (4, 7) else proton(px, py, 7)
            for k in range(len(zig) - 1):
                (x1, y1), (x2, y2) = zig[k], zig[k + 1]
                L = math.hypot(x2 - x1, y2 - y1)
                g = 7 if k else 0
                b += ray(x + x1 + (x2 - x1) / L * g, y1 + (y2 - y1) / L * g, x + x2 - (x2 - x1) / L * 7, y2 - (y2 - y1) / L * 7, GOLD, 1.7, max(2, int(L / 13)), 2.6, True)
            b += ''.join(electron(x + a, c, 4.6, True) for a, c in cid)
        else:
            for px, py, k in ((46, 60, 1), (112, 122, 2), (168, 56, 0), (226, 126, 1), (290, 58, 1), (40, 128, 1), (286, 130, 1)):
                b += he_atom(x + px, py, 17, 4, sign=False) if k == 0 else h_atom(x + px, py, 15, 5.4, a=70 * k + px)
            b += ray(x + 14, 92, x + 318, 92, GOLD, 2, 20, 3.2)
    return svg(680, 176, b)


# ── 예제와 문제 ───────────────────────────────────────────
A_L, B_L, C_L = (425, 505, 640), (460, 560, 690), (405, 535, 600)


def _compare(w, h, gray=False, names=('별 S', 'A', 'B', 'C'), x=48, sh=24, gap=34):
    b = ''
    rows = [(names[0], None), (names[1], A_L), (names[2], B_L), (names[3], C_L)]
    for k, (n, ls) in enumerate(rows):
        y = 4 + gap * k + (6 if k else 0)
        b += T(x - 8, y + sh / 2 + 4.5, n, 12, INK, 'end', 700)
        b += strip(x, y, w - x - 4, sh, cont=ls is None, lines=ls or (), dark=A_L + C_L if ls is None else (), gray=gray)
    return svg(w, 4 + gap * 4 + 2, b)


def fig_ex_star():
    """예제 2: 별 S와 원소 A, B, C의 스펙트럼 (S에는 A와 C가 있다)"""
    return _compare(282, 146)


def fig_q_kinds():
    """마무리 1: 세 스펙트럼"""
    b = ''
    ls = (430, 500, 610, 660)
    for k, n in enumerate(('(가)', '(나)', '(다)')):
        y = 4 + 40 * k
        b += T(18, y + 18, n, 12, INK, weight=700) + strip(40, y, 230, 27, cont=k != 1, lines=ls if k == 1 else (), dark=ls if k == 2 else (), gray=True)
    return svg(276, 118, b)


def fig_q_star():
    """마무리 6: 별 S1, S2와 원소 X의 스펙트럼"""
    b = ''
    x_l = (440, 520, 655)
    y_l = (470, 590)
    for k, (n, li, da) in enumerate((('원소 X', x_l, None), ('별 A', None, x_l + y_l), ('별 B', None, y_l))):
        y = 4 + 40 * k
        b += T(46, y + 18, n, 12, INK, 'end', 700) + strip(54, y, 222, 27, cont=li is None, lines=li or (), dark=da or (), gray=True)
    return svg(280, 118, b)


def fig_q_pn():
    """마무리 5: 우주 초기의 두 시기"""
    b = ''
    for i, t in enumerate(('(가)', '(나)')):
        x = 2 + 150 * i
        b += rect(x, 2, 142, 118, '#fff', INK, 3, 1.2) + T(x + 71, 138, t, 12, INK, weight=700)
    for k, (px, py) in enumerate(scatter(16, 16, 16, 114, 90, 20, 21)):
        b += neutron(px, py, 7, True) if k in (3, 11) else proton(px, py, 7, True, True)
    pts = scatter(12, 166, 16, 114, 90, 20, 33, [(222, 62, 29)])
    b += ''.join(proton(px, py, 7, True, True) for px, py in pts) + he_nucleus(222, 62, 7, True, True)
    b += proton(16, 158, 6, True, True) + T(27, 162, '양성자', 11, INK, 'start') + neutron(88, 158, 6, True) + T(99, 162, '중성자', 11, INK, 'start')
    return svg(296, 170, b)


def fig_q_temp():
    """마무리 2: 우주의 온도 변화"""
    x0, y0 = 30, 138
    b = arrow(x0, y0, 272, y0, INK, 1.3, 8) + arrow(x0, y0, x0, 6, INK, 1.3, 8) + T(x0 + 6, 13, '우주의 온도', 11, INK, 'start') + T(272, y0 + 17, '시간', 11, INK, 'end')
    f = lambda t: y0 - 112 * math.exp(-t * 2.6) - 3
    pts = [(x0 + 10 + 218 * k / 60, f(k / 60)) for k in range(61)]
    b += path('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts), 'none', INK, 1.9)
    for n, t, s in (('A', 0.2, '약 3분'), ('B', 0.66, '약 38만 년')):
        x = x0 + 10 + 218 * t
        b += line(x, f(t), x, y0, GRAY, 1, '4 3') + circle(x, f(t), 3.4, INK, '#fff', 1) + T(x + 8, f(t) - 6, n, 12.5, INK, 'start', 700) + T(x, y0 + 17, s, 11, INK)
    return svg(280, 162, b)
