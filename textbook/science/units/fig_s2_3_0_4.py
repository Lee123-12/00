"""통합과학2 Ⅲ-04 과학 관련 사회적 쟁점과 과학 윤리 그림. 색 약속: 과학 파랑, 경제 주황, 환경 초록, 사회와 윤리 보라. 지켜야 할 것 초록(GOOD), 문제 빨강(WARN)"""
import math

from draw import BLUE, GRAY, INK, MUTED, T, arrow, car, circle, ellipse, group, line, path, poly, rect, svg
from energy import home, nuclear, turbine
from fossil import shrew
from geo import bird, clip, cloud, fish, grad, waves
from icons import person, phone
from tech import AI, GOOD, STEEL, STEEL_D, WARN, magnifier, monitor, syringe
from units.fig_s2_2_1_1 import CARD_L, SKY
from units.fig_s2_2_1_3 import _row
from units.fig_s2_3_0_1 import _dna

SCI, ECO, ENV, ETH = BLUE, '#c77a14', GOOD, '#7a57b8'
PANEL, SEA, SAND = '#f5f8fd', '#8cc3ea', '#e9d9b4'
GENE = '#d0356b'


# ── 도구 ──────────────────────────────────────────────────
def _boat(x, y, s=1.0):
    """고기잡이배(앞이 왼쪽). (x, y) = 물에 닿는 가운데, 길이 60"""
    b = path('M-32,-12 H26 L20,3 H-20Z', '#ffffff', STEEL_D, 1.4) + path('M-29,-8 H24.4', 'none', '#d2453b', 3) + rect(2, -27, 17, 15, '#e8edf6', STEEL_D, 1.5, 1.2) + rect(5, -23.6, 5, 5, '#7fb9e6', STEEL_D, 0.5, 0.8) + rect(12, -23.6, 5, 5, '#7fb9e6', STEEL_D, 0.5, 0.8)
    b += line(-10, -12, -10, -40, STEEL_D, 1.8) + line(-10, -38, -31, -17, STEEL_D, 1.2) + path('M-31,-17 V-3', 'none', STEEL_D, 0.8)
    return group(b, x, y, s)


def _corn(x, y, s=1.0, plain=False):
    """옥수수 이삭. (x, y) = 아래 가운데, 키 54"""
    f, d, lf, ld = ('#ffffff', INK, '#dfe3ea', INK) if plain else ('#f7cf4a', '#a8781a', '#7dbb63', '#3f7f3a')
    b = path('M0,-54 C11,-50 13,-26 9,-6 H-9 C-13,-26 -11,-50 0,-54Z', f, d, 1.3)
    b += ''.join(line(-9.6 + 0.9 * abs(k - 3), -10 - 6 * k, 9.6 - 0.9 * abs(k - 3), -10 - 6 * k, d, 0.7) for k in range(6)) + path('M-4,-50 C-6,-34 -5,-18 -4,-6 M4,-50 C6,-34 5,-18 4,-6 M0,-54 V-6', 'none', d, 0.7)
    b += path('M0,0 C-9,-4 -17,-18 -15,-36 C-7,-28 -3,-14 0,0Z', lf, ld, 1.2) + path('M0,0 C9,-4 17,-18 15,-36 C7,-28 3,-14 0,0Z', lf, ld, 1.2)
    return group(b, x, y, s)


def _mouse(x, y, s=1.0, left=False):
    """흰쥐"""
    return shrew(x, y, s, left, '#ffffff', '#6b7488')


def _scissors(x, y, s=1.0, rot=0):
    """가위. (x, y) = 두 날이 만나는 못, 날이 아래를 향한다"""
    b = path('M-1.8,-3 L5,22 L0.6,3Z M1.8,-3 L-5,22 L-0.6,3Z', STEEL, STEEL_D, 1.1) + path('M0,0 L-6,-9 M0,0 L6,-9', 'none', STEEL_D, 2.6)
    return group(b + circle(-8.6, -14, 5.4, 'none', WARN, 2.8) + circle(8.6, -14, 5.4, 'none', WARN, 2.8) + circle(0, 0, 1.6, '#ffffff', STEEL_D, 1), x, y, s, rot)


def _pen(x, y, s=1.0, rot=0, c='#f2a93b'):
    """연필. (x, y) = 심의 끝, rot = 0일 때 위로 곧게 선다"""
    return group(poly([(0, 0), (-3.4, -8), (3.4, -8)], '#f3dcb6', INK, 0.9) + rect(-3.4, -34, 6.8, 26, c, INK, 0, 0.9) + rect(-3.4, -39, 6.8, 5, '#e88a8a', INK, 1.5, 0.9) + poly([(0, 0), (-1.2, -2.8), (1.2, -2.8)], INK), x, y, s, rot)


def _sheet(x, y, w, h, n=3, c='#aab6ca', top=9, gap=7):
    """글이 적힌 종이. (x, y) = 왼쪽 위"""
    return rect(x, y, w, h, '#ffffff', STEEL_D, 2, 1.2) + ''.join(line(x + 5, y + top + gap * k, x + w - (5 if k < n - 1 else w * 0.42), y + top + gap * k, c, 1.6) for k in range(n))


