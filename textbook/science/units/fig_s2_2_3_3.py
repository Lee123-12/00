"""통합과학2 Ⅱ-3-03 에너지 전환과 효율 그림. 색 약속: 에너지의 종류는 energy.EN의 색, 버려지는 에너지는 옅은 빨강. 굵은 화살표의 굵기는 에너지의 양을 나타낸다"""
import math

from draw import BLUE, GRAY, INK, MUTED, I, T, arrow, car, circle, group, line, path, poly, rect, sb, svg
from energy import EN, battery, coal, drum, etag, home, panel
from icons import bulb, person, phone, sun
from units.fig_s2_2_1_1 import CARD_L, SKY
from units.fig_s2_2_1_3 import _row
from units.fig_s2_2_2_1 import fat
from units.fig_s2_2_2_2 import _plant
from units.fig_s2_2_3_1 import conv

LIT, HOT, KIN, CHE, ELE, SND = (EN[k][0] for k in ('빛에너지', '열에너지', '운동 에너지', '화학 에너지', '전기 에너지', '소리 에너지'))
WASTE, WASTE_D = '#f3b3a5', '#a5341f'


# ── 도구 ──────────────────────────────────────────────────
def heat(x, y, n=3, h=20, gap=9, c=HOT, w=2.1):
    """열이 퍼지는 물결선. (x, y) = 아래 가운데"""
    return ''.join(path(f'M{x + gap * (k - (n - 1) / 2):.1f},{y} q{-h * 0.2:.1f},{-h / 4:.1f} 0,{-h / 2:.1f} t0,{-h / 2:.1f}', 'none', c, w) for k in range(n))


def ledbulb(cx, cy, r=20, on=True):
    """LED 전구: 반투명 둥근 덮개와 큰 받침"""
    b = ''.join(line(round(cx + r * 1.3 * math.cos(a), 1), round(cy + r * 1.3 * math.sin(a), 1), round(cx + r * 1.62 * math.cos(a), 1), round(cy + r * 1.62 * math.sin(a), 1), '#e59a1a', 1.8) for a in (math.radians(-90 + 36 * k) for k in range(-2, 3))) if on else ''
    b += path(f'M{cx - r},{cy + r * 0.3:.1f} A{r},{r} 0 1 1 {cx + r},{cy + r * 0.3:.1f}Z', '#fffbe6' if on else '#f2f4f8', INK, 1.4)
    b += poly([(cx - r, round(cy + r * 0.3, 1)), (cx + r, round(cy + r * 0.3, 1)), (round(cx + r * 0.56, 1), round(cy + r * 1.15, 1)), (round(cx - r * 0.56, 1), round(cy + r * 1.15, 1))], '#dfe4ec', INK, 1.4)
    return b + rect(round(cx - r * 0.42, 1), round(cy + r * 1.15, 1), round(r * 0.84, 1), round(r * 0.5, 1), '#aeb8ca', INK, 1, 1.1)


def ev(x, y, s=1.0, c='#7fc6bb'):
    """전기 자동차 (번개 표시). (x, y) = 차체 왼쪽 위"""
    return group(car(0, 0, c) + poly([(43, 3), (35, 14), (41, 14), (38, 22), (48, 10), (42, 10)], '#ffffff', INK, 0.8), x, y, s)


# ── 첫머리 ────────────────────────────────────────────────
def _o_phone(cx):
    return phone(cx, 43, 38, 66, '#33415f') + poly([(cx - 7, 32), (cx - 7, 52), (cx + 10, 42)], '#ffffff') + heat(cx - 42, 58, 3, 28) + heat(cx + 42, 58, 3, 28)


def _o_laptop(cx):
    b = rect(cx - 48, 12, 68, 44, '#2b3350', INK, 4, 1.3) + rect(cx - 44, 16, 60, 35, '#cfe0fb', 'none', 1, 0) + ''.join(line(cx - 38, v, cx - 38 + u, v, '#7f97c4', 2.4) for v, u in ((24, 36), (31, 46), (38, 28)))
    b += poly([(cx - 58, 66), (cx + 30, 66), (cx + 20, 56), (cx - 48, 56)], '#c3cad6', INK, 1.3) + rect(cx - 58, 66, 88, 5, '#9aa3b2', INK, 1, 1)
    return b + ''.join(path(f'M{cx + 34},{v} q7,-5 14,0 t14,0', 'none', HOT, 2.1) + poly([(cx + 61, v - 4.6), (cx + 70, v - 0.6), (cx + 62, v + 4.4)], HOT) for v in (52, 64))


