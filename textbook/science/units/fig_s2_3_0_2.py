"""통합과학2 Ⅲ-02 과학 기술 사회에서 빅데이터 활용 그림. 색 약속: 데이터와 분석 남색(AI), 좋은 점 초록(GOOD), 문제점 빨강(WARN)"""
import math
import random

from draw import BLUE, GRAY, INK, T, arrow, car, circle, ellipse, group, line, mix, path, poly, rect, svg
from geo import clip, cloud
from icons import clock, person, phone, satellite, thermometer
from tech import AI, GOOD, STEEL_D, WARN, lock, magnifier, monitor, pin
from units.fig_s2_2_1_1 import CARD_L, SKY
from units.fig_s2_2_1_3 import _row

NAVY, AI_L = '#27324f', '#e9ebfb'
HOTS = ((98, 58, '홍대'), (206, 40, '종로'), (268, 50, '동대문'), (316, 118, '강남'), (158, 128, '신림'))


def _server(x, y, s=1.0, n=3):
    """자료를 저장하는 서버. (x, y) = 바닥 가운데"""
    b = rect(-16, -14 * n - 3, 32, 14 * n + 3, '#3b4660', '#1f2638', 3, 1.2)
    for k in range(n):
        q = -14 * n + 14 * k
        b += rect(-13, q, 26, 10.6, '#dfe5ee', 'none', 1.5, 0) + line(-9, q + 5.3, 3, q + 5.3, '#8a94a6', 1.6) + circle(8, q + 5.3, 1.8, '#3fa76b', 'none', 0)
    return group(b, x, y, s)


# ── 첫머리: 심야 버스 노선 ────────────────────────────────
def _bus(x, y, s=1.0, c='#3d63b8'):
    b = rect(-22, -20, 44, 20, c, NAVY, 4, 1.2) + ''.join(rect(-18 + 10.4 * k, -16.4, 8.4, 7.4, '#fff3b8', NAVY, 1, 0.7) for k in range(4)) + circle(-12, 0, 4.2, INK, 'none', 0) + circle(12, 0, 4.2, INK, 'none', 0)
    return group(b, x, y, s)


def fig_open():
    """통화 기록으로 심야 버스의 노선을 정하기"""
    r, b = 14.6, rect(0, 0, 430, 160, '#f7f9fc', 'none', 0, 0)
    dens = lambda x, y: min(1, sum(math.exp(-(math.hypot(x - u, y - v) / 27) ** 2) for u, v, _ in HOTS) + 0.05 + 0.1 * math.sin(x / 31) ** 2)
    for i in range(21):
        for j in range(8):
            x, y = 1.5 * r * i, r * math.sqrt(3) * (j + 0.5 * (i % 2)) - 4
            c = mix('#f4f6fa', '#d8512f', round(dens(x, y) ** 1.15 * 0.92, 2))
            b += poly([(x + 0.94 * r * math.cos(math.radians(60 * k)), y + 0.94 * r * math.sin(math.radians(60 * k))) for k in range(6)], c)
    b += path('M-6,92 C60,58 110,104 186,96 S300,66 350,84 S410,74 440,56', 'none', '#a9cfee', 10)
    p = 'M40,30 L98,58 L206,40 L268,50 L316,118 L158,128 L60,142'
    b += path(p, 'none', '#ffffff', 7) + path(p, 'none', BLUE, 3.8) + ''.join(circle(u, v, 5, '#ffffff', BLUE, 2.6) for u, v, _ in HOTS)
    b += ''.join(T(u + (0 if n != '강남' else 26), v + (-10 if n != '강남' else 4), n, 12.4, INK, weight=700, halo=True) for u, v, n in HOTS) + _bus(376, 146, 1.0)
    b = clip(0.7, 0.7, 428.6, 157.6, b, 8, CARD_L)
    for k, (t, u) in enumerate((('통화 기록을 모은다', '한 달 동안 밤 12시~새벽 5시 30억 건'), ('사람이 모인 곳을 찾는다', '통화가 많은 곳일수록 진하게 칠한다'), ('노선을 정한다', '사람이 많은 곳을 이어 버스가 달린다'))):
        y = 0.7 + 55.5 * k
        b += rect(443, y, 236, 46.6, '#f5f8fd', CARD_L, 7, 1.2) + circle(459, y + 23, 9.5, NAVY, 'none', 0) + T(459, y + 27.3, str(k + 1), 12, '#ffffff', weight=700)
        b += T(475, y + 19.6, t, 12.6, INK, 'start', 700) + T(475, y + 37, u, 11.4, INK, 'start')
    return svg(680, 160, b)


