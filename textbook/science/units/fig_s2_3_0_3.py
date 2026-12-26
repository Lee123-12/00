"""통합과학2 Ⅲ-03 과학 기술과 인간의 삶 그림. 색 약속: 인공지능과 인터넷 남색(AI), 유용성 초록(GOOD), 한계 빨강(WARN)"""
import math

from draw import BLUE, GRAY, INK, MUTED, T, arrow, car, circle, ellipse, group, line, path, poly, rect, svg
from energy import home
from geo import clip, cloud, conifer
from icons import eye, person, phone
from tech import AI, GOOD, STEEL, STEEL_D, WARN, monitor, robot
from units.fig_s2_2_1_1 import CARD_L, SKY
from units.fig_s2_2_1_3 import _row
from units.fig_s2_3_0_2 import _bus, _server

PANEL, AI_L, FLOOR = '#f5f8fd', '#e9ebfb', '#e6dccb'


# ── 도구: 여러 가지 로봇과 사물 ───────────────────────────
def _vac(x, y, s=1.0, c='#e8edf6'):
    """청소 로봇의 옆모습(앞이 오른쪽). (x, y) = 바닥 가운데, 폭 56"""
    b = circle(-17, -4, 4, INK, 'none', 0) + circle(15, -4, 4, INK, 'none', 0) + path('M-28,-6 V-12 Q-28,-19 -20,-19 H20 Q28,-19 28,-12 V-6Z', c, STEEL_D, 1.4)
    b += rect(-9, -25, 18, 6.5, STEEL, STEEL_D, 2.5, 1.2) + rect(19, -15.5, 9, 6.5, '#27324f', 'none', 1.5, 0) + circle(23.5, -12.2, 1.6, '#ff8a6b', 'none', 0) + line(-20, -13, 8, -13, AI, 1.8)
    return group(b, x, y, s)


def _chair(x, y, s=1.0, c='#8a6a42'):
    """의자의 옆모습. (x, y) = 바닥 가운데, 등받이가 오른쪽"""
    return group(path('M-12,0 V-20 M12,0 V-44 M-14,-20 H12', 'none', c, 4.2, None, 'stroke-linecap="round"'), x, y, s)


def _arm(x, y, s=1.0, c='#f2a93b', p=((0, -13), (-10, -48), (30, -60), (44, -36))):
    """공장의 로봇 팔. (x, y) = 받침 바닥의 가운데, p = 관절의 위치"""
    b = poly([(-16, 0), (16, 0), (10, -12), (-10, -12)], STEEL, STEEL_D, 1.3)
    for (x1, y1), (x2, y2), w in zip(p, p[1:], (11, 9, 5)):
        b += line(x1, y1, x2, y2, '#8f5a12', w + 2.4) + line(x1, y1, x2, y2, c, w)
    return group(b + ''.join(circle(u, v, r, '#ffffff', STEEL_D, 1.4) for (u, v), r in zip(p, (6, 5.6, 4.6))), x, y, s)


def _serve(x, y, s=1.0):
    """물건을 나르는 로봇. (x, y) = 바닥 가운데, 키 58"""
    b = circle(-9, -3, 3, INK, 'none', 0) + circle(9, -3, 3, INK, 'none', 0) + rect(-15, -12, 30, 8, '#dfe7f3', STEEL_D, 3, 1.3) + rect(-13, -44, 4, 32, STEEL, STEEL_D, 0, 1) + rect(9, -44, 4, 32, STEEL, STEEL_D, 0, 1)
    b += rect(-14, -29, 28, 3.4, '#ffffff', STEEL_D, 1, 1) + rect(-7, -25, 13, 12, '#d9a86a', '#8a5f2c', 1, 1) + rect(-6, -38, 11, 8.6, '#d9a86a', '#8a5f2c', 1, 1)
    return group(b + rect(-15, -58, 30, 15, '#27324f', STEEL_D, 4.5, 1.2) + circle(-5, -50.5, 2, '#8fe0ff', 'none', 0) + circle(5, -50.5, 2, '#8fe0ff', 'none', 0), x, y, s)


def _rover(x, y, s=1.0):
    """화성 탐사 로버(앞이 오른쪽). (x, y) = 바닥 가운데"""
    b = path('M-24,-8 L-12,-18 H8 L24,-8 M2,-18 V-8', 'none', STEEL_D, 3) + ''.join(circle(u, -7, 7, '#4a5266', INK, 1.2) + circle(u, -7, 2.6, '#c9d3e2', 'none', 0) for u in (-24, 1, 25))
    b += rect(-26, -31, 48, 13, '#f3f5f9', STEEL_D, 2, 1.3) + poly([(-26, -31), (-35, -39), (-31, -42), (-20, -31)], '#8a94a6', STEEL_D, 1) + line(13, -31, 13, -50, STEEL_D, 3) + rect(5, -58, 18, 9, '#f3f5f9', STEEL_D, 2, 1.3)
    return group(b + circle(19, -53.5, 2.3, '#27324f', 'none', 0) + line(22, -26, 34, -22, STEEL_D, 3) + line(34, -22, 38, -13, STEEL_D, 3), x, y, s)


def _fire_robot(x, y, s=1.0):
    """무인 소방 로봇(앞이 오른쪽)"""
    b = ''.join(circle(u, -6, 6.6, INK, 'none', 0) + circle(u, -6, 2.4, '#c9d3e2', 'none', 0) for u in (-20, -4, 12, 27)) + path('M-29,-11 V-24 H20 L33,-17 V-11Z', '#d2453b', '#7a1f18', 1.3)
    return group(b + rect(-14, -31, 15, 7, STEEL, STEEL_D, 1.5, 1.1) + line(-5, -32, 20, -39, STEEL_D, 5) + circle(27, -19, 2.4, '#fff3b0', '#7a1f18', 0.8) + line(-24, -18, 10, -18, '#ffffff', 2), x, y, s)


def _flame(x, y, h):
    """불꽃. (x, y) = 아래 가운데"""
    b = path(f'M0,0 C-{h * 0.45:.1f},-{h * 0.12:.1f} -{h * 0.3:.1f},-{h * 0.55:.1f} 0,-{h} C{h * 0.08:.1f},-{h * 0.7:.1f} {h * 0.46:.1f},-{h * 0.5:.1f} 0,0Z', '#f08a2c', 'none', 0)
    return group(b + path(f'M0,0 C-{h * 0.2:.1f},-{h * 0.08:.1f} -{h * 0.14:.1f},-{h * 0.32:.1f} 0,-{h * 0.55:.1f} C{h * 0.16:.1f},-{h * 0.34:.1f} {h * 0.2:.1f},-{h * 0.16:.1f} 0,0Z', '#ffd45e', 'none', 0), x, y)