def _o_car(cx):
    return rect(cx - 90, 70, 180, 20, '#c9d0db', 'none', 0, 0) + group(car(0, 0, '#e88a6a'), cx - 58, 37, 1.3) + heat(cx + 41, 32, 3, 24, 10)


def _o_brake(cx):
    b = circle(cx, 92, 58, 'none', INK, 7) + circle(cx, 92, 52, 'none', '#aeb8ca', 3)
    for k in range(-5, 6):
        a = math.radians(-90 + 16 * k)
        b += line(round(cx + 51 * math.cos(a), 1), round(92 + 51 * math.sin(a), 1), cx, 92, '#aeb8ca', 0.9)
    b += path(f'M{cx - 15},46 V26 Q{cx},12 {cx + 15},26 V46', 'none', '#4d5668', 6) + rect(cx - 20, 34, 9, 14, HOT, INK, 2, 1.1) + rect(cx + 11, 34, 9, 14, HOT, INK, 2, 1.1)
    return b + heat(cx - 40, 34, 2, 20) + heat(cx + 40, 34, 2, 20)


def fig_open():
    it = ((_o_phone, SKY, '스마트폰', '영상을 오래 보면'), (_o_laptop, SKY, '노트북 컴퓨터', '더운 바람이 나온다'), (_o_car, SKY, '자동차의 엔진', '차를 세운 뒤에도'), (_o_brake, SKY, '자전거의 브레이크', '바퀴를 멈춘 뒤'))
    return svg(680, 120, _row(it, 0, 82))


# ── 1절 전환과 보존 ───────────────────────────────────────
def fig_phone():
    """스마트폰에서 일어나는 에너지 전환"""
    b = rect(0.8, 54, 56, 56, '#ffffff', '#9aa3b2', 9, 1.4) + circle(28.8, 82, 18, '#eef0f5', '#9aa3b2', 1.2) + circle(22.4, 82, 2.8, INK, 'none', 0) + circle(35.2, 82, 2.8, INK, 'none', 0)
    b += fat(66, 82, 186, 82, 28, ELE) + T(116, 86.4, '전기 에너지', 12, '#ffffff', weight=700) + T(118, 56, '충전할 때', 12.4, INK, weight=700)
    b += rect(198, 4, 100, 156, '#2b3350', INK, 14, 1.4) + rect(204, 14, 88, 134, '#f7f9fd', 'none', 7, 0) + T(248, 36, '배터리', 12, INK, weight=700)
    b += rect(240, 46, 16, 6, '#3b4356', 'none', 1.5, 0) + rect(227, 52, 42, 54, '#ffffff', '#3b4356', 5, 2) + rect(230.4, 68, 35.2, 34.6, CHE, 'none', 2, 0) + etag(248, 128, '화학 에너지', 78, 11.5, 21)
    b += T(356, 14, '사용할 때', 12.4, INK, weight=700)
    for k, (s, u) in enumerate((('빛에너지', '화면이 밝게 빛난다'), ('소리 에너지', '스피커에서 소리가 난다'), ('운동 에너지', '진동으로 전화를 알린다'), ('열에너지', '몸체가 따뜻해진다'))):
        y = 34 + 36 * k
        b += fat(308, y, 402, y, 13, EN[s][0]) + etag(452, y, s, 82, 12, 23) + T(504, y + 4.4, u, 12.3, INK, 'start')
    return svg(680, 164, b)


BOUNCE = ((100, 0), (64, 36), (41, 59), (0, 100))      # 역학적 에너지, 열에너지와 소리 에너지 (튈 때마다 0.64배)