def _bubble(x, y, w, h, tx, ty, c=CARD_L, bg='#ffffff', sw=1.2):
    """말풍선. (tx, ty) = 꼬리의 끝(왼쪽에 있으면 왼쪽 옆에 꼬리를 단다)"""
    if tx < x and y < ty < y + h:
        return poly([(x, ty - 5), (x, ty + 6), (tx, ty)], bg, c, sw) + rect(x, y, w, h, bg, c, 7, sw) + rect(x - 1.6, ty - 4.4, 3.2, 9.8, bg, 'none', 0, 0)
    k = max(x + 14, min(x + w - 14, tx))
    up = ty < y
    e = y if up else y + h
    tail = poly([(k - 6, e), (k + 6, e), (tx, ty)], bg, c, sw)
    return tail + rect(x, y, w, h, bg, c, 7, sw) + rect(k - 5.4, e - 1.6, 10.8, 3.2, bg, 'none', 0, 0)


def _baby(x, y, s=1.0):
    """포대기에 싸인 아기. (x, y) = 가운데, 길이 58"""
    b = path('M-29,2 C-30,-12 -14,-15 0,-14 C16,-14 29,-9 29,2 C29,12 14,15 -2,14 C-18,14 -28,12 -29,2Z', '#cfe0f7', '#4a6ea8', 1.3) + path('M-4,-14 C4,-4 4,5 -3,14 M10,-13 C16,-4 16,4 9,14', 'none', '#4a6ea8', 1)
    b += circle(-16, 0, 10.4, '#f6d7bb', '#a8764a', 1.1) + path('M-20.4,-1 q1.8,2 3.6,0 M-14.6,-1 q1.8,2 3.6,0', 'none', INK, 1.1) + path('M-18,4.6 q2.2,2 4.4,0', 'none', '#a8504a', 1.2) + path('M-18,-10 q2,-4 5,-2', 'none', '#7a5630', 1.4)
    return group(b, x, y, s)


def _spray(x, y, s=1.0, c='#5aa5e6'):
    """스프레이 통. (x, y) = 바닥 가운데, 키 48. 왼쪽으로 뿜는다"""
    return group(rect(-9, -36, 18, 36, c, STEEL_D, 2.5, 1.2) + path('M-9,-36 Q-8,-42 -4,-42 H4 Q8,-42 9,-36Z', STEEL, STEEL_D, 1.1) + rect(-3.4, -48, 6.8, 6, '#ffffff', STEEL_D, 1, 1.1) + rect(-9, -26, 18, 12, '#ffffff', 'none', 0, 0), x, y, s)


def _mark(cx, cy, ok, r=8):
    """맞음(초록)과 틀림(빨강) 표시"""
    b = circle(cx, cy, r, GOOD if ok else WARN, 'none', 0)
    u = r / 8
    return b + (path(f'M{cx - 3.8 * u:.1f},{cy + 0.3 * u:.1f} l{2.8 * u:.1f},{3 * u:.1f} l{5 * u:.1f},{-6 * u:.1f}', 'none', '#ffffff', 2 * u) if ok
                else path(f'M{cx - 3 * u:.1f},{cy - 3 * u:.1f} l{6 * u:.1f},{6 * u:.1f} m0,{-6 * u:.1f} l{-6 * u:.1f},{6 * u:.1f}', 'none', '#ffffff', 2 * u))


def fig_tools():
    """도구 모아 보기"""
    b = _boat(40, 60) + _corn(110, 66) + _corn(150, 66, 1, True) + _mouse(205, 60) + _scissors(260, 40) + _pen(300, 66, 1, 20) + _sheet(320, 14, 44, 50, 5) + _bubble(376, 10, 70, 34, 392, 62) + _baby(490, 40) + _spray(550, 66) + _mark(590, 40, True) + _mark(620, 40, False)
    return svg(680, 80, b)


# ── 첫머리: 마을 앞바다의 풍력 발전소 ─────────────────────
def fig_open():
    """앞바다 풍력 발전소 계획에 대한 네 가지 의견"""
    d, sky = grad([(0, '#bfdcf6'), (1, '#f0f7fd')])
    b = d + rect(0, 0, 680, 96, sky, 'none', 0, 0) + cloud(66, 20, 58) + cloud(520, 17, 50) + rect(0, 56, 680, 42, SEA, 'none', 0, 0)
    b += ''.join(turbine(x, y, h, a) for x, y, h, a in ((236, 61, 34, 20), (322, 61, 34, 75), (408, 61, 34, 48), (280, 70, 45, 5), (366, 70, 45, 62), (452, 70, 45, 34)))
    b += ''.join(waves(x, x + w, y, '#ffffff', 1.4) for x, w, y in ((196, 32, 68), (300, 48, 76), (392, 40, 78), (470, 48, 72), (166, 48, 88), (330, 64, 90), (26, 40, 86)))
    b += _boat(112, 80) + fish(196, 80, 0.72, left=True) + fish(238, 86, 0.66, left=True) + fish(486, 86, 0.7) + bird(170, 28, 0.9) + bird(192, 20, 0.75) + bird(204, 34, 0.7) + bird(322, 13, 0.6)
    b += path('M532,98 C546,70 566,58 604,55 C640,52 664,50 682,50 V98Z', SAND, '#c2a86a', 1.1) + path('M566,98 C582,76 606,68 682,64 V98Z', '#a9cf8f', '#6f9f58', 1) + home(618, 80, 0.72) + home(658, 77, 0.66, '#eaf1fb', '#3b5a99')
    b = clip(0.6, 0.6, 678.8, 94, b, 8, CARD_L)
    for k, (n, c, u, v) in enumerate((('환경 단체', ENV, '석탄을 덜 태우니', '온실 기체가 줄어요.'), ('어민', ECO, '고기잡이할 곳이', '줄어들어요.'), ('마을 주민', SCI, '일자리와 이익이', '생기지 않을까요?'), ('조류 학자', ETH, '새가 지나는 길부터', '조사해야 해요.'))):
        x = 0.6 + 172 * k
        b += person(x + 17, 160, 48, c) + _bubble(x + 36, 104, 126, 57, x + 27, 126) + T(x + 99, 120, n, 11.8, c, weight=700) + T(x + 99, 137, u, 11.6, INK) + T(x + 99, 153, v, 11.6, INK)
    return svg(680, 163, b)