# ── 1절 빅데이터의 뜻과 특징 ──────────────────────────────
def _c_volume(cx):
    b = ''
    for k, (x, n) in enumerate(((-70, 1), (-38, 2), (-2, 3))):
        b += ''.join(ellipse(cx + x, 58 - 13 * j, 14, 4.6, '#c9d0f3', AI, 1.2) + rect(cx + x - 14, 47 - 13 * j, 28, 11, '#c9d0f3', 'none', 0, 0) + line(cx + x - 14, 47 - 13 * j, cx + x - 14, 58 - 13 * j, AI, 1.2) + line(cx + x + 14, 47 - 13 * j, cx + x + 14, 58 - 13 * j, AI, 1.2) + ellipse(cx + x, 47 - 13 * j, 14, 4.6, '#eef0fd', AI, 1.2) for j in range(n))
    return b + T(cx + 56, 32, '통화 기록', 11.8, INK) + T(cx + 56, 50, '30억 건', 13, AI, weight=700)


def _c_speed(cx):
    b = ''.join(line(cx - 98 + 13 * (k % 2), 14 + 10 * k, cx - 34, 14 + 10 * k, mix(AI, '#ffffff', 0.45), 2) + poly([(cx - 34, 10 + 10 * k), (cx - 26, 14 + 10 * k), (cx - 34, 18 + 10 * k)], mix(AI, '#ffffff', 0.45)) for k in range(5))
    b += ''.join(rect(cx - 88 + 22 * k, 9 + 10 * j, 9, 9, c, 'none', 2, 0) for k, j, c in ((0, 0, '#e07a4a'), (2, 1, '#4b9ad0'), (1, 2, '#5bae6f'), (0, 3, '#d9a02b'), (2, 4, '#9a6bc4')))
    return b + _server(cx - 4, 60, 1.05) + clock(cx + 58, 34, 22, 10, 10)


def _c_variety(cx):
    b = rect(cx - 98, 12, 36, 26, '#ffffff', STEEL_D, 4, 1.2) + T(cx - 80, 30, '123', 13, AI, weight=700) + rect(cx - 56, 30, 40, 26, '#ffffff', STEEL_D, 4, 1.2) + T(cx - 36, 48, '가나다', 12, INK, weight=700)
    b += rect(cx - 10, 10, 38, 28, '#cfe6fb', STEEL_D, 4, 1.2) + poly([(cx - 9, 37), (cx + 3, 21), (cx + 11, 30), (cx + 17, 24), (cx + 27, 37)], '#6dbb58') + circle(cx + 18, 17, 3.4, '#f6c22e', 'none', 0)
    b += rect(cx + 26, 40, 42, 22, '#ffffff', STEEL_D, 4, 1.2) + ''.join(line(cx + 32 + 5 * k, 51 - h, cx + 32 + 5 * k, 51 + h, '#d0356b', 2.2) for k, h in enumerate((2, 5, 8, 4, 7, 3, 1.5)))
    return b + pin(cx + 86, 40, 1.35)


def fig_three():
    """빅데이터의 세 가지 특징"""
    return svg(680, 122, _row(((_c_volume, '#f5f6fd', '양이 매우 많다', '1초에 한 건씩 보아도', '모두 보는 데 약 95년이 걸린다'), (_c_speed, '#f5f6fd', '빠르게 쌓인다', '교통 카드, 센서, 위치 기록이', '쉬지 않고 만들어진다'),
                               (_c_variety, '#f5f6fd', '종류가 다양하다', '숫자와 글뿐 아니라', '사진, 소리, 위치도 데이터이다')), 0.6, 70, 214, 19))