def _lamp(x, y, s=1.0, on=True):
    """가로등(등이 오른쪽). (x, y) = 기둥의 바닥"""
    b = path('M0,0 V-46 Q0,-54 9,-54 H17', 'none', STEEL_D, 3.2) + rect(13, -56, 15, 5, STEEL, STEEL_D, 2, 1)
    return group((poly([(14, -51), (27, -51), (42, 0), (0, 0)], '#ffe48a', 'none', 0).replace('/>', ' opacity="0.7"/>') if on else '') + b, x, y, s)


def _wifi(x, y, s=1.0, c=AI, rot=0):
    """무선 신호. (x, y) = 아래의 점"""
    return group(circle(0, 0, 1.8, c, 'none', 0) + path('M-5,-5 Q0,-9.5 5,-5 M-9,-9 Q0,-17 9,-9', 'none', c, 2), x, y, s, rot)


def _bottle(x, y, s=1.0, c='#a9d6f2', rot=0):
    """페트병. (x, y) = 가운데"""
    return group(rect(-5, -7, 10, 17, c, STEEL_D, 2.5, 1) + poly([(-5, -5), (-2.2, -11), (2.2, -11), (5, -5)], c, STEEL_D, 1) + rect(-2.6, -14, 5.2, 3.6, BLUE, 'none', 1, 0) + rect(-5, -1, 10, 5, '#ffffff', 'none', 0, 0), x, y, s, rot)


def _elder(x, y, s=1.0):
    """의자에 앉은 어르신(왼쪽을 본다). (x, y) = 바닥 가운데, 키 70"""
    b = rect(-22, -26, 42, 9, '#7f9bd6', '#3d5aa8', 3, 1.2) + rect(14, -54, 8, 54, '#7f9bd6', '#3d5aa8', 3, 1.2) + rect(-20, -17, 6, 17, '#3d5aa8', 'none', 1, 0) + path('M-9,-26 V-42 Q-9,-50 -1,-50 Q7,-50 7,-42 V-26Z', '#c98b9b', '#7d4a58', 1.1)
    b += path('M-4,-26 H-18 V-3', 'none', '#5b6578', 6, None, 'stroke-linejoin="round" stroke-linecap="round"') + circle(-1, -60, 8.4, '#f1cfae', '#8a6a42', 1)
    return group(b + path('M-9.6,-61 Q-9.4,-70 -1,-69.8 Q7.4,-70 7.6,-61 Q-1,-67 -9.6,-61Z', '#dfe3ea', '#8a94a6', 0.8), x, y, s)


def fig_tools():
    """도구 모아 보기"""
    b = _vac(40, 70) + _chair(100, 70) + _arm(150, 70) + _serve(235, 70) + _rover(300, 70) + _fire_robot(380, 70) + _flame(430, 70, 34) + _lamp(460, 70) + _lamp(515, 70, 1, False) + _wifi(570, 60) + _bottle(600, 50) + _bottle(630, 50, rot=80)
    return svg(680, 80, b)


# ── 첫머리: 어르신의 안부를 전하는 플러그 ─────────────────
def fig_open():
    """전기 사용량으로 안부를 확인하는 스마트플러그"""
    a = rect(0, 0, 210, 108, '#fdf6e9', 'none', 0, 0) + rect(0, 88, 210, 20, '#dcc7a2', 'none', 0, 0) + rect(14, 60, 62, 28, '#b98a56', '#7a5630', 2, 1.2) + monitor(45, 35, 52, 32, rect(2, 2, 48, 28, '#9fd0ee', 'none', 2, 0) + poly([(20, 9), (20, 23), (32, 16)], '#ffffff'))
    a += path('M71,42 H96 V60', 'none', '#27324f', 2) + rect(86, 60, 20, 17, '#ffffff', STEEL_D, 3, 1.4) + circle(92, 68.5, 1.7, INK, 'none', 0) + circle(100, 68.5, 1.7, INK, 'none', 0) + _wifi(112, 57, 0.95, AI, 40)
    a += _elder(164, 88)
    x0, y0, w = 14, 86, 196
    X, Y = lambda t: x0 + w * t / 48, lambda v: y0 - 56 * v
    use = lambda t: 0.1 + 0.62 * math.exp(-((t - 8) / 1.7) ** 2) + 0.36 * math.exp(-((t - 12.8) / 1.4) ** 2) + 0.8 * math.exp(-((t - 20) / 1.8) ** 2)
    g = rect(0, 0, 226, 108, '#ffffff', 'none', 0, 0) + rect(X(24), 12, w / 2, y0 - 12, '#fdecea', 'none', 0, 0) + line(X(24), 12, X(24), y0, GRAY, 1.1, '4 3') + T(X(12), 25, '어제', 11.8, INK, weight=700) + T(X(36), 25, '오늘', 11.8, WARN, weight=700)
    g += '<polyline points="' + ' '.join(f'{X(k / 4):.1f},{Y(use(k / 4) if k < 96 else 0.1):.1f}' for k in range(0, 190)) + f'" fill="none" stroke="{AI}" stroke-width="2.4" stroke-linejoin="round"/>'
    g += arrow(x0, y0, x0 + w + 8, y0, INK, 1.2, 7) + arrow(x0, y0, x0, 8, INK, 1.2, 7) + T(X(36), 58, '변화가 없다', 12, WARN, weight=700) + T(x0 + w + 6, 100, '시간', 10.8, INK, 'end') + T(x0 - 2, 100, '전기 사용량', 10.8, INK, 'start')
    p = rect(0, 0, 190, 108, PANEL, 'none', 0, 0) + phone(52, 54, 52, 90, '#ffffff') + rect(30, 22, 44, 17, WARN, 'none', 3, 0) + T(52, 34.4, '확인 필요', 9.8, '#ffffff', weight=700) + home(52, 78, 0.74) + _wifi(93, 44, 1.1, AI, 40) + person(136, 98, 66, '#3b5a99')
    b = ''
    for x, w1, body, t, u in ((0.6, 208, a, '전기 사용량과 밝기를 잰다', 'TV에 연결한 스마트플러그'), (237, 226, g, '평소와 다른 점을 찾는다', '이틀 동안의 기록을 견준 모습'), (491, 188, p, '담당자에게 알린다', '전화하거나 찾아가 안부를 묻는다')):
        b += clip(x, 0.6, w1, 107, group(body, x, 0.6), 8, CARD_L) + T(x + w1 / 2, 126, t, 12.4, INK, weight=700) + T(x + w1 / 2, 142, u, 11.4, MUTED)
    return svg(680, 147, b + arrow(212, 54, 233, 54, INK, 2.3, 8) + arrow(467, 54, 487, 54, INK, 2.3, 8))