# ── 1절 과학 관련 사회적 쟁점 ─────────────────────────────
def fig_views():
    """한 가지 쟁점을 보는 네 가지 관점"""
    b = ''
    for x, y, t, c, u, v in ((0.6, 0.6, '과학', SCI, '바람은 1년 내내 충분히 부는가?', '온실 기체는 얼마나 줄어드는가?'), (463.4, 0.6, '경제', ECO, '짓는 데 돈이 얼마나 드는가?', '이익은 누구에게 돌아가는가?'),
                             (0.6, 97, '환경', ENV, '새와 바다 생물은 안전한가?', '낡은 날개는 어떻게 처리하는가?'), (463.4, 97, '사회와 윤리', ETH, '손해를 보는 사람은 없는가?', '주민의 뜻을 충분히 물었는가?')):
        left = x < 100
        b += line(x + (216 if left else 0), y + 36, 244 if left else 436, 66 if y < 50 else 104, c, 2.2) + rect(x, y, 216, 72, '#ffffff', c, 8, 1.5) + path(f'M{x + 8},{y} H{x + 208} Q{x + 216},{y} {x + 216},{y + 8} V{y + 24} H{x} V{y + 8} Q{x},{y} {x + 8},{y}Z', c, 'none', 0)
        b += T(x + 108, y + 16.6, t, 12.6, '#ffffff', weight=700) + T(x + 108, y + 43, u, 11.8, INK) + T(x + 108, y + 61, v, 11.8, INK)
    s = rect(0, 0, 192, 100, '#e8f3fc', 'none', 0, 0) + rect(0, 40, 192, 14, SEA, 'none', 0, 0) + ''.join(turbine(x, 46, 28, a) for x, a in ((36, 10), (76, 52), (116, 84), (156, 30))) + rect(0, 54, 192, 50, '#ffffff', 'none', 0, 0)
    return svg(680, 170, b + clip(244, 35, 192, 98, group(s, 244, 35), 10, '#5b6b8c', 1.6) + T(340, 106, '마을 앞바다에', 12.4, INK, weight=700) + T(340, 123, '풍력 발전소를 세워야 할까?', 12.4, INK, weight=700))


def _c_gmo(cx):
    b = rect(cx - 80, 0, 160, 72, '#eef6e6', 'none', 0, 0) + _corn(cx - 38, 67, 1.12) + rect(cx - 4, 18, 74, 36, '#ffffff', CARD_L, 5, 1.1) + _dna(cx + 3, 30, 60, '#2f7fb8', 11)
    return b + rect(cx + 24, 27.6, 18, 16, GENE, 'none', 2, 0).replace('/>', ' opacity="0.86"/>') + T(cx + 33, 64, '넣은 유전자', 9.8, GENE, weight=700) + line(cx - 20, 38, cx - 4, 36, GRAY, 1.2, '3 2')


def _c_nuc(cx):
    b = rect(cx - 80, 0, 160, 72, SKY, 'none', 0, 0) + rect(cx - 80, 58, 160, 14, '#b9d9a8', 'none', 0, 0) + nuclear(cx - 30, 62, 1.02)
    d = rect(cx + 32, 38, 22, 25, '#f6d54a', '#7a6310', 2.5, 1.2) + rect(cx + 32, 42, 22, 2.4, '#7a6310', 'none', 0, 0) + rect(cx + 32, 57, 22, 2.4, '#7a6310', 'none', 0, 0) + circle(cx + 43, 50.4, 4.6, INK, 'none', 0)
    d += ''.join(path(f'M{cx + 43},50.4 L{cx + 43 + 4 * math.cos(math.radians(a)):.1f},{50.4 + 4 * math.sin(math.radians(a)):.1f} A4,4 0 0 1 {cx + 43 + 4 * math.cos(math.radians(a + 60)):.1f},{50.4 + 4 * math.sin(math.radians(a + 60)):.1f}Z', '#f6d54a', 'none', 0) for a in (-120, 0, 120))
    return b + d


