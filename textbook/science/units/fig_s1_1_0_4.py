"""통합과학1 Ⅰ-04 정보와 디지털 기술 그림

그림 약속: 아날로그 신호 파랑, 디지털 신호(0과 1) 초록, 센서 주황.
"""
import math
import random

from draw import *  # noqa: F401,F403
from draw import _gid
from icons import NAVY, bolt, earth, heart, person, phone, ring, satellite, stars, thermometer

ANA, ANA_BG, ANA_LN = BLUE, '#e6eefc', '#a9bfea'
DIG, DIG_BG, DIG_LN = '#1f7a4c', '#e3f5ea', '#8fcbaa'
SEN, SEN_BG, SEN_LN = '#b0610f', '#fdeedd', '#e8b57f'
CARD_LN = '#c9d2e3'
MONO = 'DejaVu Sans Mono, Liberation Mono, monospace'


def _code(x, y, s, size=13, color=DIG, anchor='middle'):
    """0과 1을 같은 폭으로 쓴다"""
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="700" style="font-family:{MONO}">{s}</text>'


def _pl(pts, color=BLUE, w=2.2, dash=None):
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    return path(d, 'none', color, w, dash)


def _pulse(x, y, bits, bw, h, color=DIG, w=2.2):
    """0과 1을 낮은 값과 높은 값으로 나타낸 디지털 신호. (x, y) = 왼쪽 아래"""
    pts, prev = [], None
    for k, c in enumerate(bits):
        yy = y - (h if c == '1' else 0)
        if prev is not None and prev != yy:
            pts.append((x + bw * k, prev))
        pts += [(x + bw * k, yy), (x + bw * (k + 1), yy)]
        prev = yy
    return _pl(pts, color, w)


def _wave(x, y, w, a, color=BLUE, sw=2.2, seed=0):
    """소리의 전기 신호처럼 연속으로 변하는 곡선"""
    pts = []
    for k in range(81):
        t = k / 80
        v = math.sin(2 * math.pi * 1.6 * t) * 0.62 + math.sin(2 * math.pi * 3.7 * t + 0.8 + seed) * 0.32
        pts.append((x + w * t, y - a * v))
    return _pl(pts, color, sw)


def _next(x, y, color=GRAY):
    return poly([(x, y - 6.5), (x + 9.5, y), (x, y + 6.5)], color)


def _heartbeat(x, y, n, s=1.0, color=RED, w=1.9):
    d, xx = f'M{x},{y}', x
    for _ in range(n):
        for dx, dy in ((8, 0), (3, -5), (3, 5), (3, 0), (3, -20), (4, 28), (3, -8), (9, 0)):
            xx += dx * s
            y += dy * s
            d += f' L{xx:.1f},{y:.1f}'
    return path(d, 'none', color, w)


def fig_open():
    """스마트 워치가 심박수를 알아내는 과정"""
    b, cw = '', 157
    for i, (t, s, bg, ln, tc) in enumerate((('심장 박동', '피가 흐르는 양이 변한다', '#fdf3f2', '#eab8b4', RED), ('센서', '빛으로 피의 양을 잰다', SEN_BG, SEN_LN, SEN),
                                            ('디지털 신호', '0과 1로 바꾼다', DIG_BG, DIG_LN, DIG), ('정보', '심장은 1분에 72번 뛴다', ANA_BG, ANA_LN, BLUE))):
        x = 3 + 172 * i
        c = x + cw / 2
        b += rect(x, 2, cw, 128, '#fff', ln, 8, 1.4) + rect(x, 2, cw, 24, bg, ln, 8, 1.4) + T(c, 19, t, 12.5, tc, weight=700) + T(c, 119, s, 11, INK)
        if i == 0:
            b += heart(c - 44, 66, 21) + _heartbeat(c - 14, 70, 2, 1.0)
        elif i == 1:
            b += rect(c - 13, 30, 26, 74, '#4b5568', INK, 4, 1.1) + rect(c - 23, 46, 46, 42, INK, INK, 9, 1.2) + circle(c, 67, 14, '#0f2f1f', '#7fd8a4', 1.4) + circle(c, 67, 5.5, '#5fe08f', 'none', 0)
            for d in (-1, 1):
                b += path(f'M{c + 30 * d},{57} q{5 * d},10 0,20', 'none', '#3fae6d', 1.7) + path(f'M{c + 37 * d},{52} q{8 * d},15 0,30', 'none', '#3fae6d', 1.7)
        elif i == 2:
            b += _pulse(c - 56, 62, '1001000', 16, 20) + ''.join(_code(c - 48 + 16 * k, 84, q, 14) for k, q in enumerate('1001000'))
        else:
            b += phone(c, 66, 42, 72) + heart(c, 51, 7) + T(c, 78, '72', 17, INK, weight=700) + T(c, 90, '회/분', 9, MUTED)
        if i < 3:
            b += _next(x + cw + 2.8, 66)
    return svg(680, 132, b)