def _roads(w, h, hot=False):
    b = rect(0, 0, w, h, '#eef3e6', 'none', 0, 0)
    for d, c in ((f'M0,{h * 0.3:.0f} H{w}', '#ffffff'), (f'M0,{h * 0.74:.0f} H{w}', '#ffffff'), (f'M{w * 0.3:.0f},0 V{h}', '#ffffff'), (f'M{w * 0.72:.0f},0 V{h}', '#ffffff')):
        b += path(d, 'none', c, 6)
    if hot:
        b += path(f'M{w * 0.3:.0f},{h * 0.3:.0f} H{w * 0.72:.0f}', 'none', WARN, 3.6) + path(f'M{w * 0.3:.0f},{h * 0.74:.0f} H{w * 0.72:.0f} V{h * 0.3:.0f} H{w}', 'none', GOOD, 3.6) + path(f'M0,{h * 0.3:.0f} H{w * 0.3:.0f} V{h * 0.74:.0f}', 'none', GOOD, 3.6)
    return b


def fig_flow():
    """빅데이터를 활용하는 과정: 빠른 길 안내"""
    def c1(cx):
        b = rect(cx - 80, 44, 160, 28, '#d5dae3', 'none', 0, 0) + line(cx - 80, 60, cx + 80, 60, '#ffffff', 1.6, '9 7')
        for u, c in ((-66, '#e88a6a'), (-20, '#7fc6bb'), (26, '#8fb3e8')):
            b += group(car(0, 0, c), cx + u, 38, 0.46) + path(f'M{cx + u + 11},24 q8,-7 16,0 M{cx + u + 15},28 q4,-3.6 8,0', 'none', AI, 1.7)
        return b

    def c3(cx):
        return monitor(cx, 29, 84, 48, _roads(84, 48, True)) + magnifier(cx + 40, 36, 12, line(-6, 0, 6, 0, WARN, 3.4))

    def c4(cx):
        return phone(cx - 24, 36, 38, 62, '#eef3e6') + path(f'M{cx - 34},56 V40 H{cx - 16} V24', 'none', GOOD, 3.4) + pin(cx - 16, 24, 0.7) + T(cx + 34, 32, '빠른 길', 12.2, GOOD, weight=700) + T(cx + 34, 50, '12분', 13.4, INK, weight=700)
    b, w, gap = '', 146, 32
    for k, (f, t, u, v) in enumerate(((c1, '수집', '자동차마다 위치와', '속력을 보낸다'), (lambda cx: _server(cx - 24, 62, 1.12) + _server(cx + 20, 62, 1.12), '저장', '수많은 기록을', '서버에 모아 둔다'),
                                      (c3, '분석', '막히는 구간과 걸리는', '시간을 계산한다'), (c4, '활용', '가장 빠른 길을', '알려 준다'))):
        x = (w + gap) * k
        b += rect(x + w / 2 - 34, 0.6, 68, 22, AI, 'none', 11, 0) + T(x + w / 2, 16.2, t, 12.6, '#ffffff', weight=700)
        b += clip(x + 0.6, 29, w - 1.2, 72, group(rect(x, 0, w, 72, '#f5f6fd', 'none', 0, 0) + f(x + w / 2), 0, 29), 8, CARD_L) + T(x + w / 2, 118, u, 11.6, INK) + T(x + w / 2, 134, v, 11.6, INK)
        if k < 3:
            b += arrow(x + w + 6, 65, x + w + gap - 6, 65, INK, 2.2, 9)
    return svg(680, 138, b)


def _axes(x, y, w, h, xl, yl, xt=(), yt=()):
    """축: (x, y) = 두 축이 만나는 점. xt, yt = [(위치, 글자)]"""
    b = arrow(x, y, x + w, y, INK, 1.2, 8) + arrow(x, y, x, y - h, INK, 1.2, 8) + T(x + w, y + 31, xl, 11.5, INK, 'end') + T(x + 8, y - h + 8, yl, 11.5, INK, 'start')
    return b + ''.join(line(u, y - 3, u, y + 3, INK, 1.2) + T(u, y + 15, s, 11, INK) for u, s in xt) + ''.join(line(x - 3, v, x + 3, v, INK, 1.2) + T(x - 7, v + 4, s, 11, INK, 'end') for v, s in yt)


