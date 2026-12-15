"""Ⅰ-4 기관계의 통합적 작용: 그림

색 약속: 물질의 이동 = 파랑(BLUE) 화살표 (책 전체 약속). 기관계마다 상자 색을 정해 단원 전체에서 같게 쓴다.
소화계 DIG 주황 계열, 호흡계 RES 하늘색, 순환계 CIR 빨강 계열, 배설계 EXC 노랑 계열, 조직 세포 = CYTO·MEMB.
혈액: 산소가 많은 혈액 ART 빨강, 산소가 적은 혈액 VEN 청보라 (혈관 선 색으로만 쓴다).
영양소 구슬: 포도당 GLU 하늘, 아미노산 AA(여러 색), 지방산 꼬리 FA, 글리세롤 GLY.
"""
import math

from draw import *  # noqa: F401,F403

DIG = ('#fdebd3', '#c07a2c')               # 소화계
RES = ('#e1f0fb', '#3d84b8')               # 호흡계
CIR = ('#fbe1e1', '#c0453b')               # 순환계
EXC = ('#fdf5c4', '#a8901c')               # 배설계
ART, VEN = '#d64541', '#5f6ec9'            # 산소가 많은 혈액, 적은 혈액
SKIN, SKIN_D = '#fdf3ea', '#d4b8a2'        # 몸 윤곽
GLU = ('#cfe0fb', '#3d6fb0')               # 포도당 구슬
AA = ['#f6c9c4', '#cfe8c6', '#fbe3a8', '#d9d2f3', '#c9e6ef']   # 아미노산 구슬 (여러 종류)
AA_S = '#8a7d6b'
GLY = ('#fde3c8', '#c46a1c')               # 글리세롤
FA = '#a8901c'                             # 지방산 꼬리


def _sys_box(x, y, w, h, c, title, sub='', size=12.5):
    """기관계 상자: 옅은 칠 + 진한 테두리, 제목은 테두리 색"""
    b = rect(x, y, w, h, c[0], c[1], 8, 1.6) + T(x + w / 2, y + (20 if sub else h / 2 + 4.5), title, size, c[1], weight=700)
    if sub:
        for k, s in enumerate(sub.split('|')):
            b += T(x + w / 2, y + 37 + k * 14, s, 9.5, MUTED)
    return b


# ── 개념 지도 ────────────────────────────────────────────
def concept_map():
    b = node(0, 4, 140, 42, '소화계', DIG[0], DIG[1], DIG[1], 12, sub='영양소를 흡수한다.', subsize=9)
    b += node(0, 56, 140, 42, '호흡계', RES[0], RES[1], RES[1], 12, sub='기체를 교환한다.', subsize=9)
    b += node(0, 108, 140, 42, '배설계', EXC[0], EXC[1], EXC[1], 12, sub='노폐물을 내보낸다.', subsize=9)
    b += node(240, 4, 120, 146, '순환계', CIR[0], CIR[1], CIR[1], 12.5, sub='물질을 운반한다.', subsize=9.5)
    b += node(472, 46, 168, 62, '조직 세포', CYTO, MEMB, INK, 12.5, sub='세포 호흡 → ATP', subsize=10)
    b += arrow(142, 25, 238, 25, BLUE, 2, 8) + T(190, 19, '영양소', 9.5, BLUE, weight=700)
    b += arrow(142, 70, 238, 70, BLUE, 2, 8) + T(190, 64, '산소', 9.5, BLUE, weight=700)
    b += arrow(238, 86, 142, 86, BLUE, 2, 8) + T(190, 100, '이산화 탄소', 9.5, BLUE, weight=700)
    b += arrow(238, 129, 142, 129, BLUE, 2, 8) + T(190, 123, '요소, 물', 9.5, BLUE, weight=700)
    b += arrow(362, 66, 470, 66, BLUE, 2, 8) + T(416, 60, '영양소, 산소', 9.5, BLUE, weight=700)
    b += arrow(470, 90, 362, 90, BLUE, 2, 8) + T(416, 104, '이산화 탄소, 노폐물', 9.5, BLUE, weight=700)
    return svg(650, 154, b)


# ── 1. 소화계 ────────────────────────────────────────────
def _torso(cx):
    """앞에서 본 사람의 머리와 몸통 윤곽. cx = 몸 가운데"""
    b = ellipse(cx, 34, 26, 30, SKIN, SKIN_D, 1.3)
    b += rect(cx - 12, 60, 24, 18, SKIN, 'none', 0, 0) + line(cx - 12, 60, cx - 12, 80, SKIN_D, 1.3) + line(cx + 12, 60, cx + 12, 80, SKIN_D, 1.3)
    b += path(f'M{cx - 60},84 Q{cx},74 {cx + 60},84 Q{cx + 80},90 {cx + 82},112 L{cx + 76},292 Q{cx},308 {cx - 76},292 '
              f'L{cx - 82},112 Q{cx - 80},90 {cx - 60},84Z', SKIN, SKIN_D, 1.3)
    return b


