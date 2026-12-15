"""Ⅲ-4 화학 평형의 이동: 그림

색 약속(Ⅲ-1~Ⅲ-3과 같다): 정반응 = 초록, 역반응 = 보라, 반응물 농도 = 파랑, 생성물 농도 = 주황.
조건을 바꾼 순간은 회색 점선과 ↓ 표시로 나타낸다. 이산화 질소의 적갈색은 진하기로 [NO2]를 나타낸다.
물중탕은 얼음물 연파랑, 뜨거운 물 연분홍. 하버·보슈 공정의 수득률 그래프는 경향만 나타낸다(눈금 값 없음).
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u3_1 import (FWD, REV, REACT, PROD, GLASS, EQ_BG, NO2_GAS, eqline, ease, curve, tt,
                            no2, n2o4, _testtube, _dropper, _flask)
from units.fig_u3_2 import br
from units.fig_u3_3 import KLINE, Q, K

COLD_W, HOT_W = '#dcecfb', '#fde2dc'      # 얼음물, 뜨거운 물
SCN_L, SCN_D = '#e9a3a3', '#b3242f'       # 싸이오사이안산 철(Ⅲ) 이온의 붉은색 (연함, 진함)


def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 10, 148, 56, '#fff', color, 9, 2)
                + T(x + 74, 34, title, 12.5, color, weight=700) + T(x + 74, 53, subt, 10, MUTED))
    b = node_(2, '① 평형 상태', Q() + ' = ' + K() + ', 농도 일정', BLUE)
    b += node_(168, '② 조건 변화', '농도, 압력, 온도', ORANGE)
    b += node_(334, '③ 평형 이동', '변화를 줄이는 쪽으로', GREEN)
    b += node_(500, '④ 새로운 평형', '다시 ' + Q() + ' = ' + K(), PURPLE)
    for x in (150, 316, 482):
        b += arrow(x + 1, 38, x + 17, 38, MUTED, 1.6, 6)
    b += line(4, 76, 646, 76, INK, 1.2)
    b += T(325, 93, '평형 상태의 반응은 바뀐 조건의 효과를 줄이는 쪽으로 이동하여 새로운 평형 상태에 이른다 (르샤틀리에 원리)',
           10.5, INK, weight=700)
    return svg(650, 100, b)


# ── 1. 평형 이동과 르샤틀리에 원리 ────────────────────────
def fig_causes():
    """평형이 이동하는 까닭: 농도·압력은 Q를, 온도는 K를 바꾼다. 촉매는 둘 다 바꾸지 않는다."""
    rows = (('농도·압력 변화', [Q() + '가 변한다', K() + '는 그대로'], Q() + ' ≠ ' + K() + ' → 반응 진행', '새 평형: ' + Q() + ' = ' + K()),
            ('온도 변화', [K() + '가 변한다', Q() + '는 그대로'], Q() + ' ≠ 새 ' + K() + ' → 반응 진행', '새 평형: ' + Q() + ' = 새 ' + K()),
            ('촉매', [Q() + '와 ' + K() + ' 모두', '그대로'], '평형이 이동하지 않는다', ''))
    b = ''
    xs, bw, bh = (122, 252, 382, 512), 118, 40
    for k, (lab, ch_, mid, end) in enumerate(rows):
        y = 6 + k * 54
        cy = y + bh / 2
        b += T(6, cy + 4, lab, 11.5, INK, 'start', 700)
        b += rect(xs[0], y, bw, bh, '#f5f6f9', GRAY, 7, 1.2)
        b += T(xs[0] + bw / 2, cy + 4, '평형: ' + Q() + ' = ' + K(), 11, INK)
        b += rect(xs[1], y, bw, bh, '#fff7ee', ORANGE, 7, 1.4)
        b += T(xs[1] + bw / 2, cy - 3, ch_[0], 10.5, INK, weight=700) + T(xs[1] + bw / 2, cy + 12, ch_[1], 10.5, MUTED)
        last = 2 if end else 2
        col = INK if end else MUTED
        b += rect(xs[2], y, bw if end else bw * 2 + 12, bh, '#fff', GRAY if end else '#c9ced8', 7, 1.2)
        b += T(xs[2] + (bw / 2 if end else bw + 6), cy + 4, mid, 10.5, col, weight=700 if end else 400)
        if end:
            b += rect(xs[3], y, bw, bh, '#f5f6f9', GRAY, 7, 1.2)
            b += T(xs[3] + bw / 2, cy + 4, end, 10.5, INK, weight=700)
        for j in range(last + (1 if end else 0)):
            b += arrow(xs[j] + bw + 1, cy, xs[j + 1] - 1, cy, MUTED, 1.4, 5)
    return svg(640, 160, b)


# ── 2. 농도 변화 ─────────────────────────────────────────
# A(g) + B(g) ⇌ 2C(g), K = 9: 평형 [A] = [B] = 0.4, [C] = 1.2 → t1에 A를 넣어 [A] = 0.8 → 새 평형 약 0.705, 0.305, 1.39
_T1, _TE = 3.0, 7.6
_X = (15.6 - math.sqrt(15.6 ** 2 - 4 * 5 * 1.44)) / 10      # 새 평형까지 반응한 양


def _e(t):
    return ease(t - _T1, _TE - _T1) if t > _T1 else 0.0


def _ca(t):
    return 0.4 if t < _T1 else 0.8 - _X * _e(t)


def _cb(t):
    return 0.4 - _X * _e(t)


def _cc(t):
    return 1.2 + 2 * _X * _e(t)


def _bands(g, label2='새 평형 상태'):
    for a, z, lab in ((0, _T1, '평형 상태'), (_TE, 10, label2)):
        g.back.append(rect(round(g.X(a), 1), round(g.Y(g.y1), 1), round(g.X(z) - g.X(a), 1), round(g.Y(0) - g.Y(g.y1), 1), EQ_BG, 'none', 0, 0))
        g.front.append(T((g.X(a) + g.X(z)) / 2, g.Y(g.y1) + 14, lab, 10, MUTED, weight=700))
    g.back.append(line(g.X(_T1), g.Y(0), g.X(_T1), g.Y(g.y1), GRAY, 1.1, '4 3'))
    g.back.append(line(g.X(_TE), g.Y(0), g.X(_TE), g.Y(g.y1), GRAY, 1.1, '4 3'))
    return g


def fig_conc_shift():
    """반응물 A를 더 넣을 때 농도와 반응 속도의 변화"""
    w, h = 316, 196
    g = Graph(w, h, (0, 10), (0, 1.62), '시간', '농도(M)', ox=0, L=34, R=40, Tm=24, B=26)
    _bands(g)
    g.plot([(0, 0.4), (_T1, 0.4)], REACT).plot([(_T1, 0.8)] + curve(_ca, _T1 + 1e-6, 10, 60)[1:], REACT)
    g.back.append(line(g.X(_T1), g.Y(0.4), g.X(_T1), g.Y(0.8), REACT, 1.6, '3 2'))
    g.plot(curve(_cb, 0, 10, 100), REACT, 2.2, '6 4')
    g.plot(curve(_cc, 0, 10, 100), PROD)
    g.note(10.3, _ca(10) - 0.04, '[A]', 10.5, REACT, 'start', 700)
    g.note(10.3, _cb(10) - 0.06, '[B]', 10.5, REACT, 'start', 700)
    g.note(10.3, _cc(10) - 0.04, '[C]', 10.5, PROD, 'start', 700)
    g.note(1.5, 0.47, '[A] = [B]', 10, REACT, 'middle', 700)
    g.xtick(_T1, tt('1'))
    g.note(_T1 - 0.2, 0.66, 'A 넣음', 10, INK, 'end', 700)
    b = g.render() + T(w / 2, h + 14, '(가) 농도의 변화', 11.5, INK, weight=700)

    ox = 324
    g = Graph(w, h, (0, 10), (0, 0.4), '시간', '반응 속도', ox=ox, oy=0, L=34, R=40, Tm=24, B=26)
    _bands(g)
    vf = [(t, _ca(t) * _cb(t)) for t, _ in curve(lambda t: 0, _T1 + 1e-6, 10, 80)]
    vr = curve(lambda t: _cc(t) ** 2 / 9, 0, 10, 100)
    g.plot([(0, 0.16), (_T1, 0.16)], FWD).plot([(_T1, 0.32)] + vf[1:], FWD)
    g.back.append(line(g.X(_T1), g.Y(0.16), g.X(_T1), g.Y(0.32), FWD, 1.6, '3 2'))
    g.plot(vr, REV, 2.6, '7 5')
    g.note(_T1 + 0.3, 0.335, '정반응 속도', 10.5, FWD, 'start', 700)
    g.note(_T1 + 1.2, 0.12, '역반응 속도', 10.5, REV, 'start', 700)
    g.xtick(_T1, tt('1'))
    b += g.render() + T(ox + w / 2, h + 14, '(나) 반응 속도의 변화', 11.5, INK, weight=700)
    return svg(640, 216, b)


def fig_scn():
    """탐구 결과: 반응물을 더 넣은 B, C는 A보다 붉은색이 진하다"""
    b = ''
    for k, (lab, col, add) in enumerate((('A', SCN_L, '그대로'), ('B', SCN_D, chs('FeCl3', 10) + ' 수용액'), ('C', SCN_D, 'KSCN 수용액'))):
        x = 50 + k * 100
        tb, ys = _testtube(x, 62, 96, 30, col, 0.62)
        b += tb
        if k:
            b += _dropper(x, 54, 0.8)
            b += T(x, 14, add, 10, INK, weight=700)
            b += T(x + 22, 34, '3방울', 10, MUTED, 'start')
        else:
            b += T(x, 14, '아무것도', 10, MUTED) + T(x, 28, '넣지 않음', 10, MUTED)
        b += T(x, 176, lab, 12, INK, weight=700)
        b += T(x, 192, '연한 붉은색' if k == 0 else '진한 붉은색', 10.5, INK if k else MUTED)
    return svg(300, 200, b)


# ── 3. 압력 변화 ─────────────────────────────────────────
_SL = [(c, r) for r in range(4) for c in range(4)]


def _cyl(cx, yb, gas_h, n_no2, n_n2o4, op, wall=150, w=122):
    """피스톤이 달린 실린더. 기체 칸의 높이 = gas_h, 적갈색 진하기 = op"""
    top = yb - gas_h
    b = rect(cx - w / 2, top, w, gas_h, NO2_GAS, 'none', 0, 0, f' fill-opacity="{op:.2f}"')
    b += f'<path d="M{cx - w / 2},{yb - wall} V{yb} H{cx + w / 2} V{yb - wall}" fill="none" stroke="{GLASS}" stroke-width="1.8"/>'
    b += rect(cx - w / 2 + 1.5, top - 9, w - 3, 9, '#9aa3b5', '#6b7385', 1.5, 1)
    b += rect(cx - 4, yb - wall - 14, 8, top - 9 - (yb - wall - 14), '#c3c9d4', '#6b7385', 1, 0.9)
    b += rect(cx - 22, yb - wall - 20, 44, 7, '#9aa3b5', '#6b7385', 2, 1)
    seq = ['n'] * n_no2 + ['d'] * n_n2o4
    order = [0, 5, 10, 15, 2, 7, 8, 13, 1, 4, 11, 14, 3, 6, 9, 12]
    rows = 4
    for k, kind in enumerate(seq):
        c, r = _SL[order[k]]
        x = cx - w / 2 + w * (c + 0.5) / 4
        y = top + gas_h * (r + 0.5) / rows
        b += no2(x, y, 0.82) if kind == 'n' else n2o4(x, y, 0.72)
    return b


def fig_syringe():
    """부피를 1/2로 줄일 때 2NO2 ⇌ N2O4의 평형 이동 (분자 모형 1개 = 0.05 mol)"""
    s = 12
    b = eqline(250, 14, '2' + eq_t('NO2', 'g', s), eq_t('N2O4', 'g', s), s)
    b += T(360, 14, '온도 ' + I('T') + ', ' + K() + ' = 5', 11.5, MUTED, 'start', 700)
    yb = 196
    panels = ((92, 140, 8, 8, 0.24, '(가) 처음 평형 상태 (2 L)', br('NO2', 10.5) + ' = 0.2 M, ' + br('N2O4', 10.5) + ' = 0.2 M', Q() + ' = ' + K() + ' = 5', INK),
              (320, 70, 8, 8, 0.48, '(나) 부피를 1 L로 줄인 직후', br('NO2', 10.5) + ' = 0.4 M, ' + br('N2O4', 10.5) + ' = 0.4 M', Q() + ' = 2.5 < ' + K() + ' → 정반응 쪽', FWD),
              (548, 70, 6, 9, 0.36, '(다) 새로운 평형 상태 (1 L)', br('NO2', 10.5) + ' = 0.3 M, ' + br('N2O4', 10.5) + ' = 0.45 M', Q() + ' = ' + K() + ' = 5', INK))
    for cx, gh, nn, nd, op, t1, t2, t3, c3 in panels:
        b += _cyl(cx, yb, gh, nn, nd, op)
        b += T(cx, yb + 18, t1, 11, INK, weight=700)
        b += T(cx, yb + 34, t2, 10.5, INK)
        b += T(cx, yb + 50, t3, 10.5, c3, weight=700)
    b += arrow(160, 120, 252, 120, GRAY, 1.8, 8) + T(206, 110, '피스톤을 눌러', 10, MUTED) + T(206, 140, '부피를 1/2로', 10, MUTED)
    b += arrow(388, 120, 480, 120, FWD, 2.2, 9) + T(434, 110, '평형 이동', 10.5, FWD, weight=700)
    b += T(434, 140, chs('NO2', 10) + ' 감소, ' + chs('N2O4', 10) + ' 증가', 10, MUTED)
    ly = yb + 74
    b += no2(176, ly - 4) + T(190, ly, chs('NO2', 10.5) + '(적갈색)', 10.5, INK, 'start')
    b += n2o4(286, ly - 4) + T(302, ly, chs('N2O4', 10.5) + '(무색)', 10.5, INK, 'start')
    b += T(372, ly, '분자 모형 1개 = 0.05 mol', 10.5, MUTED, 'start')
    return svg(640, ly + 8, b)


def fig_press_graph():
    """부피를 1/2로 줄일 때 농도의 변화"""
    t1, te = 3.0, 7.0

    def e(t):
        return ease(t - t1, te - t1) if t > t1 else 0.0
    g = Graph(330, 214, (0, 10), (0, 0.56), '시간', '농도(M)', L=36, R=50, Tm=24, B=26)
    for a, z, lab in ((0, t1, '평형 상태'), (te, 10, '새 평형 상태')):
        g.back.append(rect(round(g.X(a), 1), round(g.Y(0.56), 1), round(g.X(z) - g.X(a), 1), round(g.Y(0) - g.Y(0.56), 1), EQ_BG, 'none', 0, 0))
        g.front.append(T((g.X(a) + g.X(z)) / 2, g.Y(0.56) + 14, lab, 10, MUTED, weight=700))
    g.back.append(line(g.X(te), g.Y(0), g.X(te), g.Y(0.56), GRAY, 1.1, '4 3'))
    g.plot([(0, 0.2), (t1, 0.2)], REACT).plot([(t1, 0.4)] + [(t, 0.4 - 0.1 * e(t)) for t, _ in curve(lambda t: 0, t1 + 1e-6, 10, 60)][1:], REACT)
    g.plot([(0, 0.2), (t1, 0.2)], PROD, 2.2, '6 4').plot([(t1, 0.4)] + [(t, 0.4 + 0.05 * e(t)) for t, _ in curve(lambda t: 0, t1 + 1e-6, 10, 60)][1:], PROD)
    g.back.append(line(g.X(t1), g.Y(0.2), g.X(t1), g.Y(0.4), GRAY, 1.4, '3 2'))
    for v in (0.2, 0.3, 0.45):
        g.ytick(v, f'{v:g}')
    g.ytick(0.4, '0.4')
    g.note(10.25, 0.285, br('NO2', 10.5), 10.5, REACT, 'start', 700)
    g.note(10.25, 0.44, br('N2O4', 10.5), 10.5, PROD, 'start', 700)
    g.note(1.5, 0.23, '두 농도 0.2', 10, MUTED, 'middle', 700)
    g.xtick(t1, tt('1'))
    g.note(t1 + 0.2, 0.08, '부피를 1/2로', 10, INK, 'start', 700)
    return svg(330, 216, g.render())


# ── 4. 온도 변화 ─────────────────────────────────────────
def _flask_w(cx, cy, r, op):
    """Ⅲ-1의 마개 막은 플라스크에 흰 바탕을 깐 것 (물중탕 색이 비치지 않게)"""
    nw = r * 0.3
    ny = cy - math.sqrt(r * r - nw * nw)
    top = cy - r - 28
    path = f'M{cx - nw:.1f},{top:.1f} V{ny:.1f} A{r},{r} 0 1 0 {cx + nw:.1f},{ny:.1f} V{top:.1f} Z'
    return f'<path d="{path}" fill="#ffffff"/>' + _flask(cx, cy, r, op)


def _bath(cx, top, w, h, water):
    return (rect(cx - w / 2, top, w, h, water, 'none', 0, 0)
            + f'<path d="M{cx - w / 2},{top - 18} V{top + h} H{cx + w / 2} V{top - 18}" fill="none" stroke="{GLASS}" stroke-width="1.6"/>')


def fig_temp_tubes():
    """밀폐된 플라스크 속 2NO2 ⇌ N2O4 (정반응은 발열 반응)를 온도가 다른 물에 넣었을 때"""
    s = 12
    b = eqline(250, 14, '2' + eq_t('NO2', 'g', s) + ' (적갈색)', eq_t('N2O4', 'g', s) + ' (무색)', s)
    b += T(424, 14, '정반응은 발열 반응', 11.5, MUTED, 'start', 700)
    cy, r = 112, 38
    panels = ((110, COLD_W, 0.14, '얼음물 (약 0 °C)', '색이 옅어진다', '정반응(발열) 쪽으로 이동', FWD),
              (320, None, 0.42, '실온 (약 25 °C)', '처음 평형 상태', '', INK),
              (530, HOT_W, 0.78, '뜨거운 물 (약 80 °C)', '색이 진해진다', '역반응(흡열) 쪽으로 이동', REV))
    for cx, water, op, t1, t2, t3, col in panels:
        if water:
            b += _bath(cx, cy - 12, 150, 72, water)
        b += _flask_w(cx, cy, r, op)
        if water == COLD_W:
            for dx, dy in ((-58, 2), (50, 10), (-44, 34), (56, 40)):
                b += rect(cx + dx - 7, cy + dy - 7, 14, 14, '#f4faff', '#9cc3e6', 3, 1)
        if water == HOT_W:
            for dx in (-56, 56):
                b += f'<path d="M{cx + dx},{cy - 16} q6,-8 0,-16 q-6,-8 0,-16" fill="none" stroke="#e39a8c" stroke-width="1.6"/>'
        b += T(cx, cy + 82, t1, 11, INK, weight=700)
        b += T(cx, cy + 98, t2, 10.5, INK)
        if t3:
            b += T(cx, cy + 114, t3, 10.5, col, weight=700)
    return svg(640, cy + 122, b)


def fig_k_temp():
    """온도에 따른 평형 상수 (경향)"""
    b = ''
    for k, (title, f_) in enumerate((('(가) 정반응이 흡열 반응', lambda t: 0.12 + 0.75 * (t / 10) ** 1.6),
                                     ('(나) 정반응이 발열 반응', lambda t: 0.9 - 0.78 * (1 - (1 - t / 10) ** 1.8)))):
        ox = k * 166
        g = Graph(160, 150, (0, 10), (0, 1.05), '온도', '평형 상수', ox=ox, L=18, R=10, Tm=22, B=22)
        g.plot(curve(f_, 0.3, 9.6, 60), INK, 2.4)
        b += g.render() + T(ox + 82, 168, title, 10.5, INK, weight=700)
        b += T(ox + 92, 186, '온도가 높을수록 ' + K() + (' 증가' if k == 0 else ' 감소'), 10.5, MUTED)
    return svg(330, 194, b)


def fig_catalyst():
    """촉매가 있을 때와 없을 때 생성물의 농도"""
    g = Graph(330, 190, (0, 10), (0, 1.1), '시간', '생성물의 농도', L=30, R=16, Tm=24, B=26)
    g.back.append(line(g.X(0), g.Y(0.8), g.X(10), g.Y(0.8), KLINE, 1.1, '6 4'))
    g.plot(curve(lambda t: 0.8 * ease(t, 7.5)), GRAY, 2.4, '7 5')
    g.plot(curve(lambda t: 0.8 * ease(t, 2.6)), PROD)
    g.note(2.9, 0.92, '촉매가 있을 때', 10.5, PROD, 'start', 700)
    g.note(5.0, 0.42, '촉매가 없을 때', 10.5, MUTED, 'start', 700)
    g.note(8.6, 0.6, '평형 농도는 같다', 10, INK, 'middle', 700)
    for t in (2.6, 7.5):
        g.back.append(line(g.X(t), g.Y(0), g.X(t), g.Y(0.8), GRAY, 1, '4 3'))
    g.xtick(2.6, '빨리 도달')
    g.xtick(7.5, '늦게 도달')
    return svg(330, 194, g.render())


# ── 5. 생활과 산업 속 평형 이동 ────────────────────────────
def fig_haber():
    """하버·보슈 공정의 흐름"""
    b = ''
    boxes = ((8, '원료', chs('N2', 11) + ', ' + chs('H2', 11), '#f5f6f9', GRAY),
             (136, '압축기', '약 200기압', '#fff7ee', ORANGE),
             (264, '반응탑', '철 촉매, 약 450 °C', '#fff7ee', ORANGE),
             (392, '냉각기', chs('NH3', 11) + '만 액체로', '#eef4fb', BLUE),
             (520, '생성물', '액체 ' + chs('NH3', 11), '#fff3e6', PROD))
    bw, y, bh = 112, 50, 52
    b += f'<path d="M448,{y} V30 H320 V{y - 9}" fill="none" stroke="{GRAY}" stroke-width="1.5" stroke-dasharray="5 3"/>'
    b += poly([(320, y - 1), (315.5, y - 10), (324.5, y - 10)], GRAY)
    b += T(384, 22, '반응하지 않은 ' + chs('N2', 10.5) + ', ' + chs('H2', 10.5) + '는 반응탑으로 다시 보낸다', 10.5, INK, weight=700)
    for x, t1, t2, fill, edge in boxes:
        b += rect(x, y, bw, bh, fill, edge, 8, 1.6)
        b += T(x + bw / 2, y + 22, t1, 12, edge if edge != GRAY else INK, weight=700) + T(x + bw / 2, y + 40, t2, 10.5, INK)
    for x, _, _, _, _ in boxes[:-1]:
        b += arrow(x + bw + 1, y + bh / 2, x + 128 - 1, y + bh / 2, INK, 1.6, 7)
    notes = ((192, ['압력을 높이면 기체 분자 수가', '적은 ' + chs('NH3', 10) + ' 쪽으로 이동']),
             (320, ['촉매: 평형에 빨리 도달', '온도: 반응 속도와', chs('NH3', 10) + ' 비율의 타협']),
             (448, [chs('NH3', 10) + '를 빼내면', '정반응 쪽으로 이동']))
    for cx, lines in notes:
        for j, t in enumerate(lines):
            b += T(cx, y + bh + 18 + j * 15, t, 10, MUTED)
    return svg(640, y + bh + 56, b)


def fig_yield():
    """온도와 압력에 따른 평형 상태의 NH3 비율 (경향)"""
    g = Graph(330, 200, (0, 10), (0, 1.0), '압력', chs('NH3', 11) + '의 비율', L=22, R=56, Tm=24, B=26)
    for k, (temp, a) in enumerate((('300 °C', 0.82), ('400 °C', 0.58), ('500 °C', 0.36))):
        col = ['#2b3a55', '#5d6b86', '#98a3b8'][k]
        f_ = (lambda a_: (lambda p: a_ * (1 - math.exp(-p / 3.2))))(a)
        g.plot(curve(f_, 0.2, 9.8, 60), col, 2.4)
        g.note(10.1, f_(9.8) - 0.02, temp, 10.5, col, 'start', 700)
    g.back.append(line(g.X(4.0), g.Y(0), g.X(4.0), g.Y(0.95), GRAY, 1.1, '4 3'))
    g.note(4.15, 0.93, '실제 공정 (약 200기압)', 10, INK, 'start', 700)
    return svg(330, 202, g.render())


def fig_blood():
    """폐와 온몸의 조직에서 헤모글로빈과 산소의 평형"""
    b = ''
    s = 11.5
    left = eq_t('Hb', '', s) + ' + ' + eq_t('O2', '', s)
    b += eqline(300, 14, left, eq_t('HbO2', '', s), s) + T(396, 14, '(헤모글로빈과 산소, 간단히 나타낸 식)', 10.5, MUTED, 'start')
    for x, fill, edge, title, c1, c2, c3, col in ((10, '#fde8ea', '#d58b95', '폐', chs('O2', 11) + ' 농도가 크다', '정반응 쪽으로 이동', '헤모글로빈이 산소와 결합', FWD),
                                                    (430, '#eef2f7', '#9aa3b5', '온몸의 조직', chs('O2', 11) + ' 농도가 작다', '역반응 쪽으로 이동', '헤모글로빈이 산소를 내놓음', REV)):
        b += rect(x, 30, 200, 104, fill, edge, 12, 1.4)
        b += T(x + 100, 54, title, 12.5, INK, weight=700)
        b += T(x + 100, 76, c1, 10.5, INK)
        b += T(x + 100, 98, c2, 11, col, weight=700)
        b += T(x + 100, 118, c3, 10.5, MUTED)
    b += arrow(216, 56, 424, 56, '#c0392b', 2.6, 10)
    b += T(320, 48, '산소를 실은 혈액 (' + chs('HbO2', 10.5) + ' 많음)', 10.5, '#c0392b', weight=700)
    b += arrow(424, 112, 216, 112, '#8e3b46', 2.6, 10)
    b += T(320, 130, '산소를 내놓은 혈액 (' + chs('HbO2', 10.5) + ' 적음)', 10.5, '#8e3b46', weight=700)
    for k in range(5):
        b += circle(262 + k * 24, 84, 7, '#e8828a', '#b5525b', 1)
    return svg(640, 140, b)


# ── 문제 그림 ────────────────────────────────────────────
def fig_q_shift():
    """A(g) ⇌ 2B(g): t1에 B를 더 넣는다. 약속 색을 쓰지 않는다."""
    t1, te = 3.0, 7.0

    def e(t):
        return ease(t - t1, te - t1) if t > t1 else 0.0
    g = Graph(300, 150, (0, 10), (0, 1.35), '시간', '농도', L=28, R=26, Tm=22, B=24)
    for t in (t1, te):
        g.back.append(line(g.X(t), g.Y(0), g.X(t), g.Y(1.3), GRAY, 1, '4 3'))
    g.plot([(0, 0.8), (t1, 0.8)] + [(t, 0.8 + 0.24 * e(t)) for t, _ in curve(lambda t: 0, t1, 10, 60)], BLUE)
    g.plot([(0, 0.63), (t1, 0.63)], RED, 2.6, '6 4').plot([(t1, 1.2)] + [(t, 1.2 - 0.48 * e(t)) for t, _ in curve(lambda t: 0, t1 + 1e-6, 10, 60)][1:], RED, 2.6, '6 4')
    g.back.append(line(g.X(t1), g.Y(0.63), g.X(t1), g.Y(1.2), GRAY, 1.2, '3 2'))
    g.note(10.2, 1.0, 'A', 11, BLUE, 'start', 700).note(10.2, 0.68, 'B', 11, RED, 'start', 700)
    g.xtick(t1, tt('1')).xtick(te, tt('2'))
    return svg(300, 154, g.render())


def fig_q_cyl():
    """N2O4 ⇌ 2NO2: 부피를 2배로 늘린다. 색은 칠하지 않는다(답이 드러나지 않게)."""
    b = ''
    yb = 112
    for cx, gh, lab in ((44, 44, '(가)'), (154, 88, '(나)'), (264, 88, '(다)')):
        w = 64
        b += f'<path d="M{cx - w / 2},{yb - 96} V{yb} H{cx + w / 2} V{yb - 96}" fill="none" stroke="{GLASS}" stroke-width="1.6"/>'
        b += rect(cx - w / 2 + 1.5, yb - gh - 7, w - 3, 7, '#9aa3b5', '#6b7385', 1.5, 1)
        b += rect(cx - 3, yb - 106, 6, 99 - gh, '#c3c9d4', '#6b7385', 1, 0.8)
        b += T(cx, yb - gh / 2 + 4, 'V' if gh == 44 else '2V', 11, MUTED)
        b += T(cx, yb + 17, lab, 11, INK, weight=700)
    b += arrow(80, 70, 118, 70, GRAY, 1.4, 6) + arrow(190, 70, 228, 70, GRAY, 1.4, 6)
    return svg(300, 134, b)