def _power(t):
    """하루 평균 기온에 따른 전기 사용량(상댓값)"""
    return 58 + (0.034 * (18 - t) ** 2 if t < 18 else 0.21 * (t - 18) ** 2)


def fig_ex_temp():
    """예제: 하루 평균 기온과 전기 사용량"""
    g, X, Y = random.Random(5), lambda t: 30 + (t + 10) * 5.4, lambda v: 138 - (v - 50) * 2.3
    b = _axes(26, 138, 246, 130, '하루 평균 기온(°C)', '전기 사용량(상댓값)', [(X(t), str(t).replace('-', '−')) for t in (-10, 0, 10, 20, 30)], [(Y(v), str(v)) for v in (60, 80, 100)])
    for k in range(150):
        t = g.uniform(-9.5, 31.5)
        b += circle(X(t), Y(_power(t) + g.gauss(0, 2.1)), 2, AI, 'none', 0)
    return svg(278, 172, b)


# ── 2절 빅데이터의 활용 ───────────────────────────────────
def _s_weather(cx):
    b = ''.join(path(f'M{cx - 80},{y} C{cx - 40},{y - 12} {cx - 10},{y + 14} {cx + 80},{y - 4}', 'none', '#9cc0e4', 1.4) for y in (24, 38, 52, 66)) + satellite(cx - 42, 24, 0.9, -20) + cloud(cx + 32, 32, 54)
    return b + ''.join(path(f'M{cx - 30 + 6 * k},{36 + 5 * k} q6,1 8,7', 'none', AI, 1.7) for k in range(2)) + thermometer(cx - 58, 62, 22, 0.6, w=6)


def _s_genome(cx):
    g, b = random.Random(9), ''
    col = {'A': '#d9822b', 'T': '#3d8fd1', 'G': '#3b9a5b', 'C': '#a05ac0'}
    for j in range(4):
        for k in range(11):
            a = g.choice('ATGC')
            b += T(cx - 67 + 13.4 * k, 18 + 15.4 * j, a, 12.2, col[a], weight=700)
    return b


def _s_drug(cx):
    b = path(f'M{cx - 62},50 C{cx - 70},22 {cx - 44},14 {cx - 38},30 S{cx - 20},58 {cx - 10},36 S{cx - 24},10 {cx + 4},14 S{cx + 10},52 {cx - 14},58', 'none', '#7a57b8', 5) + path(f'M{cx - 62},50 C{cx - 70},22 {cx - 44},14 {cx - 38},30 S{cx - 20},58 {cx - 10},36 S{cx - 24},10 {cx + 4},14 S{cx + 10},52 {cx - 14},58', 'none', '#b9a2e4', 2)
    return b + arrow(cx + 16, 36, cx + 32, 36, INK, 1.9, 7) + group(rect(-17, -8, 34, 16, '#f6f8fb', STEEL_D, 8, 1.2) + path('M0,-8 H9 A8,8 0 0 1 9,8 H0Z', '#e2674f', STEEL_D, 1.2), cx + 56, 36, 1, -32)


def _s_collide(cx):
    b = circle(cx, 35, 29, '#ffffff', NAVY, 3) + circle(cx, 35, 22, 'none', '#aab3d8', 1)
    for a, c in ((12, '#d9822b'), (58, '#3d8fd1'), (101, '#3b9a5b'), (150, '#a05ac0'), (201, '#d0356b'), (243, '#d9822b'), (289, '#3d8fd1'), (331, '#3b9a5b')):
        u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
        b += path(f'M{cx},35 Q{cx + 14 * u - 5 * v:.1f},{35 + 14 * v + 5 * u:.1f} {cx + 27 * u:.1f},{35 + 27 * v:.1f}', 'none', c, 1.7)
    return b + arrow(cx - 74, 35, cx - 36, 35, BLUE, 2.4, 9) + arrow(cx + 74, 35, cx + 36, 35, WARN, 2.4, 9)


