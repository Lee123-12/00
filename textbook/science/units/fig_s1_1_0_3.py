"""통합과학1 Ⅰ-03 측정과 측정 표준 그림

그림 약속: 어림 주황, 측정 파랑, 측정 표준 초록.
"""
import random

from draw import *  # noqa: F401,F403
from draw import _gid
from icons import balance, clock, earth, p10, person, phone, ring, ruler, runner, scale_dish, sun, thermometer, NAVY

EST, EST_LN, EST_TX = '#fdeedd', '#e8b57f', '#b0610f'
MEA, MEA_LN = '#e6eefc', '#a9bfea'
STD, STD_LN, STD_TX = '#e3f5ea', '#8fcbaa', '#1f6e44'
SKIN, SKIN_LN = '#f7d7bd', '#c08a62'


def _span(x, w, y):
    """한 뼘: 엄지와 새끼손가락을 벌린 모습(호로 나타냄)"""
    return path(f'M{x + 1.5:.1f},{y} Q{x + w / 2:.1f},{y - 21} {x + w - 1.5:.1f},{y}', 'none', SKIN_LN, 2.4) + circle(x + 1.5, y, 2.2, SKIN, SKIN_LN, 1) + circle(x + w - 1.5, y, 2.2, SKIN, SKIN_LN, 1)


def fig_open():
    x0, L = 118, 490
    b = ''
    for i, (n, c) in enumerate((('A', 7), ('B', 8), ('C', 6))):
        y = 28 + 34 * i
        b += T(58, y - 2, f'학생 {n}', 12.5, INK, weight=700) + ''.join(_span(x0 + L * k / c, L / c, y) for k in range(c))
        b += T(x0 + L + 34, y - 2, f'{c}뼘', 14, RED, weight=700)
    b += rect(x0, 106, L, 15, WOOD, '#8a6a3c', 2, 1.3) + rect(x0 + 16, 121, 9, 26, WOOD, '#8a6a3c', 1, 1.2) + rect(x0 + L - 25, 121, 9, 26, WOOD, '#8a6a3c', 1, 1.2)
    b += T(58, 118, '책상', 12.5, INK, weight=700)
    b += dim(x0, x0 + L, 139, '줄자로 재면 누가 재어도 126 cm', BLUE, False, 12)
    return svg(680, 150, b)


def fig_estimate():
    b = ''
    data = [('기준과 비교하기', '한 걸음 약 70 cm', '100걸음이면 약 70 m'), ('모아서 나누기', '종이 100장의 두께 1 cm', '한 장은 0.1 mm'), ('일부로 전체 구하기', '관중석 한 구역에 약 500명', '20구역이면 약 10000명')]
    for i, (n, s1, s2) in enumerate(data):
        x = 3 + 229 * i
        c = x + 108
        b += rect(x, 2, 216, 148, '#fff', EST_LN, 8, 1.3) + rect(x, 2, 216, 25, EST, EST_LN, 8, 1.3) + T(c, 19.5, n, 12.5, EST_TX, weight=700)
        if i == 0:
            b += line(x + 16, 98, x + 200, 98, INK, 1.4) + runner(x + 46, 97, 48, BLUE)
            for k in range(5):
                b += path(f'M{x + 68 + 25 * k},92 q12.5,-15 25,0', 'none', ORANGE, 1.7)
            b += T(x + 130, 72, '70 cm씩', 11, EST_TX, weight=700)
        elif i == 1:
            for k in range(10):
                b += rect(x + 62 - (k % 2) * 1.5, 88 - 5.2 * k, 74, 4.6, '#ffffff', '#7f8ba3', 0.5, 0.9)
            b += line(x + 146, 41, x + 146, 93, RED, 1.3) + line(x + 142, 41, x + 150, 41, RED, 1.3) + line(x + 142, 93, x + 150, 93, RED, 1.3)
            b += T(x + 156, 71, '1 cm', 12, RED, 'start', 700)
        else:
            rnd = random.Random(8)
            for q in range(5):
                xx = x + 14 + 39 * q
                b += rect(xx, 44, 34, 50, EST if q == 1 else '#f4f6fa', ORANGE if q == 1 else '#b9c2d2', 2, 1.8 if q == 1 else 1)
                b += ''.join(circle(xx + 5 + 6 * a + rnd.uniform(-0.6, 0.6), 50 + 6.4 * e + rnd.uniform(-0.6, 0.6), 1.9, EST_TX if q == 1 else '#8a94a6', 'none', 0) for a in range(5) for e in range(7))
            b += T(x + 70, 39, '500명', 10.5, EST_TX, weight=700)
        b += T(c, 121, s1, 11.5, INK) + T(c, 140, s2, 12, RED, weight=700)
    return svg(680, 152, b)