# ── 1절 인공지능 로봇 ─────────────────────────────────────
def fig_robot():
    """로봇의 감지, 판단, 동작을 사람의 몸과 견주기"""
    def c1(w):
        return rect(0, 58, w, 14, FLOOR, 'none', 0, 0) + _vac(44, 58, 1.1) + _chair(142, 58, 0.98) + ''.join(path(f'M{80 + 12 * k},{37 - 4 * k} Q{86 + 13 * k},45 {80 + 12 * k},{53 + (1 if k else 0)}', 'none', WARN, 1.9) for k in range(3))

    def c2(w):
        b = rect(18, 8, 140, 56, '#ffffff', CARD_L, 3, 1.1) + ''.join(line(18, 8 + 14 * k, 158, 8 + 14 * k, '#e6ebf4', 0.9) for k in range(1, 4)) + ''.join(line(18 + 14 * k, 8, 18 + 14 * k, 64, '#e6ebf4', 0.9) for k in range(1, 10))
        b += rect(80, 27, 20, 18, '#c79b66', '#7a5630', 2, 1.1) + line(48, 36, 74, 36, WARN, 2, '4 3') + T(66, 32, '✗', 11, WARN, weight=700)
        return b + path('M46,42 C62,60 116,62 134,40', 'none', GOOD, 2.8) + poly([(129, 41.5), (137.5, 33), (138.6, 44.6)], GOOD) + circle(38, 36, 9, '#e8edf6', STEEL_D, 1.3) + circle(38, 36, 3.4, STEEL, STEEL_D, 1)

    def c3(w):
        b = rect(0, 58, w, 14, FLOOR, 'none', 0, 0) + _vac(80, 58, 1.35)
        return b + ''.join(path(f'M{u - 8},60 A9.4,9.4 0 0 0 {u + 8},60', 'none', BLUE, 2.2) + poly([(u + 11, 56), (u + 9.6, 63.4), (u + 4.4, 58.4)], BLUE) for u in (57, 100)) + arrow(124, 40, 160, 40, BLUE, 3, 10)

    def m1(w):
        return eye(26, 19, 14) + T(48, 23.4, '눈으로 의자를 본다', 11.8, INK, 'start')

    def m2(w):
        b = path('M14,25 C8,23 9,14 15,13 C16,6 27,5 30,9 C38,8 41,16 37,21 C38,27 30,29 27,26 C22,30 15,29 14,25Z', '#f3b8b8', '#a8535a', 1.3) + path('M19,12 q4,4 1,8 M27,10 q-2,5 3,7 M23,26 q0,-5 6,-5', 'none', '#a8535a', 1.1)
        return b + T(48, 23.4, '뇌가 길을 판단한다', 11.8, INK, 'start')

    def m3(w):
        return path('M18,6 C28,10 28,18 22,24 L24,32 H31 M18,6 C11,12 13,20 16,25 L15,32', '#f1cfae', '#8a6a42', 1.4) + path('M19,10 C23,14 22,19 19,23', 'none', '#c2574f', 3) + T(48, 23.4, '근육이 다리를 움직인다', 11.8, INK, 'start')
    b = T(28, 67, '청소', 12.4, AI, weight=700) + T(28, 83, '로봇', 12.4, AI, weight=700) + T(28, 151, '사람', 12.4, INK, weight=700)
    for k, (t, f, u, g) in enumerate((('감지', c1, '센서가 의자를 알아챈다', m1), ('판단', c2, '제어 장치가 피해 갈 길을 정한다', m2), ('동작', c3, '모터가 바퀴를 돌린다', m3))):
        x, w = 62 + 214 * k, 189
        b += rect(x + w / 2 - 32, 0.6, 64, 21, AI, 'none', 10.5, 0) + T(x + w / 2, 15.8, t, 12.6, '#ffffff', weight=700) + clip(x, 28, w, 72, group(rect(0, 0, w, 74, PANEL, 'none', 0, 0) + group(f(176), 6 if k == 1 else 0, 0) + (rect(0, 58, w, 14, FLOOR, 'none', 0, 0) + group(f(176), 0, 0) if k != 1 else ''), x, 28), 8, CARD_L)
        b += T(x + w / 2, 117, u, 12, INK) + clip(x, 128, w, 38, group(rect(0, 0, w, 40, '#fdf6ec', 'none', 0, 0) + g(w), x, 128), 7, '#d9c7a4')
        if k < 2:
            b += arrow(x + w + 4, 64, x + w + 22, 64, INK, 2.2, 8) + arrow(x + w + 4, 147, x + w + 22, 147, INK, 2.2, 8)
    return svg(680, 167, b)


def fig_compare():
    """정해진 대로 움직이는 로봇과 인공지능 로봇"""
    a = rect(0, 0, 330, 94, PANEL, 'none', 0, 0) + rect(0, 78, 330, 18, '#d5dae3', 'none', 0, 0) + rect(0, 70, 330, 8, STEEL, STEEL_D, 0, 1) + ''.join(circle(12 + 26 * k, 74, 2.4, STEEL_D, 'none', 0) for k in range(13))
    a += ''.join(rect(108 + 74 * k, 46, 44, 24, '#e7b18a', '#8a5f2c', 2, 1.2) + circle(130 + 74 * k, 52, 3, '#ffffff' if k > 0 else WARN, '#8a5f2c', 1) for k in range(3)) + _arm(76, 70, 0.86, p=((0, -13), (-6, -46), (34, -58), (63, -26))) + arrow(262, 34, 312, 34, BLUE, 2.8, 9) + T(286, 25, '컨베이어', 11, INK)
    c = rect(0, 0, 330, 94, '#eef3e6', 'none', 0, 0) + rect(0, 16, 330, 64, '#e4e8ef', 'none', 0, 0) + _serve(38, 74, 0.94) + person(176, 72, 48, '#c2574f') + rect(203, 58, 16, 14, '#7a5630', '#4b3218', 2, 1.1) + path('M206,58 q5,-8 10,0', 'none', '#4b3218', 1.6)
    c += line(58, 60, 160, 60, GRAY, 2, '5 4') + path('M60,66 C104,90 236,92 282,66', 'none', GOOD, 3) + poly([(276, 64), (288, 60.5), (283.6, 72)], GOOD) + pin_flag(302, 66) + ''.join(path(f'M{62 + 11 * k},{34 - 3 * k} Q{68 + 12 * k},42 {62 + 11 * k},{50 + 3 * k}', 'none', AI, 1.7) for k in range(3))
    b = ''
    for x, body, t, col, u, v in ((0.6, a, '정해진 대로 움직이는 로봇', STEEL_D, '같은 자리에서 같은 동작을 되풀이한다', '물건의 위치가 바뀌면 일하기 어렵다'), (349, c, '인공지능 로봇', AI, '주변을 살피며 갈 길을 스스로 정한다', '배우지 않은 상황에서는 실수할 수 있다')):
        b += T(x + 165, 13, t, 12.8, col, weight=700) + clip(x, 21, 330, 92, group(body, x, 21), 8, CARD_L) + T(x + 165, 130, u, 11.9, INK) + T(x + 165, 146, v, 11.9, INK)
    return svg(680, 150, b)