def _c_animal(cx):
    b = rect(cx - 80, 0, 160, 72, '#f3f1fa', 'none', 0, 0) + rect(cx - 80, 58, 160, 14, '#d9d3ea', 'none', 0, 0) + _mouse(cx - 26, 60, 1.35) + syringe(cx + 36, 26, 0.95, -24)
    return b


def _c_auto(cx):
    b = rect(cx - 80, 0, 160, 72, SKY, 'none', 0, 0) + rect(cx - 80, 48, 160, 24, '#c9ced8', 'none', 0, 0) + ''.join(rect(cx - 74 + 36 * k, 62, 18, 2.6, '#ffffff', 'none', 0, 0) for k in range(5)) + group(car(0, 0, '#ffffff'), cx - 62, 31, 0.86)
    return b + rect(cx - 26, 19, 11, 5, AI, 'none', 1.5, 0) + path(f'M{cx - 4},28 L{cx + 46},16 V52 L{cx - 4},42Z', AI, 'none', 0, None, 'opacity="0.2"') + T(cx + 58, 42, '?', 30, WARN, weight=700)


def fig_issues():
    """과학 관련 사회적 쟁점의 예"""
    return svg(680, 122, _row(((_c_gmo, '#eef6e6', '유전자 변형 생물', '다른 생물의 유전자를 넣은', '작물을 먹어도 괜찮을까?'), (_c_nuc, SKY, '핵발전', '발전소를 더 지어야 할까,', '줄여 나가야 할까?'),
                               (_c_animal, '#f3f1fa', '동물 실험', '사람의 약을 만들기 위해', '동물을 실험에 써도 될까?'), (_c_auto, SKY, '자율주행 자동차', '스스로 달리다 사고가 나면', '누가 책임져야 할까?')), 0.6, 70))


# ── 2절 근거를 들어 논증하기 ──────────────────────────────
def fig_decide():
    """쟁점을 합리적으로 결정하는 과정"""
    def i1(cx, y):
        return _bubble(cx - 38, y - 15, 32, 20, cx - 30, y + 14, SCI) + _bubble(cx + 6, y - 15, 32, 20, cx + 30, y + 14, WARN) + T(cx - 22, y, '찬성', 10, SCI, weight=700) + T(cx + 22, y, '반대', 10, WARN, weight=700)

    def i2(cx, y):
        return _sheet(cx - 32, y - 16, 26, 32, 3) + _sheet(cx - 20, y - 11, 26, 32, 3) + magnifier(cx + 18, y + 2, 11)

    def i3(cx, y):
        b = line(cx, y - 14, cx, y + 14, STEEL_D, 3) + line(cx - 14, y + 15, cx + 14, y + 15, STEEL_D, 3.4) + line(cx - 26, y - 12, cx + 26, y - 12, STEEL_D, 2.6)
        for u, c in ((-26, GOOD), (26, WARN)):
            b += path(f'M{cx + u},{y - 12} L{cx + u - 10},{y + 4} H{cx + u + 10}Z', 'none', STEEL_D, 1) + path(f'M{cx + u - 12},{y + 4} H{cx + u + 12} Q{cx + u},{y + 14} {cx + u - 12},{y + 4}Z', c, STEEL_D, 1)
        return b

    def i4(cx, y):
        return _sheet(cx - 18, y - 16, 34, 33, 4, top=8, gap=6.4) + _pen(cx + 6, y + 10, 0.8, 34)

    def i5(cx, y):
        return person(cx - 24, y + 17, 32, SCI) + person(cx + 24, y + 17, 32, ECO) + arrow(cx - 11, y - 4, cx + 11, y - 4, MUTED, 1.8, 6) + arrow(cx + 11, y + 5, cx - 11, y + 5, MUTED, 1.8, 6)
    b, w, g = '', 121, 18.4
    for k, (t, f, *u) in enumerate((('쟁점 확인', i1, '무엇을 두고 의견이', '갈리는지 정리한다'), ('정보 모으기', i2, '믿을 수 있는 자료를', '여러 곳에서 찾는다'), ('관점별로 따지기', i3, '좋은 점과 문제점을', '함께 견준다'),
                                    ('주장 세우기', i4, '근거와 이유를 들어', '주장을 쓴다'), ('반대 의견 살피기', i5, '걱정하는 점에 답하고', '해결책을 더한다'))):
        x = 0.6 + (w + g) * k
        b += rect(x, 0.6, w, 117, PANEL, CARD_L, 8, 1.2) + circle(x + 14, 14.6, 8.4, '#27324f', 'none', 0) + T(x + 14, 18.6, str(k + 1), 11, '#ffffff', weight=700) + f(x + w / 2, 33) + T(x + w / 2, 73, t, 12.3, INK, weight=700) + T(x + w / 2, 91, u[0], 11.4, INK) + T(x + w / 2, 106, u[1], 11.4, INK)
        if k < 4:
            b += arrow(x + w + 2, 59, x + w + g - 1.6, 59, INK, 2.2, 7)
    return svg(680, 119, b)