def fig_digestive():
    """소화계의 구조와 각 기관이 하는 일"""
    cx = 236
    b = _torso(cx)
    b += path(f'M{cx - 8},47 Q{cx},51 {cx + 8},47', 'none', '#b5524a', 1.6)                        # 입
    b += ellipse(cx - 18, 54, 6, 4, '#f7d6c4', '#c98b6d', 1)                                         # 침샘
    # 대장 (굵은 관): 오름 → 가로 → 내림 → 곧창자
    colon = f'M{cx - 52},252 L{cx - 52},190 Q{cx - 52},184 {cx - 46},184 L{cx + 50},184 Q{cx + 56},184 {cx + 56},190 L{cx + 56},250 Q{cx + 56},266 {cx + 20},272 Q{cx},276 {cx},296'
    b += path(colon, 'none', '#c58a4a', 14) + path(colon, 'none', '#f0c992', 10)
    # 소장 (꼬불꼬불)
    si = (f'M{cx - 34},172 C{cx - 30},194 {cx + 40},190 {cx + 36},204 C{cx + 32},218 {cx - 34},206 {cx - 36},220 '
          f'C{cx - 38},234 {cx + 38},224 {cx + 36},238 C{cx + 34},252 {cx - 30},244 {cx - 34},256 C{cx - 36},262 {cx - 44},260 {cx - 50},254')
    b += path(si, 'none', '#d8876a', 8) + path(si, 'none', '#f6b9a0', 5)
    # 간, 쓸개, 위, 이자
    b += path(f'M{cx - 72},112 C{cx - 52},96 {cx - 8},98 {cx + 4},108 C{cx + 2},126 {cx - 8},134 {cx - 26},138 '
              f'C{cx - 48},142 {cx - 66},138 {cx - 74},126Z', '#b0544a', '#7d3329', 1.3)
    b += ellipse(cx - 28, 142, 6, 9, '#9cc46a', '#5f8a2f', 1.1, -25)
    b += path(f'M{cx},50 L{cx + 6},98 Q{cx + 8},112 {cx + 16},120', 'none', '#c97b5d', 6)      # 식도
    stomach = (f'M{cx + 12},116 C{cx + 26},100 {cx + 62},102 {cx + 68},126 C{cx + 74},152 {cx + 58},172 {cx + 32},170 '
               f'C{cx + 14},169 {cx + 4},160 {cx + 10},150 C{cx + 22},154 {cx + 40},152 {cx + 44},140 '
               f'C{cx + 46},128 {cx + 30},124 {cx + 12},124Z')
    b += path(stomach, '#f2b8ad', '#b5524a', 1.4)
    b += path(f'M{cx - 34},170 C{cx - 30},160 {cx - 10},164 {cx + 4},160 L{cx + 10},152', 'none', '#d8876a', 6)  # 샘창자
    b += path(f'M{cx - 18},176 C{cx},166 {cx + 30},172 {cx + 54},162 C{cx + 62},160 {cx + 64},168 {cx + 56},172 '
              f'C{cx + 34},182 {cx + 4},180 {cx - 16},182Z', '#f5d49a', '#b88a3a', 1.2)
    # 이름표: 오른쪽은 소화관, 왼쪽은 소화액을 만드는 기관
    R = cx + 128
    for (px, py, ty, name, note) in ((cx + 4, 48, 40, '입', '침 속 아밀레이스가 녹말을 분해하기 시작한다.'),
                                     (cx + 2, 84, 80, '식도', '음식물을 위로 보낸다.'),
                                     (cx + 58, 132, 122, '위', '위액 속 펩신이 단백질을 분해하기 시작한다.'),
                                     (cx + 50, 172, 164, '이자', '이자액(여러 소화 효소)을 소장으로 보낸다.'),
                                     (cx + 56, 222, 210, '대장', '주로 물을 흡수한다.'),
                                     (cx + 30, 236, 250, '소장', '소화가 끝나고 영양소를 흡수한다.'),
                                     (cx + 2, 294, 292, '항문', '흡수되지 않은 찌꺼기(대변)를 내보낸다.')):
        b += callout(px, py, R, ty, name, 11, INK, 'start', True, GRAY, 700)
        b += T(R + 34, ty, note, 9.5, MUTED, 'start')
    L = cx - 130
    for (px, py, ty, name, note) in ((cx - 18, 56, 60, '침샘', '침을 만든다.'),
                                     (cx - 46, 120, 112, '간', '쓸개즙을 만든다.'),
                                     (cx - 30, 146, 150, '쓸개', '쓸개즙을 저장한다.')):
        b += callout(px, py, L, ty, name, 11, INK, 'end', True, GRAY, 700)
        b += T(L, ty + 14, note, 9.5, MUTED, 'end')
    b += T(L, 200, '쓸개즙은 소화 효소는', 9.5, MUTED, 'end') + T(L, 214, '없지만 지방의 소화를', 9.5, MUTED, 'end')
    b += T(L, 228, '돕는다.', 9.5, MUTED, 'end')
    return svg(650, 306, b)


def _chain(x, y, n, colors, r=5.5, gap=1.5):
    """구슬 사슬 (큰 분자). colors = 구슬 색 목록(돌려 쓴다)"""
    step = 2 * r + gap
    b = line(x, y, x + (n - 1) * step, y, AA_S, 1.6)
    for k in range(n):
        c = colors[k % len(colors)]
        b += circle(x + k * step, y, r, c[0] if isinstance(c, tuple) else c, c[1] if isinstance(c, tuple) else AA_S, 1)
    return b


def _fat(x, y, tails=3):
    """지방(중성 지방) 모형: 글리세롤 막대 + 지방산 꼬리. tails=1이면 모노글리세리드"""
    b = rect(x, y - 15, 9, 30, GLY[0], GLY[1], 3, 1.1)
    for k in range(tails):
        yy = y - 10 + k * 10
        d = f'M{x + 9},{yy}'
        for j in range(5):
            d += f' L{x + 15 + j * 6},{yy + (-3 if j % 2 == 0 else 3)}'
        b += path(d, 'none', FA, 1.8)
    return b


def _fa(x, y):
    """지방산 하나"""
    d = f'M{x},{y}'
    for j in range(6):
        d += f' L{x + 5 + j * 6},{y + (-3 if j % 2 == 0 else 3)}'
    return path(d, 'none', FA, 1.8) + circle(x, y, 2.4, GLY[0], GLY[1], 1)


def fig_digest_steps():
    """영양소가 입, 위, 소장을 지나며 분해되는 과정"""
    xs = (60, 232, 392, 560)                  # 각 단계 그림의 가운데
    zones = (('입', '침'), ('위', '위액'), ('소장', '이자액·쓸개즙 등'))
    b = ''
    for k, (z, liq) in enumerate(zones):
        x0, x1 = xs[k] + 58, xs[k + 1] - 58
        b += rect(x0 - 8, 4, x1 - x0 + 16, 214, '#f7f8fb', '#dfe3ea', 6, 1)
        b += T((x0 + x1) / 2, 22, z, 12, DIG[1], weight=700) + T((x0 + x1) / 2, 36, f'({liq})', 9, MUTED)
    rows = (70, 130, 190)
    # 녹말: 포도당 구슬 사슬
    glu = [GLU]
    b += T(xs[0], rows[0] - 16, '녹말', 11, INK, weight=700) + _chain(xs[0] - 42, rows[0], 8, glu)
    b += _chain(xs[1] - 40, rows[0], 4, glu) + _chain(xs[1] + 12, rows[0] - 6, 2, glu) + _chain(xs[1] + 12, rows[0] + 7, 2, glu)
    b += T(xs[1], rows[0] + 26, '녹말 일부가 엿당으로', 9, MUTED)
    b += _chain(xs[2] - 40, rows[0], 4, glu) + _chain(xs[2] + 12, rows[0] - 6, 2, glu) + _chain(xs[2] + 12, rows[0] + 7, 2, glu)
    b += T(xs[2], rows[0] + 26, '변화 없음', 9, MUTED)
    for k in range(5):
        b += circle(xs[3] - 30 + k * 15, rows[0] + (k % 2) * 6 - 3, 5.5, GLU[0], GLU[1], 1)
    b += T(xs[3], rows[0] + 26, '포도당', 10.5, BLUE, weight=700)
    # 단백질: 여러 아미노산 사슬
    aa = AA
    b += T(xs[0], rows[1] - 16, '단백질', 11, INK, weight=700) + _chain(xs[0] - 42, rows[1], 8, aa)
    b += _chain(xs[1] - 42, rows[1], 8, aa) + T(xs[1], rows[1] + 26, '변화 없음', 9, MUTED)
    b += _chain(xs[2] - 44, rows[1], 3, aa) + _chain(xs[2] - 6, rows[1] - 6, 3, aa[3:] + aa[:3]) + _chain(xs[2] + 30, rows[1] + 5, 2, aa[1:])
    b += T(xs[2], rows[1] + 26, '짧은 사슬로', 9, MUTED)
    for k in range(5):
        b += circle(xs[3] - 30 + k * 15, rows[1] + (k % 2) * 6 - 3, 5.5, aa[k], AA_S, 1)
    b += T(xs[3], rows[1] + 26, '아미노산', 10.5, BLUE, weight=700)
    # 지방
    b += T(xs[0], rows[2] - 22, '지방', 11, INK, weight=700) + _fat(xs[0] - 22, rows[2])
    b += _fat(xs[1] - 22, rows[2]) + T(xs[1], rows[2] + 26, '변화 없음', 9, MUTED)
    b += _fat(xs[2] - 22, rows[2]) + T(xs[2], rows[2] + 26, '변화 없음', 9, MUTED)
    b += _fa(xs[3] - 40, rows[2] - 8) + _fa(xs[3] - 40, rows[2] + 6) + _fat(xs[3] + 12, rows[2], 1)
    b += T(xs[3], rows[2] + 26, '지방산 + 모노글리세리드', 10, BLUE, weight=700)
    # 단계 사이 화살표와 효소
    for r, labels in ((rows[0], ('아밀레이스', '', '아밀레이스 등')), (rows[1], ('', '펩신', '트립신 등')),
                      (rows[2], ('', '', '라이페이스'))):
        for k in range(3):
            x0, x1 = xs[k] + 52, xs[k + 1] - 52
            if k == 0:
                x0 = xs[0] + 54
            if labels[k]:
                b += arrow(x0 + 4, r, x1 - 4, r, BLUE, 1.8, 7) + T((x0 + x1) / 2, r - 7, labels[k], 9, INK, weight=700)
            else:
                b += line(x0 + 4, r, x1 - 4, r, '#b9c0cc', 1.2, '3 3')
    return svg(650, 222, b)