def pin_flag(x, y):
    """도착할 곳의 깃발. (x, y) = 깃대의 바닥"""
    return line(x, y, x, y - 30, STEEL_D, 2.2) + poly([(x, y - 30), (x + 17, y - 25), (x, y - 19)], '#d2453b')


def _c_fire(cx):
    b = rect(cx - 80, 52, 160, 18, '#6b6f7a', 'none', 0, 0) + rect(cx - 80, 0, 160, 52, '#f6e3d3', 'none', 0, 0) + ''.join(circle(cx + u, v, r, '#b9b3ad', 'none', 0) for u, v, r in ((8, 8, 11), (26, 4, 13), (46, 9, 14), (66, 5, 12)))
    return b + ''.join(_flame(cx + u, 58, h) for u, h in ((38, 26), (50, 36), (66, 30))) + _fire_robot(cx - 36, 62, 0.94) + path(f'M{cx - 14},25 Q{cx + 14},8 {cx + 40},32 M{cx - 14},27 Q{cx + 12},14 {cx + 34},40', 'none', '#5aa5e6', 2.4)


def _c_mars(cx):
    d = rect(cx - 80, 0, 160, 46, '#f3cfae', 'none', 0, 0) + path(f'M{cx - 80},50 Q{cx - 40},36 {cx},46 T{cx + 80},42 V72 H{cx - 80}Z', '#c8794a', 'none', 0) + ''.join(ellipse(cx + u, v, r, r * 0.5, '#9a5530', 'none', 0) for u, v, r in ((44, 61, 9), (58, 56, 6), (-62, 63, 5)))
    return d + circle(cx + 56, 14, 5, '#ffffff', 'none', 0) + _rover(cx - 14, 64, 0.95) + path(f'M{cx + 22},62 Q{cx + 40},46 {cx + 68},50', 'none', '#ffffff', 2, '4 3')


def _c_surgery(cx):
    b = rect(cx - 80, 0, 160, 72, '#eaf4f4', 'none', 0, 0) + rect(cx - 66, 54, 92, 8, '#ffffff', STEEL_D, 3, 1.1) + ellipse(cx - 52, 48, 7, 6, '#f1cfae', '#8a6a42', 1) + path(f'M{cx - 44},54 Q{cx - 40},42 {cx - 24},43 H{cx + 20} V54Z', '#7fc6bb', '#3b7f76', 1.1)
    for u, v in ((-26, -8), (-10, 4), (6, 18)):
        b += path(f'M{cx + v},0 V12 L{cx + u + 2},24 V40', 'none', STEEL_D, 3.4) + circle(cx + v, 12, 3, '#ffffff', STEEL_D, 1.2) + circle(cx + u + 2, 24, 3, '#ffffff', STEEL_D, 1.2)
    return b + monitor(cx + 54, 24, 34, 24, circle(17, 12, 7, '#f3b8b8', 'none', 0) + path('M9,14 q8,-8 16,0', 'none', '#c2574f', 1.6)) + person(cx + 56, 71, 28, '#3b7f76')


def _c_care(cx):
    b = rect(cx - 80, 0, 160, 72, '#fdf6e9', 'none', 0, 0) + rect(cx - 80, 60, 160, 12, '#dcc7a2', 'none', 0, 0) + robot(cx - 46, 63, 0.86) + _elder(cx + 50, 63, 0.7)
    return b + poly([(cx - 26, 20), (cx - 33, 25), (cx - 18, 24)], '#ffffff', AI, 1.2) + rect(cx - 30, 4, 60, 20, '#ffffff', AI, 6, 1.2) + rect(cx - 25, 20, 9, 3.4, '#ffffff', 'none', 0, 0) + T(cx, 18.2, '약 드세요', 11.4, INK, weight=700)


def fig_robots():
    """로봇을 활용하는 분야"""
    return svg(680, 122, _row(((_c_fire, '#f6e3d3', '재난 현장', '사람이 들어가기 힘든', '뜨거운 곳에서 불을 끈다'), (_c_mars, '#f3cfae', '우주 탐사', '화성의 바위를 피하며', '운전의 약 90 %를 스스로 한다'),
                               (_c_surgery, '#eaf4f4', '의료', '의사가 조종하여 좁은 곳을', '정밀하게 수술한다'), (_c_care, '#fdf6e9', '돌봄', '말동무가 되어 주고', '약 먹을 시간을 알린다')), 0.6, 70))


# ── 2절 사물 인터넷 ───────────────────────────────────────
def _purifier(x, y, s=1.0, on=True):
    """공기 청정기. (x, y) = 바닥 가운데"""
    b = rect(-13, -44, 26, 44, '#ffffff', STEEL_D, 5, 1.4) + rect(-8, -26, 16, 20, STEEL, 'none', 2, 0) + ''.join(line(-8, -22 + 5 * k, 8, -22 + 5 * k, '#ffffff', 1.4) for k in range(4)) + circle(0, -35, 3, GOOD if on else GRAY, 'none', 0)
    return group(b + (''.join(path(f'M{u},-49 q-4,-5 0,-9 t0,-9', 'none', BLUE, 1.8) for u in (-7, 1, 9)) if on else ''), x, y, s)


def _window(x, y, w=44, h=46, shut=True):
    """창문. (x, y) = 왼쪽 위"""
    b = rect(x, y, w, h, '#d9d6cf' if shut else '#cfe6fb', '#8a6a42', 1, 2.4) + ''.join(circle(x + u, y + v, 1.4, '#a59a86', 'none', 0) for u, v in ((8, 10), (17, 22), (30, 12), (37, 30), (12, 36), (26, 38)))
    return b + line(x + w / 2, y, x + w / 2, y + h, '#8a6a42', 3)


