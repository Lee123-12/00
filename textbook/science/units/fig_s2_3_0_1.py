"""통합과학2 Ⅲ-01 과학의 유용성과 미래 사회 문제 해결 그림. 색 약속: 단백질(항원) 주황, 핵산 파랑, 항체 보라, 검사선 붉은 분홍"""
import math
import random

from draw import BLUE, GRAY, INK, MUTED, T, Graph, arrow, circle, group, line, path, poly, rect, svg
from energy import panel, turbine
from geo import clip, waves
from icons import p10, person, phone, virus
from tech import AI, STEEL, STEEL_D, magnifier, monitor, pin, robot, syringe, tap
from units.fig_s2_2_1_1 import CARD_L, SKY
from units.fig_s2_2_1_3 import _row
from units.fig_s2_2_2_2 import _hut, _plant

PRO, NUC, ANT, MARK = '#dd8426', '#2f7fb8', '#7a57b8', '#d0356b'
PRO_L, NUC_L, ANT_L = '#fdf0df', '#e3f0fa', '#f1ebfa'
NAVY = '#27324f'


# ── 첫머리: 1854년 런던의 콜레라 지도 ─────────────────────
def _pump(x, y, s=1.0, c=BLUE):
    b = rect(-3.4, -13, 6.8, 16, c, INK, 1.5, 0.9) + path('M3,-7 H9 V-3', 'none', c, 2.8) + path('M-3,-10 L-10,-14 L-12,-4', 'none', INK, 1.7) + rect(-6, 2, 12, 3.4, INK, 'none', 1, 0)
    return group(b, x, y, s)


def fig_open():
    """숨진 사람의 집을 지도에 나타내 콜레라의 원인을 찾은 과정"""
    xs, ys = ((-6, 58), (72, 132), (146, 214), (228, 300), (314, 372), (386, 440)), ((-6, 30), (42, 74), (88, 118), (130, 160))
    px, py, g = 221, 81, random.Random(11)
    b = rect(0, 0, 424, 152, '#fdfcf8', 'none', 0, 0) + ''.join(rect(x0, y0, x1 - x0, y1 - y0, '#e9e1cd', '#cbbf9f', 1, 0.8) for x0, x1 in xs for y0, y1 in ys)
    for x0, x1 in xs:
        for y0, y1 in ys:
            edge = [(x, y) for x in range(x0 + 5, x1 - 3, 7) for y in (y0 + 5, y1 - 5)] + [(x, y) for y in range(y0 + 12, y1 - 10, 7) for x in (x0 + 5, x1 - 5)]
            for x, y in edge:
                if g.random() < 0.96 * math.exp(-(math.hypot(x - px, y - py) / 74) ** 2) + 0.03 and 4 < x < 420 and 4 < y < 148:
                    b += circle(x, y, 2.3, '#9c2b20', 'none', 0)
    b += circle(px, py, 15, '#ffffff', BLUE, 2) + _pump(px + 1, py + 4, 0.92) + _pump(379, 40, 0.7, '#8fa3c2') + _pump(65, 128, 0.7, '#8fa3c2')
    b += rect(296, 131, 124, 17, '#ffffff', CARD_L, 4, 1) + circle(306, 139.5, 2.6, '#9c2b20', 'none', 0) + T(313, 143.6, '숨진 사람이 살던 집', 11.2, INK, 'start')
    b = clip(0.7, 0.7, 422.6, 150.6, b, 8, CARD_L)
    for k, (t, u) in enumerate((('자료를 모은다', '숨진 사람의 집과 마신 물을 조사했다'), ('지도에 나타낸다', '점이 한 펌프의 둘레에 모여 있었다'), ('원인을 찾아 막는다', '펌프의 손잡이를 떼어 냈다'))):
        y = 0.7 + 53 * k
        b += rect(438, y, 241, 44.6, '#f5f8fd', CARD_L, 7, 1.2) + circle(455, y + 22, 9.5, NAVY, 'none', 0) + T(455, y + 26.3, str(k + 1), 12, '#ffffff', weight=700)
        b += T(472, y + 18.6, t, 12.6, INK, 'start', 700) + T(472, y + 35.4, u, 11.7, INK, 'start')
    return svg(680, 152, b)