def fig_bounce():
    """튀는 공과 에너지 막대"""
    k, x, H, g = 60, 62, 84, 104
    b = line(20, g, 660, g, '#8a6a42', 2.2) + rect(20, g + 1, 640, 5, '#ead9bd', 'none', 0, 0)
    pts = [f'M{x},{g - 9 - H}']
    q, r = x + k, 1.0
    pts.append(f'Q{x + k / 2:.1f},{g - 9 - H} {q:.1f},{g - 9}')
    peaks = [(x, g - 9 - H)]
    for _ in range(9):
        r *= 0.8
        w, h = 2 * k * r, H * r * r
        pts.append(f'Q{q + w / 2:.1f},{g - 9 - 2 * h:.1f} {q + w:.1f},{g - 9}')
        peaks.append((q + w / 2, g - 9 - h))
        q += w
    b += path(' '.join(pts), 'none', '#9aa3b2', 1.5, '4 3')
    end = 604
    for px, py in (*peaks[:3], (end, g - 9)):
        b += circle(round(px, 1), round(py, 1), 9, '#f0a43c', '#9a5a10', 1.4) + path(f'M{px - 8.6:.1f},{py:.1f} q8.6,-5 17.2,0', 'none', '#9a5a10', 1)
    top, L = 132, 72
    b += line(36, top, 630, top, INK, 1.2, '5 4') + T(440, top - 6, '에너지의 총량은 변하지 않는다', 12.3, INK, weight=700)
    for (a, c), px, t in zip(BOUNCE, (*(p[0] for p in peaks[:3]), end), ('처음', '한 번 튄 뒤', '두 번 튄 뒤', '멈춘 뒤')):
        ha, hc, X = L * a / 100, L * c / 100, round(px - 20, 1)
        if c:
            b += rect(X, top, 40, round(hc, 1), WASTE, 'none', 0, 0) + T(round(px, 1), round(top + hc / 2 + 4.3, 1), str(c), 12, WASTE_D, weight=700)
        if a:
            b += rect(X, round(top + hc, 1), 40, round(ha, 1), KIN, 'none', 0, 0) + T(round(px, 1), round(top + hc + ha / 2 + 4.3, 1), str(a), 12, '#ffffff', weight=700)
        b += T(round(px, 1), top + L + 17, t, 12, INK, weight=700)
    for y, c, t in ((top + 20, WASTE, '열에너지와 소리 에너지 (흩어진 에너지)'), (top + 46, KIN, '역학적 에너지 (공이 가진 에너지)')):
        b += rect(318, y - 1, 14, 14, c, 'none', 2, 0) + T(339, y + 10.4, t, 12, INK, 'start')
    return svg(680, top + L + 24, b)


def fig_ex_tv():
    b = fat(4, 72, 84, 72, 30, ELE) + T(38, 76.2, '전기 150 J', 11.4, '#ffffff', weight=700)
    b += rect(92, 38, 84, 58, '#2b3350', INK, 4, 1.4) + rect(96, 42, 76, 49, '#9fd0f2', 'none', 1, 0) + path('M96,91 V76 L114,60 L130,75 L144,64 L172,84 V91Z', '#5fa463', 'none', 0) + circle(156, 54, 6, '#ffd75e', 'none', 0) + line(134, 96, 134, 108, INK, 4) + line(114, 109, 154, 109, INK, 4)
    for y, w, c, t in ((36, 6, LIT, '빛 30 J'), (62, 1.6, SND, '소리 5 J'), (96, 23, HOT, '열 ( ㉠ ) J')):
        b += fat(182, y, 214, y, w, c) + T(219, y + 4.2, t, 11.6, INK, 'start', 700)
    return svg(278, 126, b)


# ── 2절 효율 ──────────────────────────────────────────────
def fig_bulbs():
    """같은 밝기를 내는 백열전구와 LED 전구"""
    b, k = '', 0.62
    for ox, t, e, f, pct in ((0, '백열전구', 60, 57, '5 %'), (346, 'LED 전구', 8, 5, '약 38 %')):
        we, wh = e * k, f * k
        b += rect(ox + 0.6, 0.6, 332.8, 128, '#fbfcfe', CARD_L, 8, 1.1) + T(ox + 14, 21, t, 13, INK, 'start', 700)
        b += fat(ox + 12, 74, ox + 100, 74, we, ELE)
        b += T(ox + 48, 78.2, f'전기 {e} J', 12, '#ffffff', weight=700) if e > 20 else T(ox + 52, 64, f'전기 {e} J', 12.2, ELE, weight=700)
        b += bulb(ox + 138, 66, 23) if ox == 0 else ledbulb(ox + 138, 66, 22)
        b += fat(ox + 178, 38, ox + 236, 38, 3 * k, LIT) + T(ox + 206, 27, '빛 3 J', 12.2, '#8f5d00', weight=700)
        b += fat(ox + 178, 92, ox + 250, 92, wh, HOT)
        b += T(ox + 205, 96.2, f'열 {f} J', 12, '#ffffff', weight=700) if f > 20 else T(ox + 210, 82, f'열 {f} J', 12.2, HOT, weight=700)
        b += rect(ox + 260, 34, 64, 58, '#ffffff', LIT, 8, 1.4) + T(ox + 292, 55, '효율', 12, INK) + T(ox + 292, 78, pct, 15 if ox == 0 else 13.6, '#8f5d00', weight=700)
    return svg(680, 130, b)