def fig_source():
    """믿기 어려운 자료와 근거로 쓸 수 있는 자료"""
    b = ''
    for x, c, bg, ok, t, q, rows, end in ((0.6, WARN, '#fdf3f1', False, '인터넷에 떠도는 글', '“풍력 발전기 근처에 살면 누구나 병에 걸린대요!”', (('누가', '글쓴이를 알 수 없다'), ('언제', '날짜가 적혀 있지 않다'), ('어떻게', '조사한 방법이 없다')), '근거로 쓰기 어렵다'),
                                          (347.4, GOOD, '#f0f8f2', True, '조사 보고서', '“발전기에서 멀어질수록 소음이 작아졌다.”', (('누가', '대학 연구팀과 마을 주민이 함께'), ('언제', '2025년 1월부터 12월까지'), ('어떻게', '거리가 다른 10곳에서 소음을 쟀다')), '근거로 쓸 수 있다')):
        b += rect(x, 0.6, 332, 131, bg, c, 8, 1.4) + T(x + 14, 19.6, t, 12.5, c, 'start', 700) + rect(x + 10, 28, 312, 24, '#ffffff', CARD_L, 5, 1) + T(x + 166, 44.4, q, 11.8, INK)
        for k, (p, r) in enumerate(rows):
            y = 70 + 17.4 * k
            b += T(x + 18, y, p, 11.6, MUTED, 'start', 700) + T(x + 62, y, r, 11.8, INK, 'start') + _mark(x + 312, y - 4, ok, 6)
        b += T(x + 166, 123.6, end, 12.2, c, weight=700)
    return svg(680, 133, b)


def fig_arg():
    """논증의 구조: 근거와 주장을 이유가 잇는다"""
    b = rect(0, 0, 680, 176, '#f2f8fe', 'none', 0, 0) + rect(0, 122, 680, 56, '#a9d3f1', 'none', 0, 0) + ''.join(waves(x, x + 40, y, '#ffffff', 1.5) for x, y in ((210, 129), (272, 130), (226, 167), (366, 130), (432, 129), (412, 167)))
    b += path('M0,92 H194 C200,112 190,140 200,178 H0Z', '#b9d9a8', '#6f9f58', 1.4) + path('M680,92 H486 C480,112 490,140 480,178 H680Z', '#b9d9a8', '#6f9f58', 1.4)
    b += rect(326, 100, 28, 80, '#d9c39a', '#8a6a42', 1, 1.4) + path('M190,92 C240,92 262,104 268,122 H326 V100 M490,92 C440,92 418,104 412,122 H354 V100', 'none', 'none', 0)
    b += rect(186, 88, 308, 13, '#c79b66', '#7a5630', 1, 1.4) + ''.join(line(196 + 14.4 * k, 88, 196 + 14.4 * k, 101, '#7a5630', 0.8) for k in range(21))
    for x, w, c, t, *u in ((8, 172, SCI, '근거', '전기 1 kWh를 만들 때', '온실 기체가 석탄은 820 g,', '풍력은 11 g 나온다'), (196, 288, ETH, '이유', '기후 변화를 늦추려면 온실 기체를', '적게 내보내는 방법으로 바꿔야 하기 때문이다'), (500, 172, GOOD, '주장', '마을 앞바다에', '풍력 발전소를', '세워야 한다')):
        y, h = (8, 76) if len(u) == 3 else (16, 60)
        b += rect(x, y, w, h, '#ffffff', c, 7, 1.6) + T(x + w / 2, y + 17.6, t, 12.8, c, weight=700) + ''.join(T(x + w / 2, y + 35 + 16 * k, v, 11.8, INK) for k, v in enumerate(u))
    b += arrow(181, 60, 195, 60, INK, 2.2, 7) + arrow(485, 60, 499, 60, INK, 2.2, 7)
    b += rect(24, 112, 152, 56, '#ffffff', WARN, 6, 1.3) + T(100, 128, '반대 의견', 11.8, WARN, weight=700) + T(100, 144, '고기잡이할 곳이', 11.6, INK) + T(100, 159, '줄어든다', 11.6, INK)
    b += rect(504, 112, 152, 56, '#ffffff', ECO, 6, 1.3) + T(580, 128, '반대 의견에 대한 답', 11.8, ECO, weight=700) + T(580, 144, '어장을 피해 세우고', 11.6, INK) + T(580, 159, '이익을 나눈다', 11.6, INK)
    b += arrow(178, 150, 318, 150, WARN, 2.4, 9) + arrow(502, 150, 362, 150, ECO, 2.4, 9) + T(250, 144.6, '물살', 11, '#1f4f7a', weight=700) + T(430, 144.6, '받침', 11, '#6b4a1c', weight=700)
    return svg(680, 176, clip(0.6, 0.6, 678.8, 174.6, b, 8, CARD_L))


def fig_ex_power():
    """전기 1 kWh를 만들 때 나오는 온실 기체"""
    b = T(0, 12, '전기 1 kWh를 만들 때 나오는', 11.6, INK, 'start', 700) + T(0, 28, '온실 기체의 양(g, 이산화 탄소로 환산)', 11.6, INK, 'start', 700)
    for k, (t, v) in enumerate((('석탄', 820), ('천연가스', 490), ('태양광', 48), ('풍력', 11))):
        y = 40 + 25 * k
        b += T(50, y + 13, t, 11.6, INK, 'end') + rect(56, y, round(v * 0.215, 1), 18, '#5b6578' if k < 2 else GOOD, 'none', 0, 0) + T(62 + v * 0.215, y + 13.4, str(v), 11.8, INK, 'start', 700)
    return svg(278, 140, b + line(56, 36, 56, 137, INK, 1.2))