def fig_villus():
    """소장 융털에서의 흡수: 수용성 영양소 → 모세 혈관, 지용성 영양소 → 암죽관"""
    b = ''
    # 왼쪽: 소장 단면 (안쪽 벽에 주름과 융털)
    b += circle(80, 110, 70, '#f6c6b2', '#c9806a', 1.6) + circle(80, 110, 44, '#fff8f2', '#c9806a', 1.2)
    for k in range(24):
        a = math.radians(k * 15)
        x1, y1 = 80 + 44 * math.cos(a), 110 + 44 * math.sin(a)
        x2, y2 = 80 + 34 * math.cos(a), 110 + 34 * math.sin(a)
        b += line(x1, y1, x2, y2, '#d98f78', 3)
    b += T(80, 200, '소장의 단면', 10.5, INK, weight=700) + T(80, 214, '(안쪽 벽에 융털이 빽빽하다)', 9, MUTED)
    b += rect(108, 72, 22, 22, 'none', GRAY, 3, 1.2, ' stroke-dasharray="3 2"')
    b += path('M120,72 Q170,14 262,30', 'none', GRAY, 1.1, '3 2') + arrow(254, 28, 264, 31, GRAY, 1.1, 6)
    b += T(176, 30, '확대', 9, MUTED)
    # 오른쪽: 융털 하나를 크게
    cx, top, base = 330, 30, 196
    vill = f'M{cx - 54},{base} L{cx - 54},{top + 40} C{cx - 54},{top - 6} {cx + 54},{top - 6} {cx + 54},{top + 40} L{cx + 54},{base}'
    b += path(vill + 'Z', '#fbe2d4', '#c9806a', 1.6)
    b += path(f'M{cx - 46},{base} L{cx - 46},{top + 42} C{cx - 46},{top + 4} {cx + 46},{top + 4} {cx + 46},{top + 42} L{cx + 46},{base}',
              'none', '#e9b39d', 1, '2 3')
    # 모세 혈관 그물 (가장자리, 동맥 쪽 빨강 → 정맥 쪽 청보라)
    b += path(f'M{cx - 36},{base} L{cx - 36},{top + 44} C{cx - 36},{top + 14} {cx + 36},{top + 14} {cx + 36},{top + 44} L{cx + 36},{base}',
              'none', ART, 3)
    for k in range(5):
        y = top + 60 + k * 24
        b += path(f'M{cx - 36},{y} C{cx - 24},{y - 8} {cx - 16},{y + 8} {cx - 12},{y}', 'none', ART, 1.6)
        b += path(f'M{cx + 36},{y} C{cx + 24},{y - 8} {cx + 16},{y + 8} {cx + 12},{y}', 'none', VEN, 1.6)
    b += path(f'M{cx + 36},{base} L{cx + 36},{top + 44}', 'none', VEN, 3)
    # 암죽관 (가운데, 연노랑)
    b += path(f'M{cx - 7},{base} L{cx - 7},{top + 50} Q{cx},{top + 40} {cx + 7},{top + 50} L{cx + 7},{base}Z', '#fff6cf', '#c9a83a', 1.4)
    # 흡수 화살표
    b += T(156, 74, '수용성 영양소', 9, MUTED, 'start') + T(156, 88, '포도당, 아미노산', 10, BLUE, 'start', 700)
    b += arrow(158, 98, cx - 40, 104, BLUE, 2.4, 9)
    b += arrow(158, 134, cx - 10, 140, BLUE, 2.4, 9)
    b += T(156, 156, '지방산, 모노글리세리드', 10, BLUE, 'start', 700) + T(156, 170, '지용성 영양소', 9, MUTED, 'start')
    # 이름표
    R = cx + 84
    b += callout(cx + 36, 90, R, 70, '모세 혈관', 11, INK, 'start', True, GRAY, 700) + T(R, 84, '→ 간을 거쳐 심장으로', 9.5, MUTED, 'start')
    b += callout(cx + 4, 120, R, 130, '암죽관', 11, INK, 'start', True, GRAY, 700) + T(R, 144, '→ 림프관을 거쳐 심장으로', 9.5, MUTED, 'start')
    b += callout(cx + 50, 50, R, 30, '융털', 11, INK, 'start', True, GRAY, 700) + T(R, 44, '표면적을 넓혀 흡수를 돕는다.', 9.5, MUTED, 'start')
    b += T(cx, 214, '융털 하나를 크게 본 모습', 10, MUTED)
    return svg(650, 220, b)


def fig_tube():
    """탐구: 셀로판 튜브 속 녹말 용액에 침, 소화제, 증류수를 넣고 37 °C에 둔다."""
    b = ''
    for k, (cx, lab, what) in enumerate(((100, 'A', '녹말 용액 + 침'), (325, 'B', '녹말 용액 + 소화제 용액'),
                                         (550, 'C', '녹말 용액 + 증류수'))):
        top, bot = 22, 122
        b += rect(cx - 50, 6, 100, 5, '#c9ced8', '#8a94a6', 2, 1)                     # 걸쳐 놓은 유리 막대
        b += path(f'M{cx - 44},{top} L{cx - 42},{bot - 6} Q{cx - 42},{bot} {cx - 36},{bot} L{cx + 36},{bot} '
                  f'Q{cx + 42},{bot} {cx + 42},{bot - 6} L{cx + 44},{top}', 'none', '#7d8796', 1.6)
        b += path(f'M{cx - 43},{top + 18} L{cx - 42},{bot - 6} Q{cx - 42},{bot - 1} {cx - 36},{bot - 1} L{cx + 36},{bot - 1} '
                  f'Q{cx + 41},{bot - 1} {cx + 41},{bot - 6} L{cx + 42},{top + 18}Z', '#e9f3fb', 'none', 0)
        b += line(cx - 43, top + 18, cx + 42, top + 18, '#9cc3e0', 1)
        b += line(cx, 11, cx, 26, '#7d8796', 1.4) + rect(cx - 6, 24, 12, 6, '#7d8796', 'none', 1, 0)    # 집게
        b += path(f'M{cx - 4},30 L{cx - 13},40 L{cx - 13},104 Q{cx - 13},111 {cx - 6},111 L{cx + 6},111 '
                  f'Q{cx + 13},111 {cx + 13},104 L{cx + 13},40 L{cx + 4},30Z', '#f6f3ea', '#a9a190', 1.4)
        b += T(cx, 140, f'{lab}: {what}', 10.5, INK, weight=700)
    b += callout(112, 84, 178, 70, '셀로판 튜브', 9.5, INK, 'start')
    b += callout(128, 108, 178, 102, '증류수', 9.5, INK, 'start')
    b += T(325, 158, '세 비커를 37 °C 항온기에 30분 동안 둔다.', 10, MUTED)
    return svg(650, 164, b)