def _eye(x, y, s=1.0, flip=False):
    b = path('M-11,0 Q0,-10 11,0 Q0,10 -11,0Z', '#fff', INK, 1.3) + circle(3, 0, 4.6, '#7a5a3a', INK, 0.7) + circle(4, 0, 2.1, INK, 'none', 0)
    return group(b, x, y, s)


def fig_reading():
    b = ''
    for i, t in enumerate(('(가) 자', '(나) 눈금실린더', '(다) 디지털 온도계')):
        b += rect(3 + 229 * i, 2, 216, 178, '#fff', '#c9d2e3', 8, 1.3) + T(111 + 229 * i, 22, t, 12.5, INK, weight=700)
    # (가) 8 cm 근처를 확대한 자
    X = lambda v: 24 + (v - 7.8) / 1.0 * 176        # 7.8 ~ 8.8 cm
    cid = _gid('rd')
    b += rect(12, 76, 198, 48, '#fbe7b5', '#a8812f', 2, 1.3)
    for k in range(-1, 11):
        v = 7.8 + 0.1 * k
        big = k == 2
        if 13 < X(v) < 209:
            b += line(X(v), 76, X(v), 76 + (24 if big else 14), '#7a5a10', 1.3)
    b += T(X(8), 115, '8', 14, INK, weight=700) + T(196, 117, 'cm', 10.5, INK)
    b += (f'<defs><clipPath id="{cid}"><rect x="4" y="40" width="214" height="36"/></clipPath></defs><g clip-path="url(#{cid})">'
          + poly([(4, 48), (X(8.12), 48), (X(8.35), 61), (X(8.12), 74), (4, 74)], '#f3c65b', '#a8812f', 1.3) + poly([(X(8.28), 57), (X(8.35), 61), (X(8.28), 65)], INK) + '</g>')
    b += line(X(8.35), 61, X(8.35), 100, RED, 1.4, '3 2')
    b += T(X(8.3) - 5, 137, '8.3', 10.5, MUTED) + T(X(8.4) + 5, 137, '8.4', 10.5, MUTED) + line(X(8.3), 91, X(8.3) - 4, 127, GRAY, 0.8) + line(X(8.4), 91, X(8.4) + 4, 127, GRAY, 0.8)
    b += T(111, 160, '8.35 cm', 14, RED, weight=700) + T(111, 175, '마지막 5는 어림한 값', 10.5, MUTED)
    # (나) 눈금실린더 30~40 mL
    ox = 232
    Y = lambda v: 140 - (v - 30) * 9.6
    cx1, cx2 = ox + 92, ox + 136
    m = Y(36.5)
    b += path(f'M{cx1},36 V{144} Q{cx1},150 {cx1 + 6},150 H{cx2 - 6} Q{cx2},150 {cx2},144 V36', '#ffffff', '#5b7fae', 1.6)
    b += path(f'M{cx1 + 1},{m - 6} Q{(cx1 + cx2) / 2},{m + 6} {cx2 - 1},{m - 6} V143 Q{cx2 - 1},149 {cx2 - 7},149 H{cx1 + 7} Q{cx1 + 1},149 {cx1 + 1},143Z', '#a9cff2', '#5b8fd0', 1)
    for v in range(30, 41):
        b += line(cx1, Y(v), cx1 + (16 if v % 5 == 0 else 9), Y(v), '#33507a', 1.1)
        if v % 5 == 0:
            b += T(cx1 - 5, Y(v) + 4, str(v), 10.5, INK, 'end')
    b += line(cx2 + 34, m, cx1 - 2, m, GREEN, 1.5, '4 3') + _eye(cx2 + 50, m, 0.95) .replace('<circle cx="3.0"', '<circle cx="-3.0"').replace('<circle cx="4.0"', '<circle cx="-4.0"')
    b += line(cx2 + 34, m - 31, cx1 + 14, m + 11, GRAY, 1.1, '3 3') + _eye(cx2 + 50, m - 37, 0.8).replace('<circle cx="3.0"', '<circle cx="-3.0"').replace('<circle cx="4.0"', '<circle cx="-4.0"')
    b += T(cx2 + 68, m - 33, '×', 13, RED, weight=700) + T(cx2 + 68, m + 5, '○', 12, GREEN, weight=700)
    b += T(ox + 50, 72, '눈높이를', 10.5, MUTED) + T(ox + 50, 86, '맞춘다', 10.5, MUTED)
    b += T(ox + 108, 170, '36.5 mL', 14, RED, weight=700)
    # (다)
    ox = 461
    b += rect(ox + 60, 46, 96, 58, '#dfe4ee', INK, 8, 1.4) + rect(ox + 68, 55, 80, 34, '#cfe3c4', INK, 2, 1) + T(ox + 108, 80, '23.4 °C', 18, INK, weight=700)
    b += line(ox + 108, 104, ox + 108, 134, '#8a94a6', 3.4) + circle(ox + 108, 135, 3, '#5b6578', 'none', 0) + T(ox + 108, 98, '', 9)
    b += T(ox + 108, 160, '23.4 °C', 14, RED, weight=700) + T(ox + 108, 175, '표시된 값을 그대로 읽는다', 10.5, MUTED)
    return svg(680, 182, b)


