"""Ⅰ-6 생태계의 구조와 기능: 그림

색 약속: 비생물 요소 ABIO 회청, 생산자 PROD 초록, 소비자 CONS 적갈(영양 단계가 높을수록 진하게 CONS_LV),
분해자 DECO 갈색, 화석 연료 FOSSIL 회갈색. 대기 AIR 연하늘 띠, 토양 SOIL 연갈색 띠, 질소 화합물 상자 ION 남보라.
화살표: 물질(탄소, 질소) 이동 = 파랑(책 전체 약속), 에너지 = 주황(굵기 = 에너지양), 열 = 빨강 물결(HEAT).
세균이 하는 작용의 이름 아래에는 그 세균을 청록(TEAL) 글자로 적는다.
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u1_2 import _sun

ABIO = ('#e9eef6', '#5b7392')              # 비생물 요소
PROD = ('#e2f2e6', '#2f8a57')              # 생산자
CONS = ('#fbe4e1', '#b4473f')              # 소비자
CONS_LV = ('#fbe4e1', '#f4c3bc', '#eaa197')   # 1차, 2차, 3차 소비자 칠
DECO = ('#f1e8d8', '#8a6a3a')              # 분해자
FOSSIL = ('#e6e2dc', '#5e5346')            # 화석 연료
AIR = ('#e8f2fb', '#7aa6cf')               # 대기
AIR_T = '#3a6d9c'
SOIL = ('#f2e7d3', '#a88a5c')              # 토양
ION = ('#efedfb', '#5a52a8')               # 질소 화합물
HEAT = '#d9534f'                           # 열
ENER = '#b8651a'                           # 에너지 글자(진한 주황)
LV = (PROD, (CONS_LV[0], CONS[1]), (CONS_LV[1], CONS[1]), (CONS_LV[2], CONS[1]))


# ── 화살표 도구 ──────────────────────────────────────────
def _bez(p, t):
    mt = 1 - t
    return (mt ** 3 * p[0][0] + 3 * mt * mt * t * p[1][0] + 3 * mt * t * t * p[2][0] + t ** 3 * p[3][0],
            mt ** 3 * p[0][1] + 3 * mt * mt * t * p[1][1] + 3 * mt * t * t * p[2][1] + t ** 3 * p[3][1])


def _split(p, t):
    """베지어 곡선 p의 0~t 부분 (de Casteljau)"""
    def lerp(a, b):
        return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    p01, p12, p23 = lerp(p[0], p[1]), lerp(p[1], p[2]), lerp(p[2], p[3])
    p012, p123 = lerp(p01, p12), lerp(p12, p23)
    return [p[0], p01, p012, lerp(p012, p123)]


def carrow(p0, c1, c2, p3, color=BLUE, w=2.0, head=None, dash=None):
    """곡선 화살표 (3차 베지어). 화살촉이 곡선 끝의 방향을 따른다."""
    head = head or (6 + 2.2 * w)
    p = [p0, c1, c2, p3]
    lo, hi = 0.0, 1.0
    for _ in range(30):
        mid = (lo + hi) / 2
        x, y = _bez(p, mid)
        if math.hypot(p3[0] - x, p3[1] - y) > head:
            lo = mid
        else:
            hi = mid
    q = _split(p, lo)
    d = 'M{:.1f},{:.1f} C{:.1f},{:.1f} {:.1f},{:.1f} {:.1f},{:.1f}'.format(*q[0], *q[1], *q[2], *q[3])
    return path(d, 'none', color, w, dash) + arrow(q[3][0], q[3][1], p3[0], p3[1], color, w, head)


def parrow(pts, color=BLUE, w=2.0, head=None):
    """꺾인 화살표: 점들을 차례로 잇고 마지막 점에 화살촉"""
    head = head or (6 + 2.2 * w)
    (xa, ya), (xb, yb) = pts[-2], pts[-1]
    L = math.hypot(xb - xa, yb - ya)
    ux, uy = (xb - xa) / L, (yb - ya) / L
    bx, by = xb - ux * head, yb - uy * head
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts[:-1]) + f' L{bx:.1f},{by:.1f}'
    return path(d, 'none', color, w) + arrow(bx, by, xb, yb, color, w, head)


def _heat(x0, y0, x1, y1, color=HEAT, w=1.6, amp=3.2, head=9):
    """물결 모양 열 화살표"""
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    px, py = -uy, ux
    n = 12
    pts = []
    for k in range(n + 1):
        t = (L - head) * k / n
        o = amp * math.sin(k * math.pi / 3)
        pts.append((x0 + ux * t + px * o, y0 + uy * t + py * o))
    return smooth(pts, 'none', color, w, closed=False) + arrow(pts[-1][0], pts[-1][1], x1, y1, color, w, head)


def _dbl(x1, x2, y, color=MUTED, w=1.4):
    m = (x1 + x2) / 2
    return arrow(m, y, x1, y, color, w, 7) + arrow(m, y, x2, y, color, w, 7)


# ── 작은 그림 ─────────────────────────────────────────────
def _rabbit(x, y, s=1.0, c=('#ddd2c6', '#7d6b5a')):
    """앉아 있는 토끼 (오른쪽을 봄). (x, y) = 발 아래 가운데"""
    f, d = c
    b = circle(-17, -12, 4, '#fff', d, 1)                       # 꼬리
    b += ellipse(-3, -12, 15, 11, f, d, 1.2)                    # 몸
    b += ellipse(8, -38, 3, 10, f, d, 1.1, -12) + ellipse(14, -37, 3, 10, f, d, 1.1, 10)   # 귀
    b += ellipse(12, -24, 8.5, 7, f, d, 1.2)                    # 머리
    b += circle(15, -25, 1.3, INK, 'none', 0)
    b += ellipse(5, -2, 6, 2.5, f, d, 1)                        # 발
    return group(b, x, y, s)


def _mushroom(x, y, s=1.0):
    """버섯. (x, y) = 밑동"""
    b = path('M-4,0 L-3,-15 L3,-15 L4,0Z', '#f5efe3', '#8a6a3a', 1.1)
    b += path('M-16,-13 C-16,-31 16,-31 16,-13Z', '#c8875a', '#8a5a32', 1.2)
    b += circle(-6, -21, 2, '#f5efe3', 'none', 0) + circle(5, -23, 1.8, '#f5efe3', 'none', 0)
    b += circle(10, -16, 1.4, '#f5efe3', 'none', 0)
    return group(b, x, y, s)


def _bacteria(x, y, s=1.0):
    """막대 모양 세균 몇 개"""
    b = ''
    for dx, dy, r in ((0, 0, 20), (13, -7, -30), (7, 8, 65), (-11, 7, 5)):
        b += rect(dx - 6.5, dy - 2.8, 13, 5.6, '#cfe8c6', '#4f8f45', 2.8, 1, f' transform="rotate({r} {dx} {dy})"')
    return group(b, x, y, s)


def _fossil(x, y, s=1.0):
    """석탄 덩어리와 석유 방울. (x, y) = 가운데"""
    b = poly([(-24, 8), (-18, -5), (-8, -8), (-3, 2), (-11, 9)], '#3b3b3b', '#222', 1)
    b += poly([(-6, 9), (0, -1), (9, 1), (11, 9)], '#5a5a5a', '#222', 1)
    b += path('M20,-14 C26,-4 29,2 26,7 C22,12 15,10 15,4 C15,0 17,-6 20,-14Z', '#262626', '#111', 1)
    b += ellipse(18.5, 2, 1.5, 3, '#888', 'none', 0)
    return group(b, x, y, s)


def _bolt(x, y, s=1.0):
    """번개. (x, y) = 위 끝"""
    return group(poly([(0, 0), (10, 0), (4, 14), (12, 14), (-3, 36), (1, 20), (-7, 20)], '#ffd84d', '#c99a12', 1.2), x, y, s)


def _herb(x, y, s=1.0):
    """풀 한 포기 (잎이 큰 아이콘). (x, y) = 땅과 줄기가 만나는 점"""
    g, gd = '#8cc96f', '#3f7a33'
    b = line(-16, 0, 16, 0, '#a88a5c', 1.6) + line(0, 0, 0, -38, gd, 2.4)
    for yy, a, sc in ((-10, -25, 1.0), (-18, 205, 0.95), (-27, -35, 0.85), (-34, 200, 0.75)):
        r = math.radians(a)
        cx, cy = 11 * sc * math.cos(r), yy + 11 * sc * math.sin(r)
        b += ellipse(cx, cy, 11 * sc, 5 * sc, g, gd, 1.1, a)
    b += ellipse(0, -42, 4, 6, g, gd, 1.1)
    return group(b, x, y, s)


def _card(x, y, w, h, c, name, sub):
    """생물 요소 카드: 위쪽에 그림, 아래에 이름"""
    return (rect(x, y, w, h, c[0], c[1], 8, 1.5) + T(x + w / 2, y + h - 22, name, 11.5, c[1], weight=700)
            + T(x + w / 2, y + h - 8, sub, 9.5, MUTED))


# ── 개념 지도 ────────────────────────────────────────────
def concept_map():
    b = rect(0, 10, 150, 96, ABIO[0], ABIO[1], 8, 1.6)
    b += T(75, 34, '비생물 요소', 12.5, ABIO[1], weight=700)
    b += T(75, 56, '빛, 온도, 물,', 10.5) + T(75, 72, '공기, 토양', 10.5)
    b += T(75, 94, '(생물을 둘러싼 환경)', 9, MUTED)
    b += arrow(154, 42, 234, 42, MUTED, 1.8) + T(194, 34, '작용', 10.5, INK, weight=700)
    b += arrow(234, 76, 154, 76, MUTED, 1.8) + T(194, 94, '반작용', 10.5, INK, weight=700)
    b += rect(238, 0, 412, 116, '#fafbf7', '#9aa3b2', 10, 1.3, ' stroke-dasharray="5 4"')
    b += T(252, 18, '생물 요소', 12, INK, 'start', 700)
    items = ((256, PROD, '생산자', '식물, 식물 플랑크톤'), (392, CONS, '소비자', '동물'), (528, DECO, '분해자', '세균, 곰팡이'))
    for x, c, nm, sub in items:
        b += node(x, 30, 110, 50, nm, c[0], c[1], c[1], 12, sub=sub, subsize=9)
    b += _dbl(368, 390, 55) + _dbl(504, 526, 55)
    b += T(444, 103, '생물끼리 서로 영향을 주고받는다 (상호 작용)', 9.5, MUTED)
    b += node(0, 130, 196, 40, '물질의 순환', '#e6eefb', BLUE, BLUE, 11.5, sub='생물과 환경 사이를 돌고 돈다', subsize=9)
    b += T(214, 155, '+', 16, MUTED, weight=700)
    b += node(232, 130, 196, 40, '에너지의 흐름', '#fdeedd', ORANGE, ENER, 11.5, sub='태양 → 생물 → 열 (한 방향)', subsize=9)
    b += arrow(432, 150, 452, 150, MUTED, 1.8)
    b += node(454, 130, 196, 40, '생태계 평형', '#e3f3f1', TEAL, TEAL, 11.5, sub='구성 요소들이 균형을 이룬다', subsize=9)
    return svg(650, 172, b)


# ── 빛과 생물 (작용의 예) ─────────────────────────────────
def _alga(x, y, c, h=20, n=3, seed=0):
    """해조류 한 포기: 물결치는 잎 몇 가닥. (x, y) = 붙은 곳"""
    b = ''
    for k in range(n):
        dx = (k - (n - 1) / 2) * 4.5
        pts = [(x + dx * (1 + j / 4) + 3 * math.sin(j * 1.5 + k + seed), y - h * j / 5) for j in range(6)]
        b += smooth(pts, 'none', c, 3, closed=False)
    return b


def _leaf_sec(x, y, w, rows, ph, sh):
    """잎의 단면: 위 표피, 울타리 조직(rows 줄, 한 줄 높이 ph), 해면 조직(두께 sh), 아래 표피. (그림, 아래 끝 y)"""
    b = ''
    ew = 10
    n = int(w // ew)
    for k in range(n):
        b += rect(x + k * ew, y, ew, 7, '#f1f7ec', '#8cb37d', 1.5, 0.8)
    yy = y + 7
    for r in range(rows):
        for k in range(n):
            b += rect(x + k * ew + 0.8, yy + 0.8, ew - 1.6, ph - 1.6, '#a9d98f', '#4f8f45', 3, 0.8)
            for j in range(int(ph // 8)):
                b += circle(x + k * ew + 5, yy + 5 + j * 8, 1.3, '#3f7a33', 'none', 0)
        yy += ph
    b += rect(x, yy, n * ew, sh, '#f6faf2', 'none', 0, 0)
    for j in range(int(sh // 11)):
        for k in range(int(w // 13)):
            if (k + 2 * j) % 3:
                b += circle(x + 6 + k * 13 + (j % 2) * 5, yy + 6 + j * 11, 5, '#d3ecc3', '#6a9e57', 0.8)
    yy += sh
    for k in range(n):
        b += rect(x + k * ew, yy, ew, 7, '#f1f7ec', '#8cb37d', 1.5, 0.8)
    return b, yy + 7


def fig_algae_leaf():
    """(가) 수심에 따른 해조류 분포 (나) 양엽과 음엽"""
    def Y(d):
        return 30 + d * 2.5
    b = ''
    shades = ('#dcedf9', '#c9e1f4', '#b4d3ec', '#9ec4e2', '#88b3d7', '#74a3cc')
    for k, c in enumerate(shades):
        b += rect(40, Y(k * 10), 290, 25.5, c, 'none', 0, 0)
    b += path('M40,30 Q60,27 80,30 T120,30 T160,30 T200,30 T240,30 T280,30 T330,30', 'none', '#5d8fc0', 1.4)
    b += path('M330,32 L330,180 L130,180Z', '#ddcba9', '#a88a5c', 1.2)
    # 수심 눈금
    b += line(34, 30, 34, 180, MUTED, 1)
    for d in (0, 20, 40, 60):
        b += line(31, Y(d), 37, Y(d), MUTED, 1) + T(29, Y(d) + 4, str(d), 9.5, MUTED, 'end')
    b += T(20, 20, '수심(m)', 9.5, MUTED, 'start')
    # 빛
    b += arrow(78, 18, 78, Y(17), '#d9534f', 3.2) + T(78, 13, '적색광', 10, '#c0453b', weight=700)
    b += arrow(124, 18, 124, Y(57), '#3d63b8', 3.2) + T(124, 13, '청색광', 10, '#3d63b8', weight=700)
    # 해조류 (경사면 x = 330 - (y - 32) * 1.351)
    def X(y):
        return 330 - (y - 32) * 1.351
    for y, c, sd in ((50, '#4f9a3f', 0), (62, '#4f9a3f', 1)):
        b += _alga(X(y) - 2, y, c, 18, 3, sd)
    for y, c, sd in ((96, '#9a6a2c', 2), (110, '#9a6a2c', 0)):
        b += _alga(X(y) - 2, y, c, 22, 3, sd)
    for y, c, sd in ((146, '#c0453b', 1), (162, '#c0453b', 2)):
        b += _alga(X(y) - 2, y, c, 22, 3, sd)
    b += T(X(56) - 40, 56, '녹조류', 10.5, '#3f7a33', 'end', 700, halo=True)
    b += T(X(103) - 44, 100, '갈조류', 10.5, '#7a5220', 'end', 700, halo=True)
    b += T(X(154) - 44, 152, '홍조류', 10.5, '#a83a32', 'end', 700, halo=True)
    b += T(185, 202, '(가) 빛의 파장과 해조류의 분포', 11, INK, weight=700)
    # (나) 양엽과 음엽
    s1, y1 = _leaf_sec(404, 56, 100, 2, 22, 24)
    s2, y2 = _leaf_sec(532, 74, 110, 1, 15, 14)
    b += s1 + s2
    b += T(454, 30, '양엽', 11.5, INK, weight=700) + T(454, 46, '(강한 빛을 받는 잎)', 9.5, MUTED)
    b += T(587, 48, '음엽', 11.5, INK, weight=700) + T(587, 64, '(약한 빛을 받는 잎)', 9.5, MUTED)
    b += callout(406, 60, 396, 60, '표피', 9.5, anchor='end', dot=False)
    b += callout(406, 84, 396, 84, '울타리 조직', 9.5, anchor='end', dot=False)
    b += callout(406, 122, 396, 122, '해면 조직', 9.5, anchor='end', dot=False)
    b += T(454, y1 + 18, '울타리 조직이 발달하여', 9.5, INK) + T(454, y1 + 31, '두껍다', 9.5, INK, weight=700)
    b += T(587, y2 + 18, '얇고 넓어 약한 빛을', 9.5, INK) + T(587, y2 + 31, '잘 받는다', 9.5, INK, weight=700)
    b += T(500, 202, '(나) 빛의 세기와 잎의 구조', 11, INK, weight=700)
    return svg(650, 208, b)


# ── 탄소 순환 ─────────────────────────────────────────────
def fig_carbon():
    b = rect(10, 6, 630, 38, AIR[0], AIR[1], 8, 1.3)
    b += T(325, 30, f'대기 중의 이산화 탄소 ({chs("CO2", 12)})', 12, AIR_T, weight=700)
    cy, ch_ = 120, 84
    for x, c, nm, sub in ((14, FOSSIL, '화석 연료', '석탄, 석유'), (170, PROD, '생산자', '식물'),
                          (340, CONS, '소비자', '동물'), (520, DECO, '분해자', '세균, 곰팡이')):
        b += _card(x, cy, 110, ch_, c, nm, sub)
    b += _fossil(66, 150, 1.15)
    b += _herb(225, 164, 0.95)
    b += _rabbit(396, 164, 0.95)
    b += _mushroom(560, 164, 1.0) + _bacteria(598, 150, 0.9)
    # 대기 ↔ 생물
    b += arrow(66, 118, 66, 47, BLUE, 2.2) + T(73, 86, '연소', 10.5, INK, 'start', 700)
    b += arrow(198, 47, 198, 118, BLUE, 2.2) + T(191, 86, '광합성', 10.5, INK, 'end', 700)
    b += arrow(254, 118, 254, 47, BLUE, 2.2) + T(261, 86, '세포 호흡', 10.5, INK, 'start', 700)
    b += arrow(396, 118, 396, 47, BLUE, 2.2) + T(403, 86, '세포 호흡', 10.5, INK, 'start', 700)
    b += arrow(576, 118, 576, 47, BLUE, 2.2) + T(583, 86, '세포 호흡', 10.5, INK, 'start', 700)
    # 생물 사이
    b += arrow(282, 160, 338, 160, BLUE, 2.2) + T(310, 152, '먹이', 10, INK, weight=700) + T(310, 176, '(유기물)', 9, MUTED)
    b += arrow(452, 160, 518, 160, BLUE, 2.2) + T(485, 152, '사체, 배설물', 9.5, INK, weight=700)
    b += T(485, 176, '(유기물)', 9, MUTED)
    b += carrow((250, 206), (262, 240), (562, 240), (576, 206), BLUE, 2.2)
    b += T(410, 250, '낙엽, 말라 죽은 식물 (유기물)', 9.5, INK, weight=700)
    b += carrow((190, 206), (182, 236), (84, 236), (70, 206), '#7d8796', 1.6, dash='5 3')
    b += T(128, 250, '오랜 세월 땅속에 묻힘', 9.5, MUTED)
    return svg(650, 256, b)


# ── 질소 순환 ─────────────────────────────────────────────
def fig_nitrogen():
    b = rect(0, 168, 650, 84, SOIL[0], 'none', 0, 0) + line(0, 168, 650, 168, SOIL[1], 1.6)
    b += T(644, 246, '토양', 10, SOIL[1], 'end', 700)
    b += rect(10, 4, 630, 34, AIR[0], AIR[1], 8, 1.3)
    b += T(325, 26, f'대기 중의 질소 기체 ({chs("N2", 12)}): 공기의 약 78 %', 12, AIR_T, weight=700)
    b += node(170, 92, 110, 50, '식물 (생산자)', PROD[0], PROD[1], PROD[1], 11, sub='단백질, 핵산 합성', subsize=9)
    b += node(310, 92, 90, 50, '동물 (소비자)', CONS[0], CONS[1], CONS[1], 11, sub='먹이로 얻음', subsize=9)
    b += node(430, 92, 110, 50, '분해자', DECO[0], DECO[1], DECO[1], 11, sub='세균, 곰팡이', subsize=9)
    b += rect(90, 194, 110, 38, ION[0], ION[1], 6, 1.4)
    b += T(145, 218, f'{chs("NO3-", 12)} 질산 이온', 11.5, ION[1], weight=700)
    b += rect(420, 194, 110, 38, ION[0], ION[1], 6, 1.4)
    b += T(475, 218, f'{chs("NH4+", 12)} 암모늄 이온', 11.5, ION[1], weight=700)
    # 생물 사이
    b += arrow(282, 117, 308, 117, BLUE, 2) + T(295, 110, '먹이', 9.5, INK, weight=700)
    b += arrow(402, 117, 428, 117, BLUE, 2) + T(415, 158, '사체, 배설물', 9.5, INK, weight=700)
    b += carrow((262, 92), (290, 58), (420, 58), (452, 92), BLUE, 2) + T(357, 58, '낙엽, 고사체', 9.5, INK, weight=700)
    b += arrow(485, 144, 485, 192, BLUE, 2) + T(491, 160, '분해', 9.5, INK, 'start', 700)
    # 흡수
    b += arrow(424, 193, 272, 145, BLUE, 2) + T(324, 182, '흡수', 9.5, INK, weight=700, halo=True)
    b += arrow(190, 192, 190, 145, BLUE, 2) + T(196, 160, '흡수', 9.5, INK, 'start', 700)
    # 세균이 하는 작용
    b += arrow(418, 213, 202, 213, BLUE, 2)
    b += T(310, 207, '질산화 작용', 10, INK, weight=700) + T(310, 228, '(질산화 세균)', 9, TEAL, weight=700)
    b += parrow([(600, 40), (600, 213), (532, 213)], BLUE, 2)
    b += T(594, 62, '질소 고정 작용', 10, INK, 'end', 700) + T(594, 76, '(질소 고정 세균)', 9, TEAL, 'end', 700)
    b += parrow([(88, 213), (40, 213), (40, 40)], BLUE, 2)
    b += T(46, 110, '탈질산화 작용', 10, INK, 'start', 700) + T(46, 124, '(탈질산화 세균)', 9, TEAL, 'start', 700)
    b += _bolt(146, 42, 1.25) + arrow(146, 90, 146, 192, BLUE, 2)
    b += T(166, 58, '공중 방전', 10, INK, 'start', 700) + T(166, 72, '(번개)', 9, MUTED, 'start')
    return svg(650, 252, b)


# ── 에너지의 흐름 ─────────────────────────────────────────
ELV = (('생산자', '1000'), ('1차 소비자', '100'), ('2차 소비자', '15'), ('3차 소비자', '3'))


def fig_energy_flow():
    b = rect(96, 4, 526, 26, '#fdecea', HEAT, 6, 1.1, ' stroke-dasharray="4 3"')
    b += T(359, 22, '세포 호흡으로 방출되는 열에너지: 생태계 밖으로 빠져나간다', 10.5, '#b23a35', weight=700)
    b += _sun(28, 96, 13)
    xs = (96, 238, 380, 522)
    for k, (x, (nm, v)) in enumerate(zip(xs, ELV)):
        c = LV[k]
        b += rect(x, 70, 100, 52, c[0], c[1], 7, 1.5)
        b += T(x + 50, 91, nm, 11.5, c[1], weight=700) + T(x + 50, 113, v, 14, INK, weight=700)
        b += _heat(x + 50, 68, x + 50, 33)
        b += arrow(x + 50, 124, x + 50, 156, ORANGE, 1.4, 8)
    b += arrow(52, 96, 94, 96, ORANGE, 7, 20) + T(72, 126, '빛에너지', 9.5, ENER, weight=700)
    for k, w in enumerate((5, 3, 1.8)):
        b += arrow(xs[k] + 102, 96, xs[k + 1] - 2, 96, ORANGE, w)
    b += T(152, 144, '사체, 배설물', 9, MUTED, 'start')
    b += rect(96, 158, 500, 30, DECO[0], DECO[1], 7, 1.4)
    b += T(346, 178, '분해자: 사체와 배설물 속 유기물의 에너지를 이용한다', 10.5, DECO[1], weight=700)
    b += _heat(598, 173, 646, 173) + T(622, 162, '열', 10, '#b23a35', weight=700)
    b += T(596, 206, '(상자 속 숫자 = 각 영양 단계가 가진 에너지양의 상댓값)', 9, MUTED, 'end')
    return svg(650, 212, b)


# ── 생태 피라미드 ─────────────────────────────────────────
def _pyr(cx, bottom, rows, h=28, gap=2, size=10.5):
    """막대를 아래(생산자)부터 쌓는다. rows = [(폭, (칠, 테두리), 글자)]"""
    b = ''
    for k, (w, c, txt) in enumerate(rows):
        y = bottom - (k + 1) * h - k * gap
        b += rect(cx - w / 2, y, w, h, c[0], c[1], 3, 1.3) + T(cx, y + h / 2 + 4, txt, size, INK, weight=700)
    return b


def fig_pyramid():
    names = ('생산자', '1차 소비자', '2차 소비자', '3차 소비자')
    b = _pyr(210, 160, [(260, LV[0], '1000'), (180, LV[1], '100'), (110, LV[2], '15'), (50, LV[3], '3')])
    for k, nm in enumerate(names):
        b += T(74, 160 - k * 30 - 10, nm, 10, INK, 'end', 700)
    for k, (w, e) in enumerate(((180, '10'), (110, '15'), (50, '20'))):
        b += T(210 + w / 2 + 6, 160 - (k + 1) * 30 - 10, f'효율 {e} %', 10, ENER, 'start', 700)
    b += T(210, 24, '에너지양 (상댓값)', 9.5, MUTED)
    b += T(190, 186, '(가) 에너지 피라미드', 11, INK, weight=700)
    b += _pyr(560, 160, [(40, LV[0], '1그루'), (176, LV[1], '수백 마리'), (70, LV[2], '몇 마리')], size=9.5)
    for k, nm in enumerate(('나무', '애벌레', '새')):
        b += T(466, 160 - k * 30 - 10, nm, 10, INK, 'end', 700)
    b += T(560, 54, '개체 수', 9.5, MUTED)
    b += T(520, 186, '(나) 개체 수 피라미드가 뒤집힌 예', 11, INK, weight=700)
    return svg(650, 192, b)


# ── 생산량 ───────────────────────────────────────────────
def fig_production():
    x0, x1 = 20, 630
    W = x1 - x0
    b = T(325, 16, '총생산량 (생산자가 광합성으로 만든 유기물의 총량)', 10.5, INK, weight=700)
    b += line(x0, 22, x1, 22, MUTED, 1) + line(x0, 22, x0, 28, MUTED, 1) + line(x1, 22, x1, 28, MUTED, 1)
    xa = x0 + W * 0.55
    b += rect(x0, 30, xa - x0 - 2, 32, '#fde5e2', HEAT, 4, 1.2)
    b += T((x0 + xa) / 2, 51, '호흡량 (생산자가 세포 호흡에 씀)', 10.5, '#b23a35', weight=700)
    b += rect(xa, 30, x1 - xa, 32, PROD[0], PROD[1], 4, 1.2) + T((xa + x1) / 2, 51, '순생산량', 11, PROD[1], weight=700)
    b += line(xa, 63, x0, 89, GRAY, 1, '4 3') + line(x1, 63, x1, 89, GRAY, 1, '4 3')
    x = x0
    for nm, r, c, note in (('피식량', 0.25, CONS, '1차 소비자에게 먹힘'), ('고사량, 낙엽량', 0.25, DECO, '말라 죽거나 떨어짐 → 분해자가 이용'),
                           ('생장량', 0.5, PROD, '생산자의 몸에 남아 생장에 쓰임')):
        w = W * r
        b += rect(x, 90, w - 2, 32, c[0], c[1], 4, 1.2) + T(x + (w - 2) / 2, 111, nm, 11, c[1], weight=700)
        b += T(x + (w - 2) / 2, 138, note, 9.5, MUTED)
        x += w
    return svg(650, 144, b)


# ── 먹이 그물 ─────────────────────────────────────────────
def _org(x, y, name, c, gone=False):
    w = len(name) * 11 + 16
    b = rect(x - w / 2, y - 11, w, 22, c[0], c[1], 11, 1.3) + T(x, y + 4, name, 10.5, INK, weight=700)
    if gone:
        b = f'<g opacity="0.45">{b}</g>'
        b += f'<g opacity="0.8">{line(x - 9, y - 9, x + 9, y + 9, RED, 2.2) + line(x - 9, y + 9, x + 9, y - 9, RED, 2.2)}</g>'
    return b


def _link(a, b_, gone=False):
    """먹이 → 먹는 생물 (아래 → 위). a, b_ = (x, y)"""
    (x1, y1), (x2, y2) = a, b_
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    s = arrow(x1 + ux * 13, y1 + uy * 13, x2 - ux * 13, y2 - uy * 13, ENER if not gone else GRAY, 1.6, 8)
    return f'<g opacity="0.4">{s}</g>' if gone else s


def fig_web():
    b = ''
    ch_ = {'풀': (85, 138), '토끼': (85, 78), '여우': (85, 18)}
    b += _link(ch_['풀'], ch_['토끼'], True) + _link(ch_['토끼'], ch_['여우'], True)
    b += _org(*ch_['풀'], '풀', LV[0]) + _org(*ch_['토끼'], '토끼', LV[1], True) + _org(*ch_['여우'], '여우', LV[2])
    b += T(85, 168, '(가) 단순한 먹이 사슬', 11, INK, weight=700)
    b += line(180, 6, 180, 172, '#d5dae3', 1)
    P = {'풀': (300, 138), '나무 열매': (520, 138), '메뚜기': (220, 98), '토끼': (370, 98), '다람쥐': (520, 98),
         '개구리': (220, 58), '여우': (470, 58), '매': (340, 18)}
    edges = (('풀', '메뚜기'), ('풀', '토끼'), ('나무 열매', '다람쥐'), ('메뚜기', '개구리'), ('개구리', '매'),
             ('토끼', '여우'), ('다람쥐', '여우'), ('토끼', '매'))
    for a, c in edges:
        b += _link(P[a], P[c], '토끼' in (a, c))
    lv = {'풀': 0, '나무 열매': 0, '메뚜기': 1, '토끼': 1, '다람쥐': 1, '개구리': 2, '여우': 2, '매': 3}
    for nm, (x, y) in P.items():
        b += _org(x, y, nm, LV[lv[nm]], nm == '토끼')
    b += T(420, 168, '(나) 복잡한 먹이 그물', 11, INK, weight=700)
    b += T(644, 16, '화살표: 먹히는 생물 → 먹는 생물', 9, MUTED, 'end')
    return svg(650, 174, b)


# ── 생태계 평형의 회복 ─────────────────────────────────────
NORMAL = (120, 80, 40)


def _mini_pyr(cx, base, ws, ref=NORMAL, marks=('', '', ''), h=22, size=9.5):
    b = ''
    for k, (w, nm) in enumerate(zip(ws, ('생산자', '1차', '2차'))):
        y = base - (k + 1) * (h + 2)
        c = LV[k]
        b += rect(cx - w / 2, y, w, h, c[0], c[1], 3, 1.2)
        if ref and ref[k] != w:
            b += rect(cx - ref[k] / 2, y, ref[k], h, 'none', '#7d8796', 3, 1, ' stroke-dasharray="3 2"')
        b += T(cx, y + h / 2 + 3.5, nm, size, INK, weight=700)
        if marks[k]:
            up = marks[k] == '+'
            xm = cx + max(w, ref[k] if ref else 0) / 2 + 4
            b += T(xm, y + h / 2 + 4, '▲' if up else '▼', size, GREEN if up else RED, 'start')
    return b


RECOVERY = (('(가)', NORMAL, ('', '', ''), '평형 상태'),
            ('(나)', (120, 108, 40), ('', '+', ''), '1차 소비자 증가'),
            ('(다)', (90, 108, 60), ('-', '', '+'), '생산자 감소,|2차 소비자 증가'),
            ('(라)', (90, 70, 60), ('', '-', ''), '1차 소비자 감소'))


def fig_recovery():
    b = ''
    for k, (tag, ws, mk, desc) in enumerate(RECOVERY):
        px = k * 170
        cx = px + 70
        b += T(px + 2, 14, tag, 11, INK, 'start', 700)
        b += _mini_pyr(cx, 104, ws, NORMAL if k else None, mk)
        for j, s in enumerate(desc.split('|')):
            b += T(cx, 120 + j * 13, s, 10, INK, weight=700 if j == 0 else 400)
        if k < 3:
            b += arrow(px + 144, 68, px + 166, 68, GRAY, 1.8, 9)
    b += carrow((580, 140), (566, 168), (84, 168), (70, 140), TEAL, 1.8)
    b += T(325, 180, '생산자 증가, 2차 소비자 감소 → 다시 (가)의 평형 상태로 돌아간다', 10, TEAL, weight=700)
    return svg(650, 184, b)


# ── 생태계 구성 요소의 역할 ─────────────────────────────────
ROLES = ((PROD, '생산자', ('빛에너지를 화학 에너지로', '바꾸어 에너지와 유기물을', '공급한다.'),
          ('소비자와 분해자가', '먹이를 얻지 못한다.')),
         (CONS, '소비자', ('먹고 먹히는 관계로', '개체 수를 조절하고,', '꽃가루와 씨앗을 옮긴다.'),
          ('어떤 생물이 지나치게', '늘어 평형이 깨진다.')),
         (DECO, '분해자', ('사체와 배설물을 분해하여', '무기물을 환경으로', '되돌린다.'),
          ('사체가 쌓이고 물질이', '순환하지 못한다.')),
         (ABIO, '비생물 요소', ('빛은 에너지의 근원이고,', '물, 공기, 토양은 생물이', '사는 터전이 된다.'),
          ('생물이 살아갈 수', '없다.')))


def fig_roles():
    b = ''
    for k, (c, nm, does, lost) in enumerate(ROLES):
        x = k * 166
        b += rect(x, 0, 152, 120, '#fff', c[1], 8, 1.4)
        b += path(f'M{x},24 L{x},8 Q{x},0 {x + 8},0 L{x + 144},0 Q{x + 152},0 {x + 152},8 L{x + 152},24Z', c[0], c[1], 1.4)
        b += T(x + 76, 17, nm, 11.5, c[1], weight=700)
        for j, t in enumerate(does):
            b += T(x + 76, 41 + j * 14, t, 9.5, INK)
        b += line(x + 10, 80, x + 142, 80, '#d5dae3', 1, '3 2')
        b += rect(x + 8, 86, 34, 14, '#c0453b', 'none', 7, 0) + T(x + 25, 96.5, '없다면', 8.5, '#fff', weight=700)
        b += T(x + 48, 97, lost[0], 9.5, '#a83a32', 'start', 700) + T(x + 48, 112, lost[1], 9.5, '#a83a32', 'start', 700)
    return svg(650, 122, b)


# ── 탐구: 분해자의 역할 ─────────────────────────────────────
def _dish(cx, cy, r=30, fill='#f7eecb', halo=None, soil=None):
    b = circle(cx, cy, r + 3, '#f4f6f9', '#9aa3b2', 1.2) + circle(cx, cy, r, fill, '#b9a76a', 1)
    if halo:
        b += circle(cx, cy, halo, '#f1d9a0', 'none', 0)
    if soil:
        b += blob(cx, cy, 7, 6, 0.2, 3, soil, '#5e4326', 1)
    return b


def fig_decomposer():
    b = ''
    IOD = '#2f3f73'
    for k in range(3):
        x0 = k * 225
        for j, (lab, sx) in enumerate((('A', 48), ('B', 132))):
            cx = x0 + sx
            if k == 0:
                b += _dish(cx, 62)
            elif k == 1:
                b += _dish(cx, 62, soil='#6b4a2b' if j == 0 else '#8a7a66')
            else:
                b += _dish(cx, 62, fill=IOD, halo=17 if j == 0 else None)
            b += T(cx, 110, lab, 11, INK, weight=700)
        if k < 2:
            b += arrow(x0 + 172, 62, x0 + 216, 62, GRAY, 2, 10)
    b += callout(273, 54, 258, 18, '생흙', 9.5, anchor='end') + callout(357, 54, 378, 18, '가열한 흙', 9.5, anchor='start')
    b += line(506, 52, 516, 22, GRAY, 0.9) + circle(506, 52, 1.8, GRAY, 'none', 0) + T(516, 16, '색이 변하지 않음', 9.5, INK)
    b += line(592, 40, 600, 22, '#c9ced8', 0.9) + T(600, 16, '청람색', 9.5, INK)
    for k, t in enumerate(('① 녹말 한천 배지', '② 흙을 올려 2~3일 둠', '③ 아이오딘 용액을 떨어뜨림')):
        b += T(k * 225 + 90, 130, t, 9.5, INK, weight=700)
    return svg(650, 136, b)


# ── 문제용 그림 (폭 ≤ 340) ─────────────────────────────────
def fig_q_nitrogen():
    b = rect(0, 108, 340, 70, SOIL[0], 'none', 0, 0) + line(0, 108, 340, 108, SOIL[1], 1.4)
    b += rect(95, 4, 150, 30, AIR[0], AIR[1], 6, 1.2) + T(170, 24, f'대기 중의 {chs("N2", 11)}', 11, AIR_T, weight=700)
    b += node(125, 58, 90, 32, '식물', PROD[0], PROD[1], PROD[1], 11)
    b += rect(8, 134, 96, 32, ION[0], ION[1], 5, 1.3) + T(56, 155, chs('NH4+', 12), 12, ION[1], weight=700)
    b += rect(236, 134, 96, 32, ION[0], ION[1], 5, 1.3) + T(284, 155, chs('NO3-', 12), 12, ION[1], weight=700)
    b += arrow(100, 36, 58, 131, BLUE, 1.8) + T(72, 82, '(가)', 10.5, INK, 'end', 700)
    b += arrow(106, 150, 233, 150, BLUE, 1.8) + T(170, 143, '(나)', 10.5, INK, weight=700)
    b += arrow(282, 131, 240, 36, BLUE, 1.8) + T(268, 82, '(다)', 10.5, INK, 'start', 700)
    b += arrow(84, 132, 130, 92, BLUE, 1.6) + arrow(256, 132, 210, 92, BLUE, 1.6)
    b += T(170, 104, '흡수', 9.5, MUTED)
    return svg(340, 178, b)


def fig_q_carbon():
    b = rect(0, 4, 340, 28, AIR[0], AIR[1], 6, 1.2) + T(170, 23, f'대기 중의 {chs("CO2", 11)}', 11, AIR_T, weight=700)
    for x, nm in ((10, 'A'), (130, 'B'), (250, 'C')):
        b += rect(x, 92, 80, 34, '#f3f5f9', '#6b7486', 6, 1.3) + T(x + 40, 114, nm, 13, INK, weight=700)
    b += arrow(32, 34, 32, 90, BLUE, 1.8) + T(26, 66, '(가)', 10, INK, 'end', 700)
    for x in (68, 170, 290):
        b += arrow(x, 90, x, 35, BLUE, 1.8)
    b += T(176, 66, '(나)', 10, INK, 'start', 700)
    b += arrow(92, 109, 128, 109, BLUE, 1.8) + arrow(212, 109, 248, 109, BLUE, 1.8)
    b += carrow((50, 128), (62, 156), (276, 156), (290, 128), BLUE, 1.8)
    return svg(340, 152, b)


def fig_q_recovery():
    b = ''
    for k, (tag, ws, mk, _) in enumerate(RECOVERY[:3]):
        cx = 50 + k * 120
        b += _mini_pyr(cx, 82, [w * 0.75 for w in ws], [w * 0.75 for w in NORMAL] if k else None, ('', '', ''), 18, 8.5)
        b += T(cx, 100, tag, 10.5, INK, weight=700)
        if k < 2:
            b += arrow(cx + 50, 48, cx + 70, 48, GRAY, 1.6, 8)
    return svg(340, 104, b)