def _blood_tube(pts, c0, c1, w=9):
    """혈관(모세 혈관) 한 줄: 점들을 따라 색이 c0에서 c1로 바뀐다."""
    b = ''
    n = len(pts) - 1
    for k in range(n):
        (x0, y0), (x1, y1) = pts[k], pts[k + 1]
        b += line(x0, y0, x1, y1, mix(c0, c1, k / max(1, n - 1)), w)
    return b


def _arc_pts(cx, cy, r, a0, a1, n=16):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / n)))
            for k in range(n + 1)]


def _lung(cx, cy, flip=False):
    """폐 한쪽 (위가 좁고 아래가 넓은 모양). flip=True면 왼쪽 폐"""
    s = -1 if flip else 1
    d = (f'M{cx - 8 * s},{cy - 58} C{cx + 26 * s},{cy - 60} {cx + 40 * s},{cy + 10} {cx + 38 * s},{cy + 46} '
         f'C{cx + 30 * s},{cy + 54} {cx},{cy + 50} {cx - 16 * s},{cy + 46} C{cx - 20 * s},{cy + 10} {cx - 18 * s},{cy - 40} {cx - 8 * s},{cy - 58}Z')
    return path(d, '#f6c8c8', '#c46c6c', 1.5)


def fig_resp_system():
    """호흡계의 구조와 폐포"""
    b = ellipse(140, 30, 22, 25, SKIN, SKIN_D, 1.3)                                          # 머리
    b += path('M88,70 Q140,60 192,70 Q210,76 212,96 L208,204 L72,204 L68,96 Q70,76 88,70Z', SKIN, SKIN_D, 1.3)
    b += rect(130, 52, 20, 20, SKIN, 'none', 0, 0)
    b += path('M134,30 Q130,40 136,42', 'none', '#c98b6d', 1.4)                              # 코
    b += path('M138,40 L140,96', 'none', '#e0a0a0', 8) + path('M138,40 L140,96', 'none', '#fbe6e6', 4)   # 기관
    b += _lung(110, 148, True) + _lung(170, 148)
    for sgn in (-1, 1):
        b += path(f'M140,96 Q{140 + sgn * 14},104 {140 + sgn * 26},116', 'none', '#b55a5a', 4)
        for dx, dy in ((10, 18), (22, 38), (6, 46)):
            b += path(f'M{140 + sgn * 26},116 L{140 + sgn * (26 + dx)},{116 + dy}', 'none', '#b55a5a', 1.6)
    b += path('M72,200 Q140,176 208,200', 'none', '#b8906a', 3)                              # 가로막
    for (px, py, ty, nm) in ((134, 36, 28, '코'), (140, 76, 72, '기관'), (156, 104, 104, '기관지'), (196, 150, 150, '폐')):
        b += callout(px, py, 236, ty, nm, 10.5, INK, 'start', True, GRAY, 700)
    b += callout(180, 192, 236, 196, '가로막', 10.5, INK, 'start', True, GRAY, 700)
    # 폐포 확대
    sx, sy, sr = 190, 172, 9
    zx, zy, zr = 450, 118, 86
    b += circle(sx, sy, sr, 'none', GRAY, 1, '3 2')
    d = math.hypot(zx - sx, zy - sy)
    ux, uy = (zx - sx) / d, (zy - sy) / d
    c = (sr - zr) / d
    for sg in (-1, 1):                                                                       # 두 원의 바깥 접선
        nx, ny = c * ux - sg * math.sqrt(1 - c * c) * uy, c * uy + sg * math.sqrt(1 - c * c) * ux
        b += line(sx + sr * nx, sy + sr * ny, zx + zr * nx, zy + zr * ny, GRAY, 1, '3 2')
    b += circle(zx, zy, zr, '#fbfcff', '#c9d0dc', 1.2)
    b += path(f'M{zx - 70},{zy - 60} L{zx - 24},{zy - 16}', 'none', '#c46c6c', 7) + path(f'M{zx - 70},{zy - 60} L{zx - 24},{zy - 16}', 'none', '#fbe6e6', 3.5)
    alv = ((-14, -4), (6, -16), (16, 6), (-4, 18), (22, 28), (-22, 24), (34, -8), (0, 40))
    for (dx, dy) in alv:
        b += circle(zx + dx, zy + dy, 15, '#fbe6e6', '#c46c6c', 1.3)
    gx, gy = zx + 4, zy + 12                                                                 # 폐포 덩어리 중심
    for k, (dx, dy) in enumerate(alv):
        ax, ay = zx + dx, zy + dy
        a = math.degrees(math.atan2(ay - gy, ax - gx)) if (ax, ay) != (gx, gy) else 90
        if math.hypot(ax - gx, ay - gy) < 12:
            continue
        for (a0, a1, col) in ((a - 80, a, VEN), (a, a + 80, ART)):                     # 들어오는 피(파랑) → 나가는 피(빨강)
            (x0, y0), (x1, y1) = _arc_pts(ax, ay, 17, a0, a1, 1)
            b += path(f'M{x0:.1f},{y0:.1f} A17,17 0 0 1 {x1:.1f},{y1:.1f}', 'none', col, 2.4, extra=' stroke-linecap="round"')
    b += callout(zx + 6, zy - 22, 560, 40, '폐포', 10.5, INK, 'start', True, GRAY, 700)
    b += callout(zx + 50, zy - 6, 560, 120, '모세 혈관', 10.5, INK, 'start', True, GRAY, 700)
    return svg(650, 208, b)