def fig_meter():
    """1미터를 정하는 기준의 변화"""
    b, cw = '', 157
    data = [('사람의 몸', '옛날', '팔꿈치에서 손끝까지', '사람마다 다르다', RED), ('지구', '1790년대', '북극~적도 거리의 1000만분의 1', '다시 재기 어렵다', RED),
            ('금속 막대(원기)', '1889년', '백금 합금 막대의 두 눈금 사이', '조금씩 변할 수 있다', RED), ('빛', '1983년~', '진공에서 빛이 간 거리', '언제 어디서나 같다', GREEN)]
    for i, (n, yr, s, eva, col) in enumerate(data):
        x = 3 + 172 * i
        c = x + cw / 2
        good = i == 3
        b += rect(x, 2, cw, 182, '#fff', STD_LN if good else '#c9d2e3', 8, 1.8 if good else 1.3)
        b += T(c, 21, n, 13, STD_TX if good else INK, weight=700) + T(c, 38, yr, 11, MUTED)
        if i == 0:
            b += path(f'M{x + 34},98 V66 Q{x + 34},60 {x + 41},60 H{x + 104}', 'none', SKIN_LN, 17) + path(f'M{x + 34},98 V66 Q{x + 34},60 {x + 41},60 H{x + 104}', 'none', SKIN, 14)
            for k in range(4):
                b += path(f'M{x + 104},{55 + 3.6 * k} h{(20, 24, 22, 17)[k]}', 'none', SKIN_LN, 4.4) + path(f'M{x + 104},{55 + 3.6 * k} h{(20, 24, 22, 17)[k]}', 'none', SKIN, 2.8)
            b += line(x + 27, 80, x + 129, 80, RED, 1.3) + line(x + 27, 76, x + 27, 84, RED, 1.3) + line(x + 129, 76, x + 129, 84, RED, 1.3)
        elif i == 1:
            b += earth(c, 81, 33) + path(f'M{c},48 A33,33 0 0 1 {c + 33},81', 'none', RED, 3.4) + line(c - 38, 81, c + 38, 81, '#ffffff', 0.9, '3 2')
        elif i == 2:
            b += poly([(x + 16, 74), (x + 28, 64), (x + 144, 64), (x + 132, 74)], '#eef0f4', '#6b7385', 1.2) + poly([(x + 132, 74), (x + 144, 64), (x + 144, 78), (x + 132, 88)], '#b9c0cd', '#6b7385', 1.2) + rect(x + 16, 74, 116, 14, '#d3d8e2', '#6b7385', 0, 1.2)
            b += line(x + 32, 74, x + 32, 88, RED, 1.5) + line(x + 120, 74, x + 120, 88, RED, 1.5) + arrow(x + 70, 102, x + 32, 102, RED, 1.2, 6) + arrow(x + 82, 102, x + 120, 102, RED, 1.2, 6) + T(x + 76, 106, '1 m', 10.5, RED, weight=700, halo=True)
        else:
            b += rect(x + 10, 64, 137, 24, '#1b2550', '#1b2550', 4, 1) + arrow(x + 18, 76, x + 140, 76, '#ffd25e', 3, 10) + T(c, 104, '1/299792458초 동안', 10.5, INK)
        b += ''.join(T(c, 129 + 14 * k, q, 10.8, INK) for k, q in enumerate(s.split('|') if '|' in s else ([s] if len(s) < 14 else [s[:s.rfind(' ', 0, 12)], s[s.rfind(' ', 0, 12) + 1:]])))
        b += line(x + 12, 150, x + cw - 12, 150, '#dbe1ec', 1) + T(c, 171, eva, 12, col, weight=700)
        if i < 3:
            b += poly([(x + cw + 1.5, 86), (x + cw + 10.5, 92), (x + cw + 1.5, 98)], GRAY)
    return svg(680, 186, b)