def fig_signal():
    """자연의 변화 → 신호 → 측정·분석 → 정보"""
    cols = [(58, 142, '자연의 변화', '#5b6578', '#eef0f4'), (214, 142, '신호', BLUE, ANA_BG), (370, 142, '측정과 분석', SEN, SEN_BG), (526, 151, '정보', DIG, DIG_BG)]
    b = ''
    for x, w, t, c, bg in cols:
        b += rect(x, 2, w, 24, bg, 'none', 5, 0) + T(x + w / 2, 19, t, 12.5, c, weight=700)
    rows = [('지진', '땅이 갑자기 흔들린다', '지진파', '지진계의 기록 비교', '지진이 난 곳과 규모'),
            ('별', '별이 빛을 낸다', '별빛', '스펙트럼 분석', '별을 이루는 원소'),
            ('사람', '몸에 병균이 들어온다', '체온의 변화', '체온계로 측정', '건강 상태')]
    for i, (n, a, s, m, r) in enumerate(rows):
        y = 34 + 76 * i
        b += rect(3, y, 674, 70, '#ffffff', CARD_LN, 8, 1.2)
        # 아이콘
        if i == 0:
            body = poly([(-13, 4), (-13, -8), (-1, -18), (11, -8), (11, 4)], '#f7e3c3', INK, 1.2) + rect(-5, -5, 8, 9, '#8fb3e8', INK, 0.5, 0.8)
            body = group(body, 0, 2, 1, -9) + path('M-26,9 L-12,6 L-6,13 L2,5 L10,12 L26,7 V26 H-26Z', '#c9a77a', '#7a5a30', 1.1)
        elif i == 1:
            body = rect(-26, -26, 52, 52, NAVY, 'none', 0, 0) + stars(-24, -24, 48, 48, 14, 4)
            body += poly([(0, -13), (3.4, -4), (13, -3.8), (5.4, 2.2), (8, 11.5), (0, 6), (-8, 11.5), (-5.4, 2.2), (-13, -3.8), (-3.4, -4)], '#ffe28a', '#e0a92e', 1)
        else:
            body = person(0, 25, 46, '#8a94a6') + circle(0, -16, 5.6, '#f0a29c', 'none', 0)
        b += ring(32, y + 35, 23, body, '#f5f7fb', CARD_LN)
        ty = y + 60
        b += T(cols[0][0] + 71, y + 31, n, 13, INK, weight=700) + T(cols[0][0] + 71, y + 50, a, 10.8, MUTED)
        for k, q in ((1, s), (2, m), (3, r)):
            x, w = cols[k][0], cols[k][1]
            b += T(x + w / 2, ty, q, 11.5, INK, weight=700 if k in (1, 3) else 400)
        cx = cols[1][0] + 71
        if i == 0:
            for k in range(4):
                b += path(f'M{cx - 34 + 20 * k},{y + 10} q9,14 0,28', 'none', BLUE, 2.0)
        elif i == 1:
            for k, col in enumerate(('#e2574c', '#f0a92e', '#4fb06d', '#3d63b8')):
                b += path(f'M{cx - 42},{y + 13 + 8 * k} ' + ' '.join(f'q7,{-6 if j % 2 else 6} 14,0' for j in range(6)), 'none', col, 1.7)
        else:
            b += _pl([(cx - 42, y + 38), (cx - 22, y + 37), (cx - 4, y + 30), (cx + 12, y + 17), (cx + 26, y + 13), (cx + 42, y + 12)], RED, 2.2)
        cx = cols[2][0] + 71
        if i == 0:
            rnd = random.Random(3)
            pts = []
            for k in range(76):
                t = k / 75
                amp = 0.8 if t < 0.22 else 4.2 if t < 0.52 else 15 * math.exp(-(t - 0.52) * 3.4)
                pts.append((cx - 50 + 100 * t, y + 25 + amp * rnd.uniform(-1, 1)))
            b += rect(cx - 54, y + 7, 108, 37, '#fffdf4', '#d8c79a', 2, 1) + _pl(pts, INK, 1.1)
        elif i == 1:
            cid = _gid('sp')
            b += (f'<defs><linearGradient id="{cid}"><stop offset="0" stop-color="#6a3fb0"/><stop offset="0.25" stop-color="#3d63e0"/><stop offset="0.45" stop-color="#35b36a"/>'
                  f'<stop offset="0.65" stop-color="#f2df3c"/><stop offset="0.82" stop-color="#f08a2c"/><stop offset="1" stop-color="#d23a32"/></linearGradient></defs>')
            b += rect(cx - 54, y + 12, 108, 27, f'url(#{cid})', INK, 2, 1) + ''.join(line(cx + v, y + 12, cx + v, y + 39, '#101526', q) for v, q in ((-38, 1.8), (-21, 1.4), (12, 2), (40, 2.4)))
        else:
            b += group(thermometer(0, 0, 62, 0.72, RED, 8), cx - 31, y + 26, 0.95, 90) + T(cx + 20, y + 13, '', 9)
        cx = cols[3][0] + 75
        if i == 0:
            b += path(f'M{cx - 50},{y + 34} l22,-20 h34 l18,9 h28 v14 q-30,8 -58,2Z', '#e9efdc', '#93a873', 1.1) + circle(cx + 6, y + 27, 3.4, RED, '#fff', 1) + circle(cx + 6, y + 27, 8.5, 'none', RED, 1.2) + circle(cx + 6, y + 27, 13, 'none', RED, 0.8)
        elif i == 1:
            b += T(cx, y + 33, '수소, 헬륨, …', 13, DIG, weight=700)
        else:
            b += T(cx, y + 33, '38.5 °C, 열이 난다', 13, DIG, weight=700)
        for k in (1, 2, 3):
            b += _next(cols[k][0] - 12, y + 35)
    return svg(680, 262, b)