def fig_science():
    """과학 연구에서 쌓이는 빅데이터"""
    return svg(680, 122, _row(((_s_weather, SKY, '기상 관측', '하루에 들어오는', '관측 자료 약 4000만 개'), (_s_genome, '#f7f8fb', '유전체 분석', '한 사람의 유전체를 이루는', '염기쌍 약 30억 개'),
                               (_s_drug, '#f7f8fb', '신약 개발', '인공지능이 예측한', '단백질의 구조 2억 개'), (_s_collide, '#f7f8fb', '입자 충돌 실험', '1초 동안 일어나는', '충돌 최대 10억 번')), 0.6, 70))


def fig_genome():
    """많은 사람의 유전정보를 비교하여 병과 관련된 자리를 찾기"""
    b, col = '', ('#3d8fd1', '#d9822b')
    for k, (t, s, q) in enumerate((('병이 있는 사람들', '1101101101', '70 %'), ('병이 없는 사람들', '0100000100', '20 %'))):
        y = 1 + 70 * k
        b += rect(0.7, y, 430, 62, '#fdf6ee' if k == 0 else '#f3f7fd', CARD_L, 8, 1.2) + T(14, y + 36, t, 12.6, INK, 'start', 700)
        for j, a in enumerate(s):
            x = 134 + 29 * j
            b += person(x, y + 40, 32, col[int(a)]) + T(x, y + 56, 'AG'[1 - int(a)], 12, col[int(a)], weight=700)
    b += T(446, 13, '이 자리의 염기가 A인 사람', 12.4, INK, 'start', 700)
    for k, (v, q) in enumerate(((70, '70 %'), (20, '20 %'))):
        b += rect(446, 24 + 70 * k, 2.2 * v, 22, '#d9822b', 'none', 0, 0) + T(452 + 2.2 * v, 40 + 70 * k, q, 12.8, '#a85c10', 'start', 700)
    b += line(446, 20, 446, 122, INK, 1.2) + T(456, 66, '병이 있는 쪽의 비율이 훨씬 높으므로', 11.8, INK, 'start') + T(456, 82, '이 자리는 병과 관련 있을 가능성이 크다', 11.8, INK, 'start')
    return svg(680, 134, b)


def _l_route(cx):
    return group(_roads(160, 72, True), cx - 80, 0) + _bus(cx - 52, 28, 0.62) + pin(cx + 58, 23, 0.86)


def _l_video(cx):
    b = ''
    for k, c in enumerate(('#e07a4a', '#4b9ad0', '#5bae6f')):
        x = cx - 72 + 50 * k
        b += rect(x, 12, 44, 30, c, 'none', 3, 0) + poly([(x + 17, 19), (x + 17, 35), (x + 30, 27)], '#ffffff') + line(x, 49, x + 38, 49, '#aab3c4', 2.6) + line(x, 56, x + 26, 56, '#ccd3df', 2.6)
    return b + path(f'M{cx + 60},52 c-7,-9 -17,-1 -8,8 l8,7 l8,-7 c9,-9 -1,-17 -8,-8Z', '#d2453b', '#ffffff', 1.4)


def _l_farm(cx):
    b = rect(cx - 80, 56, 160, 16, '#9b6b3f', 'none', 0, 0) + path(f'M{cx - 70},58 V26 Q{cx - 24},-2 {cx + 22},26 V58', '#ffffff', '#8a94a6', 1.6, None, ' fill-opacity="0.7"')
    b += ''.join(path(f'M{cx + u},58 V40', 'none', '#3f7f35', 2) + ellipse(cx + u - 5, 48, 5, 2.4, '#6dbb58', '#3f7f35', 0.9, 24) + ellipse(cx + u + 5, 45, 5, 2.4, '#6dbb58', '#3f7f35', 0.9, -24) + circle(cx + u, 38, 3.4, '#e2553f', 'none', 0) for u in (-54, -34, -14, 6))
    return b + thermometer(cx + 40, 54, 30, 0.55, w=6.4) + path(f'M{cx + 64},22 C{cx + 55},34 {cx + 56},42 {cx + 64},42 C{cx + 72},42 {cx + 73},34 {cx + 64},22Z', '#5ea6e0', '#2f6fb8', 1)