def _bolt_nut(cx, cy, r=1.0):
    b = poly([(-22, -9), (-14, -9), (-14, 9), (-22, 9)], '#aeb8ca', INK, 1.2) + rect(-14, -5, 26, 10, '#d3d8e2', INK, 1, 1.1) + ''.join(line(-11 + 4 * k, -5, -9 + 4 * k, 5, INK, 0.8) for k in range(6))
    b += poly([(15, -10), (25, -10), (29, 0), (25, 10), (15, 10), (11, 0)], '#c9b48c', INK, 1.2) + circle(20, 0, 5, '#fff', INK, 1.1)
    return group(b, cx, cy, r)


def fig_life():
    b = ''
    data = [('시장과 마트', '어느 가게에서 달아도', '고기 600 g은 600 g이다'), ('병원', '어느 병원에서 재어도', '혈당을 비교할 수 있다'), ('대기 정보', '전국의 미세 먼지 농도를', '같은 방법으로 잰다'),
            ('공장', '다른 공장에서 만든', '볼트와 너트도 꼭 맞는다'), ('스포츠', '다른 대회에서 세운', '기록과 비교할 수 있다'), ('시각', '모든 휴대 전화의 시각을', '표준시에 맞춘다')]
    for i, (n, s1, s2) in enumerate(data):
        x, y = 3 + 229 * (i % 3), 2 + 84 * (i // 3)
        cx, cy = x + 38, y + 38
        if i == 0:
            body = group(scale_dish(0, 0, 46, '600 g') + ellipse(0, -25, 14, 5.5, '#e88a84', '#a83a34', 1.1) + ellipse(-3, -25.5, 5, 2, '#fbdcdc', 'none', 0), 0, 15)
        elif i == 1:
            body = path('M0,-19 C10,-4 13,2 13,8 A13,13 0 0 1 -13,8 C-13,2 -10,-4 0,-19Z', '#e2574c', '#a83a34', 1.3) + path('M-7,8 A7,7 0 0 0 -1,14', 'none', '#ffffff', 1.8)
        elif i == 2:
            rnd = random.Random(5)
            body = path('M-20,8 q-6,-12 6,-14 q4,-12 16,-7 q12,-4 14,8 q10,4 3,13Z', '#e9edf5', '#8a94a6', 1.3) + ''.join(circle(-14 + rnd.random() * 30, -6 + rnd.random() * 24, 1.6, '#a08450', 'none', 0) for _ in range(12))
        elif i == 3:
            body = _bolt_nut(-3, 0, 0.95)
        elif i == 4:
            body = runner(-2, 19, 38, BLUE) + line(-26, 19, 26, 19, INK, 1.2)
        else:
            body = phone(0, 0, 24, 42) + T(0, 2, '3:00', 8.5, INK, weight=700)
        b += rect(x, y, 216, 76, '#fff', STD_LN, 8, 1.3) + ring(cx, cy, 29, body, '#f6fbf8', STD_LN)
        b += T(x + 77, y + 23, n, 12.5, STD_TX, 'start', 700) + T(x + 77, y + 43, s1, 11, INK, 'start') + T(x + 77, y + 59, s2, 11, INK, 'start')
    return svg(680, 164, b)


def fig_hose():
    """소방 호스와 소화전의 크기: 표준이 없을 때와 정한 뒤"""
    b = ''
    for i, (t, col, bg, ln) in enumerate((('도시마다 크기가 다를 때', RED, '#fdf3f2', '#eab8b4'), ('크기의 표준을 정한 뒤', STD_TX, '#f4fbf7', STD_LN))):
        x = 3 + 344 * i
        b += rect(x, 2, 330, 84, bg, ln, 8, 1.3) + T(x + 214, 21, t, 12.5, col, weight=700)
        # 소화전
        b += rect(x + 28, 22, 34, 56, '#e2574c', '#8f2f28', 4, 1.3) + ellipse(x + 45, 22, 17, 8, '#e2574c', '#8f2f28', 1.3) + rect(x + 62, 34, 22, 28, '#c9d2e3', INK, 1, 1.2)
        # 호스
        h = 18 if i == 0 else 28
        gx = x + (112 if i == 0 else 84)
        b += rect(gx, 48 - h / 2, 20, h, '#e9c46a', INK, 1, 1.2) + path(f'M{gx + 20},{48} q26,0 34,9 t40,9 t44,-8', 'none', '#7a6a4a', h * 0.62) + path(f'M{gx + 20},{48} q26,0 34,9 t40,9 t44,-8', 'none', '#d9c79a', h * 0.62 - 3)
        b += T(x + 98 if i == 0 else x + 270, 54 if i == 0 else 47, '×' if i == 0 else '○ 꼭 맞는다', 20 if i == 0 else 12.5, col, weight=700)
        if i == 0:
            b += T(x + 262, 47, '끼울 수 없다', 12.5, col, weight=700)
    return svg(680, 88, b)


def fig_phone():
    """스마트폰으로 잴 수 있는 여러 가지 양"""
    b = rect(304, 6, 72, 146, INK, INK, 10, 1) + rect(309, 18, 62, 118, '#eaf2fc', 'none', 3, 0) + circle(340, 144, 3.4, '#8a94a6', 'none', 0) + circle(340, 12, 1.8, '#5b6578', 'none', 0)
    d = 'M314,92 ' + ' '.join(f'L{314 + 4 * k},{92 - (20 if k in (5, 9) else 10 if k in (3, 7, 11) else 0) + (6 if k % 2 else 0)}' for k in range(1, 14))
    b += path(d, 'none', BLUE, 1.8) + line(314, 106, 367, 106, GRAY, 1) + line(314, 50, 314, 106, GRAY, 1) + T(340, 40, '측정 중', 11, BLUE, weight=700) + T(340, 125, '자동 기록', 10.5, MUTED)
    left = [('빛 센서', '빛의 밝기', 28), ('마이크', '소리의 세기', 79), ('가속도 센서', '움직임과 기울기', 130)]
    right = [('시계', '시간', 28), ('GPS 수신기', '위치와 이동 거리', 79), ('카메라', '물체의 길이와 높이', 130)]
    for items, x, x1, x2 in ((left, 34, 214, 303), (right, 466, 466, 377)):
        for n, s, y in items:
            b += line(x1, y, x2, y if abs(y - 79) < 60 else y, MEA_LN, 1.6) + circle(x2, y, 3, BLUE, '#fff', 1)
            b += rect(x, y - 21, 180, 42, MEA, MEA_LN, 7, 1.3) + T(x + 90, y - 3, n, 12, BLUE, weight=700) + T(x + 90, y + 13, s, 11, INK)
    return svg(680, 156, b)


def fig_ex_sound():
    """예제 2: 스마트폰으로 잰 교실의 소리 세기"""
    g = Graph(300, 190, (0, 30), (0, 90), '시간(분)', '소리의 세기(dB)', L=38, R=20, Tm=22, B=30)
    rnd = random.Random(12)
    pts = []
    for k in range(61):
        t = k / 2
        base = 70 if 10 <= t <= 20 else 45
        pts.append((t, base + rnd.uniform(-3.2, 3.2)))
    g.plot(pts, BLUE, 1.8)
    for v in (10, 20):
        g.xtick(v)
    for v in (30, 45, 70):
        g.ytick(v)
    g.guide(10, 70, True, False).guide(20, 70, True, False).guide(20, 70, False, True)
    return svg(300, 194, g.render())


# ── 문제 ──────────────────────────────────────────────────
def fig_q_ruler():
    """마무리 1: 자로 잰 나뭇잎의 길이(5.65 cm)"""
    X = lambda v: 16 + v * 38
    b = rect(8, 62, 262, 34, '#ffffff', INK, 1, 1.3)
    for k in range(66):
        v = k / 10
        b += line(X(v), 62, X(v), 62 + (13 if k % 10 == 0 else 10 if k % 5 == 0 else 6.5), INK, 0.9)
        if k % 10 == 0:
            b += T(X(v), 88, str(k // 10), 11)
    b += T(262, 91, 'cm', 9.5, INK, 'end')
    a, z = X(0), X(5.65)
    b += path(f'M{a},42 Q{(a + z) / 2 - 30},{8} {z},42 Q{(a + z) / 2 - 30},{76} {a},42Z'.replace('76', '58'), '#dfe8d6', INK, 1.3) + line(a, 42, z, 42, INK, 1)
    b += line(a, 42, a, 62, GRAY, 1, '3 2') + line(z, 42, z, 62, GRAY, 1, '3 2')
    return svg(278, 102, b)


def fig_q_dust():
    """마무리 6: 두 지역의 미세 먼지 농도"""
    g = ''
    x0, y0 = 40, 128
    Y = lambda v: y0 - v * 1.25
    for v in (20, 40, 60, 80):
        g += line(x0, Y(v), 238, Y(v), '#dbe1ec', 1) + T(x0 - 5, Y(v) + 4, str(v), 10.5, INK, 'end')
    data = [('월', 40, 25), ('화', 60, 35), ('수', 75, 50), ('목', 30, 45)]
    for k, (d, a, c) in enumerate(data):
        x = x0 + 14 + 48 * k
        g += rect(x, Y(a), 15, y0 - Y(a), '#8a94a6', INK, 0, 1) + rect(x + 16, Y(c), 15, y0 - Y(c), '#ffffff', INK, 0, 1) + T(x + 15.5, y0 + 15, d, 11)
    g += line(x0, y0, 240, y0, INK, 1.3) + line(x0, 20, x0, y0, INK, 1.3) + T(4, 13, '미세 먼지 농도(μg/m³)', 10.5, INK, 'start')
    g += rect(150, 5, 10, 10, '#8a94a6', INK, 0, 1) + T(164, 14, 'A 도시', 10.5, INK, 'start') + rect(200, 5, 10, 10, '#ffffff', INK, 0, 1) + T(213, 14, 'B 도시', 10.5, INK, 'start')
    return svg(250, 150, g)