def _axes(x, y, w, h, xl='시간', yl='신호의 세기', ty=0):
    """단순한 축: (x, y) = 원점"""
    return (arrow(x, y, x + w, y, INK, 1.3, 7) + arrow(x, y, x, y - h, INK, 1.3, 7) + T(x + w, y + 15, xl, 10.5, INK, 'end') + T(x + 6, y - h + 5 + ty, yl, 10.5, INK, 'start'))


def _curve(t):
    """아날로그 신호의 값(0~7). t = 0~8"""
    return 3.6 + 2.3 * math.sin(0.78 * t - 0.5) + 0.75 * math.sin(1.9 * t + 0.6)


def fig_ad():
    """아날로그 신호와 디지털 신호"""
    b = ''
    for i, (t, c, bg, ln) in enumerate((('아날로그 신호', ANA, ANA_BG, ANA_LN), ('디지털 신호', DIG, DIG_BG, DIG_LN))):
        x = 3 + 344 * i
        b += rect(x, 2, 330, 172, '#fff', ln, 8, 1.4) + rect(x, 2, 330, 25, bg, ln, 8, 1.4) + T(x + 165, 19.5, t, 13, c, weight=700)
        b += _axes(x + 26, 132, 286, 92)
        if i == 0:
            b += _pl([(x + 26 + 258 * k / 90, 132 - 10.4 * _curve(8 * k / 90)) for k in range(91)], ANA, 2.6)
            b += T(x + 165, 164, '값이 끊어지지 않고 이어서 변한다', 11.5, INK, weight=700)
        else:
            bits = '0110100111'
            b += _pulse(x + 40, 124, bits, 23, 50, DIG, 2.6) + ''.join(_code(x + 51.5 + 23 * k, 64, q, 13) for k, q in enumerate(bits))
            b += T(x + 21, 128, '0', 11, DIG, 'end', 700) + T(x + 21, 78, '1', 11, DIG, 'end', 700) + line(x + 26, 74, x + 40, 74, '#c9d2e3', 1, '3 3')
            b += T(x + 165, 164, '정해진 값(0과 1)만 나타난다', 11.5, INK, weight=700)
    return svg(680, 176, b)


CV = [round(_curve(k)) for k in range(9)]