def _l_flood(cx):
    b = ''.join(rect(cx - 70 + 13 * k, 62 - h, 9, h, '#5ea6e0', 'none', 0, 0) for k, h in enumerate((8, 14, 11, 22, 34, 42))) + line(cx - 76, 62, cx + 10, 62, INK, 1.2) + cloud(cx - 38, 14, 40, '#c3cbd8', '#8a94a6')
    return b + poly([(cx + 46, 16), (cx + 72, 60), (cx + 20, 60)], '#f7c948', '#a8801c', 1.6) + T(cx + 46, 54, '!', 24, INK, weight=700)


def fig_life():
    """생활에서 활용하는 빅데이터"""
    return svg(680, 122, _row(((_l_route, SKY, '빠른 길 안내', '자동차의 위치와 속력으로', '걸리는 시간을 예측한다'), (_l_video, '#f7f8fb', '맞춤형 추천', '본 영상과 산 물건으로', '좋아할 만한 것을 고른다'),
                               (_l_farm, SKY, '스마트팜', '온도와 습도, 자란 정도로', '알맞은 환경을 찾는다'), (_l_flood, '#f2f5fa', '재난 대비', '지난 강수량과 수위로', '홍수를 미리 알린다')), 0.6, 70))


def _leaf(x, y, s=1.0, sick=False):
    """잎 한 장. 병든 잎에는 갈색 얼룩이 있다."""
    b = path('M0,15 V-14', 'none', '#3f7f35', 1.6) + path('M0,-16 C13,-8 13,6 0,13 C-13,6 -13,-8 0,-16Z', '#b7cf6a' if sick else '#6dbb58', '#3f7f35', 1.2) + line(0, -13, 0, 12, '#3f7f35', 1)
    b += ''.join(line(0, v, u, v - 5, '#3f7f35', 0.8) for v in (-3, 4) for u in (-6, 6))
    return group(b + (''.join(circle(u, v, r, '#8a5a2c', 'none', 0) for u, v, r in ((-5, -5, 2.6), (4, 2, 3.1), (-3, 6, 2.1), (4, -8, 1.8))) if sick else ''), x, y, s)


def fig_ai():
    """많은 잎 사진으로 학습한 인공지능이 병든 잎을 찾는 과정"""
    b = ''
    for k, (t, sick, bg) in enumerate((('건강한 잎', False, '#eef7ea'), ('병든 잎', True, '#fbf3e6'))):
        y = 24 + 58 * k
        b += rect(0.7, y, 250, 50, bg, CARD_L, 7, 1.2) + T(12, y + 30, t, 12.2, INK, 'start', 700)
        b += ''.join(rect(76 + 34 * j, y + 6, 29, 38, '#ffffff', STEEL_D, 2, 1) + _leaf(90.5 + 34 * j, y + 25, 0.94 + 0.06 * (j % 2), sick) for j in range(5))
    b += T(126, 14, '사진 수만 장과 정답', 12.4, INK, weight=700) + arrow(258, 78, 292, 78, INK, 2.4, 9)
    b += rect(300, 46, 64, 64, AI_L, AI, 10, 2) + T(332, 86, 'AI', 24, AI, weight=700) + ''.join(line(312 + 13.3 * j, y, 312 + 13.3 * j, y + 8, AI, 2) for j in range(4) for y in (37, 111))
    b += T(332, 14, '규칙을 스스로 찾는다', 12.4, INK, weight=700) + T(490, 14, '처음 보는 잎', 12.4, INK, weight=700) + rect(462, 46, 56, 64, '#ffffff', STEEL_D, 3, 1.4) + _leaf(490, 79, 1.6, True)
    b += arrow(454, 78, 372, 78, INK, 2.4, 9) + T(413, 68, '판단', 11.8, INK) + path('M332,122 V134 H606 V116', 'none', INK, 1.8) + poly([(601.5, 118), (606, 108), (610.5, 118)], INK)
    return svg(680, 142, b + T(612, 14, '결과', 12.4, INK, weight=700) + rect(544, 46, 135, 58, '#fdf1ef', WARN, 8, 1.4) + T(611.5, 70, '병든 잎일 가능성', 12.2, INK, weight=700) + T(611.5, 92, '94 %', 15, WARN, weight=700))