def fig_iot():
    """사물 인터넷이 공기를 관리하는 과정"""
    def c1(w):
        b = rect(0, 0, w, 88, '#fdf6e9', 'none', 0, 0) + _window(14, 16, 48, 50, True) + rect(84, 22, 78, 42, '#ffffff', STEEL_D, 6, 1.5) + T(123, 40, '미세 먼지', 11, INK) + T(123, 56, '나쁨', 13.4, WARN, weight=700)
        return b + ''.join(circle(u, v, 1.7, '#a59a86', 'none', 0) for u, v in ((72, 14), (76, 40), (70, 60), (100, 12), (130, 10), (152, 14), (98, 76), (126, 78), (156, 74), (20, 78), (48, 80), (170, 40)))

    def c2(w):
        b = rect(0, 0, w, 88, PANEL, 'none', 0, 0) + cloud(w / 2, 30, 98, '#ffffff', AI, 1.4) + _server(w / 2, 58, 0.9)
        return b + T(w / 2, 77, '기준보다 높다!', 12, WARN, weight=700)

    def c3(w):
        b = rect(0, 0, w, 88, '#eef6ef', 'none', 0, 0) + _window(12, 16, 48, 50, True) + arrow(18, 74, 34, 74, GOOD, 2, 7) + arrow(54, 74, 38, 74, GOOD, 2, 7) + _purifier(92, 78, 0.98) + phone(144, 45, 47, 66, '#ffffff')
        return b + rect(125, 22, 38, 15, GOOD, 'none', 3, 0) + T(144, 33, '알림', 9.8, '#ffffff', weight=700) + T(144, 51, '창문을', 9.6, INK) + T(144, 63, '닫았어요', 9.6, INK)
    b = ''
    for k, (t, f, u, v) in enumerate((('센서가 달린 사물', c1, '공기 상태를 재어', '인터넷으로 보낸다'), ('인터넷과 서버', c2, '모인 정보를 분석하여', '할 일을 정한다'), ('통신 장치가 달린 사물', c3, '명령을 받아 창문을 닫고', '공기 청정기를 켠다'))):
        x, w = 0.6 + 246 * k, 187
        b += T(x + w / 2, 13, t, 12.6, AI, weight=700) + clip(x, 21, w, 86, group(f(w), x, 21), 8, CARD_L) + T(x + w / 2, 125, u, 11.9, INK) + T(x + w / 2, 141, v, 11.9, INK)
        if k < 2:
            b += arrow(x + w + 9, 72, x + w + 50, 72, INK, 2.4, 9) + _wifi(x + w + 29, 60, 1.15) + T(x + w + 29, 89, '정보' if k == 0 else '명령', 11.2, INK)
    return svg(680, 146, b)


def _c_home(cx):
    b = rect(cx - 80, 0, 160, 72, '#eaf1fb', 'none', 0, 0) + rect(cx - 80, 60, 160, 12, '#cfe0bd', 'none', 0, 0) + home(cx + 34, 62, 1.18) + phone(cx - 44, 36, 39, 58, '#ffffff')
    for k, (t, on) in enumerate((('전등', True), ('가스', False))):
        b += T(cx - 52, 29 + 17 * k, t, 8.6, INK) + rect(cx - 42, 22.6 + 17 * k, 13, 7.6, GOOD if on else GRAY, 'none', 3.8, 0) + circle(cx - (32.8 if on else 38.2), 26.4 + 17 * k, 2.9, '#ffffff', 'none', 0)
    return b + _wifi(cx - 10, 34, 1.1, AI, 60)


def _c_health(cx):
    b = rect(cx - 80, 0, 160, 72, '#fdf3f3', 'none', 0, 0) + path(f'M{cx - 80},52 C{cx - 50},44 {cx - 30},46 {cx - 8},44 L{cx - 4},24 C{cx - 30},22 {cx - 56},20 {cx - 80},22Z', '#f1cfae', '#8a6a42', 1.2) + path(f'M{cx - 8},44 C{cx + 6},46 {cx + 20},44 {cx + 26},38 C{cx + 28},30 {cx + 12},24 {cx - 4},24Z', '#f1cfae', '#8a6a42', 1.2)
    b += rect(cx - 45, 17, 13, 36, '#3b4660', 'none', 2, 0) + rect(cx - 50, 23, 23, 22, '#27324f', '#11182b', 4, 1.2) + T(cx - 38.5, 38, '72', 11, '#7fe0a8', weight=700)
    return b + '<polyline points="' + ' '.join(f'{cx + u},{v}' for u, v in ((26, 58), (36, 58), (40, 50), (45, 66), (50, 58), (60, 58), (64, 50), (69, 66), (73, 58))) + f'" fill="none" stroke="{WARN}" stroke-width="2"/>' + _wifi(cx + 44, 32, 1.1)


def _c_stop(cx):
    b = rect(cx - 80, 0, 160, 72, SKY, 'none', 0, 0) + rect(cx - 80, 56, 160, 16, '#c9ced8', 'none', 0, 0) + line(cx + 66, 6, cx + 66, 58, STEEL_D, 3) + rect(cx + 6, 6, 62, 25, '#27324f', '#11182b', 3, 1.2) + T(cx + 37, 16.6, '7번 버스', 9, '#ffffff') + T(cx + 37, 27.4, '3분 뒤', 9.6, '#ffd45e', weight=700)
    return b + _bus(cx - 42, 58, 1.24) + _wifi(cx - 42, 26, 1.0) + person(cx + 40, 60, 26, '#3b5a99') + person(cx + 52, 60, 24, '#c2574f')


def _c_leak(cx):
    b = rect(cx - 80, 0, 160, 24, '#c9ced8', 'none', 0, 0) + rect(cx - 80, 24, 160, 50, '#c8a67c', 'none', 0, 0) + rect(cx - 80, 43, 160, 12, '#9fb2cc', STEEL_D, 0, 1.3) + ''.join(rect(cx + u, 40, 6, 18, '#8397b5', STEEL_D, 1, 1.1) for u in (-46, 40))
    b += ''.join(path(f'M{cx + 12},55 q{u},4 {1.5 * u},{12 - abs(u) * 0.4}', 'none', '#2f7fd0', 2) for u in (-7, -2.5, 2.5, 7)) + ellipse(cx + 12, 69, 15, 4, '#6fb3ea', 'none', 0)
    return b + ''.join(rect(cx + u - 5.5, 31, 11, 9, '#ffffff', AI, 2, 1.3) + line(cx + u, 31, cx + u, 18, AI, 1.6) + _wifi(cx + u, 17, 0.72) for u in (-24, 28))