def fig_convert():
    """아날로그 신호를 디지털 신호로 바꾸는 과정"""
    b = ''
    data = [('① 일정한 시간마다 잰다', '1초마다 값을 하나씩 읽는다'), ('② 정해진 값에 맞춘다', '가장 가까운 눈금의 값으로 적는다'), ('③ 0과 1로 나타낸다', '값마다 0과 1을 세 개씩 쓴다')]
    for i, (t, s) in enumerate(data):
        x = 3 + 229 * i
        b += rect(x, 2, 216, 170, '#fff', DIG_LN if i == 2 else CARD_LN, 8, 1.4) + T(x + 108, 21, t, 12.5, DIG if i == 2 else INK, weight=700) + T(x + 108, 163, s, 11, MUTED)
        if i < 2:
            ox, oy, u, v = x + 30, 134, 21, 12.6
            for q in range(1, 8):
                b += line(ox, oy - v * q, ox + 176, oy - v * q, '#e1e6ef', 0.8)
            b += ''.join(T(ox - 5, oy - v * q + 3.5, str(q), 8.5, MUTED, 'end') for q in range(0, 8))
            b += arrow(ox, oy, ox + 182, oy, INK, 1.2, 6) + arrow(ox, oy, ox, oy - 104, INK, 1.2, 6)
            if i == 0:
                b += _pl([(ox + u * 8 * k / 90, oy - v * _curve(8 * k / 90)) for k in range(91)], ANA, 2)
                b += ''.join(line(ox + u * k, oy, ox + u * k, oy - v * _curve(k), '#9db4e6', 1, '2 2') + circle(ox + u * k, oy - v * _curve(k), 3.1, RED, '#fff', 0.8) for k in range(9))
            else:
                b += _pl([(ox + u * 8 * k / 90, oy - v * _curve(8 * k / 90)) for k in range(91)], '#bccbee', 1.3)
                b += ''.join(line(ox + u * k, oy, ox + u * k, oy - v * CV[k], DIG, 2.2) + circle(ox + u * k, oy - v * CV[k], 3.1, DIG, '#fff', 0.8) for k in range(9))
            b += ''.join(T(ox + u * k, oy + 11, str(k), 8.5, MUTED) for k in range(9))
        else:
            for k in range(9):
                r, c = divmod(k, 3)
                xx, yy = x + 18 + 62 * c, 34 + 37 * r
                b += rect(xx, yy, 56, 31, DIG_BG, DIG_LN, 4, 1) + T(xx + 13, yy + 20.5, str(CV[k]), 12, MUTED, weight=700) + _code(xx + 37, yy + 20.5, f'{CV[k]:03b}', 12.5)
        if i < 2:
            b += _next(x + 217.8, 86)
    return svg(680, 174, b)


def fig_noise():
    """잡음이 섞였을 때 아날로그와 디지털"""
    b = ''
    rnd = random.Random(7)
    noise = [rnd.uniform(-1, 1) for _ in range(200)]
    heads = ['보낸 신호', '전달되는 동안 잡음이 섞임', '되살린 신호']
    for i, t in enumerate(heads):
        b += T(174 + 200 * i, 15, t, 11.5, INK, weight=700)
    for r, (n, c, bg, ln) in enumerate((('아날로그', ANA, ANA_BG, ANA_LN), ('디지털', DIG, DIG_BG, DIG_LN))):
        y = 24 + 68 * r
        b += rect(3, y, 674, 62, '#fff', ln, 8, 1.3) + rect(3, y, 72, 62, bg, ln, 8, 1.3) + T(39, y + 36, n, 12.5, c, weight=700)
        bits = '0110100'
        for i in range(3):
            x = 98 + 200 * i
            if r == 0:
                pts = [(x + 150 * k / 80, y + 33 - 15 * math.sin(2 * math.pi * 1.5 * k / 80 + 0.3) - (0 if i == 0 else 6.5 * noise[k])) for k in range(81)]
                b += _pl(pts, c, 1.9)
            else:
                if i == 1:
                    pts = []
                    for k in range(106):
                        t = k / 105 * 6.999
                        pts.append((x + 150 * k / 105, y + 47 - (30 if bits[int(t)] == '1' else 0) - 5.5 * noise[k + 60]))
                    b += _pl(pts, c, 1.6) + line(x - 4, y + 32, x + 154, y + 32, RED, 1, '4 3')
                else:
                    b += _pulse(x, y + 47, bits, 150 / 7, 30, c, 2)
        for i in (0, 1):
            b += _next(260 + 200 * i, y + 32)
        b += T(666, y + 36, '×' if r == 0 else '○', 15, RED if r == 0 else GREEN, 'end', 700)
    return svg(680, 156, b)