# ── 3절 과학 윤리 ─────────────────────────────────────────
def fig_baby():
    """배아의 유전자를 고친 일과 문제점"""
    def c1(w):
        b = rect(0, 0, w, 90, '#eef4fb', 'none', 0, 0) + circle(48, 45, 34, '#fdf6ec', '#c79b66', 1.8) + ''.join(circle(48 + u, 45 + v, 15, '#fbe3c2', '#d9a865', 1.2) + circle(48 + u, 45 + v, 6, '#e6d6f3', '#8a63b8', 1.1) for u, v in ((-13, -12), (13, 13), (-13, 13), (13, -12)))
        b += path('M64,28 L98,25 M65,38 L98,67', 'none', '#8a63b8', 1, '3 2') + rect(98, 24, 98, 44, '#ffffff', '#8a63b8', 5, 1.2) + _dna(106, 45, 82, '#2f7fb8', 11) + rect(139, 42.6, 16, 16, GENE, 'none', 2, 0).replace('/>', ' opacity="0.86"/>')
        return b + _scissors(147, 21, 0.86) + T(147, 81, '바꾸려는 유전자', 11, GENE, weight=700)

    def c2(w):
        b = rect(0, 0, w, 90, '#fdf6ec', 'none', 0, 0) + _baby(60, 50, 1.55)
        for u, v in ((130, 20), (168, 30), (136, 56), (178, 66)):
            b += circle(u, v, 15, '#ffffff', '#c79b66', 1.3) + circle(u, v, 6.6, '#e6d6f3', '#8a63b8', 1) + rect(u - 2, v - 4.4, 4, 8.8, GENE, 'none', 1, 0)
        return b + ''.join(line(104, 48, u - 15, v, GRAY, 1, '3 2') for u, v in ((130, 20), (136, 56)))

    def c3(w):
        b = rect(0, 0, w, 90, '#f3f1fa', 'none', 0, 0) + line(100, 34, 100, 44, MUTED, 1.4) + line(40, 44, 160, 44, MUTED, 1.4) + ''.join(line(u, 44, u, 50, MUTED, 1.4) for u in (40, 100, 160))
        for u, v, h, m in ((100, 33, 28, True), (40, 82, 30, True), (100, 82, 30, False), (160, 82, 30, True)):
            b += person(u, v, h, GENE if m else '#8a94a6')
        return b + T(116, 17, '고친 유전자를', 10.8, GENE, 'start', 700) + T(116, 31, '지닌 사람', 10.8, GENE, 'start', 700)
    b = ''
    for k, (t, f, u) in enumerate((('배아의 유전자를 고친다', c1, '엉뚱한 곳이 잘릴 수 있다'), ('온몸의 세포가 지니게 된다', c2, '아기는 스스로 동의할 수 없었다'), ('후손에게도 전해질 수 있다', c3, '문제가 생겨도 되돌리기 어렵다'))):
        x, w = 0.6 + 235.4 * k, 208
        b += T(x + w / 2, 13, t, 12.5, INK, weight=700) + clip(x, 21, w, 88, group(f(w), x, 21), 8, CARD_L) + rect(x, 116, w, 23, '#fdeceb', 'none', 6, 0) + _mark(x + 15, 127.5, False, 6.4) + T(x + 27 + (w - 27) / 2, 131.8, u, 11.7, WARN, weight=700)
        if k < 2:
            b += arrow(x + w + 4, 65, x + w + 24, 65, INK, 2.3, 8)
    return svg(680, 140, b)


def _c_note(cx):
    b = rect(cx - 80, 0, 160, 72, '#eaf4f4', 'none', 0, 0) + rect(cx - 52, 6, 82, 62, '#ffffff', STEEL_D, 3, 1.3) + line(cx - 40, 6, cx - 40, 68, '#e39a9a', 1)
    for k, (n, v) in enumerate((('1회', '12.1'), ('2회', '15.0'), ('3회', '12.3'))):
        y = 22 + 17 * k
        b += T(cx - 24, y, n, 10.6, MUTED) + T(cx + 8, y, v, 11.4, INK, weight=700) + line(cx - 38, y + 4.6, cx + 28, y + 4.6, '#d3dcea', 0.9)
    return b + ellipse(cx + 8, 35, 16, 8, 'none', GOOD, 1.8) + _pen(cx + 29, 46, 0.98, 38)


def _c_cite(cx):
    b = rect(cx - 80, 0, 160, 72, '#fdf6e9', 'none', 0, 0) + _sheet(cx - 60, 8, 54, 58, 5, top=10, gap=7.4) + rect(cx - 55, 52, 44, 11, '#fff3b0', 'none', 1, 0) + T(cx - 33, 60.6, '출처: …', 9, INK, weight=700)
    b += rect(cx + 18, 16, 42, 42, '#3d63b8', '#24386b', 3, 1.2) + rect(cx + 22, 16, 3, 42, '#24386b', 'none', 0, 0) + rect(cx + 31, 24, 23, 11, '#ffffff', 'none', 1, 0) + rect(cx + 19, 54, 40, 4, '#ffffff', '#24386b', 0, 0.8)
    return b + arrow(cx - 8, 57, cx + 14, 46, GOOD, 2, 7)