# ── 1절 감염병의 진단 ─────────────────────────────────────
def _strand(cx, cy, r, c=NUC, w=2.6):
    """바이러스 속 핵산: 감긴 한 가닥과 염기를 나타낸 짧은 선"""
    pts = []
    for k in range(121):
        a, q = 4 * math.pi * k / 120, r * (0.2 + 0.8 * k / 120)
        pts.append((cx + q * math.cos(a), cy + q * math.sin(a)))
    b = '<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    for k in range(10, 120, 6):
        (x0, y0), (x1, y1) = pts[k - 1], pts[k + 1]
        d = math.hypot(x1 - x0, y1 - y0)
        nx, ny = (y1 - y0) / d, -(x1 - x0) / d
        b += line(pts[k][0], pts[k][1], pts[k][0] - 5 * nx, pts[k][1] - 5 * ny, c, 1.5)
    return b


def _capsid(cx, cy, r, plain=False):
    """바이러스의 단면: 겉의 단백질과 속의 핵산"""
    c, bg = ('#7d8797', '#ffffff') if plain else (PRO, PRO_L)
    b = ''
    for k in range(14):
        a = 2 * math.pi * k / 14
        u, v = math.cos(a), math.sin(a)
        b += line(cx + r * u, cy + r * v, cx + (r + 10) * u, cy + (r + 10) * v, c, 3) + circle(cx + (r + 12) * u, cy + (r + 12) * v, 4.6, c, 'none', 0)
    return b + circle(cx, cy, r, bg, c, 4.6) + _strand(cx, cy, r * 0.68, INK if plain else NUC)


def _kit(x, y, w=150, c=True, t=True, label=True, mark=MARK):
    """신속 항원 검사 키트. c, t = C선과 T선에 색이 나타났는지"""
    wx, ww = x + w * 0.44, w * 0.42
    b = rect(x, y, w, 32, '#f4f6fa', STEEL_D, 9, 1.4) + circle(x + w * 0.2, y + 16, 7.5, '#ffffff', STEEL_D, 1.3) + rect(round(wx, 1), y + 8, round(ww, 1), 16, '#ffffff', STEEL_D, 3, 1.1)
    for u, on, s in ((0.32, t, 'T'), (0.7, c, 'C')):
        q = wx + ww * u
        b += (rect(round(q - 1.8, 1), y + 9, 3.6, 14, mark, 'none', 0, 0) if on else '') + (T(q, y - 4, s, 11.5, INK, weight=700) if label else '')
    return b