def fig_gas():
    """폐포와 조직 세포에서의 기체 교환 (확산)"""
    b = T(150, 16, '(가) 폐포에서', 12, INK, weight=700) + T(490, 16, '(나) 조직 세포에서', 12, INK, weight=700)
    # (가) 폐포 + 아래쪽을 감싸는 모세 혈관
    cx, cy = 150, 82
    b += rect(cx - 9, 24, 18, 14, '#f2f8ff', '#d79a9a', 4, 1.3)                      # 세기관지
    b += circle(cx, cy, 50, '#f2f8ff', '#d79a9a', 1.6)
    b += rect(cx - 7.5, 30, 15, 6, '#f2f8ff', 'none', 0, 0)
    b += T(cx, cy - 22, '폐포 (공기)', 10.5, INK, weight=700)
    b += _blood_tube(_arc_pts(cx, cy, 60, 172, 8, 20), VEN, ART, 10)
    b += T(cx - 68, cy + 22, '산소가 적은', 9.5, VEN, 'end', 700) + T(cx - 68, cy + 35, '혈액', 9.5, VEN, 'end', 700)
    b += T(cx + 68, cy + 22, '산소가 많은', 9.5, ART, 'start', 700) + T(cx + 68, cy + 35, '혈액', 9.5, ART, 'start', 700)
    b += arrow(cx - 22, cy + 8, cx - 26, cy + 60, BLUE, 2.2, 8) + T(cx - 24, cy - 2, '산소', 9.5, BLUE, weight=700)
    b += arrow(cx + 26, cy + 60, cx + 22, cy + 8, BLUE, 2.2, 8) + T(cx + 22, cy - 2, '이산화 탄소', 9.5, BLUE, weight=700)
    b += T(cx, cy + 84, '모세 혈관', 10, MUTED)
    # (나) 조직 세포 사이를 지나는 모세 혈관
    ox = 340
    b += _blood_tube([(ox + k * 20, 98) for k in range(16)], ART, VEN, 12)
    for (x, y) in ((ox + 90, 50), (ox + 220, 50), (ox + 150, 148)):
        b += ellipse(x, y, 38, 22, CYTO, MEMB, 1.4) + ellipse(x - 12, y, 8, 6, NUC[0], NUC[1], 1) + mito(x + 16, y - 5, 14, 7, 20)
    for k, (x, up) in enumerate(((ox + 80, True), (ox + 210, True), (ox + 140, False))):
        y0, y1 = (90, 68) if up else (106, 128)
        b += arrow(x, y0, x, y1, BLUE, 2.2, 8) + arrow(x + 22, y1, x + 22, y0, BLUE, 2.2, 8)
    b += T(ox + 74, 84, '산소', 10, BLUE, 'end', 700) + T(ox + 108, 84, '이산화 탄소', 10, BLUE, 'start', 700)
    b += T(ox + 4, 126, '산소가 많은 혈액', 9.5, ART, 'start', 700) + T(ox + 300, 126, '산소가 적은 혈액', 9.5, VEN, 'end', 700)
    b += T(ox + 150, 186, '조직 세포', 10, MUTED)
    return svg(650, 190, b)


def fig_circulation():
    """온몸 순환과 폐순환 (심장의 오른쪽 = 그림의 왼쪽)"""
    b = ''
    # 폐와 온몸의 모세 혈관
    b += rect(236, 10, 178, 52, '#eef6ff', '#9cb8d8', 8, 1.3)
    b += T(325, 32, '폐의 모세 혈관', 11.5, INK, weight=700) + T(325, 49, '이산화 탄소를 내보내고 산소를 받는다.', 9, MUTED)
    b += rect(236, 236, 178, 52, CYTO, MEMB, 8, 1.3)
    b += T(325, 258, '온몸의 모세 혈관', 11.5, INK, weight=700) + T(325, 275, '산소·영양소를 주고 이산화 탄소를 받는다.', 9, MUTED)
    # 혈관: (선, 색, 화살표 위치)
    def vessel(pts, c, w=7, bridge=False):
        d = 'M' + ' L'.join(f'{x},{y}' for x, y in pts)
        out = path(d, 'none', '#ffffff', w + 6) if bridge else ''
        return out + path(d, 'none', c, w)
    b += vessel([(256, 170), (206, 170), (206, 36), (236, 36)], VEN)                     # 폐동맥
    b += vessel([(414, 36), (444, 36), (444, 122), (394, 122)], ART)                     # 폐정맥
    b += vessel([(394, 170), (470, 170), (470, 262), (414, 262)], ART)                   # 대동맥
    b += vessel([(236, 262), (180, 262), (180, 122), (256, 122)], VEN, bridge=True)      # 대정맥
    for (x1, y1, x2, y2, c) in ((206, 110, 206, 92, VEN), (444, 70, 444, 88, ART), (470, 200, 470, 218, ART),
                                (180, 214, 180, 196, VEN), (228, 36, 236, 36, VEN), (402, 122, 394, 122, ART),
                                (422, 262, 414, 262, ART), (248, 122, 256, 122, VEN)):
        b += arrow(x1, y1, x2, y2, c, 0.1, 13)
    # 심장 (네 방)
    b += rect(256, 100, 69, 44, '#e6e8f8', '#7d86c9', 6, 1.4) + rect(325, 100, 69, 44, '#fbe3e1', '#c97a73', 6, 1.4)
    b += rect(256, 144, 69, 52, '#e6e8f8', '#7d86c9', 6, 1.4) + rect(325, 144, 69, 52, '#fbe3e1', '#c97a73', 6, 1.4)
    b += T(290, 126, '우심방', 10.5, INK, weight=700) + T(360, 126, '좌심방', 10.5, INK, weight=700)
    b += T(290, 174, '우심실', 10.5, INK, weight=700) + T(360, 174, '좌심실', 10.5, INK, weight=700)
    b += arrow(290, 134, 290, 156, VEN, 1.8, 7) + arrow(360, 134, 360, 156, ART, 1.8, 7)
    # 이름표
    b += T(212, 76, '폐동맥', 10.5, VEN, 'start', 700) + T(172, 190, '대정맥', 10.5, VEN, 'end', 700)
    b += T(452, 80, '폐정맥', 10.5, ART, 'start', 700) + T(478, 214, '대동맥', 10.5, ART, 'start', 700)
    b += T(325, 84, '폐순환', 11, BLUE, weight=700) + T(325, 222, '온몸 순환', 11, BLUE, weight=700)
    # 범례
    b += line(520, 24, 548, 24, ART, 6) + T(556, 28, '산소가 많은 혈액', 9.5, INK, 'start')
    b += line(520, 44, 548, 44, VEN, 6) + T(556, 48, '산소가 적은 혈액', 9.5, INK, 'start')
    b += T(20, 24, '심장을 앞에서 본 모습이라', 9, MUTED, 'start') + T(20, 38, '심장의 오른쪽(우심방·우심실)이', 9, MUTED, 'start')
    b += T(20, 52, '그림의 왼쪽에 있다.', 9, MUTED, 'start')
    return svg(650, 294, b)