def _c_consent(cx):
    b = rect(cx - 80, 0, 160, 72, '#f3f1fa', 'none', 0, 0) + person(cx - 52, 68, 48, '#3b7f76') + person(cx + 54, 68, 48, '#c2574f') + rect(cx - 27, 8, 52, 58, '#ffffff', STEEL_D, 2, 1.3) + T(cx - 1, 22, '동의서', 10.6, INK, weight=700)
    b += ''.join(rect(cx - 21, 28 + 11 * k, 7, 7, '#ffffff', GOOD, 1, 1.2) + path(f'M{cx - 20},{31.6 + 11 * k} l2.2,2.4 l4,-5', 'none', GOOD, 1.6) + line(cx - 10, 32 + 11 * k, cx + 18, 32 + 11 * k, '#aab6ca', 1.6) for k in range(2))
    return b + path(f'M{cx - 4},58 q3,-6 6,-1 t6,-1 t7,-2', 'none', INK, 1.3)


def _c_protect(cx):
    b = rect(cx - 80, 0, 160, 72, '#eef6e6', 'none', 0, 0) + rect(cx - 70, 26, 66, 42, '#ffffff', STEEL_D, 4, 1.3) + ''.join(line(cx - 66 + 9.6 * k, 27, cx - 66 + 9.6 * k, 40, '#c3ccda', 1) for k in range(7)) + ellipse(cx - 37, 64, 30, 4, '#e8cf9a', 'none', 0) + _mouse(cx - 38, 64, 0.94)
    b += rect(cx + 14, 30, 54, 32, '#dfe7f3', STEEL_D, 4, 1.3) + ''.join(circle(cx + 23 + 12 * i, 39 + 13 * j, 4.2, '#f6b8c4' if (i + j) % 2 else '#fbe0a8', STEEL_D, 0.9) for i in range(4) for j in range(2))
    return b + T(cx + 41, 21, '세포로 대신', 10.6, GOOD, weight=700) + T(cx - 37, 18, '고통 줄이기', 10.6, GOOD, weight=700)


def fig_ethics():
    """연구할 때 지켜야 할 윤리"""
    return svg(680, 122, _row(((_c_note, '#eaf4f4', '정직한 기록', '예상과 다른 결과도', '지우지 않고 남긴다'), (_c_cite, '#fdf6e9', '출처 밝히기', '남의 글과 자료를 쓰면', '누구의 것인지 적는다'),
                               (_c_consent, '#f3f1fa', '참여자의 동의', '목적과 위험을 알리고', '참여할지 스스로 정하게 한다'), (_c_protect, '#eef6e6', '실험동물 보호', '대신할 방법을 먼저 찾고', '수와 고통을 줄인다')), 0.6, 70))


def fig_use():
    """과학 기술을 책임 있게 이용한 예"""
    def c1(w):
        b = rect(0, 0, w, 82, '#eef4fb', 'none', 0, 0) + ''.join(person(u, v, 42, c) for u, v, c in ((24, 66, SCI), (58, 58, ETH), (92, 58, GOOD), (126, 66, ECO))) + ellipse(75, 64, 60, 14, '#d9b27a', '#7a5630', 1.3) + ''.join(rect(u, v, 11, 7, '#ffffff', '#a8842f', 0.5, 0.8) for u, v in ((38, 60), (69, 55), (100, 61), (69, 67)))
        b += rect(146, 14, 54, 26, '#ffffff', CARD_L, 4, 1.1) + _dna(151, 21.6, 44, '#2f7fb8', 10) + rect(168, 19.6, 11, 14, GENE, 'none', 2, 0).replace('/>', ' opacity="0.86"/>')
        return b + rect(150, 48, 46, 21, WARN, 'none', 10, 0) + T(173, 62.6, '잠시 멈춤', 9.8, '#ffffff', weight=700)

    def c2(w):
        b = rect(0, 0, w, 82, '#27324f', 'none', 0, 0) + circle(62, 104, 74, 'none', '#7fd0ff', 5) + circle(62, 104, 62, '#4a90c8', '#2a5f8c', 1) + path('M22,60 C36,48 60,52 66,62 C60,72 44,66 40,80 C28,78 20,70 22,60Z M84,58 C98,58 108,68 114,82 H92 C88,74 80,66 84,58Z', '#7dbb63', 'none', 0)
        b += T(62, 20, '오존층', 11, '#bfe6ff', weight=700) + _spray(168, 70, 1.12) + ''.join(circle(150 - 7 * k, 20 - 3 * math.sin(k * 1.7), 2 + 0.5 * k, '#e6edf7', 'none', 0) for k in range(4))
        return b + circle(168, 42, 26, 'none', '#ff6a5a', 3.6) + line(150, 60.4, 186, 23.6, '#ff6a5a', 3.6)

    def c3(w):
        s = rect(3, 3, 112, 58, '#cfe6fb', 'none', 1, 0) + path('M3,48 L32,24 L54,42 L78,18 L115,46 V61 H3Z', '#8fbf86', 'none', 0) + circle(94, 14, 6, '#ffd45e', 'none', 0) + rect(56, 44, 56, 14, AI, 'none', 3, 0) + T(84, 54.4, 'AI로 만듦', 9.4, '#ffffff', weight=700)
        return rect(0, 0, w, 82, '#f0f1fc', 'none', 0, 0) + monitor(78, 38, 118, 64, s) + phone(170, 42, 34, 60, '#ffffff') + _sheet(157, 20, 26, 26, 3, top=7, gap=6) + rect(157, 51, 26, 11, AI, 'none', 2.5, 0) + T(170, 59, 'AI', 8.6, '#ffffff', weight=700)
    b = line(8, 11, 672, 11, '#b7c4d8', 3)
    for k, (yr, t, f, u, v) in enumerate((('1975년', '애실로마 회의', c1, '유전자를 옮겨 넣는 실험을 멈추고', '안전 규칙을 정한 뒤에 다시 시작했다'), ('1987년', '몬트리올 의정서', c2, '오존층을 파괴하는 물질을', '함께 줄이기로 약속했다'), ('2026년', '인공지능 기본법', c3, '인공지능으로 만든 결과물임을', '표시하게 했다 (우리나라)'))):
        x, w = 0.6 + 235.4 * k, 208
        b += rect(x + w / 2 - 32, 0.6, 64, 21, '#27324f', 'none', 10.5, 0) + T(x + w / 2, 15.6, yr, 12.2, '#ffffff', weight=700) + clip(x, 28, w, 80, group(f(w), x, 28), 8, CARD_L) + T(x + w / 2, 126, t, 12.4, INK, weight=700) + T(x + w / 2, 142, u, 11.5, INK) + T(x + w / 2, 157, v, 11.5, INK)
    return svg(680, 161, b)