def fig_engine():
    """열기관의 에너지 흐름"""
    y = 42
    b = rect(0.8, y - 33, 104, 66, '#fbdcd3', HOT, 8, 1.5) + T(53, y - 4, '고열원', 13, WASTE_D, weight=700) + T(53, y + 16, '타는 연료', 11.8, INK)
    b += fat(113, y, 222, y, 50, HOT) + T(157, y - 3, '받은 열', 12, '#ffffff', weight=700) + T(157, y + 14, sb('Q', '1'), 13.5, '#ffffff', weight=700)
    b += circle(268, y, 40, '#e9edf3', INK, 1.6) + T(268, y + 4.6, '열기관', 13, INK, weight=700)
    b += fat(316, y, 424, y, 35, HOT) + T(362, y + 4.6, '내보낸 열 ' + sb('Q', '2'), 12, '#ffffff', weight=700)
    b += rect(432.6, y - 33, 104, 66, '#dbe8fb', BLUE, 8, 1.5) + T(485, y - 4, '저열원', 13, '#2b4f86', weight=700) + T(485, y + 16, '바깥 공기', 11.8, INK)
    b += fat(268, y + 45, 268, y + 82, 15, KIN) + T(290, y + 63, '한 일 ' + I('W'), 12.6, KIN, 'start', 700) + T(290, y + 80, '바퀴나 발전기를 돌린다', 11.8, MUTED, 'start')
    b += rect(556, y - 33, 123, 66, '#ffffff', '#9aa3b2', 8, 1.2) + T(617.5, y - 5, sb('Q', '1') + ' = ' + I('W') + ' + ' + sb('Q', '2'), 14.5, INK, weight=700) + T(617.5, y + 17, '에너지의 총량은 보존', 11.4, MUTED)
    return svg(680, y + 84, b)


USE = (('휘발유 자동차', (20, 70, 10), KIN), ('전기 자동차', (67, 33), KIN), ('석탄 화력 발전소', (40, 60), ELE), ('천연가스 발전소', (55, 45), ELE))


def fig_use():
    """여러 장치의 효율"""
    x0, W, h = 118, 562, 25
    b, y = '', 24
    for k, (c, t) in enumerate(((KIN, '바퀴를 굴리는 에너지'), (ELE, '전기 에너지'), (WASTE, '버려지는 에너지'))):
        x = x0 + (0, 160, 266)[k]
        b += rect(x, 1, 13, 13, c, 'none', 2, 0) + T(x + 19, 12.2, t, 12, INK, 'start')
    b += T(680, 12.2, '공급한 에너지 = 100', 12, INK, 'end', 700)
    for k, (t, v, c) in enumerate(USE):
        x = x0
        b += T(x0 - 9, y + 17, t, 12.3, INK, 'end', 700)
        for j, u in enumerate(v):
            w = W * u / 100
            b += rect(round(x, 1), y, round(w, 1), h, c if j == 0 else WASTE, '#ffffff', 0, 1.2)
            s = {(0, 1): '엔진에서 나가는 열 70', (0, 2): '그 밖 10', (1, 1): '충전하거나 전동기를 돌릴 때 33'}.get((k, j), str(u) if j == 0 else f'버려지는 열 {u}')
            b += T(round(x + w / 2, 1), y + 17, s, 12, '#ffffff' if j == 0 else WASTE_D, weight=700)
            x += w
        y += h + (15 if k == 1 else 7)
    return svg(680, y - 5, b)


def _mini(cx, q1, w, q2, lab, name):
    """작은 열기관 그림"""
    k = 0.05
    b = T(cx, 13, name, 12.2, INK, weight=700) + rect(cx - 44, 20, 88, 22, '#fbdcd3', HOT, 5, 1.2) + T(cx, 35, '고열원', 11.6, WASTE_D, weight=700)
    b += fat(cx, 44, cx, 76, q1 * k, HOT) + T(cx + 21, 62, lab[0], 11.6, INK, 'start', 700)
    b += circle(cx, 98, 20, '#e9edf3', INK, 1.4) + T(cx, 102, '열기관', 11, INK, weight=700)
    b += fat(cx + 22, 98, cx + 50, 98, w * k, KIN) + T(cx + 53, 102, lab[1], 11.6, INK, 'start', 700)
    b += fat(cx, 120, cx, 152, q2 * k, HOT) + T(cx + 21, 138, lab[2], 11.6, INK, 'start', 700)
    return b + rect(cx - 44, 154, 88, 22, '#dbe8fb', BLUE, 5, 1.2) + T(cx, 169, '저열원', 11.6, '#2b4f86', weight=700)