# ── 4. 배설계 ────────────────────────────────────────────
def fig_waste():
    """영양소가 세포 호흡으로 분해될 때 생기는 노폐물과 그 노폐물이 나가는 길"""
    b = ''
    for k, nm in enumerate(('탄수화물', '지방', '단백질')):
        y = 16 + k * 48
        b += node(0, y, 92, 34, nm, '#ffffff', '#9aa7c2', INK, 11)
        b += arrow(94, y + 17, 134, 82 + (k - 1) * 22, BLUE, 1.8, 7)
    b += node(136, 14, 104, 132, '세포 호흡', CYTO, MEMB, INK, 12, sub='(조직 세포)', subsize=9.5)
    prods = (('이산화 탄소', 16), ('물', 64), ('암모니아', 112))
    for nm, y in prods:
        b += node(282, y, 104, 34, nm, '#ffffff', '#9aa7c2', INK, 11)
        b += arrow(242, 80 + (y - 64) * 0.55, 280, y + 17, BLUE, 1.8, 7)
    b += T(334, 160, '암모니아는 단백질이', 9, MUTED) + T(334, 173, '분해될 때만 생긴다.', 9, MUTED)
    # 나가는 곳
    b += node(526, 8, 124, 46, '폐 (호흡계)', RES[0], RES[1], RES[1], 11, sub='날숨으로 나간다.', subsize=9)
    b += node(526, 96, 124, 46, '콩팥 (배설계)', EXC[0], EXC[1], EXC[1], 11, sub='오줌으로 나간다.', subsize=9)
    b += node(418, 112, 54, 34, '간', DIG[0], DIG[1], DIG[1], 11)
    b += arrow(388, 33, 524, 31, BLUE, 1.8, 7)
    b += arrow(388, 76, 524, 44, BLUE, 1.8, 7) + arrow(388, 86, 524, 112, BLUE, 1.8, 7)
    b += arrow(388, 129, 416, 129, BLUE, 1.8, 7)
    b += arrow(474, 129, 524, 125, BLUE, 1.8, 7) + T(499, 145, '요소', 10, BLUE, weight=700)
    b += T(462, 166, '독성이 강한 암모니아를', 9, MUTED) + T(462, 179, '독성이 약한 요소로 바꾼다.', 9, MUTED)
    b += T(588, 166, '물은 땀(피부)으로도', 9, MUTED) + T(588, 179, '나간다.', 9, MUTED)
    return svg(650, 184, b)


def _kidney(cx, cy, flip=False):
    """콩팥 (강낭콩 모양). flip=True면 오목한 쪽이 왼쪽"""
    s = -1 if flip else 1
    d = (f'M{cx},{cy - 34} C{cx - 30 * s},{cy - 36} {cx - 34 * s},{cy + 30} {cx},{cy + 34} '
         f'C{cx + 16 * s},{cy + 34} {cx + 22 * s},{cy + 22} {cx + 16 * s},{cy + 10} '
         f'C{cx + 10 * s},{cy + 4} {cx + 10 * s},{cy - 4} {cx + 16 * s},{cy - 10} '
         f'C{cx + 22 * s},{cy - 22} {cx + 16 * s},{cy - 34} {cx},{cy - 34}Z')
    return path(d, '#d98b74', '#9e4f3c', 1.5) + path(d.replace('Z', ''), 'none', '#f0b7a3', 0)


def fig_kidney():
    """(가) 배설계의 구조, (나) 콩팥에서 오줌이 만들어지는 과정(네프론)"""
    b = T(130, 14, '(가) 배설계', 12, INK, weight=700) + T(470, 14, '(나) 오줌이 만들어지는 과정', 12, INK, weight=700)
    # (가)
    ax, vx = 124, 138
    b += line(ax, 26, ax, 150, ART, 6) + line(vx, 26, vx, 150, VEN, 6)
    for kx, flip in ((62, False), (200, True)):
        b += _kidney(kx, 84, flip)
        hx = kx + (14 if not flip else -14)
        b += line(hx, 78, ax if not flip else vx, 78, ART if not flip else VEN, 3.4)
        b += line(hx, 88, vx if not flip else ax, 88, VEN if not flip else ART, 3.4)
        b += path(f'M{hx},{96} C{hx + (12 if not flip else -12)},{140} {131 + (-14 if not flip else 14)},{150} {131 + (-12 if not flip else 12)},{176}',
                  'none', '#e0b64a', 3.6)
    b += path('M106,176 C106,160 156,160 156,176 C158,196 146,206 131,206 C116,206 104,196 106,176Z', '#f6d98a', '#b8901c', 1.5)
    b += line(131, 206, 131, 232, '#e0b64a', 3.6)
    b += callout(48, 70, 12, 40, '콩팥', 10.5, INK, 'start', True, GRAY, 700)
    b += callout(94, 140, 30, 150, '오줌관', 10.5, INK, 'end', True, GRAY, 700)
    b += callout(152, 192, 210, 196, '방광', 10.5, INK, 'start', True, GRAY, 700)
    b += callout(131, 226, 180, 230, '요도', 10.5, INK, 'start', True, GRAY, 700)
    b += T(ax - 4, 42, '동맥', 9, ART, 'end', 700) + T(vx + 4, 42, '정맥', 9, VEN, 'start', 700)
    # (나) 네프론 (사구체 + 보먼주머니 + 세뇨관 + 집합관, 세뇨관을 둘러싼 모세 혈관)
    b += path('M366,54 C312,44 312,124 366,114', '#eef4fb', '#7d8796', 1.8)
    for k in range(6):
        a = math.radians(k * 60)
        b += circle(350 + 10 * math.cos(a), 84 + 10 * math.sin(a), 7, '#f3a59c', ART, 1.2)
    b += line(302, 78, 340, 78, ART, 4) + line(354, 98, 360, 136, ART, 3)
    tub = 'M366,62 C400,52 420,74 450,66 L600,66 L600,204'
    b += path(tub, 'none', '#7d8796', 9) + path(tub, 'none', '#fff8df', 6)
    b += path('M360,136 C400,124 430,112 460,110 L570,110 L570,204', 'none', mix(ART, VEN, 0.5), 3.2)
    b += arrow(346, 78, 368, 62, BLUE, 2.2, 8) + T(334, 40, '① 여과', 10.5, BLUE, weight=700)
    b += arrow(450, 72, 450, 104, BLUE, 2.2, 8) + T(450, 132, '② 재흡수', 10.5, BLUE, weight=700)
    b += T(450, 146, '포도당·아미노산·물', 9, MUTED)
    b += arrow(535, 104, 535, 72, BLUE, 2.2, 8) + T(535, 132, '③ 분비', 10.5, BLUE, weight=700)
    b += T(535, 146, '노폐물 일부', 9, MUTED)
    b += arrow(600, 196, 600, 226, BLUE, 2.2, 8) + T(608, 222, '오줌', 10.5, BLUE, 'start', 700)
    b += T(608, 150, '집합관', 10, INK, 'start', 700)
    b += callout(342, 92, 306, 166, '사구체', 10, INK, 'start', True, GRAY, 700)
    b += callout(322, 108, 306, 188, '보먼주머니', 10, INK, 'start', True, GRAY, 700)
    b += callout(510, 66, 510, 40, '세뇨관', 10, INK, 'middle', True, GRAY, 700)
    b += callout(404, 122, 416, 186, '모세 혈관', 10, INK, 'middle', True, GRAY, 700)
    return svg(650, 240, b)