# ── 문제 ──────────────────────────────────────────────────
def fig_q_gmo():
    """유전자 변형 옥수수에 대한 두 의견"""
    b = _corn(139, 141, 1.02, True) + person(24, 140, 52, INK) + person(254, 140, 52, '#5b6578')
    b += _bubble(0.7, 18, 134, 58, 26, 86, INK) + _bubble(143.3, 18, 134, 58, 252, 86, INK) + T(67, 12, '(가)', 12, INK, weight=700) + T(210, 12, '(나)', 12, INK, weight=700)
    for x, u in ((67.7, ('해충에 강해서 농약을', '덜 쓰고 더 많이', '거둘 수 있어요.')), (210.3, ('야생 식물과 섞여', '생태계에 영향을', '줄 수 있어요.'))):
        b += ''.join(T(x, 35 + 16 * k, v, 11.6, INK) for k, v in enumerate(u))
    return svg(278, 144, b)


def fig_q_animals():
    """우리나라에서 실험에 쓰인 동물의 수"""
    b = arrow(34, 134, 34, 12, INK, 1.2, 8) + line(34, 134, 272, 134, INK, 1.2) + T(40, 16, '동물 수(만 마리)', 11.4, INK, 'start')
    for v in (100, 200, 300, 400, 500):
        b += line(34, 134 - v * 0.192, 268, 134 - v * 0.192, '#cfd6e2', 0.9, '3 3') + T(29, 138 - v * 0.192, str(v), 10.8, INK, 'end')
    for x, t, v in ((44, '2017', 308), (100, '2022', 499), (142, '2023', 458), (184, '2024', 459), (226, '2025', 495)):
        H = v * 0.192
        b += rect(x, round(134 - H, 1), 30, round(H, 1), '#c9d0dc', INK, 0, 1.3) + T(x + 15, 130 - H, str(v), 11.4, INK, weight=700, halo=True) + T(x + 15, 149, t, 11.2, INK)
    b += path('M82,137 l3,-7 M88,137 l3,-7', 'none', INK, 1.2)
    return svg(278, 166, b + T(272, 164, '연도(년)', 11.2, INK, 'end'))


def fig_q_vote():
    """토론회 전과 뒤의 의견"""
    b = ''
    for k, (t, vs) in enumerate((('토론 전', (44.7, 30.7, 24.6)), ('토론 뒤', (57.2, 39.4, 3.3)))):
        y, x = 34 + 46 * k, 46
        b += T(40, y + 19, t, 11.6, INK, 'end', 700)
        for v, f in zip(vs, ('#8a94a6', '#dfe3ea', '#ffffff')):
            w = v * 2.28
            b += rect(round(x, 1), y, round(w, 1), 28, f, INK, 0, 1.2)
            b += T(x + w / 2, y + 18.6, f'{v} %', 11.4, INK, weight=700) if v > 10 else T(278, y - 5, f'{v} %', 11.4, INK, 'end', 700)
            x += w
    for x, f, t in ((46, '#8a94a6', '계속 짓는다'), (134, '#dfe3ea', '멈춘다'), (196, '#ffffff', '정하지 못했다')):
        b += rect(x, 6, 12, 11, f, INK, 0, 1) + T(x + 16, 15.6, t, 11.2, INK, 'start')
    return svg(280, 114, b)
