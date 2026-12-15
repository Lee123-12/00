"""Ⅲ-3 반응 지수와 반응의 방향: 그림

색 약속(Ⅲ-1·Ⅲ-2와 같다): 정반응 = 초록, 역반응 = 보라, 반응물 농도 = 파랑, 생성물 농도 = 주황.
반응 지수(Q) 곡선은 Q < K라서 정반응 쪽으로 진행하는 동안 초록, Q > K라서 역반응 쪽으로 진행하는 동안 보라로 그린다.
평형 상수(K)는 회색 점선으로 나타낸다. 아이오딘 기체는 보라색이므로 용기 바탕을 연보라로 칠해 [I2]를 나타낸다.
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u3_1 import FWD, REV, REACT, PROD, GLASS, EQ_BG, eqline, ease, curve, eq_band, tt
from units.fig_u3_2 import h2, i2, hi, _a2, _b2, _ab, _box_mols, br

KLINE = '#8a93a6'        # 평형 상수 K를 나타내는 점선


def Q(s=''):
    """그림 속 기울임꼴 Q"""
    return I('Q') + s


def K(s=''):
    return I('K') + s


def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 10, 148, 56, '#fff', color, 9, 2)
                + T(x + 74, 34, title, 12.5, color, weight=700) + T(x + 74, 53, subt, 10, MUTED))
    b = node_(2, '① 반응 지수', '지금의 농도로 계산한 값', BLUE)
    b += node_(168, '② ' + Q() + '와 ' + K() + ' 비교', '작다, 같다, 크다', GREEN)
    b += node_(334, '③ 반응의 방향', Q() + '가 ' + K() + '에 가까워지는 쪽', PURPLE)
    b += node_(500, '④ 평형 농도 예측', '방향을 정한 뒤 계산', ORANGE)
    for x in (150, 316, 482):
        b += arrow(x + 1, 38, x + 17, 38, MUTED, 1.6, 6)
    b += line(4, 76, 646, 76, INK, 1.2)
    b += T(325, 93, '반응은 언제나 반응 지수가 평형 상수와 같아지는 쪽으로 진행되고, 두 값이 같아지면 평형 상태에 이른다',
           10.5, INK, weight=700)
    return svg(650, 100, b)


def _kline(g, k, label, x_lab=None, size=11):
    g.back.append(line(g.X(0), g.Y(k), g.X(g.x1), g.Y(k), KLINE, 1.3, '6 4'))
    g.front.append(T(g.X(g.x1 if x_lab is None else x_lab) + 4, g.Y(k) + 4, label, size, INK, 'start', 700))
    return g


# ── 1. 반응 지수 ──────────────────────────────────────────
# Ⅲ-2 탐구 실험 1(약 450 °C): [H2] = [I2] = 0.100 M에서 출발 → 평형 0.022, 0.022, 0.156 M
_TE = 6.0
_DX = 0.078


def _t_at(e):
    """ease(t, _TE) = e 인 시각"""
    return _TE * (1 - math.sqrt(1 - e))


_T1, _T2, _T3 = _t_at(0.05 / _DX), _t_at(0.07 / _DX), 8.3


def _h2(t):
    return 0.100 - _DX * ease(t, _TE)


def _hi(t):
    return 2 * _DX * ease(t, _TE)


def _q(t):
    return _hi(t) ** 2 / _h2(t) ** 2


def fig_q_time():
    """반응이 진행되면서 농도와 반응 지수가 변한다 (Ⅲ-2 탐구 실험 1)"""
    w, h = 316, 192
    g = Graph(w, h, (0, 10), (0, 0.185), '시간', '농도(M)', ox=0, L=40, R=68, Tm=24, B=26)
    eq_band(g, _TE)
    for t in (_T1, _T2, _T3):
        g.back.append(line(g.X(t), g.Y(0), g.X(t), g.Y(0.17), GRAY, 1, '4 3'))
    g.plot(curve(_h2), REACT).plot(curve(_hi), PROD)
    g.xtick(round(_T1, 2), tt('1')).xtick(round(_T2, 2), tt('2')).xtick(_T3, tt('3'))
    g.ytick(0.1, '0.1')
    g.note(10.2, 0.018, br('H2', 10.5) + ' = ' + br('I2', 10.5), 10.5, REACT, 'start', 700)
    g.note(10.2, 0.150, br('HI', 10.5), 10.5, PROD, 'start', 700)
    b = g.render() + T(w / 2, h + 14, '(가) 농도의 변화', 11.5, INK, weight=700)

    ox = 324
    g = Graph(w, h, (0, 10), (0, 62), '시간', '반응 지수', ox=ox, oy=0, L=34, R=56, Tm=24, B=26)
    eq_band(g, _TE)
    _kline(g, 50, K(' = 50'))
    for t in (_T1, _T2, _T3):
        g.back.append(line(g.X(t), g.Y(0), g.X(t), g.Y(_q(min(t, _TE))), GRAY, 1, '4 3'))
    g.plot(curve(_q, 0, _TE, 120), FWD).plot([(_TE, _q(_TE)), (10, _q(_TE))], FWD)
    for t, lab, dx, dy in ((0, '0', 0.25, 3), (_T1, '4', -0.15, 4), (_T2, '약 22', -0.3, 3), (_T3, '50', 0.25, -5)):
        v = _q(min(t, _TE))
        g.front.append(circle(g.X(t), g.Y(v), 3.6, FWD, '#fff', 1.2))
        if t:
            g.note(t + dx, v + dy, lab, 10.5, INK, 'end' if t < _TE else 'start', 700)
    g.xtick(round(_T1, 2), tt('1')).xtick(round(_T2, 2), tt('2')).xtick(_T3, tt('3'))
    g.note(0.4, 44, Q() + ' < ' + K(), 10.5, FWD, 'start', 700).note(0.4, 36, Q() + '가 커진다', 10.5, FWD, 'start', 700)
    b += g.render() + T(ox + w / 2, h + 14, '(나) 반응 지수(' + Q() + ')의 변화', 11.5, INK, weight=700)
    return svg(640, 212, b)


# ── 2. 반응 지수와 반응의 방향 ─────────────────────────────
def _rate_pair(cx, y, lf, lr):
    """정반응(초록, 오른쪽)과 역반응(보라, 왼쪽) 화살표. 길이 = 속도"""
    return (arrow(cx - lf / 2, y, cx + lf / 2, y, FWD, 2.4, 8)
            + arrow(cx + lr / 2, y + 9, cx - lr / 2, y + 9, REV, 2.4, 8))


def fig_compare():
    """반응 지수와 평형 상수의 비교"""
    x0, x1, xk, ya = 34, 612, 323, 58
    cl, cr = 170, 476
    b = rect(x0, ya - 40, xk - 18 - x0, 52, '#eef7f1', 'none', 6, 0)
    b += rect(xk + 18, ya - 40, x1 - xk - 18, 52, '#f4eff9', 'none', 6, 0)
    b += arrow(x0 - 6, ya, x1 + 18, ya, INK, 1.3, 8)
    b += T(x0, ya + 17, '0', 11, INK) + line(x0, ya - 4, x0, ya + 4, INK, 1.2)
    b += T(x1 + 18, ya + 18, Q(), 13, INK, 'end')
    b += line(xk, ya - 30, xk, ya + 6, KLINE, 1.6, '5 3') + circle(xk, ya, 5, INK, '#fff', 1.4)
    b += T(xk, ya + 20, K() + ' (평형 상수)', 11.5, INK, weight=700)
    b += T(cl, ya - 24, Q() + ' < ' + K(), 13.5, FWD, weight=700)
    b += T(cr, ya - 24, Q() + ' > ' + K(), 13.5, REV, weight=700)
    b += T(xk, ya - 36, Q() + ' = ' + K(), 12, INK, weight=700)
    b += arrow(x0 + 40, ya - 9, xk - 24, ya - 9, FWD, 2.6, 9)
    b += arrow(x1 - 40, ya - 9, xk + 24, ya - 9, REV, 2.6, 9)
    rows = ((cl, FWD, '정반응 쪽으로 진행', '반응물 감소, 생성물 증가', Q() + '가 커진다', 58, 24, '정반응 속도 > 역반응 속도'),
            (xk, INK, '평형 상태', '농도가 일정하다', Q() + '가 변하지 않는다', 40, 40, '정반응 속도 = 역반응 속도'),
            (cr, REV, '역반응 쪽으로 진행', '반응물 증가, 생성물 감소', Q() + '가 작아진다', 24, 58, '정반응 속도 < 역반응 속도'))
    for cx, col, head, l1, l2, lf, lr, rate in rows:
        y = ya + 40
        b += T(cx, y, head, 12, col, weight=700)
        b += T(cx, y + 15, l1, 10.5, INK) + T(cx, y + 29, l2, 10.5, INK)
        b += _rate_pair(cx, y + 40, lf, lr)
        b += T(cx, y + 67, rate, 10.5, MUTED)
    return svg(640, 172, b)


_MIX = (('(가)', [(h2, 2), (i2, 2), (hi, 4)], (0.2, 0.2, 0.4)),
        ('(나)', [(h2, 1), (i2, 1), (hi, 10)], (0.1, 0.1, 1.0)),
        ('(다)', [(h2, 1), (i2, 2), (hi, 10)], (0.1, 0.2, 1.0)))


def fig_mixtures():
    """약 450 °C (K = 50)에서 세 혼합물의 반응 지수와 반응의 방향"""
    s = 12
    b = eqline(250, 16, eq_t('H2', 'g', s) + ' + ' + eq_t('I2', 'g', s), eq_t('HI', 'g', s, '2'), s)
    b += T(372, 16, '약 450 °C, ' + K() + ' = 50', 11.5, MUTED, 'start', 700)
    for k, (lab, items, (a, bb, c)) in enumerate(_MIX):
        cx = 108 + k * 212
        top, w, hh = 42, 186, 96
        b += rect(cx - w / 2, top, w, hh, '#ffffff', 'none', 6, 0)
        b += rect(cx - w / 2, top, w, hh, '#8e5bb5', 'none', 6, 0, f' fill-opacity="{0.9 * bb:.2f}"')
        b += _box_mols(cx, top, w, hh, items, cols=5).replace('fill="#f8f9fc"', 'fill="none"', 1)
        b += T(cx - w / 2 + 4, top - 4, lab, 11.5, INK, 'start', 700)
        q = round(c * c / (a * bb), 6)
        b += T(cx, top + hh + 17, br('H2', 10.5) + f' = {a}, ' + br('I2', 10.5) + f' = {bb}, ' + br('HI', 10.5) + f' = {c}', 10.5, INK)
        b += T(cx, top + hh + 34, Q() + f' = {c}² ÷ ({a} × {bb}) = {q:g}', 10.5, INK)
        if q < 50:
            col, verdict, color_ = FWD, Q() + ' < ' + K() + ' → 정반응 쪽으로 진행', '보라색이 옅어진다'
        elif q > 50:
            col, verdict, color_ = REV, Q() + ' > ' + K() + ' → 역반응 쪽으로 진행', '보라색이 진해진다'
        else:
            col, verdict, color_ = INK, Q() + ' = ' + K() + ' → 평형 상태', '색이 변하지 않는다'
        b += T(cx, top + hh + 52, verdict, 11, col, weight=700)
        b += T(cx, top + hh + 68, color_, 10.5, MUTED)
    ly = 234
    b += h2(150, ly - 4) + T(162, ly, chs('H2', 10.5), 10.5, INK, 'start')
    b += i2(208, ly - 4) + T(222, ly, chs('I2', 10.5) + '(보라색 기체)', 10.5, INK, 'start')
    b += hi(330, ly - 4) + T(343, ly, chs('HI', 10.5), 10.5, INK, 'start')
    b += T(378, ly, '부피 1 L, 분자 모형 1개 = 0.1 mol (단위: M)', 10.5, MUTED, 'start')
    return svg(640, 242, b)


# 탐구: A ⇌ B 모형. 단계마다 A의 20 %가 B로, B의 10 %가 A로 바뀐다 → 평형에서 [B]/[A] = 2
def sim(a0, n=12):
    seq = [a0]
    for _ in range(n):
        a = seq[-1]
        seq.append(a - 0.2 * a + 0.1 * (1 - a))
    return seq


def fig_sim():
    """모형에서 반응 지수의 변화 (K = 2)"""
    n = 12
    g = Graph(640, 178, (0, n + 0.6), (0, 4.6), '단계', '반응 지수', L=40, R=150, Tm=20, B=28)
    _kline(g, 2, K(' = 2'), n + 0.6)
    for a0, col in ((1.0, FWD), (0.2, REV)):
        seq = sim(a0, n)
        pts = [(k, (1 - a) / a) for k, a in enumerate(seq)]
        g.plot(pts, col, 2.2)
        for x, y in pts:
            g.front.append(circle(g.X(x), g.Y(y), 3.4, col, '#fff', 1))
    for k in range(2, n + 1, 2):
        g.xtick(k)
    for v in (1, 2, 3, 4):
        g.ytick(v)
    g.note(4.0, 0.45, '(가) [A] 1.00, [B] 0에서 출발: ' + Q() + ' = 0 → 커진다', 10.5, FWD, 'start', 700)
    g.note(1.2, 4.3, '(나) [A] 0.20, [B] 0.80에서 출발: ' + Q() + ' = 4 → 작아진다', 10.5, REV, 'start', 700)
    g.front.append(T(g.X(n + 0.6) + 8, g.Y(2) + 24, '두 경우 모두', 10.5, MUTED, 'start'))
    g.front.append(T(g.X(n + 0.6) + 8, g.Y(2) + 39, K() + ' = 2에 가까워진다', 10.5, MUTED, 'start'))
    return svg(640, 182, g.render())


# ── 3. 평형 농도 예측과 농도 변화 ──────────────────────────
def fig_example():
    """Q < K에서 출발: [H2] = [I2] = [HI] = 0.5 M → 평형 0.15, 0.15, 1.2 M (K = 64)"""
    te = 5.0
    g = Graph(330, 196, (0, 10), (0, 1.4), '시간', '농도(M)', L=38, R=64, Tm=24, B=26)
    eq_band(g, te)
    for v in (0.15, 1.2):
        g.back.append(line(g.X(0), g.Y(v), g.X(10), g.Y(v), '#c4cad6', 1, '2 3'))
        g.ytick(v, f'{v:g}')
    g.ytick(0.5, '0.5')
    g.plot(curve(lambda t: 0.5 - 0.35 * ease(t, te)), REACT).plot(curve(lambda t: 0.5 + 0.7 * ease(t, te)), PROD)
    g.note(10.2, 1.17, br('HI', 10.5), 10.5, PROD, 'start', 700)
    g.note(10.2, 0.12, br('H2', 10.5) + ' = ' + br('I2', 10.5), 10.5, REACT, 'start', 700)
    return svg(330, 198, g.render())


def fig_add():
    """평형 상태에 H2를 더 넣을 때 반응 지수의 변화 (K = 64)"""
    t1, te = 3.0, 7.2
    g = Graph(330, 204, (0, 10), (0, 84), '시간', '반응 지수', L=30, R=48, Tm=26, B=26)
    for a, z, lab in ((0, t1, '평형 상태'), (te, 10, '새 평형 상태')):
        g.back.append(rect(round(g.X(a), 1), round(g.Y(84), 1), round(g.X(z) - g.X(a), 1), round(g.Y(0) - g.Y(84), 1), EQ_BG, 'none', 0, 0))
        g.front.append(T((g.X(a) + g.X(z)) / 2, g.Y(84) + 14, lab, 10.5, MUTED, weight=700))
    g.back.append(line(g.X(te), g.Y(0), g.X(te), g.Y(84), GRAY, 1.1, '4 3'))
    _kline(g, 64, K(' = 64'))
    g.plot([(0, 64), (t1, 64)], INK, 2.4)
    g.back.append(line(g.X(t1), g.Y(64), g.X(t1), g.Y(32), GRAY, 1.4, '3 3'))
    g.plot(curve(lambda t: 32 + 32 * ease(t - t1, te - t1), t1, te, 60), FWD)
    g.plot([(te, 64), (10, 64)], INK, 2.4)
    g.front.append(circle(g.X(t1), g.Y(32), 3.6, FWD, '#fff', 1.2))
    g.note(t1 - 0.25, 28, Q() + ' = 32', 10.5, INK, 'end', 700)
    g.note(t1 + 1.1, 30, Q() + ' < ' + K(), 10.5, FWD, 'start', 700)
    g.note(t1 + 1.1, 21, '정반응 쪽으로', 10.5, FWD, 'start', 700)
    g.note(t1, 7, chs('H2', 10.5) + ' 넣음', 10.5, INK, weight=700)
    g.xtick(t1, tt('1'))
    return svg(330, 206, g.render())


# ── 문제 그림 ────────────────────────────────────────────
def fig_q_qt():
    """(가): Q가 0에서 K로, (나): Q가 K보다 큰 값에서 K로. 약속 색을 쓰지 않는다."""
    te = 6.0
    g = Graph(300, 150, (0, 10), (0, 1.25), '시간', '반응 지수', L=28, R=24, Tm=22, B=24)
    g.back.append(line(g.X(0), g.Y(0.6), g.X(10), g.Y(0.6), KLINE, 1.2, '6 4'))
    g.ytick(0.6, K())
    for t in (2.5, 8.0):
        g.back.append(line(g.X(t), g.Y(0), g.X(t), g.Y(1.2), GRAY, 1, '4 3'))
    g.plot(curve(lambda t: 0.6 * ease(t, te)), BLUE)
    g.plot(curve(lambda t: 1.15 - 0.55 * ease(t, te)), RED, 2.6, '6 4')
    g.note(3.0, 0.2, '(가)', 11, BLUE, 'start', 700).note(3.0, 0.98, '(나)', 11, RED, 'start', 700)
    g.xtick(2.5, tt('1')).xtick(8.0, tt('2'))
    return svg(300, 154, g.render())


def fig_q_box():
    """A2 + B2 ⇌ 2AB: 어느 순간의 분자 (부피 1 L, 분자 모형 1개 = 1 mol)"""
    b = _box_mols(98, 8, 176, 96, [(_a2, 2), (_b2, 1), (_ab, 4)], cols=4)
    b += _a2(38, 126) + T(50, 130, chs('A2', 10.5), 10.5, INK, 'start')
    b += _b2(98, 126) + T(110, 130, chs('B2', 10.5), 10.5, INK, 'start')
    b += _ab(158, 126) + T(170, 130, 'AB', 10.5, INK, 'start')
    return svg(200, 138, b)