def _dna(x, y, w=58, c=NUC, h=9):
    """DNA 조각: 두 가닥과 그 사이의 염기쌍. (x, y) = 왼쪽 위"""
    n = int(w // 9)
    return ''.join(line(x + 6 + (w - 12) * k / (n - 1), y, x + 6 + (w - 12) * k / (n - 1), y + h, '#9cc4e3', 1.8) for k in range(n)) + line(x, y, x + w, y, c, 2.4) + line(x, y + h, x + w, y + h, c, 2.4)


def fig_virus():
    """바이러스를 이루는 물질과 두 가지 진단 검사"""
    cx, cy = 340, 76
    b = _capsid(cx, cy, 44)
    b += line(262, 45, 298, 45, PRO, 1.3) + T(256, 49.5, '단백질', 13, '#a85c10', 'end', 700) + line(418, 45, 361, 64, NUC, 1.3) + T(424, 49.5, '핵산', 13, NUC, 'start', 700)
    b += arrow(236, 76, 206, 76, PRO, 2.6, 9) + arrow(444, 76, 474, 76, NUC, 2.6, 9)
    for x, t, u, c, bg in ((0.7, '신속 항원 검사', '단백질이 있는지 확인한다', PRO, PRO_L), (483.3, '유전자 증폭 검사', '핵산을 늘려서 확인한다', NUC, NUC_L)):
        b += rect(x, 20, 196, 112, bg, c, 9, 1.4) + T(x + 98, 41, t, 13.2, INK, weight=700) + T(x + 98, 121, u, 12, INK)
    b += _kit(30, 66, 138) + _dna(502, 74, 44) + arrow(554, 78.5, 580, 78.5, INK, 2, 8) + ''.join(_dna(592 + 42 * (k % 2), 54 + 16 * (k // 2), 34, h=7) for k in range(6))
    return svg(680, 150, b + T(cx, 148, '바이러스의 단면', 11.8, MUTED))


def _ab(x, y, s=1.0, rot=0, c=ANT, dot=False):
    """항체(Y 모양). (x, y) = 아래 끝. dot = 색 입자가 붙은 항체"""
    b = line(0, 0, 0, -9, c, 2.7) + line(0, -9, -6, -17, c, 2.7) + line(0, -9, 6, -17, c, 2.7)
    return group(b + (circle(0, 1, 4, MARK, 'none', 0) if dot else ''), x, y, s, rot)


def _ag(x, y, s=1.0):
    """바이러스의 단백질(항원)"""
    return group(poly([(0, -5.4), (5.4, 0), (0, 5.4), (-5.4, 0)], PRO, '#a85c10', 0.9), x, y, s)


def _strip(ox, title, body, on):
    """키트 속 종이 한 칸. on = T선과 C선에 색이 나타났는지"""
    b = rect(ox + 0.7, 22, 212.6, 92, '#f8fafd', CARD_L, 8, 1.2) + T(ox + 107, 13.6, title, 12.6, INK, weight=700)
    b += rect(ox + 8, 78, 198, 12, '#f0e9d8', '#c9b98d', 2, 0.9) + rect(ox + 8, 78, 34, 12, '#d9e6f5', '#9fb6d3', 2, 0.9)
    for u, s in ((146, 'T'), (184, 'C')):
        b += rect(ox + u - 4, 78, 8, 12, MARK if on else '#dcd3bd', 'none', 0, 0) + T(ox + u, 106, f'{s}선', 11.5, MARK if on else MUTED, weight=700)
    return b + group(body, ox, 0)


def fig_kit():
    """신속 항원 검사의 원리와 결과 읽기"""
    fixed = _ab(141, 78) + _ab(151, 78) + _ab(180, 78, c='#8a94a6') + _ab(190, 78, c='#8a94a6')
    drop = path('M25,28 C15,44 12,50 12,57 A13,13 0 0 0 38,57 C38,50 35,44 25,28Z', '#cfe6fb', '#5b8fc0', 1.2)
    b = _strip(0, '검체를 떨어뜨린다', drop + _ag(20, 56) + _ag(30, 60) + _ag(26, 47) + ''.join(_ab(x, 74, dot=True) for x in (62, 80, 98)) + fixed + T(72, 106, '색 입자가 붙은 항체', 11, ANT), False)
    move = ''.join(_ab(x, 66, 1, 90, dot=True) + _ag(x + 21, y) for x, y in ((62, 66),)) + _ab(84, 44, 1, 90, dot=True) + _ag(105, 44) + arrow(42, 32, 112, 32, BLUE, 2.2, 9)
    b += _strip(233.3, '단백질이 항체와 결합해 이동한다', move + _ab(34, 72, 1, 90, dot=True) + fixed, False)
    hold = _ab(141, 78) + _ab(151, 78) + _ag(146, 57) + _ab(146, 33, 1, 180, dot=True) + _ab(180, 78, c='#8a94a6') + _ab(190, 78, c='#8a94a6') + _ab(185, 38, 1, 180, dot=True)
    b += _strip(466.6, 'T선과 C선에 붙잡힌다', hold + T(66, 48, '색 입자가 모여', 11.6, INK) + T(66, 64, '선이 나타난다', 11.6, INK), True)
    for x, c, t, u, v in ((0, True, True, '양성: 두 줄', '바이러스의 단백질이 있다'), (233.3, True, False, '음성: C선만', '단백질을 찾지 못했다'), (466.6, False, False, '무효: C선이 없다', '다시 검사한다')):
        b += _kit(x + 4, 148, 96, c, t) + T(x + 110, 160, u, 12.4, INK, 'start', 700) + T(x + 110, 177, v, 11.2, INK, 'start')
    return svg(680, 184, b + line(0, 126, 680, 126, '#d6deea', 1, '4 4'))


def fig_pcr():
    """핵산을 한 번에 두 배씩 늘린다"""
    b = ''
    for k, (x, t) in enumerate(((0, '처음'), (112, '1회'), (224, '2회'), (336, '3회'))):
        n = 2 ** k
        b += T(x + 32, 14, t, 12.6, INK, weight=700) + ''.join(_dna(x, 82 - 8 * n + 16 * j + 3, 64, h=8) for j in range(n)) + T(x + 32, 166, f'{n}개', 12.6, NUC, weight=700)
        if k < 3:
            b += arrow(x + 72, 84, x + 104, 84, INK, 2, 8) + T(x + 88, 74, '2배', 11.8, INK, weight=700)
    b += rect(452, 8, 227, 156, NUC_L, NUC, 9, 1.3) + T(566, 31, '반복 횟수와 DNA 조각의 수', 12.6, INK, weight=700)
    for k, (n, u, v) in enumerate(((10, p10(3, 13), '약 1000배'), (20, p10(6, 13), '약 100만 배'), (30, p10(9, 13), '약 10억 배'))):
        y = 62 + 38 * k
        b += rect(466, y - 18, 58, 27, '#ffffff', NUC, 6, 1.1) + T(495, y, f'{n}회', 12.8, INK, weight=700) + arrow(531, y - 4.6, 556, y - 4.6, INK, 1.8, 8) + T(566, y, v, 13, NUC, 'start', 700) + T(670, y, f'({u})', 12.4, MUTED, 'end')
    return svg(680, 172, b)


# ── 2절 감염병의 추적과 예방 ──────────────────────────────
SEQ = (('가', 'AUGCCAUG'), ('나', 'AUGCUAUG'), ('다', 'AUGCUACG'), ('라', 'ACGCCAUG'))


def _bases(x, y, s, ref, w=27, h=22, plain=False, size=12.4):
    """염기 서열 한 줄. ref와 다른 곳은 색칠한다."""
    b = ''
    for k, (a, r) in enumerate(zip(s, ref)):
        hot = a != r and not plain
        b += rect(x + w * k, y, w, h, '#fbd9b5' if hot else '#ffffff', '#9fb0c9', 0, 1) + T(x + w * k + w / 2, y + h / 2 + 4.6, a, size, '#a85c10' if hot else INK, weight=700 if hot else 400)
    return b


def fig_seq():
    """바이러스의 염기 서열을 비교하여 전파 경로를 추정하기"""
    b = T(192, 13, '환자에게서 얻은 바이러스의 염기 서열 일부', 12.4, INK, weight=700) + T(356, 13, '달라진 곳', 12.4, INK, weight=700)
    for k, (n, s) in enumerate(SEQ):
        y, d = 24 + 33 * k, sum(p != q for p, q in zip(s, SEQ[0][1]))
        b += person(12, y + 23, 24, '#5b6578') + T(28, y + 15.6, f'환자 {n}', 12.2, INK, 'start', 700) + _bases(84, y, s, SEQ[0][1]) + T(356, y + 15.6, f'{d}곳' if d else '기준', 12.2, INK)
    b += rect(410, 0.7, 269.3, 152, '#f8fafd', CARD_L, 9, 1.2) + T(545, 20, '추정한 전파 경로', 12.6, INK, weight=700)
    P = {'가': (446, 82), '나': (546, 54), '다': (644, 54), '라': (546, 112)}
    for p, q in (('가', '나'), ('나', '다'), ('가', '라')):
        (x0, y0), (x1, y1) = P[p], P[q]
        d = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / d, (y1 - y0) / d
        b += arrow(x0 + 20 * ux, y0 + 20 * uy, x1 - 20 * ux, y1 - 20 * uy, BLUE, 2.4, 9)
    b += ''.join(circle(x, y, 17, '#ffffff', NAVY, 1.6) + T(x, y + 5, n, 13.4, INK, weight=700) for n, (x, y) in P.items())
    return svg(680, 154, b + T(545, 145, '바뀐 곳이 적은 것끼리 이어진다', 11.8, MUTED))


def _c_sewer(cx):
    b = rect(cx - 80, 30, 160, 40, '#b98d62', 'none', 0, 0) + rect(cx - 80, 28, 160, 4, '#8fbf6d', 'none', 0, 0) + ''.join(_hut(cx + u, 29, 0.62) for u in (-60, -34, -8))
    b += ''.join(line(cx + u, 32, cx + u, 48, '#6c7f98', 4.4) for u in (-60, -34, -8)) + path(f'M{cx - 80},49 H{cx + 80}', 'none', '#6c7f98', 12) + path(f'M{cx - 80},49 H{cx + 80}', 'none', '#a8c4dd', 7)
    b += ''.join(virus(cx + u, 49, 3.6) for u in (-52, -28, 0))
    return b + magnifier(cx + 40, 40, 17, virus(-5, -3, 7) + virus(6, 5, 5.4))


def _c_trace(cx):
    b = rect(cx - 80, 0, 160, 70, '#eef3e6', 'none', 0, 0) + ''.join(path(d, 'none', '#ffffff', 7) for d in (f'M{cx - 80},22 H{cx + 80}', f'M{cx - 80},54 H{cx + 80}', f'M{cx - 36},0 V70', f'M{cx + 14},0 V70', f'M{cx + 58},0 V70'))
    b += path(f'M{cx - 58},54 H{cx - 36} V22 H{cx + 14} V54 H{cx + 40}', 'none', BLUE, 2.4, '5 4')
    return b + pin(cx - 58, 55, 0.95, BLUE) + pin(cx - 10, 23, 0.95, BLUE) + pin(cx + 14, 47, 0.95, BLUE) + phone(cx + 54, 42, 26, 46, '#dcebfb') + circle(cx + 54, 39, 5, BLUE, '#ffffff', 1.4)


def _c_heat(cx):
    b = rect(0, 0, 84, 50, '#2c3f8f', 'none', 0, 0)
    for u, v, c in ((26, 24, '#e2562f'), (60, 23, '#f0a52f')):
        b += circle(u, v - 6, 8.4, c, 'none', 0) + path(f'M{u - 14},50 V{v + 14} Q{u - 14},{v + 5} {u - 4},{v + 5} H{u + 4} Q{u + 14},{v + 5} {u + 14},{v + 14} V50Z', c, 'none', 0)
    b += circle(26, 18, 4.4, '#fff3b8', 'none', 0) + rect(13, 5.4, 26, 26, 'none', '#ffffff', 0, 1.2)
    return monitor(cx - 16, 29, 84, 50, b, '#2c3f8f') + T(cx + 53, 27, '38.2', 12.4, '#c2392b', weight=700) + T(cx + 53, 42, '°C', 11.6, '#c2392b', weight=700)


def _c_ai(cx):
    b = path('M10,42 H78 M10,42 V6', 'none', GRAY, 1.2) + path('M12,40 C24,39 32,36 40,28', 'none', INK, 2.4) + path('M40,28 C50,17 60,12 76,10', 'none', MARK, 2.4, '4 3') + circle(40, 28, 3, INK, 'none', 0)
    return monitor(cx - 26, 29, 86, 50, b) + rect(cx + 32, 16, 30, 30, '#e6e8fb', AI, 5, 1.6) + T(cx + 47, 36, 'AI', 13, AI, weight=700) + ''.join(line(cx + 38 + 6 * k, y, cx + 38 + 6 * k, y + 5, AI, 1.6) for k in range(4) for y in (10, 47))


def fig_watch():
    """감염병의 유행을 살피고 추적하는 방법"""
    b = _row(((_c_sewer, SKY, '하수 감시', '하수에 섞인 바이러스의', '양을 매주 측정한다'), (_c_trace, SKY, '이동 경로 조사', '위치 정보로 감염된 사람이', '다녀간 곳을 찾는다'),
              (_c_heat, '#f2f5fa', '열화상 카메라', '적외선으로 열이 나는', '사람을 빠르게 찾는다'), (_c_ai, '#f2f5fa', '인공지능의 예측', '여러 자료를 분석하여', '확산 정도를 예측한다')), 0.6, 70)
    return svg(680, 122, b)


def fig_vaccine():
    """백신 개발에 걸린 시간"""
    b = rect(0.6, 0.6, 600, 24, '#dfe5ee', '#9fb0c9', 4, 1) + T(300, 17.4, '보통의 백신 개발: 10년 정도', 12.6, INK, weight=700)
    b += rect(0.6, 32, 55, 24, '#3b8f4c', '#2b6b38', 4, 1) + T(64, 48.6, '코로나19 백신: 약 11개월', 12.6, '#2b6b38', 'start', 700)
    b += poly([(0.6, 57), (55.6, 57), (679, 82), (0.6, 82)], '#eaf5ec') + rect(0.6, 82, 678.8, 68, '#f4faf5', '#8fc29b', 7, 1.2)
    X = lambda m: 26 + 52 * m
    b += line(X(0), 98, X(12), 98, '#3b8f4c', 3) + ''.join(line(X(m), 93, X(m), 103, '#3b8f4c', 1.4) for m in range(13))
    for m, t, u, an in ((0.32, '2020년 1월', '염기 서열 공개', 'start'), (2.5, '3월', '사람에게 첫 시험 접종', 'start'), (11.25, '12월', '접종 시작', 'middle')):
        x = X(m)
        q = x - 6 if an == 'start' else x
        b += circle(x, 98, 5.6, '#ffffff', '#2b6b38', 2.4) + T(q, 121, t, 12.2, '#2b6b38', an, 700) + T(q, 138, u, 12, INK, an)
    return svg(680, 151, b)


# ── 3절 미래 사회 문제와 과학 ─────────────────────────────
def fig_future():
    """미래 사회 문제를 보여 주는 자료"""
    b, base = '', 124
    for x, w, t in ((0.6, 192, '세계 인구'), (208.6, 214, '안전하게 관리되는 물'), (438.6, 240.8, '우리나라의 65세 이상 인구 비율')):
        b += rect(x, 0.6, w, 150, '#f8fafd', CARD_L, 8, 1.2) + T(x + w / 2, 20, t, 12.6, INK, weight=700)
    for x, v, y, dash in ((38, 82, '2024년', False), (108, 103, '2080년대', True)):
        h = 72 * v / 103
        b += rect(x, round(base - h, 1), 46, round(h, 1), '#dbe7f8' if dash else BLUE, BLUE, 0, 1.4, ' stroke-dasharray="5 3"' if dash else '') + T(x + 23, round(base - h - 6, 1), f'{v}억 명', 12.2, INK, weight=700) + T(x + 23, base + 17, y, 11.8, INK)
    b += line(20, base, 174, base, INK, 1.2)
    b += ''.join(person(249 + 44 * k, 96, 54, '#c2392b' if k == 3 else '#a9b6c8') for k in range(4)) + T(315.6, 118, '4명 가운데 1명이 쓰지 못한다', 12, INK, weight=700) + T(315.6, 136, '약 21억 명, 2024년', 11.8, INK)
    for k, (y, v) in enumerate((('2026년', 21.6), ('2036년', 30.9), ('2050년', 40.1))):
        x, h = 463 + 72 * k, 72 * v / 40.1
        b += rect(x, round(base - h, 1), 46, round(h, 1), '#f7dfc3' if k else PRO, PRO, 0, 1.4, ' stroke-dasharray="5 3"' if k else '') + T(x + 23, round(base - h - 6, 1), f'{v} %', 12.2, INK, weight=700) + T(x + 23, base + 17, y, 11.8, INK)
    return svg(680, 152, b + line(452, base, 666, base, INK, 1.2))


def _co2(x, y, s=12):
    return T(x, y, 'CO', s, INK, 'end', 700) + T(x + 0.5, y + 3.4, '2', s * 0.72, INK, 'start', 700)


def _t_climate(cx):
    b = rect(cx - 108, 48, 216, 20, '#bcdca2', 'none', 0, 0) + turbine(cx - 78, 60, 42, 12) + panel(cx - 56, 56, 44, 18, 4) + _plant(cx + 24, 57, 0.8)
    return b + path(f'M{cx + 48},44 H{cx + 66}', 'none', STEEL_D, 3) + rect(cx + 66, 32, 34, 26, STEEL, STEEL_D, 8, 1.3) + _co2(cx + 87, 49, 11.4)


def _t_water(cx):
    b = rect(cx - 108, 30, 70, 40, '#5fa3dc', 'none', 0, 0) + waves(cx - 108, cx - 38, 30, '#ffffff', 1.6) + rect(cx - 38, 52, 146, 18, '#d8c39a', 'none', 0, 0)
    b += path(f'M{cx - 52},46 H{cx - 22}', 'none', '#6c7f98', 6) + rect(cx - 22, 18, 56, 38, '#eef3fa', STEEL_D, 3, 1.4) + ''.join(line(cx - 12 + 9 * k, 24, cx - 12 + 9 * k, 50, NUC, 2.4) for k in range(5))
    return b + path(f'M{cx + 34},36 H{cx + 52}', 'none', '#6c7f98', 5) + tap(cx + 86, 38, 0.94, 2) + T(cx - 74, 57, '바닷물', 11.6, '#ffffff', weight=700)


def _t_food(cx):
    b = ''
    for k in range(2):
        y = 32 + 32 * k
        b += rect(cx - 86, y - 25, 128, 4, '#b06fd0', 'none', 2, 0) + rect(cx - 86, y - 21, 128, 18, '#f6eafb', 'none', 0, 0)
        for j in range(7):
            x = cx - 77 + 18.3 * j
            b += path(f'M{x},{y - 2} C{x - 11},{y - 5} {x - 9},{y - 14} {x - 3},{y - 11} C{x - 3},{y - 18} {x + 3},{y - 18} {x + 3},{y - 11} C{x + 9},{y - 14} {x + 11},{y - 5} {x},{y - 2}Z', '#6dbb58', '#3f7f35', 0.9)
        b += rect(cx - 90, y - 2, 136, 5, '#ffffff', STEEL_D, 2, 1)
    return b + phone(cx + 76, 34, 30, 52, '#eef7ee') + T(cx + 76, 31, '24 °C', 10.6, INK, weight=700) + T(cx + 76, 45, '60 %', 10.6, NUC, weight=700)


def _t_reuse(cx):
    b = ''.join(phone(cx - 82 + 25 * k, 36 + 4 * (k % 2), 20, 38, '#9aa6b8') for k in range(3)) + arrow(cx - 14, 36, cx + 18, 36, '#3b8f4c', 3.4, 11)
    for u, v, c, d in ((48, 50, '#f2c14b', '#a87d14'), (80, 50, '#d98b57', '#8f4f22'), (64, 32, '#d5dce6', '#7d8797')):
        b += poly([(cx + u - 15, v), (cx + u - 11, v - 13), (cx + u + 11, v - 13), (cx + u + 15, v)], c, d, 1.2)
    return b + T(cx + 64, 63, '금, 구리, 은', 11, INK)


def _t_virus(cx):
    return virus(cx - 74, 34, 23) + _kit(cx - 40, 20, 78, label=False) + syringe(cx + 78, 36, 0.98, -22, '#8fd0a8')


def _t_care(cx):
    b = robot(cx + 22, 66, 0.92) + person(cx - 34, 64, 50, '#5b6578') + path(f'M{cx - 22},42 V64', 'none', '#8a5a30', 2.4)
    doc = rect(0, 0, 46, 32, '#e4f3ee', 'none', 0, 0) + circle(23, 11.5, 6, '#f3cfb0', '#8a5a30', 0.9) + path('M11,32 V27 Q11,19.5 19,19.5 H27 Q35,19.5 35,27 V32Z', '#ffffff', STEEL_D, 1) + line(23, 23, 23, 30, '#d2453b', 1.8) + line(19.5, 26.5, 26.5, 26.5, '#d2453b', 1.8)
    return b + monitor(cx + 77, 28, 46, 32, doc) + path(f'M{cx - 100},34 H{cx - 88} L{cx - 83},22 L{cx - 76},46 L{cx - 71},34 H{cx - 60}', 'none', '#d2453b', 2)


def fig_tech():
    """미래 사회 문제와 이를 해결하는 과학 기술"""
    A = ((_t_climate, SKY, '기후 변화', '신재생 에너지, 이산화 탄소 포집'), (_t_water, SKY, '물 부족', '바닷물을 민물로 바꾸는 기술'), (_t_food, '#f7f8fb', '식량 부족', '환경을 조절하는 스마트팜'))
    B = ((_t_reuse, '#f7f8fb', '자원 부족', '다 쓴 제품에서 금속을 다시 얻기'), (_t_virus, '#f7f8fb', '새로운 감염병', '진단 키트, 백신, 치료제'), (_t_care, '#f7f8fb', '초고령 사회', '돌봄 로봇, 원격 진료'))
    return svg(680, 224, _row(A, 0.6, 68, 214, 19) + _row(B, 116, 68, 214, 19))


# ── 예제 ──────────────────────────────────────────────────
def fig_ex_kit():
    """세 사람의 신속 항원 검사 결과"""
    b = ''
    for k, (n, c, t) in enumerate((('(가)', True, True), ('(나)', True, False), ('(다)', False, True))):
        b += T(2, 37 + 52 * k, n, 13, INK, 'start', 700) + _kit(40, 16 + 52 * k, 200, c, t)
    return svg(278, 156, b)


def _table(rows, x=56, w=26, h=26, gap=9, plain=True):
    """환자와 염기 서열을 나란히 쓴 표"""
    b = ''
    for k, (n, s) in enumerate(rows):
        y = 1 + (h + gap) * k
        b += T(0, y + h / 2 + 4.6, f'환자 {n}', 12.4, INK, 'start', 700) + _bases(x, y, s, rows[0][1], w, h, plain, 12.8)
    return b


EX_SEQ = (('A', 'GCAUUCGA'), ('B', 'GCAUUCAA'), ('C', 'GUAUUCAA'), ('D', 'GUAUUCAU'))
Q_SEQ = (('P', 'ACGUACGU'), ('Q', 'ACGUACAU'), ('R', 'AUGUACAU'), ('S', 'ACGGACGU'))


def fig_ex_seq():
    """예제: 네 환자에게서 얻은 바이러스의 염기 서열"""
    return svg(278, 134, _table(EX_SEQ))


# ── 마무리 문제 ───────────────────────────────────────────
def fig_q_virus():
    """바이러스의 단면"""
    b = _capsid(128, 72, 46, True) + line(181, 40, 212, 28, INK, 1.1) + T(222, 33, '㉠', 14.5, INK) + line(146, 80, 212, 92, INK, 1.1) + T(222, 97, '㉡', 14.5, INK)
    return svg(278, 146, b)


def fig_q_pcr():
    """반복 횟수에 따른 DNA 조각의 수"""
    g = Graph(278, 178, (0, 6), (0, 74), '반복 횟수(회)', 'DNA 조각의 수(개)', 0, 0, 34, 14, 24, 36)
    g.xdrop = 31
    a, c = [(k, 8 * 2 ** k) for k in range(4)], [(k, 2 * 2 ** k) for k in range(6)]
    g.plot(a, INK, 2).plot(c, INK, 2, '5 4').plot([(0, 64), (5.8, 64)], GRAY, 1.2, '3 3')
    for k in range(1, 6):
        g.xtick(k)
    g.ytick(8).ytick(64)
    b = g.render() + ''.join(circle(g.X(x), g.Y(y), 3.2, INK, 'none', 0) for x, y in a) + ''.join(circle(g.X(x), g.Y(y), 3.2, '#ffffff', INK, 1.4) for x, y in c)
    return svg(278, 178, b + T(g.X(1.55), g.Y(33), '(가)', 12.4, INK, 'end', 700) + T(g.X(4.3), g.Y(31), '(나)', 12.4, INK, 'start', 700) + T(g.X(0.25), g.Y(67.5), '검출할 수 있는 양', 11, MUTED, 'start'))


def fig_q_sewer():
    """하수 속 바이러스의 양과 환자 수"""
    g = Graph(278, 176, (0, 12.6), (0, 112), '시간(주)', '상댓값', 0, 0, 22, 12, 22, 36)
    g.xdrop = 31
    f = lambda m: [(k / 4, 8 + 90 * math.exp(-((k / 4 - m) / 2.1) ** 2)) for k in range(0, 49)]
    g.plot(f(5), INK, 2.2).plot(f(7), INK, 2, '5 4')
    for k in (3, 5, 7, 9, 11):
        g.xtick(k)
    b = g.render() + T(g.X(3.4), g.Y(76), '하수 속', 11.6, INK, 'end', 700) + T(g.X(3.4), g.Y(64), '바이러스', 11.6, INK, 'end', 700) + T(g.X(8.9), g.Y(68), '환자 수', 11.6, INK, 'start', 700)
    return svg(278, 176, b)


def fig_q_seq():
    """네 환자에게서 얻은 바이러스의 염기 서열"""
    return svg(278, 134, _table(Q_SEQ))