def fig_ex_engine():
    return svg(278, 178, _mini(46, 400, 100, 300, ('400 J', '100 J', '( ㉠ ) J'), '(가)') + _mini(186, 500, 150, 350, ('500 J', '( ㉡ ) J', '350 J'), '(나)'))


def fig_ex_ev():
    b = coal(24, 58, 1.15) + T(24, 78, '석탄', 11.8, INK, weight=700) + fat(48, 46, 92, 46, 26, CHE) + T(68, 26, '1000 J', 11.8, INK, weight=700)
    b += _plant(122, 60, 0.62) + T(122, 78, '화력 발전소', 11.8, INK, weight=700) + T(122, 94, '효율 40 %', 11.8, WASTE_D, weight=700)
    b += fat(152, 46, 194, 46, 10.4, ELE) + T(172, 34, '( ㉠ ) J', 11.8, INK, weight=700) + ev(202, 36, 0.88) + T(238, 78, '전기 자동차', 11.8, INK, weight=700) + T(238, 94, '효율 70 %', 11.8, WASTE_D, weight=700)
    b += line(0, 106, 278, 106, '#d5dbe6', 1.1)
    b += drum(24, 154, 1.05) + T(24, 172, '휘발유', 11.8, INK, weight=700) + fat(48, 142, 194, 142, 26, CHE) + T(116, 146.4, '1000 J', 11.8, '#ffffff', weight=700)
    return svg(278, 192, b + group(car(0, 0, '#e88a6a'), 202, 132, 0.88) + T(234, 172, '휘발유 자동차', 11.8, INK, weight=700) + T(238, 188, '효율 20 %', 11.8, WASTE_D, weight=700))


# ── 3절 효율적으로 쓰기 ───────────────────────────────────
def _w_label(cx):
    """에너지 소비 효율 등급 표시"""
    cy, R, r = 68, 56, 34
    b = ''
    for k, c in enumerate(('#2f9e5b', '#8fbf45', '#f2c531', '#f0943f', '#dd5244')):
        a, e = math.radians(180 + 36 * k), math.radians(216 + 36 * k)
        P = [(cx + q * math.cos(z), cy + q * math.sin(z)) for q, z in ((R, a), (R, e), (r, e), (r, a))]
        b += path(f'M{P[0][0]:.1f},{P[0][1]:.1f} A{R},{R} 0 0 1 {P[1][0]:.1f},{P[1][1]:.1f} L{P[2][0]:.1f},{P[2][1]:.1f} A{r},{r} 0 0 0 {P[3][0]:.1f},{P[3][1]:.1f}Z', c, '#ffffff', 1.6)
        m = (a + e) / 2
        b += T(round(cx + 45 * math.cos(m), 1), round(cy + 45 * math.sin(m) + 4.4, 1), str(k + 1), 12.5, '#ffffff', weight=700)
    return rect(cx - 66, 6, 132, 72, '#ffffff', '#c9d2e3', 6, 1) + b + T(cx - 7, cy + 1, '1', 25, '#2f9e5b', weight=700) + T(cx + 12, cy, '등급', 10.8, INK, weight=700)


def _w_plug(cx):
    b = rect(cx - 62, 44, 124, 26, '#ffffff', '#4d5668', 7, 1.5)
    for u in (-14, 14, 42):
        b += circle(cx + u, 57, 9.4, '#e9edf3', '#7f8ba3', 1.2) + circle(cx + u - 3.4, 57, 1.5, INK, 'none', 0) + circle(cx + u + 3.4, 57, 1.5, INK, 'none', 0)
    b += rect(cx - 55, 49, 20, 16, '#dd5244', '#7a2418', 3, 1.2) + line(cx - 49, 57, cx - 41, 57, '#ffffff', 2)
    b += rect(cx + 4, 12, 20, 17, '#4d5668', INK, 4, 1.1) + line(cx + 10, 29, cx + 10, 36, '#aeb8ca', 2.6) + line(cx + 18, 29, cx + 18, 36, '#aeb8ca', 2.6) + path(f'M{cx + 14},12 C{cx + 14},0 {cx + 34},10 {cx + 46},-4', 'none', '#4d5668', 3)
    return b + arrow(cx - 8, 34, cx - 8, 13, INK, 2, 7)