def fig_sensors():
    """여러 가지 센서와 쓰임"""
    b = ''
    data = [('빛 센서', '빛의 밝기', '화면 밝기를 저절로 바꾼다'), ('온도 센서', '온도', '에어컨이 실내 온도를 맞춘다'), ('압력 센서', '누르는 힘', '전자저울이 질량을 표시한다'),
            ('가속도 센서', '움직임', '만보기가 걸음 수를 센다'), ('초음파 센서', '되돌아온 초음파', '자동차가 물체와의 거리를 잰다'), ('화학 센서', '기체의 농도', '가스가 새면 경보를 울린다')]
    for i, (n, s, u) in enumerate(data):
        x, y = 3 + 229 * (i % 3), 2 + 84 * (i // 3)
        cx, cy = x + 34, y + 38
        if i == 0:
            body = phone(3, 4, 22, 40, '#fff6cf') + ''.join(line(-20 + 7 * k, -24, -14 + 7 * k, -12, '#e59a1a', 1.8) for k in range(3))
        elif i == 1:
            body = group(rect(-20, -11, 40, 20, '#f4f7fb', INK, 4, 1.2) + line(-16, 4, 16, 4, INK, 1.1) + T(8, -1, '24°', 8, BLUE, weight=700), 0, -7) + ''.join(path(f'M{-12 + 11 * k},8 q4,5 0,9 q-4,4 0,8', 'none', '#7fa9e6', 1.6) for k in range(3))
        elif i == 2:
            body = rect(-20, 4, 40, 13, '#dfe4ee', INK, 3, 1.2) + rect(-14, -1, 28, 5, '#aeb8ca', INK, 1.5, 1) + circle(0, -8, 7, '#e88a5a', '#a8502a', 1.1) + rect(-11, 7, 22, 7, '#1f3b2c', INK, 1, 0.6) + T(0, 13, '180 g', 6.5, '#9df0b8', weight=700)
        elif i == 3:
            body = person(-3, 21, 40, BLUE) + path('M13,-12 q8,10 0,20 M19,-17 q12,15 0,30', 'none', SEN, 1.7)
        elif i == 4:
            body = group(path('M-24,8 V0 Q-24,-3 -20,-4 L-14,-13 H4 L12,-4 Q18,-3 18,2 V8Z', '#8fb3e8', INK, 1.2) + circle(-14, 9, 4.6, INK, '#fff', 1) + circle(8, 9, 4.6, INK, '#fff', 1), -4, 2, 0.85) + ''.join(path(f'M{14 + 5 * k},{-6 - 2 * k} q{4 + k},{7 + 2 * k} 0,{14 + 4 * k}', 'none', SEN, 1.6) for k in range(3))
        else:
            body = rect(-15, -9, 30, 26, '#f4f7fb', INK, 5, 1.2) + circle(0, 4, 6, '#e2574c', INK, 1) + ''.join(circle(q, w, 2.2, '#c9b26a', '#8a7a3a', 0.7) for q, w in ((-12, -17), (-2, -20), (8, -16), (17, -19)))
        b += rect(x, y, 216, 76, '#fff', SEN_LN, 8, 1.3) + ring(cx, cy, 27, body, '#fffaf4', SEN_LN)
        b += T(x + 69, y + 23, n, 12.5, SEN, 'start', 700) + T(x + 69, y + 42, s, 11, INK, 'start', 700) + T(x + 69, y + 60, u, 10.3, MUTED, 'start')
    return svg(680, 164, b)


def _mic(cx, cy, s=1.0):
    b = rect(-7, -21, 14, 26, '#aeb8ca', INK, 7, 1.3) + line(-7, -12, 7, -12, INK, 0.9) + line(-7, -6, 7, -6, INK, 0.9) + path('M-12,-5 V0 Q-12,11 0,11 Q12,11 12,0 V-5', 'none', INK, 1.6) + line(0, 11, 0, 20, INK, 1.8) + line(-8, 20, 8, 20, INK, 2)
    return group(b, cx, cy, s)


def _speaker(cx, cy, s=1.0):
    b = poly([(-14, -7), (-5, -7), (6, -17), (6, 17), (-5, 7), (-14, 7)], '#aeb8ca', INK, 1.3) + ''.join(path(f'M{11 + 6 * k},{-7 - 4 * k} q{5 + 2 * k},{7 + 4 * k} 0,{14 + 8 * k}', 'none', BLUE, 1.8) for k in range(3))
    return group(b, cx, cy, s)


def _chip(cx, cy, w=54, h=30, label='변환'):
    b = ''.join(line(cx - w / 2 + 9 + 12 * k, cy - h / 2 - 5, cx - w / 2 + 9 + 12 * k, cy + h / 2 + 5, INK, 1.3) for k in range(4))
    return b + rect(cx - w / 2, cy - h / 2, w, h, '#33405c', INK, 3, 1.2) + T(cx, cy + 4.5, label, 11.5, '#ffffff', weight=700)


def fig_call():
    """목소리가 디지털 신호로 바뀌어 전달되는 과정"""
    b = ''
    # 위: 말하는 쪽
    y = 52
    b += rect(3, 4, 674, 96, '#fbfcfe', CARD_LN, 8, 1.2) + rect(3, 108, 674, 96, '#fbfcfe', CARD_LN, 8, 1.2)
    b += T(12, 20, '말하는 쪽', 11, MUTED, 'start', 700) + T(12, 124, '듣는 쪽', 11, MUTED, 'start', 700)
    b += person(40, 84, 50, '#8a94a6') + ''.join(path(f'M{56 + 7 * k},{y - 12 - 3 * k} q{6 + k},{8 + 3 * k} 0,{16 + 6 * k}', 'none', BLUE, 1.9) for k in range(3)) + T(72, 92, '소리', 11.5, BLUE, weight=700)
    b += _next(96, y) + _mic(130, y, 0.95) + T(130, 92, '마이크(센서)', 11.5, SEN, weight=700)
    b += _next(160, y) + _wave(178, y, 116, 21) + T(236, 92, '아날로그 전기 신호', 11.5, ANA, weight=700)
    b += _next(303, y) + _chip(350, y) + T(350, 92, '디지털로 변환', 11.5, INK, weight=700)
    b += _next(386, y) + _pulse(404, y + 13, '01101001', 15, 26, DIG, 2.1) + T(464, 92, '디지털 신호', 11.5, DIG, weight=700)
    b += _next(533, y)
    # 통신망
    b += path('M560,62 q-14,-2 -12,-15 q2,-12 16,-11 q6,-14 23,-11 q14,2 17,12 q17,-3 20,11 q1,13 -13,14Z', '#eef4fb', '#8aa0c8', 1.4) + T(590, 53, '인터넷', 11.5, INK, weight=700) + T(590, 92, '빠르게 전달', 11.5, INK, weight=700)
    # 아래: 듣는 쪽
    y = 156
    b += path('M638,54 h12 q10,0 10,10 v82 q0,10 -10,10 h-12', 'none', DIG, 2.2) + poly([(638, y - 6), (627, y), (638, y + 6)], DIG) + _pulse(494, y + 13, '01101001', 15, 26, DIG, 2.1) + T(554, 196, '디지털 신호', 11.5, DIG, weight=700)

    def back(x):
        return poly([(x + 9.5, y - 6.5), (x, y), (x + 9.5, y + 6.5)], GRAY)
    b += back(476) + _chip(436, y) + T(436, 196, '아날로그로 변환', 11.5, INK, weight=700)
    b += back(389) + _wave(262, y, 116, 21) + T(320, 196, '아날로그 전기 신호', 11.5, ANA, weight=700)
    b += back(244) + _speaker(210, y, 0.95).replace('scale(0.95)', 'scale(-0.95 0.95)') + T(214, 196, '스피커', 11.5, INK, weight=700)
    b += back(158) + ''.join(path(f'M{142 - 7 * k},{y - 9 - 3 * k} q{-6 - k},{9 + 3 * k} 0,{18 + 6 * k}', 'none', BLUE, 1.9) for k in range(3)) + T(132, 196, '소리', 11.5, BLUE, weight=700) + person(74, 188, 50, '#8a94a6')
    return svg(680, 206, b)


def fig_quake():
    """지진 조기 경보: P파를 먼저 잡아 S파가 오기 전에 알린다"""
    b = rect(3, 14, 674, 139, '#f7faf4', CARD_LN, 8, 1.2)
    g = 100
    b += path(f'M4,{g} H676 V145 Q676,152 669,152 H11 Q4,152 4,145Z', '#e6d6b8', 'none', 0) + line(4, g, 676, g, '#8a6a3c', 1.6)
    # 진원
    fx, fy = 78, 136
    cid = _gid('qk')
    b += f'<defs><clipPath id="{cid}"><rect x="{fx}" y="{g}" width="560" height="52"/></clipPath></defs><g clip-path="url(#{cid})">'
    b += circle(fx, fy, 80, 'none', RED, 2.6) + circle(fx, fy, 138, 'none', BLUE, 2.2, '7 4') + '</g>'
    b += poly([(fx, fy - 13), (fx + 4, fy - 4), (fx + 13, fy - 4), (fx + 6, fy + 2), (fx + 9, fy + 11), (fx, fy + 5.5), (fx - 9, fy + 11), (fx - 6, fy + 2), (fx - 13, fy - 4), (fx - 4, fy - 4)], '#f6c22e', RED, 1.3)
    b += T(fx, fy - 20, '지진 발생', 11.5, RED, weight=700)
    b += T(144, 147, 'S파', 11.5, RED, 'end', 700) + T(203, 147, 'P파', 11.5, BLUE, 'end', 700)
    b += T(238, 120, 'P파: 빠르지만 약하게 흔든다', 11, BLUE, 'start', 700) + T(238, 138, 'S파: 느리지만 크게 흔들어 피해를 준다', 11, RED, 'start', 700)
    # 관측소
    sx = 196
    b += rect(sx - 17, g - 24, 34, 24, '#dfe4ee', INK, 2, 1.2) + poly([(sx - 21, g - 24), (sx, g - 38), (sx + 21, g - 24)], '#8fa3c7', INK, 1.2) + rect(sx - 9, g - 17, 18, 11, '#fffdf4', INK, 1, 0.8) + _pl([(sx - 8, g - 11), (sx - 4, g - 11), (sx - 2, g - 15), (sx + 1, g - 8), (sx + 3, g - 12), (sx + 8, g - 11)], RED, 1)
    b += T(sx, g - 46, '① 지진계(센서)', 11.5, SEN, weight=700) + T(sx, g - 61, 'P파를 먼저 잡는다', 10.5, MUTED)
    # 기상청
    kx = 372
    b += rect(kx - 27, g - 48, 54, 48, '#e6eefc', INK, 2, 1.3) + ''.join(rect(kx - 19 + 15 * i, g - 40 + 15 * j, 9, 9, '#8fb3e8', INK, 0.5, 0.8) for i in range(3) for j in range(2)) + rect(kx - 5, g - 12, 10, 12, '#5b6578', INK, 0.5, 0.8)
    b += T(kx, g - 70, '② 자료를 분석한다', 11.5, INK, weight=700) + T(kx, g - 56, '지진의 위치와 규모', 10.5, MUTED)
    # 도시
    tx = 588
    for dx, h in ((-34, 34), (-14, 50), (10, 40), (30, 28)):
        b += rect(tx + dx - 9, g - h, 18, h, '#dfe4ee', INK, 1, 1.1) + ''.join(rect(tx + dx - 5 + 6 * i, g - h + 6 + 9 * j, 4, 5, '#f6d98a', 'none', 0, 0) for i in range(2) for j in range(int((h - 8) / 10)))
    b += T(tx, g - 70, '③ 휴대 전화로 알린다', 11.5, DIG, weight=700) + T(tx, g - 56, 'S파가 오기 전에 대피', 10.5, MUTED)
    # 디지털 신호
    b += arrow(226, 70, 336, 70, DIG, 2.4, 9) + _code(281, 62, '0110…', 11.5) + arrow(406, 70, 536, 70, DIG, 2.4, 9) + _code(470, 62, '1011…', 11.5)
    return svg(680, 143, group(b, 0, -12))


# ── 예제와 문제 ───────────────────────────────────────────
def fig_ex_graph():
    """예제 2: (가)와 (나) 신호 그래프"""
    b = ''
    for i in range(2):
        x = 6 + 152 * i
        b += _axes(x + 14, 98, 128, 76, '시간', '세기') + T(x + 72, 128, ('(가)', '(나)')[i], 12, INK, weight=700)
        if i == 0:
            b += _pl([(x + 14 + 112 * k / 70, 98 - 8.6 * _curve(8 * k / 70)) for k in range(71)], INK, 2)
        else:
            b += _pulse(x + 20, 92, '1011010', 15, 44, INK, 2) + ''.join(T(x + 27.5 + 15 * k, 42, q, 10, INK) for k, q in enumerate('1011010'))
    return svg(310, 134, b)


FARM = [(8, 20), (9, 23), (10, 26), (11, 30), (12, 27), (13, 30), (14, 27), (15, 28), (16, 25), (17, 23), (18, 21)]


def fig_ex_farm():
    """예제 4: 온실의 온도 센서가 기록한 온도"""
    g = Graph(312, 200, (8, 18), (15, 33), '시각(시)', '온실의 온도(°C)', L=36, R=22, Tm=24, B=40)
    g.xdrop = 31
    for v in (20, 25, 30):
        g.ytick(v)
    for v in range(8, 19, 2):
        g.xtick(v)
    g.guide(18, 30, False, True)
    g.plot(FARM, BLUE, 2)
    s = g.render() + ''.join(circle(g.X(t), g.Y(v), 3, BLUE, '#fff', 0.9) for t, v in FARM)
    return svg(312, 200, s)


def _flow(items, w, gap=20, h=44, y=6):
    """시험지용 흐름도 (흰 상자와 화살표)"""
    b, x = '', 3
    for k, (t, q, bw) in enumerate(items):
        b += rect(x, y, bw, h, '#fff', INK, 2, 1.2) + T(x + bw / 2, y + (18 if q else 27), t, 12, INK, weight=700 if q else 400) + (T(x + bw / 2, y + 35, q, 11, INK) if q else '')
        if k < len(items) - 1:
            b += arrow(x + bw + 2, y + h / 2, x + bw + gap - 2, y + h / 2, INK, 1.4, 6)
        x += bw + gap
    return svg(w, h + 2 * y, b)


def fig_q_flow():
    """마무리 1: 지진에서 정보를 얻는 과정"""
    return _flow([('지진 발생', '', 92), ('(가)', '지진파가 퍼져 나간다', 158), ('(나)', '지진계로 측정하고 분석한다', 184), ('(다)', '지진이 난 곳과 규모를 알아낸다', 178)], 680)


def fig_q_ad():
    """마무리 2: 두 신호"""
    b = ''
    for i in range(2):
        x = 2 + 138 * i
        b += _axes(x + 12, 92, 120, 72, '시간', '세기') + T(x + 66, 122, ('(가)', '(나)')[i], 12, INK, weight=700)
        if i == 0:
            b += _pulse(x + 18, 86, '0110100', 14, 42, INK, 1.9)
        else:
            b += _pl([(x + 12 + 104 * k / 70, 92 - 9 * (3.5 + 2.4 * math.sin(4.6 * k / 70 * math.pi + 1.1))) for k in range(71)], INK, 1.9)
    return svg(278, 128, b)


def fig_q_heart():
    """마무리 5: 스마트 워치가 잰 심박수"""
    g = Graph(300, 184, (0, 50), (40, 165), '시간(분)', '심박수(회/분)', L=40, R=22, Tm=24, B=40)
    g.xdrop = 31
    for v in (70, 100, 150):
        g.ytick(v)
    for v in range(0, 51, 10):
        g.xtick(v)
    pts = [(0, 70), (4, 71), (8, 69), (10, 70), (13, 105), (16, 135), (20, 150), (24, 149), (28, 151), (30, 150), (33, 122), (36, 100), (40, 84), (44, 75), (47, 71), (50, 70)]
    g.plot(pts, INK, 1.9)
    g.guide(10, 70, True, False).guide(30, 150, True, True)
    return svg(300, 184, g.render())


def fig_q_record():
    """마무리 6: 소리를 녹음하고 다시 듣는 과정"""
    return _flow([('소리', '', 62), ('A', '', 62), ('전기 신호 (가)', '연속으로 변한다', 122), ('변환', '', 62), ('신호 (나)', '0과 1로 나타낸다', 122), ('저장', '', 62)], 610, gap=22)
