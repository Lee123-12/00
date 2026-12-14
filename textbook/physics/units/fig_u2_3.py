"""Ⅱ-3 축전기와 전기 에너지: 그림

색 약속: 전류 = 주황 화살표, 전자 = 연한 파랑 원, 전기장 = 청록,
(+)극판 = 연한 빨강, (−)극판 = 연한 파랑, 축전기에 저장된 에너지(그래프 넓이) = 연한 초록
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u1_4 import vdim
from units.fig_u2_1 import EF, EF_TEXT, PLATE_NEG, PLATE_POS, electron, panel
from units.fig_u2_2 import CUR, CUR_TEXT, battery_v, bulb, cur, node, resistor_v, wire

PLATE0 = '#c9ced8'          # 대전되지 않은 극판
INSUL = '#fff4cc'           # 절연체
ENERGY, ENERGY_LINE = '#cdebd8', '#2f8a57'
FINGER, FINGER_LINE = '#f6d5bf', '#b07a55'


# ── 공용 도구 ─────────────────────────────────────────────
def pm(x, y, sign, s=3.4, w=1.7):
    """작은 (+) 또는 (−) 표시"""
    c = RED if sign > 0 else BLUE
    out = line(x - s, y, x + s, y, c, w)
    if sign > 0:
        out += line(x, y - s, x, y + s, c, w)
    return out


def cap_sym(x, cy, gap=10, w=30, q=0):
    """세로 도선 위의 축전기 기호(가로로 누운 두 극판). q개만큼 위 극판에 (+), 아래 극판에 (−)를 표시한다."""
    y1, y2 = cy - gap / 2, cy + gap / 2
    out = line(x - w / 2, y1, x + w / 2, y1, INK, 2.8) + line(x - w / 2, y2, x + w / 2, y2, INK, 2.8)
    for k in range(q):
        mx = x - w / 2 + w * (k + 0.5) / q
        out += pm(mx, y1 - 7, 1, 3) + pm(mx, y2 + 7, -1, 3)
    return out


def cap_pic(cx, cy, w=60, gap=24, n=0, field=False, th=8):
    """그림으로 그린 평행판 축전기. n개만큼 극판 안쪽에 전하를 표시한다.
    돌려주는 값: (그림, 위 극판 윗면 y, 아래 극판 아랫면 y)"""
    yt = cy - gap / 2 - th           # 위 극판 윗면
    yb = cy + gap / 2                 # 아래 극판 윗면
    ft, fb = (PLATE_POS, PLATE_NEG) if n else (PLATE0, PLATE0)
    out = rect(cx - w / 2, yt, w, th, ft, INK, 1, 1.2) + rect(cx - w / 2, yb, w, th, fb, INK, 1, 1.2)
    if field:
        for k in range(4):
            fx = cx - w / 2 + w * (k + 0.5) / 4
            out += line(fx, cy - gap / 2 + 1, fx, cy + gap / 2 - 1, EF, 1.1)
            out += poly([(fx, cy + 3), (fx - 2.6, cy - 2), (fx + 2.6, cy - 2)], EF)
    for k in range(n):
        mx = cx - w / 2 + w * (k + 0.5) / n
        out += pm(mx, cy - gap / 2 + 5, 1, 3.2) + pm(mx, cy + gap / 2 - 5, -1, 3.2)
    return out, yt, yb + th


def hdim(x1, x2, y, color=MUTED, w=1.1, head=6):
    """가로 치수선(양쪽 화살표)"""
    m = (x1 + x2) / 2
    return arrow(m, y, x1, y, color, w, head) + arrow(m, y, x2, y, color, w, head)


def spring(x1, y1, x2, y2, n=6, amp=6, color=MUTED):
    """(x1, y1)에서 (x2, y2)까지 이어진 용수철"""
    L = math.hypot(x2 - x1, y2 - y1) or 1
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    px, py = -uy, ux
    pts = [(x1, y1)]
    for k in range(n):
        t, a = (k + 0.5) / n, amp if k % 2 == 0 else -amp
        pts.append((x1 + ux * L * t + px * a, y1 + uy * L * t + py * a))
    pts.append((x2, y2))
    return wire(*pts, w=1.4, color=color)


def node_open(x, y, r=3.2):
    return circle(x, y, r, '#fff', INK, 1.4)


def axes(ox, oy, w, h, xlab, ylab, size=11):
    """원점 (ox, oy)에서 오른쪽과 위로 뻗은 좌표축"""
    return (arrow(ox, oy, ox + w + 12, oy, INK, 1.2, 7) + arrow(ox, oy, ox, oy - h - 12, INK, 1.2, 7)
            + T(ox + w + 14, oy + 18, xlab, size, INK, 'end') + T(ox + 8, oy - h - 8, ylab, size, INK, 'start')
            + T(ox - 6, oy + 14, '0', 10, MUTED, 'end'))


def path(pts, color, w=2.4, fill='none', dash=None):
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    da = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"{da}/>'


# ── 개념 지도 ─────────────────────────────────────────────
def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 14, 190, 58, '#fff', color, 9, 2)
                + T(x + 95, 39, title, 12.5, color, weight=700) + T(x + 95, 59, subt, 10.5, MUTED))
    b = node_(4, '① 축전기의 충전과 방전', '극판에 전하가 쌓이고 빠져나간다', BLUE)
    b += node_(226, '② 전기 에너지의 저장', '극판 사이 전기장에 저장', GREEN)
    b += node_(448, '③ 센서와 입력 장치', '터치스크린, 마이크, 키보드', CUR)
    for x in (194, 416):
        b += arrow(x + 1, 43, x + 31, 43, MUTED, 1.8, 9)
    return svg(642, 86, b)


# ── 1. 충전과 방전 ────────────────────────────────────────
def fig_structure():
    b = panel(4, 4, 300, 196) + panel(318, 4, 140, 196) + panel(472, 4, 164, 196)
    # (가) 평행판 축전기의 구조
    x1, x2 = 60, 220
    b += wire((140, 26), (140, 58)) + wire((140, 130), (140, 160))
    b += rect(x1, 58, x2 - x1, 12, PLATE0, INK, 1, 1.3)
    b += rect(x1, 70, x2 - x1, 48, INSUL, INK, 0, 1)
    b += rect(x1, 118, x2 - x1, 12, PLATE0, INK, 1, 1.3)
    b += T(232, 68, '극판(금속판)', 11, INK, 'start', 700) + T(232, 128, '극판(금속판)', 11, INK, 'start', 700)
    b += T(140, 98, '절연체', 11.5, '#8a6d00', weight=700)
    b += T(140, 112, '(공기, 종이, 플라스틱 등)', 9.5, '#8a6d00')
    b += T(154, 188, '(가) 평행판 축전기의 구조', 11.5, INK, weight=700)
    # (나) 회로 기호
    b += wire((388, 40), (388, 95)) + wire((388, 107), (388, 150)) + cap_sym(388, 101, 12, 40)
    b += T(388, 188, '(나) 회로 기호', 11.5, INK, weight=700)
    # (다) 여러 가지 축전기
    # 원통형(전해) 축전기
    b += line(520, 150, 520, 166, INK, 1.6) + line(536, 150, 536, 172, INK, 1.6)
    b += rect(506, 62, 44, 88, '#5b7fc4', INK, 8, 1.3) + rect(538, 62, 12, 88, '#e8eef9', 'none', 0, 0)
    b += line(538, 62, 538, 150, INK, 1) + T(544, 110, '−', 12, INK, weight=700)
    # 원판형(세라믹) 축전기
    b += line(594, 118, 590, 166, INK, 1.6) + line(606, 118, 610, 166, INK, 1.6)
    b += f'<ellipse cx="600" cy="100" rx="22" ry="22" fill="#e9a23b" stroke="{INK}" stroke-width="1.3"/>'
    b += T(600, 104, '104', 9.5, INK)
    b += T(528, 52, '전해 축전기', 9.5, MUTED) + T(600, 70, '세라믹 축전기', 9.5, MUTED)
    b += T(554, 188, '(다) 여러 가지 축전기', 11.5, INK, weight=700)
    return svg(640, 204, b)


def _charge_panel(ox, n, wcur, label, cap_label=False):
    xb, xc, yt, yb, cy = ox + 40, ox + 146, 44, 156, 100
    pic, ptop, pbot = cap_pic(xc, cy, 58, 26, n)
    b = wire((xb, cy - 6), (xb, yt), (xc, yt), (xc, ptop)) + wire((xc, pbot), (xc, yb), (xb, yb), (xb, cy + 6))
    b += battery_v(xb, cy, True, I('V')) + pic
    if wcur:
        b += arrow(ox + 66, yt, ox + 66 + 22 + 10 * wcur, yt, CUR, 1.4 + 1.3 * wcur, 7 + 2.5 * wcur)
        # 전자: (−)극에서 아래 극판으로 몰려간다
        for k in range(wcur + 1):
            ex = ox + 70 + 24 * k
            b += electron(ex, yb, 5) + arrow(ex + 7, yb + 11, ex + 17, yb + 11, BLUE, 1.2, 5)
    b += T(ox + 102, 28, label, 11, CUR_TEXT if wcur else MUTED, weight=700)
    if cap_label:
        b += vdim(xc + 42, ptop + 8, pbot - 8, I('V'), MUTED, 'right', 11.5)
    return b


def fig_charge_steps():
    b = panel(4, 4, 204, 212) + panel(218, 4, 204, 212) + panel(432, 4, 204, 212)
    b += _charge_panel(4, 1, 2, '큰 전류가 흐른다')
    b += _charge_panel(218, 3, 1, '전류가 줄어든다')
    b += _charge_panel(432, 5, 0, '전류가 흐르지 않는다', cap_label=True)
    b += T(106, 202, '(가) 연결한 직후', 11.5, INK, weight=700)
    b += T(320, 202, '(나) 충전되는 중', 11.5, INK, weight=700)
    b += T(534, 202, '(다) 충전이 끝남', 11.5, INK, weight=700)
    return svg(640, 220, b)


def fig_charge_graph():
    b = panel(4, 4, 306, 196) + panel(330, 4, 306, 196)
    tau = 34
    # (가) 전류-시간
    ox, oy, w, h = 46, 156, 230, 110
    b += axes(ox, oy, w, h, '시간', '전류')
    pts = [(ox + t, oy - h * 0.92 * math.exp(-t / tau)) for t in range(0, w + 1, 4)]
    b += path(pts, CUR, 2.6)
    b += T(ox + 20, oy - h * 0.92 + 8, '처음에 가장 크다', 10.5, CUR_TEXT, 'start', 700)
    b += T(ox + w - 4, oy - 16, '0에 가까워진다', 10.5, MUTED, 'end')
    b += T(157, 190, '(가) 회로에 흐르는 전류', 11.5, INK, weight=700)
    # (나) 극판 사이의 전압-시간
    ox = 372
    b += axes(ox, oy, w, h, '시간', '극판 사이의 전압')
    vmax = h * 0.8
    b += line(ox, oy - vmax, ox + w, oy - vmax, MUTED, 1.1, '5 4')
    b += T(ox - 6, oy - vmax + 4, I('V'), 11.5, INK, 'end', 700)
    b += T(ox + w - 4, oy - vmax - 8, '전지의 전압', 10.5, MUTED, 'end')
    pts = [(ox + t, oy - vmax * (1 - math.exp(-t / tau))) for t in range(0, w + 1, 4)]
    b += path(pts, BLUE, 2.6)
    b += T(483, 190, '(나) 극판 사이의 전압', 11.5, INK, weight=700)
    return svg(640, 204, b)


def _switch_panel(ox, to_a, load='bulb', glow=0.0, q=3, labels=('a', 'b'), arrows=True):
    """전지(a 쪽)와 전구(b 쪽) 사이에서 축전기를 바꾸어 연결하는 회로"""
    xb, xc, xl, yt, yb, cy = ox + 40, ox + 150, ox + 262, 50, 178, 128
    ya, yp = yt, yt + 24            # 접점 높이, 스위치 축 높이
    xa, xbb = xc - 34, xc + 34
    b = wire((xb, cy - 6), (xb, yt), (xa - 3, ya)) + wire((xbb + 3, ya), (xl, yt), (xl, cy - 30))
    b += battery_v(xb, cy, True, I('V'))
    b += node_open(xa, ya) + node_open(xbb, ya) + circle(xc, yp, 3.4, INK, INK)
    tip = (xa + 2, ya + 1) if to_a else (xbb - 2, ya + 1)
    b += line(xc, yp, *tip, INK, 2.2)
    b += T(xa - 2, ya - 10, labels[0], 12, INK, weight=700) + T(xbb + 2, ya - 10, labels[1], 12, INK, weight=700)
    b += T(xc + 10, yp + 14, 'S', 12, INK, 'start', 700)
    b += wire((xc, yp), (xc, cy - 6)) + cap_sym(xc, cy, 12, 34, q) + wire((xc, cy + 6), (xc, yb))
    b += wire((xb, cy + 6), (xb, yb), (xl, yb), (xl, cy + 30)) + node(xc, yb)
    if load == 'bulb':
        b += wire((xl, cy - 30), (xl, cy - 11)) + bulb(xl, cy, 11, glow) + wire((xl, cy + 11), (xl, cy + 30))
        b += T(xl - 38, cy + 4, '전구', 11, INK, 'end', 700)
    else:
        b += resistor_v(xl, cy - 30, cy + 30, I('R'), 'right')
    if arrows and to_a:
        b += cur(ox + 60, yt, ox + 100, yt) + cur(xc - 12, yp + 10, xc - 12, cy - 22)
        b += cur(xc - 22, yb, xc - 72, yb)
    elif arrows:
        b += cur(xc - 12, cy - 22, xc - 12, yp + 10) + cur(xbb + 14, yt, xl - 16, yt)
        b += cur(xl - 16, yb, xc + 22, yb)
    return b


def fig_switch():
    b = panel(4, 4, 306, 222) + panel(330, 4, 306, 222)
    b += _switch_panel(4, True)
    b += _switch_panel(330, False, glow=0.6)
    b += T(157, 214, '(가) S를 a에 연결: 충전', 11.5, INK, weight=700)
    b += T(483, 214, '(나) S를 b로 옮김: 방전', 11.5, INK, weight=700)
    return svg(640, 230, b)


def fig_ex_cap():
    """예제: 전지, 스위치, 축전기"""
    xb, xc, yt, yb, cy = 40, 200, 40, 150, 95
    b = wire((xb, cy - 6), (xb, yt), (96, yt)) + node_open(100, yt) + node_open(140, yt)
    b += line(100, yt, 137, yt - 16, INK, 2.2) + T(120, yt - 20, 'S', 12, INK, weight=700)
    b += wire((144, yt), (xc, yt), (xc, cy - 6)) + cap_sym(xc, cy, 12, 36)
    b += wire((xc, cy + 6), (xc, yb), (xb, yb), (xb, cy + 6)) + battery_v(xb, cy, True, I('V'))
    b += T(xc + 26, cy - 2, 'A', 12, INK, 'start', 700) + T(xc + 26, cy + 14, 'B', 12, INK, 'start', 700)
    return svg(250, 166, b)


# ── 2. 전기 에너지의 저장 ─────────────────────────────────
def fig_qv():
    b = panel(4, 4, 306, 226) + panel(330, 4, 306, 226)
    # (가) 전하량-전압 그래프와 넓이
    ox, oy = 52, 180
    q0, v0 = 170, 112
    b += poly([(ox, oy), (ox + q0, oy), (ox + q0, oy - v0)], ENERGY)
    sx, sh = ox + 60, v0 * 66 / q0
    b += rect(sx, oy - sh, 12, sh, '#8fd0aa', 'none', 0, 0)
    b += line(ox, oy, ox + q0 + 18, oy - v0 - 12, BLUE, 2.6)
    b += line(ox + q0, oy, ox + q0, oy - v0, MUTED, 1, '4 3') + line(ox, oy - v0, ox + q0, oy - v0, MUTED, 1, '4 3')
    b += axes(ox, oy, 210, 140, '전하량', '극판 사이의 전압')
    b += T(ox + q0, oy + 15, I('Q'), 12, INK, weight=700) + T(ox - 6, oy - v0 + 4, I('V'), 12, INK, 'end', 700)
    b += T(ox + 128, oy - 14, '저장된 에너지', 11, ENERGY_LINE, weight=700)
    b += line(sx + 6, oy - sh - 2, ox + 54, oy - 84, MUTED, 1)
    b += T(ox + 12, oy - 92, '조금씩 옮길 때 하는 일', 10, MUTED, 'start')
    b += T(157, 220, '(가) 그래프 아래 넓이 = 저장된 에너지', 11, INK, weight=700)
    # (나) 전압이 2배일 때
    ox = 378
    q0, v0 = 85, 56
    b += poly([(ox, oy), (ox + q0, oy), (ox + q0, oy - v0)], '#9fd8b6')
    b += poly([(ox + q0, oy), (ox + 2 * q0, oy), (ox + 2 * q0, oy - v0)], ENERGY)
    b += poly([(ox + q0, oy - v0), (ox + 2 * q0, oy - v0), (ox + 2 * q0, oy - 2 * v0)], ENERGY)
    b += poly([(ox + q0, oy), (ox + 2 * q0, oy - v0), (ox + q0, oy - v0)], ENERGY)
    b += line(ox + q0, oy, ox + q0, oy - v0, ENERGY_LINE, 1) + line(ox + q0, oy - v0, ox + 2 * q0, oy - v0, ENERGY_LINE, 1)
    b += line(ox + q0, oy, ox + 2 * q0, oy - v0, ENERGY_LINE, 1)
    b += line(ox, oy, ox + 2 * q0 + 18, oy - 2 * v0 - 12, BLUE, 2.6)
    b += line(ox + 2 * q0, oy, ox + 2 * q0, oy - 2 * v0, MUTED, 1, '4 3') + line(ox, oy - 2 * v0, ox + 2 * q0, oy - 2 * v0, MUTED, 1, '4 3')
    b += line(ox, oy - v0, ox + q0, oy - v0, MUTED, 1, '4 3')
    b += axes(ox, oy, 210, 140, '전하량', '극판 사이의 전압')
    b += T(ox + q0, oy + 15, I('Q'), 12, INK, weight=700) + T(ox + 2 * q0, oy + 15, '2' + I('Q'), 12, INK, weight=700)
    b += T(ox - 6, oy - v0 + 4, I('V'), 12, INK, 'end', 700) + T(ox - 6, oy - 2 * v0 + 4, '2' + I('V'), 12, INK, 'end', 700)
    for k, (tx, ty) in enumerate(((ox + q0 * 0.68, oy - v0 * 0.3), (ox + q0 * 1.68, oy - v0 * 0.3),
                                  (ox + q0 * 1.68, oy - v0 * 1.3), (ox + q0 * 1.33, oy - v0 * 0.66))):
        b += T(tx, ty + 4, '①②③④'[k], 10.5, ENERGY_LINE, weight=700)
    b += T(483, 220, '(나) 전압 2배 → 넓이(에너지) 4배', 11, INK, weight=700)
    return svg(640, 234, b)


def _box(x, y, w, h, title, inner=''):
    return rect(x, y, w, h, '#fff', INK, 8, 1.5) + T(x + w / 2, y + h + 16, title, 11.5, INK, weight=700) + inner


def fig_flash():
    y, h = 26, 64
    cy = y + h / 2
    # 전지
    b = _box(30, y, 110, h, '전지', battery_v(85, cy, True, ''))
    # 축전기
    b += _box(265, y, 110, h, '축전기', cap_sym(320, cy, 12, 40, 3) + line(320, cy - 26, 320, cy - 6, INK, 1.6) + line(320, cy + 6, 320, cy + 26, INK, 1.6))
    # 섬광 전구
    star = ''.join(line(560 + 12 * math.cos(math.radians(a)), cy + 12 * math.sin(math.radians(a)),
                        560 + 24 * math.cos(math.radians(a)), cy + 24 * math.sin(math.radians(a)), '#e0a800', 2.2)
                   for a in range(0, 360, 45))
    b += _box(500, y, 120, h, '섬광 전구', circle(560, cy, 18, '#ffe38a', 'none', 0) + bulb(560, cy, 10) + star)
    b += arrow(146, cy, 258, cy, CUR, 2.4, 10) + T(202, cy - 10, '천천히 충전', 11, CUR_TEXT, weight=700)
    b += T(202, cy + 20, '(몇 초)', 10.5, MUTED)
    b += arrow(381, cy, 493, cy, CUR, 5, 16) + T(437, cy - 12, '한꺼번에 방전', 11, CUR_TEXT, weight=700)
    b += T(437, cy + 22, '(약 1/1000초)', 10.5, MUTED)
    return svg(640, 116, b)


# ── 3. 센서와 입력 장치 ───────────────────────────────────
def fig_touch():
    b = panel(4, 4, 346, 214) + panel(362, 4, 274, 214)
    # (가) 옆에서 본 모습
    gy, ey = 104, 126
    b += rect(18, gy, 318, 16, '#e3ecf5', '#9fb3cc', 0, 1) + T(330, gy - 6, '보호 유리', 10.5, MUTED, 'end')
    b += rect(18, 140, 318, 22, '#3a4150', 'none', 0, 0) + T(177, 155, '디스플레이', 10.5, '#fff', weight=700)
    xs = [40, 92, 144, 196, 248, 300]
    for k, x in enumerate(xs):
        b += rect(x - 14, ey, 28, 6, '#5b7fc4' if k % 2 == 0 else '#d9822b', 'none', 1, 0)
    # 손가락이 없는 곳: 전극 사이의 전기장
    for a, c in ((xs[0], xs[1]), (xs[3], xs[4]), (xs[4], xs[5])):
        m, r = (a + c) / 2, (c - a) / 2
        b += f'<path d="M{a + 6},{ey} A{r - 6},{30} 0 0 1 {c - 6},{ey}" fill="none" stroke="{EF}" stroke-width="1.3"/>'
    # 손가락 아래: 전기장의 일부가 손가락으로
    fx = 170
    b += f'<path d="M{fx - 40},18 L{fx - 40},70 Q{fx - 40},{gy} {fx},{gy} Q{fx + 40},{gy} {fx + 40},70 L{fx + 40},18" fill="{FINGER}" stroke="{FINGER_LINE}" stroke-width="1.5"/>'
    for x0, x1 in ((xs[1] + 4, fx - 22), (xs[2] - 4, fx - 8), (xs[2] + 6, fx + 8), (xs[3] - 4, fx + 22)):
        b += line(x0, ey - 1, x1, gy + 1, EF, 1.3)
    b += f'<path d="M{xs[1] + 8},{ey} A20,14 0 0 1 {xs[2] - 8},{ey}" fill="none" stroke="{EF}" stroke-width="1.1" stroke-dasharray="3 3"/>'
    b += T(fx + 50, 44, '손가락', 11, FINGER_LINE, 'start', 700) + T(fx + 50, 60, '(전기가 통한다)', 10, FINGER_LINE, 'start')
    b += T(320, ey + 7, '전극', 10.5, '#3d63b8', 'start', 700)
    b += T(177, 204, '(가) 손가락이 전극 사이의 전기장을 바꾼다', 11, INK, weight=700)
    # (나) 위에서 본 전극 격자
    gx0, gy0, n, step = 404, 40, 5, 30
    for i in range(n):
        b += rect(gx0 - 10, gy0 + i * step - 3, (n - 1) * step + 20, 6, '#5b7fc4', 'none', 3, 0, ' opacity="0.85"')
    for j in range(n):
        b += rect(gx0 + j * step - 3, gy0 - 10, 6, (n - 1) * step + 20, '#d9822b', 'none', 3, 0, ' opacity="0.85"')
    tx, ty = gx0 + 3 * step, gy0 + 2 * step
    b += f'<ellipse cx="{tx + 6}" cy="{ty + 8}" rx="20" ry="25" fill="{FINGER}" opacity="0.75" stroke="{FINGER_LINE}" stroke-width="1.3"/>'
    b += circle(tx, ty, 9, 'none', RED, 2.2)
    b += T(gx0 + (n - 1) * step + 26, ty - 22, '전하량이', 10.5, RED, 'start', 700)
    b += T(gx0 + (n - 1) * step + 26, ty - 8, '변한 곳', 10.5, RED, 'start', 700)
    b += T(gx0 + (n - 1) * step + 26, ty + 8, '= 닿은 곳', 10.5, RED, 'start', 700)
    b += T(gx0 - 14, gy0 + 4, '가로', 10, '#3d63b8', 'end', 700) + T(gx0 - 14, gy0 + 16, '전극', 10, '#3d63b8', 'end', 700)
    b += T(gx0 + (n - 1) * step + 12, gy0 - 12, '세로 전극', 10, '#b5651d', 'start', 700)
    b += T(499, 204, '(나) 위에서 본 전극', 11, INK, weight=700)
    return svg(640, 222, b)


def _gap_panel(ox, gap, w, n, dlabel):
    """전지에 연결된 평행판 축전기. 극판 안에 전하 n개, 극판 사이에 전기력선 n개"""
    xb, xc, cy, th = ox + 30, ox + 64 + w / 2, 86, 12
    yt, yb = cy - gap / 2 - th, cy + gap / 2
    b = wire((xb, cy - 6), (xb, 26), (xc, 26), (xc, yt)) + wire((xc, yb + th), (xc, 146), (xb, 146), (xb, cy + 6))
    b += battery_v(xb, cy, True, I('V'))
    b += rect(xc - w / 2, yt, w, th, PLATE_POS, INK, 1, 1.2) + rect(xc - w / 2, yb, w, th, PLATE_NEG, INK, 1, 1.2)
    for k in range(n):
        mx = xc - w / 2 + w * (k + 0.5) / n
        b += pm(mx, yt + th / 2, 1, 3.2, 1.9) + pm(mx, yb + th / 2, -1, 3.2, 1.9)
        b += line(mx, yt + th, mx, yb, EF, 1.3) + poly([(mx, cy + 4), (mx - 3, cy - 2), (mx + 3, cy - 2)], EF)
    b += vdim(xc + w / 2 + 12, yt + th, yb, dlabel, MUTED, 'right', 11)
    return b


def fig_gap_area():
    b = panel(4, 4, 190, 200) + panel(202, 4, 190, 200) + panel(400, 4, 236, 200)
    b += _gap_panel(4, 48, 72, 3, I('d'))
    b += _gap_panel(202, 24, 72, 6, I('d') + '/2')
    b += _gap_panel(400, 48, 144, 6, I('d'))
    for x, q in ((99, I('Q')), (297, '2' + I('Q')), (518, '2' + I('Q'))):
        b += T(x, 168, '전하량 ' + q, 11.5, RED if q != I('Q') else INK, weight=700)
    b += T(99, 192, '(가) 처음', 11.5, INK, weight=700)
    b += T(297, 192, '(나) 간격을 1/2로', 11.5, INK, weight=700)
    b += T(518, 192, '(다) 극판의 면적을 2배로', 11.5, INK, weight=700)
    return svg(640, 208, b)


def _spring_v(x, y1, y2, n=6, w=7, color=MUTED):
    pts = [(x, y1)]
    L = y2 - y1
    for k in range(n):
        pts.append((x + (w if k % 2 == 0 else -w), y1 + L * (k + 0.5) / n))
    pts.append((x, y2))
    return wire(*pts, w=1.4, color=color)


def _key_panel(ox, pressed):
    cx = ox + 112
    top = 108 if pressed else 86          # 움직이는 극판 위치
    cap_y = top - 44
    b = rect(cx - 52, cap_y, 104, 28, '#eef1f6', INK, 6, 1.4) + T(cx, cap_y + 19, '키', 11, INK, weight=700)
    b += line(cx, cap_y + 28, cx, top, INK, 3)
    n = 4 if pressed else 2
    b += rect(cx - 44, top, 88, 7, PLATE_POS, INK, 1, 1.2) + rect(cx - 44, 140, 88, 7, PLATE_NEG, INK, 1, 1.2)
    for k in range(n):
        mx = cx - 44 + 88 * (k + 0.5) / n
        b += pm(mx, top + 13, 1, 3) + pm(mx, 134, -1, 3)
    b += rect(ox + 30, 147, 170, 12, '#d5dbe6', INK, 2, 1)
    # 회로: 위 극판 - 전지 - 아래 극판
    xr = ox + 250
    b += wire((cx + 44, top + 3), (xr, top + 3), (xr, 114)) + wire((xr, 126), (xr, 143), (cx + 44, 143))
    b += battery_v(xr, 120, True, '')
    if pressed:
        b += cur(cx + 52, top + 3, cx + 92, top + 3)
        b += T(cx + 72, top - 8, '전류(신호)', 10.5, CUR_TEXT, weight=700)
    b += vdim(cx - 58, top + 7, 140, '좁다' if pressed else '넓다', BLUE if pressed else MUTED, 'left', 10.5)
    return b


def fig_keyboard():
    b = panel(4, 4, 306, 206) + panel(330, 4, 306, 206)
    b += _key_panel(4, False) + _key_panel(330, True)
    b += T(157, 198, '(가) 누르기 전', 11.5, INK, weight=700)
    b += T(483, 198, '(나) 누른 순간: 전하가 더 들어온다', 11.5, INK, weight=700)
    return svg(640, 214, b)


def fig_mic():
    b = ''
    # 소리
    for k, r in enumerate((26, 44, 62)):
        b += f'<path d="M{40 + r * 0.3},{100 - r} A{r},{r} 0 0 1 {40 + r * 0.3},{100 + r}" fill="none" stroke="{MUTED}" stroke-width="1.6" transform="translate({k * 14},0)"/>'
    b += T(60, 182, '소리', 11.5, MUTED, weight=700)
    # 진동판과 고정판
    b += f'<path d="M150,46 Q142,100 150,154" fill="none" stroke="{INK}" stroke-width="2.4"/>'
    b += rect(186, 46, 10, 108, '#b8c0cc', INK, 1, 1.2)
    for y in range(60, 150, 18):
        b += circle(191, y, 2.2, '#fff', 'none', 0)
    b += T(144, 38, '진동판', 11, INK, 'end', 700) + T(200, 38, '고정판', 11, INK, 'start', 700)
    b += hdim(150, 185, 100, BLUE) + T(182, 174, '간격이 변한다', 10.5, BLUE, 'end', 700)
    # 회로: 진동판-저항-전지-고정판
    b += wire((150, 46), (150, 22), (420, 22), (420, 62)) + resistor_v(420, 62, 138, I('R'), 'left')
    b += wire((420, 138), (420, 190), (330, 190)) + wire((322, 190), (191, 190), (191, 154))
    b += line(318, 177, 318, 203, INK, 1.6) + line(326, 183, 326, 197, INK, 3.6)
    # 출력 신호
    b += wire((420, 62), (470, 62)) + wire((420, 138), (470, 138)) + node(420, 62) + node(420, 138)
    b += rect(470, 52, 150, 96, '#fff', INK, 6, 1.3)
    pts = ' '.join(f'{482 + t:.1f},{100 - 26 * math.sin(t / 126 * 4 * math.pi) * (0.6 + 0.4 * math.sin(t / 40)):.1f}' for t in range(0, 127, 2))
    b += f'<polyline points="{pts}" fill="none" stroke="{CUR}" stroke-width="2"/>'
    b += line(480, 100, 612, 100, MUTED, 0.8, '3 3') + T(545, 166, '전기 신호', 11.5, CUR_TEXT, weight=700)
    return svg(640, 214, b)


def _accel_panel(ox, shift):
    x0, y0, w, h = ox + 40, 34, 226, 136
    mx, cy = x0 + w / 2, y0 + h / 2
    cx = mx + shift
    b = rect(x0, y0, w, h, '#fbfcfe', INK, 6, 1.6)
    # 고정판(왼쪽, 오른쪽)
    lp, rp = x0 + 16, x0 + w - 24
    b += rect(lp, cy - 36, 8, 72, '#b8c0cc', INK, 1, 1.2) + rect(rp, cy - 36, 8, 72, '#b8c0cc', INK, 1, 1.2)
    b += T(lp + 4, cy - 44, '고정판', 9.5, MUTED, weight=700) + T(rp + 4, cy - 44, '고정판', 9.5, MUTED, weight=700)
    if shift:
        b += rect(mx - 36, cy - 30, 72, 60, 'none', MUTED, 4, 1, ' stroke-dasharray="4 3"')
    # 움직이는 추와 용수철(상자 가운데에 매달려 있다)
    b += spring(mx, y0, cx, cy - 30, 6, 6) + spring(mx, y0 + h, cx, cy + 30, 6, 6)
    b += rect(cx - 36, cy - 30, 72, 60, '#e7dcf5', PURPLE, 4, 1.4) + T(cx, cy + 5, '추', 11.5, PURPLE, weight=700)
    gl, gr = (cx - 36) - (lp + 8), rp - (cx + 36)
    cl = BLUE if gl < gr else MUTED
    cr = BLUE if gr < gl else MUTED
    b += hdim(lp + 8, cx - 36, cy + 44, cl) + hdim(cx + 36, rp, cy + 44, cr)
    return b, gl, gr


def fig_accel():
    b = panel(4, 4, 306, 226) + panel(330, 4, 306, 226)
    p, gl, gr = _accel_panel(4, 0)
    b += p + T(157, 194, '간격이 같다', 10.5, MUTED, weight=700)
    b += T(157, 220, '(가) 정지해 있을 때', 11, INK, weight=700)
    p, gl, gr = _accel_panel(330, -18)
    b += p
    b += arrow(456, 22, 520, 22, GREEN, 2.6) + T(526, 27, '가속도', 11.5, GREEN, 'start', 700)
    b += T(398, 194, '간격 좁아짐', 10.5, BLUE, 'start', 700) + T(588, 194, '간격 넓어짐', 10.5, MUTED, 'end', 700)
    b += T(483, 220, '(나) 오른쪽으로 가속할 때', 11, INK, weight=700)
    return svg(640, 234, b)


def fig_q_switch():
    return svg(320, 200, _switch_panel(0, True, 'resistor', q=0, arrows=False))


def fig_q_graphs():
    """마무리 문제: 시간에 따른 그래프 고르기"""
    b = ''
    shapes = [('A', lambda t: 1 - math.exp(-t / 0.28)), ('B', lambda t: math.exp(-t / 0.28)),
              ('C', lambda t: 0.62), ('D', lambda t: 0.9 * t)]
    for k, (name, f) in enumerate(shapes):
        ox, oy, w, h = 22 + k * 158, 104, 118, 78
        b += arrow(ox, oy, ox + w + 10, oy, INK, 1.2, 7) + arrow(ox, oy, ox, oy - h - 10, INK, 1.2, 7)
        b += T(ox + w + 12, oy + 16, '시간', 10.5, INK, 'end') + T(ox - 5, oy + 13, '0', 10, MUTED, 'end')
        pts = [(ox + w * t / 50, oy - h * 0.92 * f(t / 50)) for t in range(51)]
        b += path(pts, INK, 2.2)
        b += T(ox + w / 2 + 6, oy + 30, name, 12.5, INK, weight=700)
    return svg(640, 142, b)


def fig_q_fingerprint():
    """마무리 문제: 지문 센서의 단면. 융선 아래 전극 P, 골 아래 전극 Q"""
    x0, x1 = 14, 232

    def wy(x):
        return 66 + 11 * math.cos(2 * math.pi * (x - 46) / 64)
    xs = list(range(x0, x1 + 1, 2))
    edge = ' L'.join(f'{x},{wy(x):.1f}' for x in xs)
    back = ' L'.join(f'{x},{wy(x):.1f}' for x in reversed(xs))
    b = f'<path d="M{x0},8 L{x1},8 L{back} Z" fill="{FINGER}"/>'
    b += f'<path d="M{edge}" fill="none" stroke="{FINGER_LINE}" stroke-width="1.6"/>'
    b += T(22, 26, '손가락의 피부', 10.5, FINGER_LINE, 'start', 700)
    b += rect(x0, 77, x1 - x0, 10, '#e3ecf5', '#9fb3cc', 0, 1) + T(x1 + 6, 86, '보호막', 10, MUTED, 'start')
    b += rect(x0, 93, x1 - x0, 22, '#e9edf3', '#c3cbd8', 2, 1)
    for x in range(46, x1, 32):
        b += rect(x - 10, 87, 20, 6, '#8d99ad', INK, 1, 0.9)
    b += T(110, 109, 'P', 11.5, INK, weight=700) + T(142, 109, 'Q', 11.5, INK, weight=700)
    b += T((x0 + x1) / 2, 132, '전극(극판)이 촘촘하게 놓인 센서', 10, MUTED)
    b += arrow(88, 44, 106, 73, FINGER_LINE, 1.2, 6) + T(84, 46, '융선', 10.5, FINGER_LINE, 'end', 700)
    b += arrow(164, 36, 146, 52, FINGER_LINE, 1.2, 6) + T(168, 38, '골', 10.5, FINGER_LINE, 'start', 700)
    return svg(290, 140, b)