def _apt(x, y, w=30, h=46, c='#f6ead4'):
    """아파트. (x, y) = 왼쪽 아래"""
    return rect(x, y - h, w, h, c, '#8a6a42', 1, 1.1) + ''.join(rect(x + 5 + 11 * i, y - h + 6 + 11 * j, 7, 6, '#ffe48a', '#b99a5c', 0, 0.7) for i in range(2) for j in range(3))


def _w_chp(cx):
    b = rect(cx - 90, 66, 180, 24, '#cfe0bd', 'none', 0, 0) + _plant(cx - 44, 66, 0.72)
    b += _apt(cx + 16, 66, 27, 44) + _apt(cx + 47, 66, 27, 52) + path(f'M{cx - 40},68 V75 H{cx + 60} V67', 'none', HOT, 5, None, 'stroke-linejoin="round"')
    return b + ''.join(poly([(cx + u, 71), (cx + u + 7, 75), (cx + u, 79)], '#ffffff') for u in (-22, 0, 22)) + heat(cx + 30, 19, 2, 13, 9)


def _w_house(cx):
    b = rect(cx - 90, 68, 180, 22, '#bcdca2', 'none', 0, 0) + sun(cx - 56, 20, 10)
    b += path(f'M{cx - 27},70 V38 L{cx + 6},12 L{cx + 39},38 V70Z', '#fff6df', '#e0a53a', 6, None, 'stroke-linejoin="round"') + path(f'M{cx - 27},70 V38 L{cx + 6},12 L{cx + 39},38 V70Z', 'none', '#8a6a42', 1.1)
    b += poly([(cx - 34, 35), (cx + 1, 7), (cx + 5, 12), (cx - 30, 40)], '#3d63b8', '#24386b', 1.1) + line(cx - 23, 26, cx - 18.6, 31, '#c6d5f5', 1) + line(cx - 11, 16.6, cx - 6.6, 21.6, '#c6d5f5', 1)
    b += rect(cx - 15, 42, 17, 15, '#cfe6fb', '#2f5c9a', 1, 1.6) + rect(cx - 12, 45, 11, 9, '#e9f5ff', '#2f5c9a', 0, 0.9) + rect(cx + 13, 44, 15, 26, '#a8794a', '#6b4a30', 1, 1.1)
    return b


def fig_ways():
    it = ((_w_label, SKY, '에너지 소비 효율 등급', '1등급의 효율이 가장 높다'), (_w_plug, SKY, '대기 전력 차단', '안 쓸 때 전기를 끊는다'), (_w_chp, SKY, '열병합 발전', '남은 열로 난방을 한다'), (_w_house, SKY, '에너지 제로 하우스', '열을 가두고 전기를 만든다'))
    return svg(680, 120, _row(it, 0, 82))


def _block(cx, cy, s, c, on, w=46, h=24):
    return rect(cx - w / 2, cy - h / 2, w, h, c if on else '#eceff4', INK if on else '#b7c0ce', 4, 1.2) + T(cx, cy + 4.2, s, 11.6, '#ffffff' if on else '#8a94a6', weight=700)


