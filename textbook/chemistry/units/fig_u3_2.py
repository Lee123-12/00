"""Ⅲ-2 평형 상수: 그림

색 약속(Ⅲ-1과 같다): 정반응 = 초록, 역반응 = 보라, 반응물 = 파랑, 생성물 = 주황.
규칙을 찾는 탐구 그래프에서 일정한 값이 나오는 식은 주황, 나머지는 회청색으로 그린다.
분자 모형: H 흰색, I 보라(Ⅱ-4의 아이오딘 색), 문제 속 임의의 원소 A 파랑·B 빨강.
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u2_1 import WATER, WATER_D
from units.fig_u3_1 import FWD, REV, REACT, PROD, GLASS, eqline

OTHER = '#9aa8c4'      # 일정하지 않은 값의 막대


def sq(s, size=11):
    """SVG 글자 뒤에 위 첨자 2를 붙이고 기준선을 되돌린다."""
    return f'{s}<tspan dy="{-size * 0.4:.1f}" font-size="{size * 0.7:.1f}">2</tspan><tspan dy="{size * 0.4:.1f}">​</tspan>'


def br(f, size=11):
    """[화학식]"""
    return '[' + chs(f, size) + ']'


# 분자 아이콘 (원소 기호는 쓰지 않는다)
def h2(x, y, s=1.0):
    r = round(4.6 * s, 1)
    return ball(x - 3.6 * s, y, r, 'H', False) + ball(x + 3.6 * s, y, r, 'H', False)


def i2(x, y, s=1.0):
    r = round(6.2 * s, 1)
    return ball(x - 5 * s, y, r, 'I', False) + ball(x + 5 * s, y, r, 'I', False)


def hi(x, y, s=1.0):
    return ball(x - 5.4 * s, y, round(4.6 * s, 1), 'H', False) + ball(x + 3.2 * s, y, round(6.2 * s, 1), 'I', False)


def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 10, 148, 56, '#fff', color, 9, 2)
                + T(x + 74, 34, title, 12.5, color, weight=700) + T(x + 74, 53, subt, 10, MUTED))
    b = node_(2, '① 몰 농도', '부피 1 L 속 물질의 양(mol)', BLUE)
    b += node_(168, '② 평형 농도 자료', '처음 농도를 바꾸어 비교', GREEN)
    b += node_(334, '③ 평형 상수', '온도가 같으면 일정한 값', ORANGE)
    b += node_(500, '④ 평형 상수의 이용', 'K의 크기, 평형 농도 계산', PURPLE)
    for x in (150, 316, 482):
        b += arrow(x + 1, 38, x + 17, 38, MUTED, 1.6, 6)
    b += line(4, 76, 646, 76, INK, 1.2)
    b += T(325, 93, '평형 농도로 만든 어떤 비는 처음 농도와 관계없이 일정하다. 이 값으로 평형에서 반응이 얼마나 진행되었는지 알 수 있다',
           10.5, INK, weight=700)
    return svg(650, 100, b)


# ── 1. 몰 농도 ────────────────────────────────────────────
def _vol_flask(cx, cy, r=44):
    """부피 플라스크와 표시선까지 채운 용액. (cx, cy) = 몸통 중심"""
    nw = 9
    ny = cy - math.sqrt(r * r - nw * nw)
    top, mark = cy - r - 62, cy - r - 34
    path = f'M{cx - nw},{top} V{ny:.1f} A{r},{r} 0 1 0 {cx + nw},{ny:.1f} V{top}'
    sol = f'M{cx - nw},{mark} V{ny:.1f} A{r},{r} 0 1 0 {cx + nw},{ny:.1f} V{mark} Z'
    b = f'<path d="{sol}" fill="{WATER}"/>' + line(cx - nw, mark, cx + nw, mark, WATER_D, 1)
    b += f'<path d="{path}" fill="none" stroke="{GLASS}" stroke-width="1.5"/>'
    b += line(cx - nw - 5, mark, cx + nw + 5, mark, INK, 1.4)
    b += rect(cx - nw - 2, top - 10, 2 * nw + 4, 12, '#c9ced8', '#6b7385', 2, 1)
    return b, mark


def fig_molarity():
    """용액과 기체의 몰 농도"""
    b = T(110, 14, '(가) 용액의 몰 농도', 11.5, INK, weight=700)
    fb, mark = _vol_flask(110, 134)
    b += fb
    for dx, dy in ((-20, -8), (14, -16), (-4, 10), (22, 12), (-24, 22)):
        b += circle(110 + dx, 134 + dy, 4.5, BLUE, '#24386b', 1)
    b += T(132, mark + 4, '1 L 표시선', 10, MUTED, 'start')
    b += T(110, 196, '용질 0.5 mol을 녹여 용액 1 L', 10.5, INK)
    b += T(110, 212, '0.5 mol ÷ 1 L = 0.5 M', 11, BLUE, weight=700)
    b += line(232, 10, 232, 214, '#d5dae4', 1, '4 3')
    b += T(440, 16, '(나) 기체의 몰 농도: 같은 양을 다른 부피의 용기에 넣을 때', 11.5, INK, weight=700)
    pts = [(-16, -14), (14, -10), (-10, 14), (18, 16)]
    for cx, w, h, vol, res in ((330, 84, 84, '1 L', '0.4 mol ÷ 1 L = 0.4 M'), (530, 150, 112, '2 L', '0.4 mol ÷ 2 L = 0.2 M')):
        top = 152 - h
        b += rect(cx - w / 2, top, w, h, '#f6f8fc', GLASS, 6, 1.5)
        k = w / 84
        for dx, dy in pts:
            b += model('N2', cx + dx * k * 1.15, top + h / 2 + dy * (h / 84) * 1.15, 9, 'fill', label=False)
        b += T(cx, top - 6, f'부피 {vol}', 10.5, MUTED)
        b += T(cx, 172, '기체 0.4 mol', 10.5, INK) + T(cx, 188, res, 11, BLUE, weight=700)
    b += T(440, 212, '분자 모형 1개 = 0.1 mol', 10, MUTED)
    return svg(640, 220, b)


# ── 2. 평형 상수 ─────────────────────────────────────────
# 탐구 자료(약 450 °C, H2 + I2 ⇌ 2HI)의 평형 농도로 계산한 값
RATIO = {
    'a': [3.55, 1.65, 3.53, 0.929],
    'b': [322, 266, 214, 259],
    'c': [50.3, 49.8, 50.0, 50.0],
}


def fig_ratio():
    """세 가지 식의 값을 실험별로 비교한다. (다)만 일정하다."""
    b = ''
    s = 11
    titles = {
        'a': '(가) ' + br('HI', s) + ' / (' + br('H2', s) + ' + ' + br('I2', s) + ')',
        'b': '(나) ' + br('HI', s) + ' / (' + br('H2', s) + br('I2', s) + ')',
        'c': '(다) ' + sq(br('HI', s), s) + ' / (' + br('H2', s) + br('I2', s) + ')',
    }
    verdict = {'a': ('실험마다 다르다', MUTED), 'b': ('실험마다 다르다', MUTED), 'c': ('약 50으로 거의 일정하다', ORANGE)}
    for k, key in enumerate('abc'):
        ox = 6 + k * 214
        vals = RATIO[key]
        top = max(vals) * 1.25
        y0, y1 = 146, 40
        col = ORANGE if key == 'c' else OTHER
        b += T(ox + 100, 16, titles[key], s, INK, weight=700)
        b += line(ox + 14, y0, ox + 194, y0, INK, 1.1)
        for j, v in enumerate(vals):
            x = ox + 34 + j * 42
            h = (y0 - y1) * v / top
            b += f'<path d="M{x - 11},{y0} V{y0 - h + 4:.1f} Q{x - 11},{y0 - h:.1f} {x - 7},{y0 - h:.1f} H{x + 7} Q{x + 11},{y0 - h:.1f} {x + 11},{y0 - h + 4:.1f} V{y0} Z" fill="{col}"/>'
            lab = f'{v:.0f}' if v >= 100 else (f'{v:.1f}' if key == 'c' else f'{v:g}')
            b += T(x, y0 - h - 5, lab, 10, INK)
            b += T(x, y0 + 14, str(j + 1), 10, MUTED)
        if key == 'c':
            yy = y0 - (y0 - y1) * 50 / top
            b += line(ox + 16, yy, ox + 194, yy, ORANGE, 1, '4 3')
        b += T(ox + 100, y0 + 28, '실험', 10, MUTED)
        b += T(ox + 100, y0 + 45, verdict[key][0], 11, verdict[key][1], weight=700)
    return svg(640, 198, b)


def _chunk(x, y, fill, edge):
    return rect(round(x - 6, 1), round(y - 10, 1), 12, 10, fill, edge, 2, 0.9)


CACO3_C, CAO_C = ('#f4f1ea', '#a9a291'), ('#d9dde5', '#8a94a6')


def fig_solid():
    """고체의 양이 달라도 평형에서 CO2의 농도는 같다."""
    b = eqline(320, 16, eq_t('CaCO3', 's', 12.5), eq_t('CaO', 's', 12.5) + ' + ' + eq_t('CO2', 'g', 12.5), 12.5)
    gas = [(-30, -66), (20, -74), (-8, -46), (30, -40)]
    for cx, n1, lab in ((190, 9, '(가) ' + chs('CaCO3', 11.5) + '이 많을 때'), (450, 3, '(나) ' + chs('CaCO3', 11.5) + '이 적을 때')):
        top, h, w = 30, 100, 150
        bot = top + h
        b += rect(cx - w / 2, top, w, h, '#fbf7f2', GLASS, 6, 1.5)
        for k in range(n1):
            row, col = divmod(k, 5)
            b += _chunk(cx - 58 + col * 13 + row * 6, bot - 2 - row * 10, *CACO3_C)
        for k in range(3):
            b += _chunk(cx + 32 + k * 13 - (k == 2) * 6, bot - 2 - (k == 2) * 10, *CAO_C)
        for dx, dy in gas:
            b += model('CO2', cx + dx, bot + dy, 8.5, 'fill', label=False)
        b += T(cx, bot + 17, lab, 11.5, INK, weight=700)
        b += T(cx, bot + 32, '기체 ' + chs('CO2', 10.5) + '의 분자 수가 같다', 10.5, MUTED)
    b += _chunk(226, 189, *CACO3_C) + T(236, 188, chs('CaCO3', 10.5) + '(s)', 10.5, INK, 'start')
    b += _chunk(318, 189, *CAO_C) + T(328, 188, 'CaO(s)', 10.5, INK, 'start')
    b += model('CO2', 400, 184, 7.5, 'fill', label=False) + T(414, 188, chs('CO2', 10.5) + '(g)', 10.5, INK, 'start')
    b += T(320, 210, '온도가 같으면 고체의 양과 관계없이 ' + br('CO2', 11) + '가 같다', 11, ORANGE, weight=700)
    return svg(640, 216, b)


# ── 3. 평형 상수의 의미와 이용 ────────────────────────────
def fig_k_scale():
    """평형 상수의 크기와 평형 상태의 조성"""
    x0, x1, lo, hi_ = 40, 600, -34, 36

    def X(lg):
        return x0 + (lg - lo) / (hi_ - lo) * (x1 - x0)
    b = ''
    ya = 104
    b += arrow(x0 - 6, ya, x1 + 22, ya, INK, 1.3, 8)
    for lg in (-30, -20, -10, 0, 10, 20, 30):
        b += line(X(lg), ya - 4, X(lg), ya + 4, INK, 1.2)
        lab = '1' if lg == 0 else '10' + f'<tspan dy="-5" font-size="8">{str(lg).replace("-", "−")}</tspan>'
        b += T(X(lg), ya + 18, lab, 10.5, INK)
    b += T(x1 + 22, ya - 8, I('K'), 13, INK, 'end')
    ex = [(-30.3, 'N2 + O2 <=> 2NO', '25 °C', sci_t(5, -31, 10.5), 1.0),
          (1.7, 'H2 + I2 <=> 2HI', '약 450 °C', '50', 0.22),
          (33.3, 'H2 + Cl2 <=> 2HCl', '25 °C', sci_t(2, 33, 10.5), 0.0)]
    for lg, eq, temp, kv, frac in ex:
        x = X(lg)
        l, r_ = eq.split(' <=> ')
        parts = l.split(' + ')
        left = ' + '.join(chs(p, 11) for p in parts)
        right = '2' + chs(r_[1:], 11)
        xt = min(max(x, 92), 548)
        b += T(xt, 18, left + ' ⇌ ' + right, 11, INK, weight=700)
        b += T(xt, 34, f'{temp}, {I("K")} ≈ {kv}', 10.5, MUTED)
        b += line(x, 42, x, ya - 6, GRAY, 1, '3 3') + circle(x, ya, 4.5, PURPLE, '#fff', 1.2)
        bw = 92
        bx = xt - bw / 2
        b += rect(bx, 128, bw * frac, 14, REACT, 'none', 0, 0) if frac else ''
        b += rect(bx + bw * frac, 128, bw * (1 - frac), 14, PROD, 'none', 0, 0) if frac < 1 else ''
        b += rect(bx, 128, bw, 14, 'none', '#6b7385', 2, 1)
        word = {1.0: '거의 반응물', 0.22: '반응물·생성물 함께', 0.0: '거의 생성물'}[frac]
        b += T(xt, 158, word, 10.5, INK, weight=700)
    b += rect(205, 172, 12, 10, REACT, 'none', 0, 0) + T(222, 181, '반응물', 10.5, INK, 'start')
    b += rect(278, 172, 12, 10, PROD, 'none', 0, 0) + T(295, 181, '생성물', 10.5, INK, 'start')
    b += T(352, 181, '(평형 상태의 조성)', 10.5, MUTED, 'start')
    return svg(640, 190, b)


def _box_mols(cx, top, w, h, items, cols=5):
    """용기 속 분자 아이콘을 격자로 늘어놓는다. items = [(그리는 함수, 개수)]"""
    seq = [fn for fn, n in items for _ in range(n)]
    rows = math.ceil(len(seq) / cols)
    b = rect(cx - w / 2, top, w, h, '#f8f9fc', GLASS, 6, 1.5)
    for k, fn in enumerate(seq):
        r, c = divmod(k, cols)
        x = cx - w / 2 + w * (c + 0.5) / cols + (6 if r % 2 else -6) * 0.5
        y = top + h * (r + 0.5) / rows
        b += fn(x, y, 0.92)
    return b


def fig_ice():
    """반응 전과 평형 상태 (부피 1 L, 분자 모형 1개 = 0.1 mol)"""
    b = ''
    b += T(130, 16, '(가) 반응 전', 11.5, INK, weight=700)
    b += _box_mols(130, 26, 220, 126, [(h2, 10), (i2, 10)])
    b += T(130, 170, chs('H2', 10.5) + ' 1.0 mol, ' + chs('I2', 10.5) + ' 1.0 mol', 10.5, INK)
    b += arrow(262, 89, 372, 89, FWD, 2.6)
    b += T(317, 78, '반응', 11, FWD, weight=700)
    b += T(317, 110, chs('H2', 10) + ', ' + chs('I2', 10) + ' 0.8 mol씩 반응', 10, MUTED)
    b += T(317, 124, chs('HI', 10) + ' 1.6 mol 생성', 10, MUTED)
    b += T(510, 16, '(나) 평형 상태', 11.5, PURPLE, weight=700)
    b += _box_mols(510, 26, 220, 126, [(h2, 2), (i2, 2), (hi, 16)])
    b += T(510, 170, chs('H2', 10.5) + ' 0.2 mol, ' + chs('I2', 10.5) + ' 0.2 mol, ' + chs('HI', 10.5) + ' 1.6 mol', 10.5, INK)
    b += h2(214, 194) + T(226, 198, chs('H2', 10.5), 10.5, INK, 'start')
    b += i2(272, 194) + T(286, 198, chs('I2', 10.5), 10.5, INK, 'start')
    b += hi(330, 194) + T(343, 198, chs('HI', 10.5), 10.5, INK, 'start')
    b += T(380, 198, '부피 1 L, 분자 모형 1개 = 0.1 mol', 10.5, MUTED, 'start')
    return svg(640, 206, b)


# ── 문제 그림 ────────────────────────────────────────────
def _a2(x, y, s=1.0):
    r = round(5.4 * s, 1)
    return ball(x - 4.4 * s, y, r, 'N', False) + ball(x + 4.4 * s, y, r, 'N', False)


def _b2(x, y, s=1.0):
    r = round(5.4 * s, 1)
    return ball(x - 4.4 * s, y, r, 'O', False) + ball(x + 4.4 * s, y, r, 'O', False)


def _ab(x, y, s=1.0):
    r = round(5.4 * s, 1)
    return ball(x - 4.4 * s, y, r, 'N', False) + ball(x + 4.4 * s, y, r, 'O', False)


def fig_q_model():
    """A2 + B2 ⇌ 2AB: 반응 전과 평형 상태 (부피 1 L, 분자 모형 1개 = 1 mol)"""
    b = ''
    for cx, lab, items in ((80, '반응 전', [(_a2, 4), (_b2, 3)]), (250, '평형 상태', [(_a2, 2), (_b2, 1), (_ab, 4)])):
        b += _box_mols(cx, 8, 130, 86, items, cols=4)
        b += T(cx, 112, lab, 11.5, INK, weight=700)
    b += arrow(150, 51, 180, 51, GRAY, 1.6, 7)
    b += _a2(92, 134) + T(104, 138, chs('A2', 10.5), 10.5, INK, 'start')
    b += _b2(154, 134) + T(166, 138, chs('B2', 10.5), 10.5, INK, 'start')
    b += _ab(216, 134) + T(228, 138, 'AB', 10.5, INK, 'start')
    return svg(330, 146, b)
