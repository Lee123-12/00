"""통합과학1 Ⅰ-02 기본량과 단위 그림

그림 약속(기본량 블록 색): 길이 파랑, 시간 주황, 질량 초록, 물질량 보라, 온도 빨강, 전류 청록, 광도 노랑.
"""
import random

from draw import *  # noqa: F401,F403
from draw import _gid
from icons import bottle, bulb, candle, clock, p10, person, ring, ruler, scale_dish, stars, thermometer, NAVY

Q = {'길이': ('#dbe6fb', '#3d63b8'), '시간': ('#fde3c8', '#c06a14'), '질량': ('#d6efe0', '#2f8a57'), '물질량': ('#ece1f8', '#7b4fb3'),
     '온도': ('#fbdcdc', '#c63d3d'), '전류': ('#cdebe8', '#14837d'), '광도': ('#fdf0b8', '#a07a00')}


def _block(x, y, w, h, name, size=12, unit=None):
    """기본량 블록 (장난감 블록처럼 위에 돌기가 있다)"""
    bg, ln = Q[name]
    n = max(1, round(w / 24))
    b = ''.join(rect(f'{x + w * (k + 0.5) / n - 5:.1f}', y - 4, 10, 5, bg, ln, 1.5, 1.1) for k in range(n))
    b += rect(x, y, w, h, bg, ln, 2.5, 1.3)
    if unit:
        return b + T(x + w / 2, y + h / 2 - 2, name, size, ln, weight=700) + T(x + w / 2, y + h / 2 + 12, unit, size - 1, INK)
    return b + T(x + w / 2, y + h / 2 + size * 0.36, name, size, ln, weight=700)


def _speed_sign(cx, cy, r, s):
    return circle(cx, cy, r, '#ffffff', RED, r * 0.24) + T(cx, cy + r * 0.3, s, r * 0.8, INK, weight=700)