def fig_iot_use():
    """생활에서 활용하는 사물 인터넷"""
    return svg(680, 122, _row(((_c_home, '#eaf1fb', '스마트 홈', '집 밖에서 전등과 가스를', '확인하고 끈다'), (_c_health, '#fdf3f3', '건강 관리', '손목 기기로 잰 심박수를', '병원이나 가족에게 보낸다'),
                               (_c_stop, SKY, '버스 도착 안내', '버스의 위치를 받아', '도착할 시각을 알린다'), (_c_leak, '#c8a67c', '수도관 관리', '수압과 소리의 변화로', '물이 새는 곳을 찾는다')), 0.6, 70))


# ── 3절 유용성과 한계 ─────────────────────────────────────
def _c_sort(cx):
    b = rect(cx - 80, 0, 160, 72, PANEL, 'none', 0, 0) + rect(cx - 80, 54, 160, 8, STEEL, STEEL_D, 0, 1) + ''.join(circle(cx - 74 + 21 * k, 58, 2.3, STEEL_D, 'none', 0) for k in range(8)) + rect(cx - 80, 0, 160, 6, STEEL_D, 'none', 0, 0)
    b += path(f'M{cx - 14},6 L{cx - 6},24 L{cx},32 M{cx + 14},6 L{cx + 6},24 L{cx},32', 'none', '#f2a93b', 3.4) + rect(cx - 5, 30, 10, 5, STEEL_D, 'none', 1, 0) + _bottle(cx, 43, 0.62, rot=90)
    b += _bottle(cx - 52, 49, 0.78, rot=90) + rect(cx - 28, 44, 12, 10, '#c2c8d2', STEEL_D, 2, 1) + _bottle(cx + 32, 49, 0.78, '#bfe3c4', 90) + rect(cx + 54, 43, 14, 11, '#d9a86a', '#8a5f2c', 1, 1)
    return b + rect(cx + 24, 10, 44, 19, AI_L, AI, 4, 1.2) + T(cx + 46, 23.4, '페트병', 10.6, AI, weight=700)


def _c_light(cx):
    b = rect(cx - 80, 0, 160, 72, '#27324f', 'none', 0, 0) + rect(cx - 80, 62, 160, 10, '#4a5470', 'none', 0, 0) + circle(cx - 27, 13, 5, '#fff3c4', 'none', 0)
    for u, on in ((-66, False), (-14, True), (38, False)):
        b += _lamp(cx + u, 62, 0.94, on) + ('' if on else ellipse(cx + u + 19.4, 12.4, 5, 1.6, '#ffe48a', 'none', 0))
    return b + person(cx + 5, 63, 26, '#c2574f')


def _c_wildfire(cx):
    b = rect(cx - 80, 0, 160, 72, SKY, 'none', 0, 0) + path(f'M{cx - 80},48 L{cx - 46},24 L{cx - 18},46 L{cx + 20},20 L{cx + 54},44 L{cx + 80},30 V72 H{cx - 80}Z', '#8fbf86', '#5f9a5a', 1.1) + ''.join(conifer(cx + u, 66, h) for u, h in ((-28, 22), (6, 24), (28, 22), (58, 24)))
    b += ''.join(circle(cx + u, v, r, '#a9adb5', 'none', 0) for u, v, r in ((40, 24, 7), (45, 14, 8), (54, 7, 8))) + rect(cx + 27, 3, 38, 32, 'none', WARN, 2, 1.8, 'stroke-dasharray="5 3"')
    return b + line(cx - 60, 66, cx - 60, 26, STEEL_D, 3) + rect(cx - 70, 16, 21, 11, '#ffffff', STEEL_D, 2, 1.3) + rect(cx - 49, 18.4, 5, 6, '#27324f', 'none', 1, 0) + path(f'M{cx - 42},20 L{cx + 22},8 M{cx - 42},23 L{cx + 22},32', 'none', AI, 1.2, '4 3')


def _c_boat(cx):
    b = rect(cx - 80, 0, 160, 72, SKY, 'none', 0, 0) + rect(cx - 80, 40, 160, 32, '#7fb9e6', 'none', 0, 0) + ''.join(path(f'M{cx - 78 + 32 * k + d},{y} q8,-4 16,0', 'none', '#ffffff', 1.6) for k in range(5) for y, d in ((50, 0), (62, 14)))
    b += path(f'M{cx - 50},38 H{cx + 14} L{cx + 6},52 H{cx - 42}Z', '#ffffff', STEEL_D, 1.4) + rect(cx - 40, 26, 26, 12, '#3d63b8', '#24386b', 1, 1) + ''.join(line(cx - 40 + 6.5 * k, 26, cx - 40 + 6.5 * k, 38, '#c6d5f5', 0.8) for k in range(1, 4)) + line(cx - 4, 38, cx - 4, 18, STEEL_D, 2) + _wifi(cx - 4, 17, 0.8)
    b += path(f'M{cx + 13},40 L{cx + 27},44 V56 L{cx + 7},52', '#ffffff', STEEL_D, 1.2) + ''.join(line(cx + 14 + 4 * k, 41 + 1.2 * k, cx + 11 + 5 * k, 53 + 1.0 * k, STEEL_D, 0.8) for k in range(3))
    return b + _bottle(cx + 42, 46, 0.78, rot=74) + _bottle(cx + 64, 54, 0.74, '#bfe3c4', 100) + rect(cx + 50, 38, 10, 7, '#e88a6a', '#8a3d22', 1, 1)


def fig_env():
    """환경을 개선하는 과학 기술"""
    return svg(680, 122, _row(((_c_sort, PANEL, '재활용 선별 로봇', '1분에 약 80개를 고른다', '사람보다 약 2배 빠르다'), (_c_light, '#27324f', '스마트 가로등', '사람이 지날 때만 밝아져', '전기를 아낀다'),
                               (_c_wildfire, SKY, '산불 감시', '인공지능이 영상에서', '연기를 찾아 바로 알린다'), (_c_boat, SKY, '물 위 청소 로봇', '항구를 떠다니는 쓰레기와', '기름을 모은다')), 0.6, 70))