# ── 3절 장점과 문제점 ─────────────────────────────────────
def fig_flu():
    """검색 기록으로 예측한 독감 환자의 비율과 실제 값"""
    X, Y = lambda t: 34 + 31 * t, lambda v: 138 - 11.6 * v
    real = [(k / 4, 1.4 + 3.5 * math.exp(-((k / 4 - 5.4) / 1.9) ** 2)) for k in range(0, 45)]
    pred = [(k / 4, 1.5 + 8.4 * math.exp(-((k / 4 - 5.6) / 1.75) ** 2)) for k in range(0, 45)]
    pl = lambda P, c, w, d='': '<polyline points="' + ' '.join(f'{X(t):.1f},{Y(v):.1f}' for t, v in P) + f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{d}/>'
    b = _axes(34, 138, 370, 132, '', '독감 환자의 비율') + T(404, 156, '시간', 11.5, INK, 'end') + pl(pred, WARN, 2.8, ' stroke-dasharray="7 5"') + pl(real, INK, 2.8)
    b += T(X(7.4), Y(7.4), '검색 기록으로 예측한 값', 12.2, WARN, 'start', 700) + T(X(5.4), Y(2.7), '실제 값', 12.2, INK, weight=700) + arrow(X(5.5), Y(5.2), X(5.5), Y(9.5), WARN, 1.6, 7) + T(X(5.65), Y(5.9), '2배', 12.2, WARN, 'start', 700)
    for k, t in enumerate(('독감을 다룬 뉴스가 늘었다', '걱정이 되어 검색한 사람도 늘었다', '환자가 많다고 잘못 예측하였다')):
        y = 14 + 48 * k
        b += rect(446, y, 233, 32, '#fdf1ef' if k == 2 else '#f5f8fd', WARN if k == 2 else CARD_L, 7, 1.3) + T(562.5, y + 20.6, t, 12.2, INK, weight=700 if k == 2 else 400)
        if k < 2:
            b += arrow(562.5, y + 33.5, 562.5, y + 46.5, INK, 1.8, 7)
    return svg(680, 170, b)


ICE = (12, 14, 22, 34, 50, 68, 88, 94, 60, 34, 20, 13)
ACC = (4, 4, 7, 14, 28, 46, 74, 82, 34, 12, 6, 4)


def fig_cause():
    """함께 변하는 두 값과 숨은 원인"""
    X, Y = lambda m: 36 + 26.5 * m, lambda v: 132 - 1.08 * v
    b = _axes(30, 132, 336, 126, '', '상댓값') + ''.join(T(X(m), 148, str(m + 1), 11, INK) for m in range(12)) + T(366, 148, '월', 11.5, INK, 'end')
    for d, c, dash in ((ICE, '#4b9ad0', ''), (ACC, WARN, ' stroke-dasharray="6 4"')):
        b += '<polyline points="' + ' '.join(f'{X(m):.1f},{Y(v):.1f}' for m, v in enumerate(d)) + f'" fill="none" stroke="{c}" stroke-width="2.6" stroke-linejoin="round"{dash}/>'
    b += T(X(4.6), Y(80), '아이스크림', 12, '#2f78ad', 'end', 700) + T(X(4.6), Y(66), '판매량', 12, '#2f78ad', 'end', 700) + T(X(6.35), Y(19), '물놀이 사고 건수', 12, WARN, weight=700)
    b += rect(470, 4, 130, 34, '#fdf0df', '#d9822b', 8, 1.5) + T(535, 26, '기온이 높아진다', 12.6, INK, weight=700)
    for x, t in ((398, '아이스크림이 많이 팔린다'), (542, '물놀이를 많이 한다')):
        b += rect(x, 78, 136, 34, '#f5f8fd', CARD_L, 8, 1.3) + T(x + 68, 99.6, t, 11.4, INK, weight=700)
    b += arrow(512, 40, 478, 75, '#d9822b', 2.4, 9) + arrow(558, 40, 596, 75, '#d9822b', 2.4, 9)
    return svg(680, 152, b + path('M466,115 V130 H610 V115', 'none', GRAY, 1.6, '5 4') + rect(478, 120, 120, 20, '#ffffff', 'none', 0, 0) + T(538, 134.4, '✗ 원인이 아니다', 12, WARN, weight=700))