# ── 5. 기관계의 통합적 작용 ─────────────────────────────
def fig_integration():
    """기관계의 통합적 작용"""
    b = rect(66, 34, 568, 236, 'none', '#9aa7c2', 16, 1.4, ' stroke-dasharray="6 4"')
    b += T(80, 54, '우리 몸', 10.5, MUTED, 'start', 700)
    for (x, y, w, h), c, nm, sub in (((84, 128, 136, 54), DIG, '소화계', '입, 위, 소장, 대장, 간, 이자'),
                                     ((262, 48, 136, 50), RES, '호흡계', '코, 기관, 폐'),
                                     ((262, 128, 136, 54), CIR, '순환계', '심장, 혈관, 혈액'),
                                     ((262, 206, 136, 50), EXC, '배설계', '콩팥, 오줌관, 방광, 요도')):
        b += rect(x, y, w, h, c[0], c[1], 8, 1.6) + T(x + w / 2, y + 21, nm, 12.5, c[1], weight=700) + T(x + w / 2, y + 39, sub, 9, MUTED)
    b += rect(490, 128, 128, 54, CYTO, MEMB, 8, 1.6) + T(554, 150, '조직 세포', 12.5, INK, weight=700) + T(554, 168, '세포 호흡 → ATP', 9.5, MUTED)
    # 바깥 ↔ 호흡계, 호흡계 ↔ 순환계
    b += arrow(312, 4, 312, 46, BLUE, 2, 8) + T(306, 18, '산소', 10, BLUE, 'end', 700)
    b += arrow(350, 46, 350, 4, BLUE, 2, 8) + T(356, 18, '이산화 탄소, 수증기', 10, BLUE, 'start', 700)
    b += arrow(312, 100, 312, 126, BLUE, 2, 7) + T(306, 117, '산소', 9.5, BLUE, 'end', 700)
    b += arrow(350, 126, 350, 100, BLUE, 2, 7) + T(356, 117, '이산화 탄소', 9.5, BLUE, 'start', 700)
    # 바깥 → 소화계 → 순환계, 소화계 → 바깥
    b += arrow(8, 145, 82, 145, BLUE, 2, 8) + T(10, 138, '음식물', 10, BLUE, 'start', 700)
    b += arrow(222, 155, 260, 155, BLUE, 2, 8) + T(241, 148, '영양소', 9.5, BLUE, weight=700)
    b += arrow(108, 184, 108, 292, BLUE, 2, 8) + T(114, 288, '흡수되지 않은 찌꺼기(대변)', 9.5, BLUE, 'start', 700)
    # 순환계 ↔ 조직 세포
    b += arrow(400, 144, 488, 144, BLUE, 2, 8) + T(444, 137, '영양소, 산소', 9.5, BLUE, weight=700)
    b += arrow(488, 166, 400, 166, BLUE, 2, 8) + T(444, 196, '이산화 탄소, 노폐물', 9.5, BLUE, weight=700)
    # 순환계 → 배설계 → 바깥
    b += arrow(330, 184, 330, 204, BLUE, 2, 7) + T(338, 198, '요소, 물', 9.5, BLUE, 'start', 700)
    b += arrow(330, 258, 330, 292, BLUE, 2, 8) + T(338, 288, '오줌', 10, BLUE, 'start', 700)
    return svg(650, 298, b)


def _runner(x, y, s=1.0, c='#5b6578'):
    """달리는 사람 (선 그림). (x, y) = 허리"""
    st = ' stroke-linecap="round" stroke-linejoin="round"'
    b = circle(8, -52, 9, c, 'none', 0)
    b += path('M4,-40 L-2,0', 'none', c, 7, extra=st)                               # 몸통
    b += path('M3,-34 L18,-20 L30,-30', 'none', c, 5, extra=st)                     # 앞팔
    b += path('M1,-34 L-14,-24 L-24,-34', 'none', c, 5, extra=st)                   # 뒤팔
    b += path('M-2,0 L14,18 L8,40', 'none', c, 6, extra=st)                         # 앞다리
    b += path('M-2,0 L-14,20 L-32,24', 'none', c, 6, extra=st)                      # 뒷다리
    return group(b, x, y, s)


def fig_marathon():
    """마라톤을 할 때 여러 기관계에서 일어나는 생리적 변화"""
    cx, cy = 325, 112
    b = circle(cx, cy, 58, '#f3f5f9', '#c9d0dc', 1.2) + _runner(cx, cy + 6, 1.0)
    b += T(cx, cy + 74, '근육 세포: ATP 사용 증가', 10, INK, weight=700) + T(cx, cy + 88, '→ 세포 호흡 증가', 10, INK, weight=700)
    cards = ((8, 8, RES, '호흡계', '호흡이 빨라진다.', '산소를 더 많이 받아들이고|이산화 탄소를 더 많이 내보낸다.'),
             (452, 8, CIR, '순환계', '심장 박동이 빨라진다.', '산소와 영양소를 근육으로|더 빨리 운반한다.'),
             (8, 128, DIG, '소화계', '달리는 중에 음식물을 먹는다.', '소화·흡수한 영양소로|에너지를 보충한다.'),
             (452, 128, EXC, '배설계', '오줌이 적고 진해진다.', '땀으로 물을 많이 잃고|요소 농도가 높은 오줌이 생긴다.'))
    for x, y, c, nm, head, body in cards:
        b += rect(x, y, 190, 100, c[0], c[1], 8, 1.4)
        b += T(x + 12, y + 22, nm, 12, c[1], 'start', 700) + T(x + 12, y + 44, head, 10.5, INK, 'start', 700)
        for k, ln in enumerate(body.split('|')):
            b += T(x + 12, y + 64 + k * 15, ln, 9.5, MUTED, 'start')
        ex = x + 190 if x < cx else x
        b += line(ex, y + 50, cx + (-60 if x < cx else 60), cy + (-24 if y < 100 else 24), '#b9c0cc', 1.4, '4 3')
    b += T(cx, 16, '피부: 땀을 흘려 체온을 낮춘다.', 9.5, MUTED)
    return svg(650, 232, b)


# ── 단원 마무리 문제용 그림 (side()로 보기 옆에 놓는 작은 그림) ──
def fig_q_villus():
    """문제: 융털의 A(암죽관), B(모세 혈관)"""
    cx, top, base = 120, 14, 150
    b = path(f'M{cx - 46},{base} L{cx - 46},{top + 36} C{cx - 46},{top - 4} {cx + 46},{top - 4} {cx + 46},{top + 36} L{cx + 46},{base}Z',
             '#fbe2d4', '#c9806a', 1.5)
    b += path(f'M{cx - 30},{base} L{cx - 30},{top + 40} C{cx - 30},{top + 14} {cx + 30},{top + 14} {cx + 30},{top + 40} L{cx + 30},{base}',
              'none', INK, 2.4)
    for k in range(4):
        y = top + 52 + k * 22
        b += path(f'M{cx - 30},{y} C{cx - 20},{y - 7} {cx - 14},{y + 7} {cx - 10},{y}', 'none', INK, 1.3)
        b += path(f'M{cx + 30},{y} C{cx + 20},{y - 7} {cx + 14},{y + 7} {cx + 10},{y}', 'none', INK, 1.3)
    b += path(f'M{cx - 6},{base} L{cx - 6},{top + 46} Q{cx},{top + 38} {cx + 6},{top + 46} L{cx + 6},{base}Z', '#ffffff', INK, 1.3)
    b += callout(cx + 2, 100, cx + 76, 74, 'A', 12, INK, 'start', True, GRAY, 700)
    b += callout(cx - 30, 120, cx - 80, 100, 'B', 12, INK, 'end', True, GRAY, 700)
    b += T(cx, 168, '융털', 10.5, MUTED)
    return svg(230, 174, b)