def fig_sensors():
    """자율주행 자동차의 세 가지 센서와 한계"""
    cam, rad, lid = '#d98a1f', '#2f7fb8', '#8a4fb0'
    a = rect(0, 0, 300, 152, '#eef3e6', 'none', 0, 0) + rect(0, 112, 300, 40, '#c9ced8', 'none', 0, 0) + ''.join(rect(10 + 44 * k, 131, 24, 3.4, '#ffffff', 'none', 0, 0) for k in range(7))
    for d, c in (('M100,82 L246,14 L262,58Z', cam), ('M104,100 L300,84 L300,122Z', rad), ('M76,72 L190,20 L196,120Z', lid)):
        a += path(d, c, 'none', 0, None, 'opacity="0.2"')
    a += rect(248, 14, 15, 41, '#27324f', '#11182b', 3, 1.2) + ''.join(circle(255.5, 21.6 + 12.8 * k, 4.4, c, 'none', 0) for k, c in enumerate(('#ff5a4a', '#5d5a3a', '#355a43'))) + line(255.5, 55, 255.5, 112, STEEL_D, 3) + person(178, 118, 44, '#5b6578')
    a += car(18, 88, '#ffffff') + rect(50, 69, 14, 6.4, lid, 'none', 2, 0) + circle(84, 80, 3.6, cam, '#ffffff', 1) + rect(96.4, 97, 5.6, 8, rad, 'none', 1.5, 0)
    a += group(poly([(6, 0), (12, -9), (30, -9), (36, 0)], '#c9d8f5', INK, 1) + rect(0, 0, 40, 14, '#e88a6a', INK, 3, 1.1) + circle(9, 14, 4.4, INK, 'none', 0) + circle(31, 14, 4.4, INK, 'none', 0), 268, 98)
    b = clip(0.6, 0.6, 300, 150, group(a, 0, 0), 8, CARD_L)
    for k, (t, c, u, v) in enumerate((('카메라', cam, '차선과 신호등의 색을 구별한다', '어둡거나 비가 오면 잘 보지 못한다'), ('레이다', rad, '전파로 앞차까지의 거리와 속력을 잰다', '물체의 모양은 구별하기 어렵다'), ('라이다', lid, '레이저 빛으로 주변의 입체 모습을 그린다', '짙은 안개나 눈이 있으면 약해진다'))):
        y = 0.6 + 51.5 * k
        b += rect(312, y, 367, 47, '#ffffff', CARD_L, 7, 1.2) + rect(312, y, 62, 47, c, 'none', 7, 0) + rect(364, y, 10, 47, c, 'none', 0, 0) + T(343, y + 28, t, 12.6, '#ffffff', weight=700)
        b += T(385, y + 19.6, '○', 11.4, GOOD, 'start', 700) + T(400, y + 19.8, u, 11.9, INK, 'start') + T(385, y + 38, '△', 11, WARN, 'start', 700) + T(400, y + 38, v, 11.9, INK, 'start')
    return svg(680, 152, b)