def fig_cost():
    """개인 정보 유출과 전기 사용량"""
    b, base = '', 124
    for x, t in ((0.7, '개인 정보 유출 신고 건수 (우리나라)'), (349.3, '데이터 센터의 전기 사용량 (세계)')):
        b += rect(x, 0.7, 330, 148.6, '#f8fafd', CARD_L, 8, 1.2) + T(x + 165, 20, t, 12.6, INK, weight=700)
    for x0, u, top, rows, c, bg in ((30, '건', 447, (('2024년', 307, False), ('2025년', 447, False)), WARN, '#f6d5cf'), (378, ' TWh', 950, (('2025년', 485, False), ('2030년(예상)', 950, True)), AI, '#dfe2fa')):
        for k, (y, v, dash) in enumerate(rows):
            x, h = x0 + 18 + 92 * k, 76 * v / top
            b += rect(x, round(base - h, 1), 52, round(h, 1), bg if dash else c, c, 0, 1.4, ' stroke-dasharray="5 3"' if dash else '') + T(x + 26, round(base - h - 6, 1), f'{v}{u}', 12.2, INK, weight=700) + T(x + 26, base + 17, y, 11.8, INK)
        b += line(x0, base, x0 + 180, base, INK, 1.2)
    b += person(270, 116, 62, '#8a94a6') + lock(288, 92, 1.5) + _server(602, 116, 1.24, 4) + _server(646, 116, 1.24, 4)
    return svg(680, 150, b)


# ── 마무리 문제 ───────────────────────────────────────────
def fig_q_flow():
    """빠른 길 안내의 과정"""
    b = ''
    for k, (n, t) in enumerate((('(가)', '자동차의 위치와 속력을 모은다'), ('(나)', '모은 기록을 서버에 저장한다'), ('(다)', '막히는 구간을 찾는다'), ('(라)', '빠른 길을 알려 준다'))):
        y = 1 + 40 * k
        b += T(0, y + 18, n, 12.8, INK, 'start', 700) + rect(32, y, 214, 27, '#ffffff', INK, 5, 1.2) + T(139, y + 18, t, 12.2, INK)
        if k < 3:
            b += arrow(139, y + 28, 139, y + 39.4, INK, 1.4, 6)
    return svg(278, 150, b)


def fig_q_wind():
    """두 지역의 계절별 평균 풍속"""
    Y = lambda v: 128 - 12.6 * v
    b = _axes(24, 128, 250, 120, '', '평균 풍속(m/s)', (), [(Y(v), str(v)) for v in (2, 4, 6, 8)]) + ''.join(line(24, Y(v), 264, Y(v), '#d3dae6', 1, '3 3') for v in (2, 4, 6, 8))
    for k, (s, p, q) in enumerate((('봄', 6, 5), ('여름', 3, 5), ('가을', 5, 5), ('겨울', 8, 5))):
        x = 38 + 57 * k
        b += rect(x, Y(p), 18, round(12.6 * p, 1), '#5b6578', INK, 0, 1) + rect(x + 20, Y(q), 18, round(12.6 * q, 1), '#ffffff', INK, 0, 1) + T(x + 19, 144, s, 11.8, INK)
    b += rect(150, 157, 12, 10, '#5b6578', INK, 0, 1) + T(167, 166.4, 'A 지역', 11.8, INK, 'start') + rect(214, 157, 12, 10, '#ffffff', INK, 0, 1) + T(231, 166.4, 'B 지역', 11.8, INK, 'start')
    return svg(278, 172, b)


def fig_q_scatter():
    """달마다 조사한 아이스크림 판매량과 물놀이 사고 건수"""
    X, Y = lambda v: 28 + 2.3 * v, lambda v: 132 - 1.24 * v
    b = _axes(28, 132, 244, 124, '아이스크림 판매량(상댓값)', '물놀이 사고 건수(상댓값)', [(X(v), str(v)) for v in (20, 40, 60, 80)], [(Y(v), str(v)) for v in (20, 40, 60, 80)])
    return svg(278, 168, b + ''.join(circle(X(p), Y(q), 3.3, INK, 'none', 0) for p, q in zip(ICE, ACC)))