def fig_hybrid():
    """하이브리드 자동차의 세 가지 상태"""
    b = ''
    for k, (t, u, names) in enumerate((('출발하거나 천천히 달릴 때', '전동기로 바퀴를 굴린다', ('화학', '전기', '운동')), ('빠르게 달릴 때', '주로 엔진으로 바퀴를 굴린다', ('화학', '열', '운동')), ('속력을 줄일 때', '바퀴가 전동기를 돌려 전기를 만든다', ('운동', '전기', '화학')))):
        ox, m, n = 230 * k, k != 1, k == 1
        b += rect(ox + 0.6, 0.6, 218.8, 180, '#fbfcfe' if k < 2 else '#f2faf8', CARD_L if k < 2 else ELE, 8, 1.1 if k < 2 else 1.6) + T(ox + 110, 22, t, 12.8, INK, weight=700) + T(ox + 110, 40, u, 11.8, MUTED)
        b += path(f'M{ox + 8},118 V96 Q{ox + 8},84 {ox + 24},82 L{ox + 52},79 L{ox + 76},56 H{ox + 134} L{ox + 160},78 L{ox + 194},84 Q{ox + 211},87 {ox + 211},100 V118Z', '#eef3fb', '#7f8ba3', 1.4)
        b += path(f'M{ox + 64},78 L{ox + 81},61.6 H{ox + 104} V78Z M{ox + 109},61.6 H{ox + 131} L{ox + 150},78 H{ox + 109}Z', '#ffffff', '#b7c0ce', 1)
        for wx in (44, 146):
            b += circle(ox + wx, 122, 15, INK, 'none', 0) + circle(ox + wx, 122, 6.4, '#ffffff', 'none', 0)
        b += _block(ox + 42, 95, '배터리', CHE, m) + _block(ox + 108, 95, '전동기', ELE, m) + _block(ox + 184, 97, '엔진', '#8a5a3a', n, 42)
        if k == 0:
            b += fat(ox + 67, 95, ox + 84, 95, 6, ELE) + fat(ox + 110, 108, ox + 129, 119, 6, KIN)
        elif k == 1:
            b += fat(ox + 187, 110, ox + 164, 120, 7, KIN)
        else:
            b += fat(ox + 129, 119, ox + 110, 108, 6, KIN) + fat(ox + 84, 95, ox + 67, 95, 6, ELE)
        b += conv(ox + 110, 160, *names)
    return svg(680, 182, b)


def fig_house():
    """에너지 제로 하우스의 단면"""
    b = rect(236, 150, 220, 9, '#bcdca2', 'none', 3, 0) + poly([(250, 150), (250, 76), (346, 18), (442, 76), (442, 150)], '#f4c95d', '#8a6a42', 1.4) + poly([(262, 140), (262, 83), (346, 32), (430, 83), (430, 140)], '#fffaf0', '#8a6a42', 1.2)
    dx, dy, nx, ny = 0.857, -0.516, -0.516, -0.857
    P = lambda t, u: (round(250 + t * dx + u * nx, 1), round(76 + t * dy + u * ny, 1))  # noqa: E731  지붕 면을 따라 t, 바깥으로 u
    b += poly([P(12, 2), P(104, 2), P(104, 10), P(12, 10)], '#3d63b8', '#24386b', 1.2) + ''.join(line(*P(t, 2), *P(t, 10), '#c6d5f5', 1) for t in (35, 58, 81))
    b += sun(204, 20, 11.5) + arrow(222, 26, 262, 45, '#e59a1a', 2.2, 8)
    b += rect(249, 92, 14, 34, '#e9f5ff', '#2f5c9a', 1, 1.4) + ''.join(line(u, 94, u, 124, '#5b9bd5', 1.5) for u in (253, 256, 259))
    b += line(346, 33, 346, 48, INK, 1.4) + path('M334,58 A12,12 0 0 1 358,58Z', '#fff3b0', INK, 1.2) + ''.join(line(346 + u, 63, 346 + u * 1.5, 71, '#e59a1a', 1.5) for u in (-9, 0, 9)) + person(318, 122, 36, '#4d5668')
    b += rect(390, 97, 30, 30, '#ffffff', INK, 4, 1.4) + line(394, 101, 416, 123, '#9aa3b2', 1.2) + line(394, 123, 416, 101, '#9aa3b2', 1.2)
    b += line(364, 104, 390, 104, HOT, 3) + arrow(420, 104, 474, 104, '#9ab6d6', 3, 9) + line(474, 120, 420, 120, '#4a86c9', 3) + arrow(390, 120, 362, 120, '#ef9a4c', 3, 9)
    for x, y, t, *u in ((4, 34, '태양 전지', '필요한 전기를 직접 만든다'), (4, 104, '여러 겹의 유리창', '창으로 열이 새지 않는다'), (500, 34, '두꺼운 단열재', '벽과 지붕으로 열이 새지 않는다'), (500, 100, '열을 다시 쓰는 환기 장치', '나가는 공기의 열로', '들어오는 공기를 데운다')):
        b += T(x, y, t, 12.5, INK, 'start', 700) + ''.join(T(x, y + 17 * (k + 1), v, 12, INK, 'start') for k, v in enumerate(u))
    return svg(680, 160, b + line(160, 47, 272, 55, GRAY, 1.1) + line(148, 106, 247, 109, GRAY, 1.1) + line(495, 32, 398, 52, GRAY, 1.1))