def fig_limit():
    """유용성 뒤에 있는 문제들"""
    b, w, h = '', 332, 98
    def bar(x, y, L, c, t, v):
        return T(x, y + 13, t, 11.4, INK, 'end') + rect(x + 7, y, L, 18, c, 'none', 0, 0) + T(x + 13 + L, y + 13.4, v, 11.9, INK, 'start', 700)
    def p1(x, y):
        g = ''.join(_vac(x + 42 + 46 * k, y + 58, 0.66, '#f6c9c2' if k < 3 else '#e8edf6') for k in range(6)) + ''.join(T(x + 42 + 46 * k, y + 38, '!', 13, WARN, weight=700) for k in range(3))
        return g + T(x + w / 2, y + 79, '청소 로봇 6개 제품 가운데 3개에서 집 안 사진이', 11.4, INK) + T(x + w / 2, y + 93, '새어 나갈 수 있는 문제가 발견되었다 (2025년)', 11.4, INK)
    def p2(x, y):
        return bar(x + 92, y + 32, 144.5, GOOD, '생기는 일자리', '1억 7000만') + bar(x + 92, y + 58, 78.2, WARN, '사라지는 일자리', '9200만') + T(x + w / 2, y + 93, '2025년부터 2030년까지 세계의 예상값 (개)', 11.4, MUTED)
    def p3(x, y):
        return bar(x + 92, y + 32, 154, AI, '일반 국민', '59.4 %') + bar(x + 92, y + 58, 78.3, WARN, '고령층', '30.2 %') + T(x + w / 2, y + 93, '인공지능 서비스를 써 본 사람 (우리나라, 2025년)', 11.4, MUTED)
    def p4(x, y):
        L = 290
        g = rect(x + 21, y + 36, L * 0.223, 26, GOOD, 'none', 0, 0) + rect(x + 21 + L * 0.223, y + 36, L * 0.777, 26, '#d9a0a0', 'none', 0, 0) + T(x + 21 + L * 0.1115, y + 53.4, '22.3 %', 11.6, '#ffffff', weight=700) + T(x + 21 + L * 0.61, y + 53.4, '재활용이 확인되지 않은 것', 11.6, INK, weight=700)
        return g + T(x + 21, y + 77, '재활용된 것', 11.2, GOOD, 'start', 700) + T(x + w / 2, y + 93, '세계의 전자 폐기물 6200만 t (2022년)', 11.4, MUTED)
    for k, (t, f) in enumerate((('해킹과 사생활 침해', p1), ('일자리의 변화', p2), ('정보 격차', p3), ('늘어나는 전자 폐기물', p4))):
        x, y = 0.6 + 347 * (k % 2), 0.6 + 109 * (k // 2)
        b += rect(x, y, w, h + 3, PANEL, CARD_L, 8, 1.2) + T(x + 14, y + 19, t, 12.4, INK, 'start', 700) + f(x, y)
    return svg(680, 212, b)


# ── 예제와 문제 ───────────────────────────────────────────
def fig_ex_density():
    """노동자 1만 명당 산업용 로봇 수"""
    b = T(0, 12, '노동자 1만 명당 산업용 로봇의 수(대)', 11.6, INK, 'start', 700)
    for k, (t, v) in enumerate((('한국', 1220), ('싱가포르', 818), ('독일', 449), ('일본', 446), ('미국', 307), ('세계 평균', 132))):
        y = 24 + 24 * k
        b += T(54, y + 12.6, t, 11.4, INK, 'end') + rect(60, y, v * 0.148, 17, AI if k < 5 else GRAY, 'none', 0, 0) + T(65 + v * 0.148, y + 13, str(v), 11.6, INK, 'start', 700)
    return svg(278, 170, b + line(60, 20, 60, 166, INK, 1.2))


def fig_ex_iot():
    """인터넷에 연결된 사물 인터넷 기기의 수"""
    b = T(12, 12, '기기 수(억 대)', 11.4, INK, 'start') + arrow(34, 142, 34, 18, INK, 1.2, 8) + line(34, 142, 272, 142, INK, 1.2)
    for v in (100, 200, 300, 400):
        y = 142 - v * 0.285
        b += line(34, y, 268, y, '#dde3ec', 1) + T(29, y + 4, str(v), 11, INK, 'end')
    for k, (t, v) in enumerate((('2020년', 113), ('2025년', 210), ('2030년', 379))):
        x = 58 + 72 * k
        b += rect(x, round(142 - v * 0.285, 1), 42, round(v * 0.285, 1), AI if k < 2 else '#dfe1fb', AI, 0, 1.3, '' if k < 2 else 'stroke-dasharray="4 3"') + T(x + 21, 136 - v * 0.285, str(v), 12, INK, weight=700) + T(x + 21, 157, t, 11.4, INK)
    return svg(278, 172, b + T(223, 171, '(예상)', 10.8, MUTED))


def fig_q_robot():
    """로봇의 세 부분"""
    b = line(4, 126, 274, 126, INK, 1.6) + rect(234, 40, 20, 86, '#e3e7ee', INK, 0, 1.4) + T(244, 32, '벽', 11.8, INK)
    b += circle(52, 116, 10, '#ffffff', INK, 1.6) + circle(122, 116, 10, '#ffffff', INK, 1.6) + circle(52, 116, 2.6, INK, 'none', 0) + circle(122, 116, 2.6, INK, 'none', 0) + rect(26, 74, 124, 34, '#f1f3f7', INK, 8, 1.6)
    b += rect(66, 81, 36, 19, '#c9d3e2', INK, 2, 1.3) + ''.join(line(72 + 8 * j, y, 72 + 8 * j, y + 4, INK, 1.2) for j in range(4) for y in (77, 100)) + rect(141, 82, 13, 14, '#5b6578', INK, 2, 1.3) + ''.join(path(f'M{164 + 14 * k},{82 - 3 * k} Q{170 + 15 * k},89 {164 + 14 * k},{96 + 3 * k}', 'none', INK, 1.4) for k in range(3))
    for x, y, u, v, t, s, a in ((148, 81, 156, 44, '(가)', '거리 센서', 'middle'), (84, 80, 78, 44, '(나)', '제어 장치', 'middle'), (52, 116, 24, 142, '(다)', '바퀴를 돌리는 모터', 'start')):
        if t == '(다)':
            b += line(52, 127, 52, 135, INK, 1.1) + T(24, 150, '(다)  바퀴를 돌리는 모터', 11.8, INK, 'start')
        else:
            b += line(x, y, u, v + 5, INK, 1.1) + T(u, v, s, 11.8, INK, a) + T(u, v - 15, t, 12, INK, a, 700)
    return svg(278, 158, b)


GREEN = [(0, 16), (2, 14.6), (4, 13.6), (6, 14.8), (8, 19.6), (10, 25), (12, 28.2), (13, 28.8), (14, 28.3), (16, 25), (18, 21.4), (20, 19), (22, 17.4), (24, 16)]


def fig_q_temp():
    """스마트 온실의 기온과 창문이 열린 시간"""
    X, Y = lambda t: 34 + 9.4 * t, lambda v: 126 - 3.6 * v
    b = rect(X(10), 20, X(16) - X(10), 106, '#e6eaf1', 'none', 0, 0) + T(X(13), 15, '창문 열림', 11.4, INK, weight=700) + arrow(34, 126, 34, 8, INK, 1.2, 8) + arrow(34, 126, 272, 126, INK, 1.2, 8)
    for v in (5, 10, 15, 20, 25, 30):
        b += line(34, Y(v), 262, Y(v), '#cfd6e2', 0.9, '3 3') + T(29, Y(v) + 4, str(v), 10.8, INK, 'end')
    pts = GREEN
    m = [(pts[min(i + 1, len(pts) - 1)][1] - pts[max(i - 1, 0)][1]) / (pts[min(i + 1, len(pts) - 1)][0] - pts[max(i - 1, 0)][0]) for i in range(len(pts))]
    d = f'M{X(pts[0][0]):.1f},{Y(pts[0][1]):.1f}' + ''.join(f' C{X(p[0] + (q[0] - p[0]) / 3):.1f},{Y(p[1] + m[i] * (q[0] - p[0]) / 3):.1f} {X(q[0] - (q[0] - p[0]) / 3):.1f},{Y(q[1] - m[i + 1] * (q[0] - p[0]) / 3):.1f} {X(q[0]):.1f},{Y(q[1]):.1f}' for i, (p, q) in enumerate(zip(pts, pts[1:])))
    b += path(d, 'none', INK, 2.2) + ''.join(line(X(t), 123, X(t), 129, INK, 1.2) + T(X(t), 141, str(t), 11, INK) for t in range(0, 25, 4))
    return svg(278, 160, b + T(38, 15, '기온(°C)', 11.2, INK, 'start') + T(272, 157, '시각(시)', 11.2, INK, 'end'))


def fig_q_waste():
    """전자 폐기물의 양과 재활용 비율"""
    b = arrow(38, 136, 38, 10, INK, 1.2, 8) + line(38, 136, 268, 136, INK, 1.2) + T(44, 15, '전자 폐기물(만 t)', 11.4, INK, 'start')
    for v in (2000, 4000, 6000, 8000):
        b += line(38, 136 - v * 0.0132, 262, 136 - v * 0.0132, '#cfd6e2', 0.9, '3 3') + T(33, 140 - v * 0.0132, str(v), 10.8, INK, 'end')
    for x, t, v, r in ((74, '2022년', 6200, 0.223), (178, '2030년(예상)', 8200, 0.20)):
        H = v * 0.0132
        b += rect(x, round(136 - H, 1), 46, round(H, 1), '#ffffff', INK, 0, 1.4) + rect(x, round(136 - H * r, 1), 46, round(H * r, 1), '#5b6578', INK, 0, 1.4) + T(x + 23, 131 - H, str(v), 11.8, INK, weight=700) + T(x + 52, 141 - H * r / 2 - 1, f'{r * 100:g} %', 11.6, INK, 'start', 700) + T(x + 23, 151, t, 11.4, INK)
    return svg(278, 176, b + rect(66, 162, 12, 10, '#5b6578', INK, 0, 1) + T(83, 171.4, '재활용이 확인됨', 11.2, INK, 'start') + rect(186, 162, 12, 10, '#ffffff', INK, 0, 1) + T(203, 171.4, '확인되지 않음', 11.2, INK, 'start'))