def fig_open():
    b = ''
    items = [('70 kg', '사람의 질량'), ('70 km/h', '자동차의 속력'), ('70 °C', '뜨거운 물의 온도'), ('70 m', '건물의 높이')]
    for i, (v, s) in enumerate(items):
        x = 3 + 171 * i
        b += rect(x, 2, 161, 96, '#fff', '#c9d2e3', 8, 1.3)
        c = x + 40
        if i == 0:
            b += rect(c - 24, 78, 48, 9, '#aeb8ca', INK, 3, 1.2) + person(c, 78, 60, BLUE)
        elif i == 1:
            b += _speed_sign(c, 40, 22, '70') + line(c, 64, c, 88, INK, 3)
        elif i == 2:
            b += rect(c - 20, 40, 34, 44, '#e3f0fd', '#5b7fae', 3, 1.3) + rect(c - 19, 52, 32, 31, '#a9cff2', 'none', 2, 0) + thermometer(c - 3, 74, 54, 0.7)
            b += path(f'M{c + 18},36 q5,-7 0,-13 q-5,-6 0,-12 M{c - 15},34 q5,-7 0,-13', 'none', GRAY, 1.3)
        else:
            b += rect(c - 13, 16, 28, 72, '#dbe6fb', BLUE, 1, 1.3)
            b += ''.join(rect(c - 9 + 10 * (k % 2), 22 + 11 * (k // 2), 5.5, 6, '#ffffff', BLUE, 0.5, 0.8) for k in range(12))
            b += line(c - 20, 16, c - 20, 88, RED, 1.4) + line(c - 23, 16, c - 17, 16, RED, 1.4) + line(c - 23, 88, c - 17, 88, RED, 1.4)
        b += T(x + 112, 46, v, 17, RED, weight=700) + T(x + 112, 68, s, 11, MUTED)
    return svg(680, 100, b)


def fig_base():
    """기본량 7가지"""
    b, w = '', 91
    data = [('시간', '초', 's', '심장이 한 번', '뛰는 시간 약 1초'), ('길이', '미터', 'm', '긴 우산의 길이', '약 1 m'), ('질량', '킬로그램', 'kg', '물 1 L의 질량', '약 1 kg'),
            ('전류', '암페어', 'A', '휴대 전화를', '충전할 때 1~2 A'), ('온도', '켈빈', 'K', '물이 어는 온도', '약 273 K(0 °C)'), ('물질량', '몰', 'mol', '물 18 g에', '물 분자 1 mol'), ('광도', '칸델라', 'cd', '촛불 하나의', '광도 약 1 cd')]
    for i, (n, u, s, e1, e2) in enumerate(data):
        x = 2 + (w + 6.6) * i
        c = x + w / 2
        bg, ln = Q[n]
        b += rect(f'{x:.1f}', 2, w, 172, '#ffffff', ln, 7, 1.4) + rect(f'{x:.1f}', 2, w, 25, bg, ln, 7, 1.4) + T(c, 19.5, n, 13, ln, weight=700)
        if i == 0:
            b += clock(c, 62, 23, 10, 10)
        elif i == 1:
            b += group(ruler(-32, -7, 64, 15, 10), c, 62, 1, -28)
        elif i == 2:
            b += bottle(c, 87, 50, 21)
        elif i == 3:
            b += rect(c - 11, 41, 22, 40, INK, INK, 4, 1) + rect(c - 9, 45, 18, 31, '#cfe0fb', 'none', 1, 0) + poly([(c + 1, 49), (c - 5, 62), (c, 62), (c - 2, 73), (c + 6, 58), (c + 1, 58)], TEAL)
            b += line(c, 81, c, 89, INK, 2)
        elif i == 4:
            b += rect(c - 25, 60, 50, 27, '#e3f0fd', '#5b7fae', 3, 1.2) + rect(c - 20, 65, 13, 12, '#ffffff', '#9fbce0', 2, 1) + rect(c + 6, 68, 13, 12, '#ffffff', '#9fbce0', 2, 1) + thermometer(c, 80, 44, 0.42)
        elif i == 5:
            rnd = random.Random(3)
            b += path(f'M{c - 20},42 V80 Q{c - 20},87 {c - 13},87 H{c + 13} Q{c + 20},87 {c + 20},80 V42', '#ffffff', '#5b7fae', 1.4)
            for r in range(4):
                for k in range(5):
                    xx, yy = c - 14.5 + 7.2 * k + rnd.uniform(-1, 1), 81 - 8.4 * r + rnd.uniform(-1, 1)
                    b += circle(xx - 2.2, yy + 2, 1.7, '#ffffff', INK, 0.6) + circle(xx + 2.2, yy + 2, 1.7, '#ffffff', INK, 0.6) + circle(xx, yy, 2.9, '#e2574c', '#a83a34', 0.6)
        else:
            b += candle(c, 87, 27)
        b += T(c, 109, f'{u}({s})', 12, INK, weight=700) + line(x + 10, 119, x + w - 10, 119, '#dbe1ec', 1)
        b += T(c, 138, e1, 10.2, MUTED) + T(c, 153, e2, 10.2, MUTED)
    return svg(680, 176, b)


def fig_derived():
    """기본량 블록을 곱하고 나누어 만든 유도량"""
    b = ''
    cw = 161
    titles = [('부피', 'm × m × m', 'm³'), ('속력', 'm ÷ s', 'm/s'), ('밀도', 'kg ÷ m³', 'kg/m³'), ('농도', 'mol ÷ m³', 'mol/m³')]
    for i, (name, calc, unit) in enumerate(titles):
        x = 3 + 171 * i
        c = x + cw / 2
        b += rect(x, 2, cw, 178, '#fff', '#c9d2e3', 8, 1.3) + T(c, 24, name, 14, INK, weight=700)
        if i == 0:
            for k in range(3):
                b += _block(x + 8 + 50 * k, 66, 45, 27, '길이', 12)
            b += T(x + 55.5, 58, '×', 13, INK, weight=700) + T(x + 105.5, 58, '×', 13, INK, weight=700)
        else:
            top = {1: '길이', 2: '질량', 3: '물질량'}[i]
            b += _block(c - 34, 43, 68, 25, top, 12) + line(x + 14, 78, x + cw - 14, 78, INK, 1.8)
            if i == 1:
                b += _block(c - 34, 90, 68, 25, '시간', 12)
            else:
                for k in range(3):
                    b += _block(x + 8 + 50 * k, 90, 45, 25, '길이', 12)
        b += line(x + 12, 128, x + cw - 12, 128, '#dbe1ec', 1) + T(c, 147, calc, 11.5, MUTED) + T(c, 168, unit, 15, RED, weight=700)
    return svg(680, 182, b)


def fig_read():
    """단위 읽기: 1 ○마다"""
    b = ''
    rnd = random.Random(11)
    data = [('25 m/s', '1초마다', '25 m를 이동한다'), ('35 μg/m³', '공기 1 m³마다', '먼지 35 μg이 있다'), ('2.7 g/cm³', '1 cm³마다', '질량이 2.7 g이다')]
    for i, (v, s1, s2) in enumerate(data):
        x = 3 + 229 * i
        b += rect(x, 2, 216, 104, '#fff', '#c9d2e3', 8, 1.3)
        if i == 0:
            b += line(x + 10, 84, x + 96, 84, INK, 1.4) + group(car(0, 0, LBLUE), x + 52, 66, 0.62) + arrow(x + 20, 95, x + 90, 95, BLUE, 1.8, 7)
            b += T(x + 36, 30, '1초', 11, Q['시간'][1], 'start', 700) + clock(x + 23, 26, 9)
        elif i == 1:
            X, Y, S, d = x + 14, 34, 58, 18
            b += poly([(X, Y), (X + d, Y - d), (X + d + S, Y - d), (X + S, Y)], '#eef5fd', '#7fa3d6', 1.2) + poly([(X + S, Y), (X + S + d, Y - d), (X + S + d, Y - d + S), (X + S, Y + S)], '#dbe9fa', '#7fa3d6', 1.2)
            b += rect(X, Y, S, S, '#f7fbff', '#7fa3d6', 0, 1.2) + ''.join(circle(X + 4 + rnd.random() * (S - 8), Y + 4 + rnd.random() * (S - 8), 1.3 + rnd.random() * 0.9, '#8a7550', 'none', 0) for _ in range(26))
        else:
            X, Y, S, d = x + 24, 44, 38, 14
            b += poly([(X, Y), (X + d, Y - d), (X + d + S, Y - d), (X + S, Y)], '#eef0f4', '#6b7385', 1.2) + poly([(X + S, Y), (X + S + d, Y - d), (X + S + d, Y - d + S), (X + S, Y + S)], '#b9c0cd', '#6b7385', 1.2)
            b += rect(X, Y, S, S, '#d3d8e2', '#6b7385', 0, 1.2) + T(X + S / 2, Y + S / 2 + 4, 'Al', 12, INK, weight=700) + T(X + S / 2, Y + S + 15, '1 cm', 10.5, MUTED)
        b += T(x + 158, 34, v, 16, RED, weight=700) + T(x + 158, 62, s1, 11.5, INK, weight=700) + T(x + 158, 80, s2, 11, INK)
    return svg(680, 108, b)


def fig_prefix():
    """접두어 사다리"""
    b, w = '', 76
    data = [('나노', 'n', -9, '바이러스', '약 100 nm'), ('마이크로', 'μ', -6, '적혈구', '약 8 μm'), ('밀리', 'm', -3, '쌀알의 길이', '약 5 mm'), ('기준', '', 0, '책상의 폭', '약 1 m'),
            ('킬로', 'k', 3, '한강 다리', '약 1 km'), ('메가', 'M', 6, '사진 한 장', '약 5 MB'), ('기가', 'G', 9, '영화 한 편', '약 4 GB'), ('테라', 'T', 12, '하드 디스크', '1 TB')]
    for i, (n, s, e, e1, e2) in enumerate(data):
        x = 3 + (w + 9.4) * i
        c = x + w / 2
        bg = '#eef0f5' if not s else mix('#efe6fa', '#ffffff', i / 6) if i < 3 else mix('#ffffff', '#dbe6fb', (i - 3) / 4)
        ln = MUTED if not s else PURPLE if i < 3 else BLUE
        b += rect(f'{x:.1f}', 34, w, 74, bg, ln, 7, 1.4)
        b += T(c, 60, s or '단위', 20 if s else 13, ln, weight=700) + T(c, 79, n, 11.5, INK, weight=700) + T(c, 98, p10(e, 12) if s else '1', 12, INK)
        b += T(c, 126, e1, 10.5, MUTED) + T(c, 141, e2, 10.5, INK)
        if i < 7:
            b += path(f'M{c + 8:.1f},30 Q{c + 43:.1f},8 {c + 77:.1f},29', 'none', ORANGE, 1.5) + poly([(c + 77, 31), (c + 69.5, 27.5), (c + 75, 22.5)], ORANGE)
            b += T(c + 43, 14, '×1000', 10, '#b0610f', weight=700, halo=True)
    return svg(680, 146, b)


def fig_orbiter():
    """화성 기후 궤도선: 단위가 어긋난 자료와 궤도"""
    out = ''
    # 왼쪽: 자료가 넘어가는 과정
    out += node(6, 20, 132, 58, '지상 프로그램', '#fdeedd', '#e8b57f', INK, 12.5, sub='파운드 단위로 계산', subsize=11, subcolor=RED)
    out += node(190, 20, 132, 58, '궤도 계산 프로그램', '#e6eefc', '#a9bfea', INK, 12.5, sub='뉴턴 단위로 읽음', subsize=11, subcolor=BLUE)
    out += arrow(140, 49, 187, 49, INK, 2, 9) + T(163, 40, '수만 전달', 10.5, INK, weight=700)
    out += T(164, 106, '힘 1파운드는 약 4.45 N이다.', 12, INK) + T(164, 126, '엔진이 민 효과를 실제의 약 4.5분의 1로', 12, INK) + T(164, 146, '잘못 알고 궤도를 정하였다.', 12, INK)
    # 오른쪽: 화성과 궤도
    cid = _gid('mo')
    x0, w, h = 344, 333, 168
    cx, cy, r = x0 + 150, 330, 220
    b = rect(x0, 2, w, h, NAVY, 'none', 0, 0) + stars(x0 + 6, 6, w - 12, 60, 40, 5)
    b += circle(cx, cy, r + 26, '#a85a3a', 'none', 0).replace('fill="#a85a3a"', 'fill="#e08a5a" fill-opacity="0.28"') + circle(cx, cy, r, '#c96f45', '#8a4526', 1.4)
    b += T(cx, 148, '화성', 13, '#ffffff', weight=700)
    b += path(f'M{x0 + 4},{92} Q{cx},{-12} {x0 + w - 4},{92}', 'none', '#8fe0b0', 2, '7 4')
    b += path(f'M{x0 + 4},{116} Q{cx - 20},{52} {cx + 48},{92}', 'none', '#ff9d92', 2.2)
    for k in range(7):
        a = 6.283 * k / 7
        b += line(cx + 52 + 5 * math.cos(a), 95 + 5 * math.sin(a), cx + 52 + 12 * math.cos(a), 95 + 12 * math.sin(a), '#ffd25e', 1.8)
    b += T(cx, 27, '계획한 궤도: 표면에서 약 150 km', 11.5, '#a9f0c4', weight=700)
    b += T(cx - 6, 63, '실제 궤도: 약 57 km', 11.5, '#ffb3ab', weight=700) + T(cx + 128, 112, '대기에 부딪쳐', 11, '#ffe3a0') + T(cx + 128, 127, '사라짐', 11, '#ffe3a0')
    out += f'<defs><clipPath id="{cid}"><rect x="{x0}" y="2" width="{w}" height="{h}" rx="8"/></clipPath></defs><g clip-path="url(#{cid})">{b}</g>'
    return svg(680, 172, out)


def _cube(X, Y, S, d, fill, side_, top, ln, sw=1.2, grid=0):
    b = poly([(X, Y), (X + d, Y - d), (X + d + S, Y - d), (X + S, Y)], top, ln, sw) + poly([(X + S, Y), (X + S + d, Y - d), (X + S + d, Y - d + S), (X + S, Y + S)], side_, ln, sw)
    b += rect(X, Y, S, S, fill, ln, 0, sw)
    for k in range(1, grid):
        q, e = S * k / grid, d * k / grid
        b += line(X + q, Y, X + q, Y + S, ln, 0.45) + line(X, Y + q, X + S, Y + q, ln, 0.45)
        b += line(X + q, Y, X + q + d, Y - d, ln, 0.45) + line(X + e, Y - e, X + e + S, Y - e, ln, 0.45)
        b += line(X + S, Y + q, X + S + d, Y + q - d, ln, 0.45) + line(X + S + e, Y - e, X + S + e, Y - e + S, ln, 0.45)
    return b


def fig_volume():
    """부피의 단위: 1 cm³ → 1 L → 1 m³"""
    c = ('#dbe6fb', '#b9cdf3', '#eef3fd', BLUE)
    b = _cube(58, 88, 9, 4, *c) + T(64, 124, '1 cm³', 13, INK, weight=700) + T(64, 142, '한 변 1 cm', 11, MUTED)
    b += _cube(262, 56, 42, 17, *c, 1, 10) + T(292, 124, '1000 cm³ = 1 L', 13, INK, weight=700) + T(292, 142, '한 변 10 cm(우유 큰 팩 하나)', 11, MUTED)
    b += _cube(516, 28, 72, 26, *c, 1, 10) + T(566, 124, '1000 L = 1 m³', 13, INK, weight=700) + T(566, 142, '한 변 1 m(물을 채우면 1000 kg)', 11, MUTED)
    for x1, x2 in ((98, 238), (344, 494)):
        b += arrow(x1, 74, x2, 74, ORANGE, 2.2, 9) + T((x1 + x2) / 2, 64, '1000배', 12.5, '#b0610f', weight=700) + T((x1 + x2) / 2, 92, '한 변이 10배', 11, INK)
    return svg(680, 146, b)


# ── 문제 ──────────────────────────────────────────────────
def fig_ex_label():
    """예제 5: 음료의 영양 정보"""
    b = rect(2, 2, 216, 132, '#ffffff', INK, 4, 1.5) + rect(2, 2, 216, 27, '#2a3142', INK, 4, 1.5)
    b += T(12, 20, '영양 정보', 13, '#ffffff', 'start', 700) + T(208, 20, '총 내용량 500 mL', 11, '#ffffff', 'end')
    for k, (n, v) in enumerate((('열량', '220 kcal'), ('나트륨', '50 mg'), ('당류', '55 g'))):
        y = 54 + 31 * k
        b += T(14, y, n, 12.5, INK, 'start', 700) + T(206, y, v, 12.5, INK, 'end') + (line(10, y + 11, 210, y + 11, '#c9d2e3', 1) if k < 2 else '')
    return svg(220, 136, b)



def fig_q_box():
    """마무리 2: 직육면체 물체"""
    X, Y, w, h, dx, dy = 40, 52, 120, 60, 44, 30
    b = poly([(X, Y), (X + dx, Y - dy), (X + dx + w, Y - dy), (X + w, Y)], '#f2f4f8', INK, 1.3) + poly([(X + w, Y), (X + w + dx, Y - dy), (X + w + dx, Y - dy + h), (X + w, Y + h)], '#c6ccd8', INK, 1.3)
    b += rect(X, Y, w, h, '#dfe3eb', INK, 0, 1.3) + T(X + w / 2, Y + h / 2 + 5, '질량 1600 kg', 12.5, INK, weight=700)
    b += T(X + w / 2, Y + h + 17, '2 m', 12) + T(X - 8, Y + h / 2 + 4, '1 m', 12, INK, 'end') + T(X + w + dx / 2 + 14, Y + h - 6, '1 m', 12, INK, 'start')
    return svg(226, 136, b)


def fig_q_board():
    """마무리 5: 대기 정보 전광판"""
    b = line(60, 128, 60, 144, INK, 5) + line(190, 128, 190, 144, INK, 5) + rect(4, 4, 242, 124, '#2a3142', INK, 6, 1.5)
    b += T(125, 24, '현재 대기 정보', 12, '#ffffff', weight=700) + line(14, 33, 236, 33, '#6b7385', 1)
    for k, (n, v) in enumerate((('기온', '23 °C'), ('풍속', '3 m/s'), ('미세 먼지(PM10)', '45 μg/m³'))):
        b += T(16, 56 + 27 * k, n, 12, '#dfe4ee', 'start') + T(234, 56 + 27 * k, v, 14, '#ffd25e', 'end', 700)
    return svg(250, 146, b)