def fig_q_integ():
    """문제: 기관계 A~D(소화계, 호흡계, 순환계, 배설계)와 물질 ㉠(영양소), ㉡(요소 등)"""
    b = ''
    for (x, y, w, h, t) in ((130, 40, 64, 30, 'B'), (130, 96, 64, 34, 'C'), (130, 158, 64, 30, 'D'),
                            (24, 96, 64, 34, 'A')):
        b += rect(x, y, w, h, '#ffffff', INK, 6, 1.4) + T(x + w / 2, y + h / 2 + 5, t, 13, INK, weight=700)
    b += rect(250, 96, 80, 34, CYTO, MEMB, 6, 1.4) + T(290, 117, '조직 세포', 10.5, INK, weight=700)
    b += arrow(146, 2, 146, 38, BLUE, 1.8, 7) + T(140, 16, '산소', 9.5, BLUE, 'end', 700)
    b += arrow(178, 38, 178, 2, BLUE, 1.8, 7) + T(184, 16, '이산화 탄소', 9.5, BLUE, 'start', 700)
    b += arrow(146, 72, 146, 94, BLUE, 1.8, 6) + arrow(178, 94, 178, 72, BLUE, 1.8, 6)
    b += arrow(0, 106, 22, 106, BLUE, 1.8, 6)
    b += arrow(90, 113, 128, 113, BLUE, 1.8, 7) + T(109, 106, '㉠', 11, BLUE, weight=700)
    b += arrow(56, 132, 56, 192, BLUE, 1.8, 7) + T(62, 188, '대변', 9.5, BLUE, 'start', 700)
    b += arrow(196, 106, 248, 106, BLUE, 1.8, 7) + arrow(248, 122, 196, 122, BLUE, 1.8, 7)
    b += arrow(162, 132, 162, 156, BLUE, 1.8, 7) + T(170, 148, '㉡', 11, BLUE, 'start', 700)
    b += arrow(162, 190, 162, 210, BLUE, 1.8, 7) + T(170, 206, '오줌', 9.5, BLUE, 'start', 700)
    return svg(334, 214, b)


def fig_q_circ():
    """문제: 혈액 순환 경로의 혈관 A(폐동맥), B(폐정맥), C(대동맥), D(대정맥). 색 없이 그린다."""
    b = rect(92, 4, 116, 32, '#f3f5f9', '#9aa7c2', 6, 1.2) + T(150, 25, '폐', 11, INK, weight=700)
    b += rect(92, 168, 116, 32, '#f3f5f9', '#9aa7c2', 6, 1.2) + T(150, 189, '온몸', 11, INK, weight=700)
    def vessel(pts, bridge=False):
        d = 'M' + ' L'.join(f'{x},{y}' for x, y in pts)
        return (path(d, 'none', '#ffffff', 9) if bridge else '') + path(d, 'none', '#6b7280', 4)
    b += vessel([(108, 114), (70, 114), (70, 20), (92, 20)])
    b += vessel([(208, 20), (236, 20), (236, 84), (192, 84)])
    b += vessel([(192, 114), (262, 114), (262, 184), (208, 184)])
    b += vessel([(92, 184), (46, 184), (46, 84), (108, 84)], True)
    for (x1, y1, x2, y2) in ((70, 64, 70, 52), (236, 44, 236, 56), (262, 146, 262, 158), (46, 140, 46, 128),
                             (86, 20, 92, 20), (198, 84, 192, 84), (214, 184, 208, 184), (102, 84, 108, 84)):
        b += arrow(x1, y1, x2, y2, '#6b7280', 0.1, 10)
    b += rect(108, 70, 42, 28, '#ffffff', INK, 4, 1.2) + rect(150, 70, 42, 28, '#ffffff', INK, 4, 1.2)
    b += rect(108, 98, 42, 32, '#ffffff', INK, 4, 1.2) + rect(150, 98, 42, 32, '#ffffff', INK, 4, 1.2)
    b += T(129, 88, '우심방', 8.5, INK) + T(171, 88, '좌심방', 8.5, INK) + T(129, 118, '우심실', 8.5, INK) + T(171, 118, '좌심실', 8.5, INK)
    b += T(78, 50, 'A', 12, INK, 'start', 700) + T(228, 56, 'B', 12, INK, 'end', 700)
    b += T(270, 152, 'C', 12, INK, 'start', 700) + T(38, 140, 'D', 12, INK, 'end', 700)
    return svg(284, 204, b)


# ── 간: 여러 기관계를 돕는 기관 ──────────────────────────────
def fig_liver():
    """간이 하는 일 네 가지와 관련된 기관계"""
    cx, cy = 325, 92
    liver = ('M-40,-4 C-20,-24 28,-22 40,-10 C38,8 26,16 8,20 C-14,24 -34,20 -42,8Z')
    b = group(path(liver, '#c56a5c', '#7d3329', 0.7), cx, cy, 2.1)
    b += group(ellipse(0, 0, 6, 9, '#9cc46a', '#5f8a2f', 0.6, -25), cx - 30, cy + 46, 1.4)     # 쓸개
    b += T(cx + 4, cy - 2, '간', 15, '#fff', weight=700)
    b += T(cx - 46, cy + 66, '쓸개', 9.5, '#5f8a2f', 'end', 700)
    W, Hh = 206, 62
    cards = ((0, 0, DIG, '쓸개즙을 만든다', '쓸개에 저장했다가 소장으로 보내|지방의 소화를 돕는다. (소화계)', (cx - 84, cy - 26)),
             (0, 112, EXC, '암모니아를 요소로 바꾼다', '요소는 혈액을 따라 콩팥으로 가서|오줌으로 나간다. (배설계)', (cx - 78, cy + 12)),
             (444, 0, CIR, '포도당을 저장한다', '포도당을 글라이코젠으로 바꾸어 두었다가|필요할 때 다시 혈액으로 내보낸다.', (cx + 82, cy - 22)),
             (444, 112, ('#eef0f4', '#6b7486'), '해로운 물질을 해독한다', '알코올, 약물 같은 물질을|덜 해로운 물질로 바꾼다.', (cx + 78, cy + 16)))
    for (x, y, c, title, sub, (px, py)) in cards:
        b += _sys_box(x, y, W, Hh, c, title, sub, 11.5)
        ex = x + W if x == 0 else x
        b += line(px, py, ex, y + Hh / 2, GRAY, 1.1) + circle(px, py, 2.4, GRAY, 'none', 0)
    b += arrow(cx + 40, 196, cx + 40, cy + 38, BLUE, 1.8)
    b += T(cx + 50, 186, '소장에서 흡수한 영양소', 9.5, BLUE, 'start', 700) + T(cx + 50, 198, '(혈액을 따라 간으로 먼저 온다.)', 9, MUTED, 'start')
    return svg(650, 200, b)