def fig_ex_chp():
    b = ''
    for y, t, v in ((0, '(가) 화력 발전소', ((40, '전기 40', ELE), (60, '버려지는 열 60', WASTE))), (70, '(나) 열병합 발전소', ((40, '전기 40', ELE), (45, '난방 45', '#e58a3c'), (15, '15', WASTE)))):
        x = 0
        b += T(0, y + 14, t, 12.2, INK, 'start', 700)
        for u, s, c in v:
            w = 276 * u / 100
            b += rect(round(x + 0.6, 1), y + 22, round(w, 1), 30, c, '#ffffff', 0, 1.2) + T(round(x + w / 2, 1), y + 41.4, s, 12, WASTE_D if c == WASTE else '#ffffff', weight=700)
            x += w
    return svg(278, 140, b + T(277, 137, '버려지는 열 15', 11.6, WASTE_D, 'end', 700))


# ── 마무리 문제 ───────────────────────────────────────────
def _sit(x, y, c=INK):
    """앉은 어린이. (x, y) = 엉덩이"""
    return circle(x - 3, y - 25, 6, c, 'none', 0) + path(f'M{x - 2},{y - 18} L{x - 1},{y - 2} L{x + 13},{y + 2}', 'none', c, 5, None, 'stroke-linejoin="round" stroke-linecap="round"') + line(x - 1, y - 14, x + 9, y - 8, c, 2.6)


def fig_q_slide():
    b = line(4, 158, 274, 158, INK, 1.4) + path('M52,46 H78 C120,50 136,132 184,146 H232', 'none', INK, 4) + line(56, 48, 56, 158, INK, 2.4) + line(38, 158, 52, 46, INK, 2.4) + ''.join(line(round(52 - 0.125 * (v - 46), 1), v, 56, v, INK, 1.8) for v in range(62, 154, 16)) + line(222, 147, 222, 158, INK, 2.4)
    b += _sit(68, 42) + _sit(206, 142) + T(92, 24, 'A', 13, INK, 'start', 700) + T(108, 24, '위치 에너지 600 J', 12, INK, 'start') + T(108, 40, '운동 에너지 0', 12, INK, 'start')
    b += T(168, 88, 'B', 13, INK, 'start', 700) + T(168, 105, '운동 에너지 200 J', 12, INK, 'start')
    return svg(278, 164, b)


def fig_q_solar():
    b = ''
    for y, t in ((0, '(가) 낮에 충전한다'), (92, '(나) 밤에 불을 켠다')):
        b += rect(0.7, y + 0.7, 276.6, 84, '#ffffff', '#9aa3b2', 6, 1.1) + T(10, y + 18, t, 12, INK, 'start', 700)
    b += sun(36, 48, 11) + arrow(56, 53, 76, 59, INK, 1.6, 7) + panel(84, 72, 50, 24, 4, False) + T(114, 40, '태양 전지', 11.4, INK) + arrow(152, 60, 186, 60, INK, 2, 8) + battery(218, 60, 1.25, 0.8) + T(218, 38, '배터리', 11.4, INK)
    b += battery(48, 146, 1.25, 0.5) + arrow(82, 146, 132, 146, INK, 2, 8) + group(ledbulb(0, 0, 15), 170, 142) + T(226, 146, 'LED 전구', 11.8, INK)
    return svg(278, 178, b)


def fig_q_car():
    b = ''
    for k, (c, t) in enumerate((('#4a5570', '바퀴를 굴림'), ('#c9d0dc', '나가는 열'), ('#ffffff', '그 밖'))):
        x = 24 + (0, 98, 184)[k]
        b += rect(x, 1, 12, 12, c, INK, 1, 1) + T(x + 17, 11.4, t, 11.6, INK, 'start')
    for k, (n, v) in enumerate((('A', (20, 70, 10)), ('B', (35, 55, 10)), ('C', (70, 25, 5)))):
        x, y = 24, 26 + 38 * k
        b += T(9, y + 19, n, 13, INK, weight=700)
        for u, c, w in zip(v, ('#4a5570', '#c9d0dc', '#ffffff'), ('#ffffff', INK, INK)):
            L = 252 * u / 100
            b += rect(round(x, 1), y, round(L, 1), 27, c, INK, 0, 1) + T(round(x + L / 2, 1), y + 18.4, str(u), 11.8, w, weight=700)
            x += L
    return svg(278, 134, b)
