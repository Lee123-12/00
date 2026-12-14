"""Ⅲ-3 빛과 물질의 이중성: 그림

색 약속: 광자 = 짧은 물결 꾸러미(빛의 색으로: 자외선·보라 = 보라, 붉은빛 = 빨강), 전자 = 연한 파랑 원 안의 (−),
금속 = 회색, 전자선 = 파랑, 물질파 = 파랑 물결, 자기렌즈 = 구리색 코일, 형광 스크린·검출기 = 초록 빛.
에너지 그림에서 전자를 떼어 내는 데 필요한 에너지 = 회색 계단, 광자 하나의 에너지 = 빛의 색 화살표,
튀어나온 전자의 운동 에너지 = 주황 괄호.
"""
import math
import random

from draw import *  # noqa: F401,F403
from units.fig_u2_1 import panel, electron, NEG_FILL
from units.fig_u2_3 import axes, path, pm
from units.fig_u3_1 import pl

UV = '#7b4fb3'                      # 자외선·보랏빛 광자
REDL = '#d64545'                    # 붉은빛 광자
METAL, METAL_LINE = '#c9ced8', '#7d8799'
BEAM = '#3d63b8'                    # 전자선
COPPER = '#c98a4b'
SCREEN_BG = '#1d2029'
GLOW = '#9be37a'                    # 형광 스크린의 빛
_clip_n = [0]


def _clip_id():
    _clip_n[0] += 1
    return f'u33c{_clip_n[0]}'


# ── 공용 도구 ─────────────────────────────────────────────
def photon(x1, y1, x2, y2, lam, color, A=5.0, w=1.8):
    """광자 하나: 앞뒤가 잦아드는 짧은 물결 꾸러미와 화살촉. lam이 작을수록 진동수가 크다."""
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    px, py = -uy, ux
    end = L - 8
    n = max(8, int(end / 1.2))
    pts = []
    for k in range(n + 1):
        s = end * k / n
        env = max(0.0, math.sin(math.pi * s / end)) ** 0.8
        off = A * env * math.sin(2 * math.pi * s / lam)
        pts.append((x1 + ux * s + px * off, y1 + uy * s + py * off))
    return pl(pts, color, w) + arrow(x1 + ux * (L - 11), y1 + uy * (L - 11), x2, y2, color, w, 7)


def lamp(x, y, color, label, w=46, h=26, size=10):
    """빛을 내는 등(왼쪽 위 모서리 x, y). 오른쪽 면에서 빛이 나온다."""
    b = rect(x, y, w, h, '#4a5163', INK, 5, 1.2)
    b += f'<ellipse cx="{x + w - 4}" cy="{y + h / 2}" rx="7" ry="{h / 2 - 3}" fill="{color}" opacity="0.85"/>'
    b += T(x + w / 2 - 4, y + h + 14, label, size, MUTED, weight=700)
    return b


def metal_block(x, y, w, h, label=None):
    b = rect(x, y, w, h, METAL, METAL_LINE, 2, 1.2)
    if label:
        b += T(x + w - 6, y + h - 8, label, 10, '#4f5768', 'end', 700)
    return b


def flying(x, y, dx, dy, r=5.5):
    """튀어나오는 전자: 전자 + 진행 방향 화살표(파랑)."""
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    return electron(x, y, r) + arrow(x + ux * (r + 2), y + uy * (r + 2), x + dx, y + dy, BEAM, 1.6, 7)


def mag_lens(cx, y, gap=10, w=26, h=16, label=None, side='right'):
    """자기렌즈(전자선을 가운데 두고 양쪽에 놓인 코일 단면)."""
    b = ''
    for s in (-1, 1):
        x0 = cx + s * gap if s > 0 else cx - gap - w
        b += rect(x0, y - h / 2, w, h, COPPER, '#8a5a2b', 3, 1.1)
        for k in range(3):
            b += circle(x0 + 5 + k * 8, y, 1.8, '#fff', 'none', 0)
    if label:
        lx = cx + gap + w + 6 if side == 'right' else cx - gap - w - 6
        b += T(lx, y + 4, label, 9.5, INK, 'start' if side == 'right' else 'end', 700)
    return b


def glass_lens(cx, y, w=60, h=12, label=None, side='right'):
    b = (f'<path d="M{cx - w / 2},{y} Q{cx},{y - h} {cx + w / 2},{y} Q{cx},{y + h} {cx - w / 2},{y} Z" '
         f'fill="#d7e7f5" stroke="#6f93b8" stroke-width="1.2"/>')
    if label:
        lx = cx + w / 2 + 6 if side == 'right' else cx - w / 2 - 6
        b += T(lx, y + 4, label, 9.5, INK, 'start' if side == 'right' else 'end', 700)
    return b


# ── 개념 지도 ─────────────────────────────────────────────
def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 14, 142, 58, '#fff', color, 9, 2)
                + T(x + 71, 39, title, 12.5, color, weight=700) + T(x + 71, 59, subt, 10.5, MUTED))
    b = node_(4, '① 빛의 입자성', '광전 효과, 광자', UV)
    b += node_(170, '② 영상 정보 저장', '이미지 센서', ORANGE)
    b += node_(336, '③ 물질의 파동성', '물질파, 전자 간섭', BLUE)
    b += node_(502, '④ 전자 현미경', '분해능, 자기렌즈', GREEN)
    for x in (146, 312, 478):
        b += arrow(x + 1, 43, x + 23, 43, MUTED, 1.8, 8)
    b += T(162, 94, '빛도 입자처럼 행동한다', 10.5, UV, weight=700)
    b += T(492, 94, '물질도 파동처럼 행동한다', 10.5, BLUE, weight=700)
    b += line(10, 82, 310, 82, UV, 1.2) + line(342, 82, 640, 82, BLUE, 1.2)
    return svg(648, 102, b)


# ── 1. 빛의 입자성: 광전 효과 ─────────────────────────────
def _electroscope(cx, top, spread, n_minus, label=True, minus_xs=None):
    """아연판을 올린 검전기. top = 아연판 윗면, spread = 금속박이 벌어진 각(도)."""
    b = ''
    jar_y = top + 40
    b += rect(cx - 46, jar_y, 92, 86, '#f2f6fb', '#9aa7c2', 9, 1.2)
    b += rect(cx - 10, jar_y - 8, 20, 12, '#b9a27e', '#8b7653', 2, 1)
    b += line(cx, top + 8, cx, jar_y + 46, '#7d8799', 3)
    b += rect(cx - 46, top, 92, 8, METAL, METAL_LINE, 1.5, 1.1)
    hx, hy, L = cx, jar_y + 46, 32
    for s in (-1, 1):
        a = math.radians(spread)
        b += line(hx, hy, hx + s * L * math.sin(a), hy + L * math.cos(a), '#d9a441', 3.4)
    # (−) 전하
    xs = minus_xs or ([cx - 34 + 68 * k / max(1, n_minus - 1) for k in range(n_minus)] if n_minus > 1 else [cx])
    for x in xs:
        b += pm(x, top - 6, -1, 3.2, 1.6)
    if spread > 5:
        a = math.radians(spread)
        for s in (-1, 1):
            b += pm(hx + s * (L * 0.7 * math.sin(a) + 9), hy + L * 0.7 * math.cos(a), -1, 3, 1.5)
    if label:
        b += T(cx + 52, top + 7, '아연판', 10, INK, 'start', 700)
        b += T(cx + 52, jar_y + 70, '금속박', 10, INK, 'start', 700)
    return b


def fig_electroscope():
    b = ''
    # (가) 자외선
    b += panel(4, 4, 312, 196)
    cx, top = 196, 70
    b += lamp(18, 18, UV, '자외선등')
    for k, (yy, tx) in enumerate(((34, cx - 34), (40, cx - 6), (46, cx + 20))):
        b += photon(68 + 6 * k, yy - 6 + 4 * k, tx, top - 2, 9, UV, 4.2)
    b += flying(cx - 20, top - 22, 4, -22) + flying(cx + 10, top - 30, 10, -20) + flying(cx + 36, top - 18, 14, -18)
    b += _electroscope(cx, top, 2, 2, minus_xs=[cx + 30, cx + 40])
    # 벌어져 있던 자리
    hx, hy = cx, top + 86
    for s in (-1, 1):
        a = math.radians(30)
        b += line(hx, hy, hx + s * 32 * math.sin(a), hy + 32 * math.cos(a), '#d9a441', 1.4, '3 3')
    b += T(160, 220, '(가) 자외선을 비추면 금속박이 오므라든다', 11.5, INK, weight=700)
    # (나) 센 붉은빛
    b += panel(324, 4, 312, 196)
    cx = 516
    b += lamp(338, 18, REDL, '센 붉은빛')
    for k in range(4):
        b += photon(390, 26 + 7 * k, cx - 36 + 22 * k, top - 12, 17, REDL, 4.2)
    b += _electroscope(cx, top, 30, 6)
    b += T(480, 220, '(나) 센 붉은빛을 비추어도 그대로이다', 11.5, INK, weight=700)
    return svg(640, 226, b)


def _tube(ox, oy):
    """광전관과 회로."""
    b = ''
    cx, cy = ox + 104, oy + 74
    b += f'<ellipse cx="{cx}" cy="{cy}" rx="70" ry="46" fill="#f2f6fb" stroke="#9aa7c2" stroke-width="1.3"/>'
    b += T(cx, cy - 52, '진공관', 9.5, MUTED)
    # 금속판(왼쪽)과 전극(오른쪽)
    b += f'<path d="M{cx - 44},{cy - 26} Q{cx - 30},{cy} {cx - 44},{cy + 26}" fill="none" stroke="{METAL_LINE}" stroke-width="6"/>'
    b += line(cx + 44, cy - 18, cx + 44, cy + 18, '#7d8799', 4)
    for yy in (-12, 2, 14):
        b += electron(cx - 18 + abs(yy), cy + yy, 4.2)
        b += arrow(cx - 12 + abs(yy), cy + yy, cx + 34, cy + yy * 0.5, BEAM, 1.3, 6)
    # 빛
    b += photon(ox + 12, oy + 22, cx - 46, cy - 8, 8, UV, 4)
    b += photon(ox + 8, oy + 44, cx - 44, cy + 4, 8, UV, 4)
    # 회로
    y_low = oy + 150
    b += line(cx - 44, cy + 26, cx - 44, y_low, INK, 1.4) + line(cx + 44, cy + 18, cx + 44, y_low, INK, 1.4)
    b += line(cx - 44, y_low, cx - 14, y_low, INK, 1.4) + line(cx + 14, y_low, cx + 44, y_low, INK, 1.4)
    b += circle(cx, y_low, 13, '#fff', INK, 1.4) + T(cx, y_low + 5, 'A', 12, INK, weight=700)
    b += T(cx, y_low + 30, '전류계(광전류)', 9.5, MUTED)
    b += T(cx - 54, cy + 58, '금속판', 9.5, INK, 'end', 700)
    b += T(cx + 52, cy + 58, '전극', 9.5, INK, 'start', 700)
    return b


def fig_photo_results():
    b = ''
    b += panel(4, 4, 208, 196) + _tube(4, 4)
    b += T(108, 220, '(가) 광전 효과 실험', 11, INK, weight=700)
    # (나) 빛의 세기와 광전자 수
    b += panel(216, 4, 208, 196)
    ox, oy = 246, 168
    b += axes(ox, oy, 150, 130, '빛의 세기', '광전자 수', 10)
    b += path([(ox, oy), (ox + 140, oy - 120)], UV, 2.6)
    b += T(ox + 96, oy - 108, '문턱 진동수보다', 9.5, MUTED, 'end') + T(ox + 96, oy - 94, '진동수가 큰 빛', 9.5, MUTED, 'end')
    b += T(320, 220, '(나) 세기가 셀수록 많이 나온다', 11, INK, weight=700)
    # (다) 진동수와 광전자의 최대 운동 에너지
    b += panel(428, 4, 208, 196)
    ox, oy = 454, 168
    b += axes(ox, oy, 156, 130, '진동수', '최대 운동 에너지', 10)
    f0 = ox + 58
    b += path([(ox, oy), (f0, oy)], UV, 2.6) + path([(f0, oy), (ox + 150, oy - 104)], UV, 2.6)
    b += line(f0, oy - 4, f0, oy + 4, INK, 1.2) + T(f0, oy + 16, sb('f', '0'), 11, INK, weight=700)
    b += T(f0 - 4, oy - 10, '문턱 진동수', 9.5, MUTED, 'end')
    b += T(532, 220, '(다) 진동수가 클수록 운동 에너지가 크다', 11, INK, weight=700)
    return svg(640, 226, b)


def _energy_step(ox, oy, hf, color, out):
    """금속 속 전자를 떼어 내는 데 필요한 에너지(우물의 깊이 80)와 광자 하나의 에너지(화살표 길이 hf)."""
    b = ''
    base, topy = oy + 150, oy + 70
    x1, x2 = ox, ox + 40
    b += f'<rect x="{x1}" y="{topy}" width="{x2 - x1}" height="{base + 10 - topy}" fill="{METAL}" opacity="0.6"/>'
    b += path([(x1 - 16, topy), (x1, topy), (x1, base + 10), (x2, base + 10), (x2, topy), (x2 + 16, topy)], METAL_LINE, 1.6)
    ex = (x1 + x2) / 2
    b += electron(ex, base, 5)
    b += arrow(ex, base - 7, ex, base - 7 - hf, color, 2.6, 9)
    # 필요한 에너지
    dx = x2 + 22
    b += line(dx, base, dx, topy, MUTED, 1.1) + line(dx - 4, base, dx + 4, base, MUTED, 1.1) + line(dx - 4, topy, dx + 4, topy, MUTED, 1.1)
    b += T(dx + 6, (base + topy) / 2 - 2, '떼어 내는 데', 8.5, MUTED, 'start') + T(dx + 6, (base + topy) / 2 + 10, '필요한 에너지', 8.5, MUTED, 'start')
    if out:
        tip = base - 7 - hf
        kx = x2 + 4
        b += line(kx, topy, kx, tip, ORANGE, 2) + line(kx - 4, tip, kx + 4, tip, ORANGE, 2) + line(kx - 4, topy, kx + 4, topy, ORANGE, 2)
        b += T(kx + 7, (tip + topy) / 2 + 4, '전자의 운동 에너지', 8.5, ORANGE, 'start', 700)
    b += arrow(x1 - 6, base + 28, x1 - 6, base + 16, color, 2, 6) + T(x1 + 2, base + 27, '광자 하나의 에너지', 8.5, color, 'start', 700)
    return b


def fig_photon_model():
    b = ''
    # (가) 붉은빛을 세게
    b += panel(4, 4, 312, 214)
    b += metal_block(12, 150, 150, 50, '금속')
    for k in range(7):
        x = 20 + 20 * k
        b += photon(x - 6, 44 + (k % 3) * 10, x + 26, 146, 17, REDL, 4.2, 1.6)
    for x in (30, 66, 102, 138):
        b += electron(x, 166, 5)
    b += T(88, 28, '광자가 많아도 하나하나의', 9.5, REDL, 'middle', 700) + T(88, 41, '에너지가 작다', 9.5, REDL, 'middle', 700)
    b += _energy_step(196, 0, 44, REDL, False)
    b += T(160, 236, '(가) 붉은빛을 세게 비출 때: 전자가 나오지 못한다', 11, INK, weight=700)
    # (나) 자외선을 약하게
    b += panel(324, 4, 312, 214)
    b += metal_block(332, 150, 150, 50, '금속')
    for x in (360, 430):
        b += photon(x - 30, 50, x, 146, 8, UV, 4.2, 1.6)
    b += flying(372, 132, 16, -40) + flying(442, 132, 16, -40)
    for x in (350, 400, 456):
        b += electron(x, 168, 5)
    b += T(408, 28, '광자 하나가 전자', 9.5, UV, 'middle', 700) + T(408, 41, '하나를 떼어 낸다', 9.5, UV, 'middle', 700)
    b += _energy_step(500, 0, 112, UV, True)
    b += T(480, 236, '(나) 자외선을 약하게 비출 때: 전자가 바로 나온다', 11, INK, weight=700)
    return svg(640, 242, b)



# ── 2. 영상 정보 저장 ─────────────────────────────────────
FILTER = {'R': '#e06060', 'G': '#55b06a', 'B': '#5a7fe0'}


def fig_sensor():
    from units.fig_u3_2 import lens as glens, image_of, up_arrow, RAY as YRAY
    b = ''
    # (가) 디지털카메라
    b += panel(4, 4, 196, 196)
    cy = 104
    b += rect(78, 48, 112, 112, '#eef1f6', '#7d8799', 8, 1.4)
    b += T(134, 42, '카메라', 10, MUTED, weight=700)
    lx, f, a, ho = 92, 30, 72, 30
    bi, hi = image_of(a, f, ho)
    sx = lx + bi
    b += glens(lx, cy, 72)
    for yl in (cy - 30, cy, cy + 30):
        b += line(lx - a, cy - ho, lx, yl, YRAY, 1.3) + line(lx, yl, sx, cy - hi, YRAY, 1.3)
    b += up_arrow(lx - a, cy, ho, INK, 3) + T(lx - a, cy + 16, '물체', 9.5, INK, weight=700)
    b += rect(sx, cy - 40, 6, 80, '#5b6578', INK, 1, 1) + up_arrow(sx - 2, cy, hi, ORANGE, 2.6)
    b += T(lx, cy + 52, '렌즈', 9.5, INK, weight=700) + T(sx + 4, cy + 54, '이미지 센서', 9.5, INK, 'middle', 700)
    b += T(102, 220, '(가) 디지털카메라', 11, INK, weight=700)
    # (나) 화소의 구조
    b += panel(204, 4, 252, 196)
    amounts = (('R', 4), ('G', 6), ('B', 2))
    for k, (c, n) in enumerate(amounts):
        x0 = 212 + 52 * k
        b += line(x0 + 25, 16, x0 + 25, 40, YRAY, 2.2) + arrow(x0 + 25, 30, x0 + 25, 44, YRAY, 2.2, 7)
        b += f'<path d="M{x0 + 3},{62} Q{x0 + 25},{34} {x0 + 47},{62} Z" fill="#e3eef9" stroke="#6f93b8" stroke-width="1"/>'
        b += rect(x0 + 2, 62, 46, 14, FILTER[c], 'none', 0, 0) + T(x0 + 25, 73, c, 10, '#fff', weight=700)
        b += arrow(x0 + 25, 78, x0 + 25, 100, FILTER[c], 2.4, 7)
        b += rect(x0 + 2, 104, 46, 70, '#b9c0cc', '#7d8799', 2, 1)
        for j in range(n):
            ex, ey = x0 + 12 + (j % 3) * 13, 116 + (j // 3) * 13
            b += electron(ex, ey, 5)
    b += T(370, 54, '마이크로렌즈', 9.5, INK, 'start', 700) + T(370, 73, '컬러 필터', 9.5, INK, 'start', 700)
    b += T(370, 124, '광 다이오드', 9.5, INK, 'start', 700)
    b += T(370, 142, '빛을 받으면', 9, MUTED, 'start') + T(370, 155, '전자가 생겨', 9, MUTED, 'start')
    b += T(370, 168, '모인다', 9, MUTED, 'start')
    b += T(330, 220, '(나) 화소의 구조', 11, INK, weight=700)
    # (다) 컬러 필터 배열
    b += panel(460, 4, 176, 196)
    pat = ('GRGR', 'BGBG', 'GRGR', 'BGBG')
    s0, x0, y0 = 30, 489, 36
    for r_, row in enumerate(pat):
        for c_, ch in enumerate(row):
            b += rect(x0 + c_ * s0, y0 + r_ * s0, s0 - 2, s0 - 2, FILTER[ch], 'none', 2, 0)
            b += T(x0 + c_ * s0 + 14, y0 + r_ * s0 + 19, ch, 11, '#fff', weight=700)
    b += T(548, 176, '초록 필터가 두 배 많다', 9.5, MUTED)
    b += T(548, 220, '(다) 컬러 필터 배열', 11, INK, weight=700)
    return svg(640, 226, b)


def _grid_pixels(x0, y0, n_c, n_r, s, amounts, cmos=False):
    b = ''
    for r_ in range(n_r):
        for c_ in range(n_c):
            x, y = x0 + c_ * s, y0 + r_ * s
            b += rect(x, y, s - 3, s - 3, '#e9edf3', '#9aa7c2', 2, 1)
            n = amounts[r_][c_]
            for j in range(n):
                b += circle(x + 7 + (j % 3) * 8, y + 8 + (j // 3) * 8, 3, NEG_FILL, BEAM, 0.9)
            if cmos:
                tx, ty = x + s - 13, y + s - 13
                b += poly([(tx, ty - 5), (tx, ty + 5), (tx + 8, ty)], ORANGE)
    return b


def fig_readout():
    amounts = ((1, 3, 5, 2), (4, 6, 3, 1), (2, 5, 6, 4))
    b = ''
    # (가) CCD
    b += panel(4, 4, 312, 196)
    x0, y0, s = 30, 22, 40
    b += _grid_pixels(x0, y0, 4, 3, s, amounts)
    for c_ in range(4):
        b += arrow(x0 + c_ * s + 31, y0 + 12, x0 + c_ * s + 31, y0 + 3 * s - 6, BEAM, 1.4, 6)
    ry = y0 + 3 * s + 4
    b += rect(x0, ry, 4 * s - 3, 18, '#d6deea', '#7d8799', 2, 1)
    b += arrow(x0 + 8, ry + 9, x0 + 4 * s + 12, ry + 9, BEAM, 1.6, 7)
    ax = x0 + 4 * s + 16
    b += poly([(ax, ry - 4), (ax, ry + 22), (ax + 22, ry + 9)], ORANGE) + T(ax + 11, ry + 38, '증폭기', 9, MUTED)
    b += arrow(ax + 24, ry + 9, ax + 64, ry + 9, INK, 1.4, 7) + T(ax + 44, ry - 2, '전기 신호', 9, INK, weight=700)
    b += T(226, 40, '각 화소에 모인 전자를', 9.5, MUTED, 'start') + T(226, 54, '양동이를 넘기듯 한 칸씩', 9.5, MUTED, 'start')
    b += T(226, 68, '옮겨 한곳에서 읽는다', 9.5, MUTED, 'start')
    b += T(160, 220, '(가) CCD', 11, INK, weight=700)
    # (나) CMOS
    b += panel(324, 4, 312, 196)
    x0 = 350
    b += _grid_pixels(x0, y0, 4, 3, s, amounts, cmos=True)
    for r_ in range(3):
        b += line(x0 - 8, y0 + r_ * s + 18, x0 + 4 * s, y0 + r_ * s + 18, '#9aa7c2', 0.8, '2 2')
    for c_ in range(4):
        b += line(x0 + c_ * s + 18, y0 + 3 * s - 3, x0 + c_ * s + 18, y0 + 3 * s + 14, INK, 1.2)
    b += rect(x0, y0 + 3 * s + 14, 4 * s - 3, 16, '#fde3c8', ORANGE, 2, 1) + T(x0 + 2 * s, y0 + 3 * s + 26, '읽는 회로', 9, INK, weight=700)
    b += T(546, 40, '화소마다 붙은', 9.5, MUTED, 'start') + T(546, 54, '증폭기(주황)로', 9.5, MUTED, 'start')
    b += T(546, 68, '바로 읽는다', 9.5, MUTED, 'start')
    b += T(480, 220, '(나) CMOS', 11, INK, weight=700)
    return svg(640, 226, b)


def _shade(x, y, cx, cy, R):
    """(가)의 방사형 그러데이션(초점이 왼쪽 위)과 같은 규칙으로 계산한 밝기(0~255)."""
    if math.hypot(x - cx, y - cy) > R:
        return 40
    fx, fy = cx - 0.35 * R, cy - 0.35 * R
    dx, dy = x - fx, y - fy
    if abs(dx) + abs(dy) < 1e-9:
        return 250
    # F + s(P - F)가 원 위에 오는 s(> 0)를 구하면 그러데이션 위치는 1/s
    ax_, bx_ = dx * dx + dy * dy, 2 * (dx * (fx - cx) + dy * (fy - cy))
    cx_ = (fx - cx) ** 2 + (fy - cy) ** 2 - R * R
    s_ = (-bx_ + math.sqrt(bx_ * bx_ - 4 * ax_ * cx_)) / (2 * ax_)
    t = min(1.0, 1 / s_)
    return int(round(250 + (70 - 250) * t))


def fig_pixels():
    b = ''
    R, size = 50, 144
    # (가) 장면
    b += panel(4, 4, 200, 196)
    x0, y0 = 32, 18
    cx, cy = x0 + size / 2, y0 + size / 2
    gid = _clip_id()
    b += (f'<defs><radialGradient id="{gid}" cx="{cx}" cy="{cy}" r="{R}" fx="{cx - 0.35 * R}" fy="{cy - 0.35 * R}" '
          f'gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="rgb(250,250,250)"/>'
          f'<stop offset="1" stop-color="rgb(70,70,70)"/></radialGradient></defs>')
    b += rect(x0, y0, size, size, 'rgb(40,40,40)', 'none', 0, 0)
    b += circle(cx, cy, R, f'url(#{gid})', 'none', 0)
    b += T(104, 220, '(가) 찍으려는 장면', 11, INK, weight=700)
    # (나) 8×8 화소
    b += panel(220, 4, 200, 196)
    x1, n = 248, 8
    c = size / n
    vals = []
    for r_ in range(n):
        row = []
        for c_ in range(n):
            v = _shade(x0 + (c_ + 0.5) * c, y0 + (r_ + 0.5) * c, cx, cy, R)
            row.append(v)
            b += f'<rect x="{x1 + c_ * c:.1f}" y="{y0 + r_ * c:.1f}" width="{c + 0.3:.1f}" height="{c + 0.3:.1f}" fill="rgb({v},{v},{v})"/>'
        vals.append(row)
    for k in range(n + 1):
        b += line(x1 + k * c, y0, x1 + k * c, y0 + size, '#666', 0.4) + line(x1, y0 + k * c, x1 + size, y0 + k * c, '#666', 0.4)
    br, bc = 1, 1
    b += rect(x1 + bc * c, y0 + br * c, 3 * c, 3 * c, 'none', RED, 0, 2)
    b += arrow(208, 90, 238, 90, MUTED, 1.8, 8)
    b += T(320, 220, '(나) 화소로 나눈 모습', 11, INK, weight=700)
    # (다) 숫자
    b += panel(436, 4, 200, 196)
    x2, s2 = 466, 48
    for r_ in range(3):
        for c_ in range(3):
            v = vals[br + r_][bc + c_]
            b += rect(x2 + c_ * s2, y0 + 8 + r_ * s2, s2, s2, f'rgb({v},{v},{v})', RED, 0, 1)
            b += T(x2 + c_ * s2 + s2 / 2, y0 + 8 + r_ * s2 + s2 / 2 + 5, str(v), 12, '#fff' if v < 150 else INK, weight=700)
    b += arrow(424, 90, 454, 90, MUTED, 1.8, 8)
    b += T(536, 182, '0 = 검정, 255 = 흰색', 9.5, MUTED)
    b += T(536, 220, '(다) 밝기를 숫자로 바꿔 저장', 11, INK, weight=700)
    return svg(640, 226, b)



# ── 3. 물질의 파동성 ─────────────────────────────────────
def _rings(x, y, w, h, radii, color, cid, spot=10, width=3.2):
    """회절 무늬(동심원 고리) 사진처럼 그리기."""
    cx, cy = x + w / 2, y + h / 2
    b = rect(x, y, w, h, SCREEN_BG, 'none', 2, 0)
    body = ''
    for k, r in enumerate(radii):
        op = max(0.35, 0.95 - 0.12 * k)
        body += circle(cx, cy, r, 'none', color, width + 3, None).replace('stroke-width', f'stroke-opacity="{op * 0.25:.2f}" stroke-width')
        body += circle(cx, cy, r, 'none', color, width * 0.55, None).replace('stroke-width', f'stroke-opacity="{op:.2f}" stroke-width')
    body += circle(cx, cy, spot, color, 'none', 0)
    body += circle(cx, cy, spot * 1.8, color, 'none', 0).replace('fill=', 'fill-opacity="0.25" fill=')
    return b + (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'
                f'<g clip-path="url(#{cid})">{body}</g>')


def fig_diffraction():
    b = ''
    # (가) 데이비슨·거머 실험: 전자선이 결정에 수직으로 들어가고, 튀어나온 전자의 각을 잰다
    b += panel(4, 4, 300, 206)
    hx, hy = 112, 168
    b += rect(hx - 14, 16, 28, 24, '#4a5163', INK, 4, 1.2) + T(hx - 20, 32, '전자총', 9.5, INK, 'end', 700)
    for i in range(-5, 6):
        for j in range(0, 3):
            b += circle(hx + i * 9, hy + 5 + j * 8, 2.6, '#7d8799', 'none', 0)
    b += T(hx, hy + 38, '니켈 결정', 9.5, INK, weight=700)
    b += line(hx, 40, hx, hy - 2, BEAM, 2.4) + arrow(hx, 70, hx, 92, BEAM, 2.4, 8)
    for yy in (56, 112, 140):
        b += circle(hx, yy, 3, NEG_FILL, BEAM, 1)
    # 검출기가 움직이는 길
    R = 118
    arc = [(hx + R * math.sin(math.radians(a)), hy - R * math.cos(math.radians(a))) for a in range(8, 86, 2)]
    b += path(arc, '#9aa7c2', 1.1).replace('stroke-width', 'stroke-dasharray="4 3" stroke-width')
    # 튀어나온 전자: 50°에서 가장 많다
    for ang, L, w in ((25, 54, 1.2), (50, 98, 2.6), (72, 54, 1.2)):
        a = math.radians(ang)
        b += arrow(hx, hy, hx + L * math.sin(a), hy - L * math.cos(a), BEAM, w, 7)
    a = math.radians(50)
    dx_, dy_ = hx + R * math.sin(a), hy - R * math.cos(a)
    b += (f'<g transform="rotate(50 {dx_:.1f} {dy_:.1f})">' + rect(dx_ - 12, dy_ - 9, 24, 18, '#5b6578', INK, 3, 1) + '</g>')
    b += T(dx_ + 18, dy_ - 14, '검출기', 9.5, INK, 'start', 700)
    # 각 표시(들어간 전자선과 튀어나온 전자 사이)
    r_ = 34
    b += (f'<path d="M{hx},{hy - r_} A{r_},{r_} 0 0 1 {hx + r_ * math.sin(a):.1f},{hy - r_ * math.cos(a):.1f}" '
          f'fill="none" stroke="{PURPLE}" stroke-width="1.4"/>')
    b += T(hx + 46 * math.sin(math.radians(22)), hy - 46 * math.cos(math.radians(22)) + 4, '50°', 10, PURPLE, weight=700)
    b += T(232, 182, '50°에서 튀어나오는', 9.5, MUTED) + T(232, 196, '전자가 가장 많다', 9.5, MUTED)
    b += T(154, 228, '(가) 데이비슨·거머 실험', 11, INK, weight=700)
    # (나), (다) 회절 무늬
    b += panel(310, 4, 160, 206) + _rings(322, 22, 136, 166, (24, 36, 52, 63, 78), '#9ec5ff', _clip_id())
    b += T(390, 228, '(나) X선의 회절 무늬', 11, INK, weight=700)
    b += panel(476, 4, 160, 206) + _rings(488, 22, 136, 166, (23, 35, 50, 61, 76), '#b8f0a0', _clip_id())
    b += T(556, 228, '(다) 전자선의 회절 무늬', 11, INK, weight=700)
    return svg(640, 234, b)


def _slit_dots(x, y, w, h, n, seed, period=13.0, sigma=0.34):
    """전자 하나하나가 스크린에 남긴 점. 간섭무늬 확률 분포를 따른다."""
    rnd = random.Random(seed)
    cx = x + w / 2
    d = ''
    k = 0
    while k < n:
        u = rnd.uniform(-w / 2, w / 2)
        p = math.cos(math.pi * u / period) ** 2 * math.exp(-(u / (sigma * w)) ** 2)
        if rnd.random() < p:
            px, py = cx + u, y + rnd.uniform(2, h - 2)
            d += f'M{px:.1f},{py:.1f}h1.3v1.3h-1.3z'
            k += 1
    return rect(x, y, w, h, SCREEN_BG, 'none', 2, 0) + f'<path d="{d}" fill="#d9f2ff"/>'


def fig_electron_slit():
    b = ''
    # (가) 장치
    b += panel(4, 4, 140, 186)
    b += rect(14, 84, 30, 22, '#4a5163', INK, 3, 1) + T(29, 122, '전자총', 9, MUTED, weight=700)
    b += rect(76, 30, 6, 52, INK, 'none', 0, 0) + rect(76, 90, 6, 10, INK, 'none', 0, 0) + rect(76, 108, 6, 52, INK, 'none', 0, 0)
    b += T(79, 24, '이중 슬릿', 9, MUTED, weight=700)
    b += rect(122, 30, 8, 130, SCREEN_BG, 'none', 1, 0) + T(126, 176, '스크린', 9, MUTED, weight=700)
    for t in (0.3, 0.7):
        b += circle(44 + 32 * t, 95, 2.6, NEG_FILL, BEAM, 0.9)
    b += arrow(46, 95, 72, 95, BEAM, 1.6, 6)
    for yy in (60, 80, 110, 130):
        b += line(82, 95 + (yy - 95) * 0.15, 120, yy, BEAM, 0.8, '3 2')
    b += T(74, 206, '(가) 장치', 11, INK, weight=700)
    # (나)~(마) 점이 쌓이는 모습
    counts = (10, 100, 1500, 7000)
    names = ('(나)', '(다)', '(라)', '(마)')
    for k, (n, nm) in enumerate(zip(counts, names)):
        ox = 150 + 122 * k
        b += panel(ox, 4, 118, 186)
        b += _slit_dots(ox + 8, 14, 102, 150, n, 7 + k)
        b += T(ox + 59, 180, f'전자 {n:,}개', 10, INK, weight=700)
        b += T(ox + 59, 206, nm, 11, INK, weight=700)
    return svg(640, 212, b)


# ── 4. 전자 현미경 ───────────────────────────────────────
def _blob(cx, cy, r, gid):
    return (f'<defs><radialGradient id="{gid}"><stop offset="0" stop-color="#fff" stop-opacity="1"/>'
            f'<stop offset="0.45" stop-color="#fff" stop-opacity="0.65"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>'
            f'</radialGradient></defs><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{gid})"/>')


def _profile(x, y, w, h, d, s):
    """두 점의 밝기 분포(가우스 두 개의 합)."""
    pts = []
    for i in range(0, int(w) + 1, 2):
        u = i - w / 2
        v = math.exp(-((u - d) / s) ** 2) + math.exp(-((u + d) / s) ** 2)
        pts.append((x + i, y + h - min(1.3, v) / 1.3 * h))
    return path(pts, ORANGE, 2.2)


def fig_resolution():
    b = ''
    for k, (r, s, cap) in enumerate(((34, 22, '(가) 파장이 길 때: 하나로 보인다'), (13, 8, '(나) 파장이 짧을 때: 둘로 구별된다'))):
        ox = 4 + 320 * k
        b += panel(ox, 4, 312, 196)
        x0 = ox + 26
        b += rect(x0, 16, 120, 120, SCREEN_BG, 'none', 2, 0)
        for sgn in (-1, 1):
            b += _blob(x0 + 60 + sgn * 15, 76, r, _clip_id())
        px = ox + 166
        b += line(px, 120, px + 124, 120, INK, 1.1) + T(px + 62, 136, '위치', 9.5, MUTED)
        b += T(px, 30, '밝기', 9.5, MUTED, 'start')
        b += _profile(px + 2, 40, 120, 78, 15, s)
        b += T(ox + 86, 156, '가까이 있는 두 점의 상', 9.5, MUTED) + T(ox + 228, 156, '밝기 분포', 9.5, MUTED)
        b += T(ox + 156, 220, cap, 11, INK, weight=700)
    return svg(640, 226, b)


def _column(ox, title, kind):
    """현미경 한 대의 구조(위에서 아래로)."""
    cx = ox + 70
    b = panel(ox, 4, 204, 286)
    if kind == 'light':
        b += lamp(cx - 22, 18, RAY_Y, '', 44, 22) + T(cx + 30, 34, '광원', 9.5, INK, 'start', 700)
        beam = RAY_Y
    else:
        b += rect(cx - 18, 16, 36, 26, '#4a5163', INK, 4, 1.2) + T(cx + 26, 34, '전자총', 9.5, INK, 'start', 700)
        beam = BEAM
        b += rect(ox + 12, 48, 180, 226, 'none', '#9aa7c2', 6, 1).replace('stroke-width', 'stroke-dasharray="4 3" stroke-width')
        b += T(ox + 186, 64, '진공', 9, MUTED, 'end', 700)
    if kind in ('light', 'tem'):
        ys = (78, 132, 186, 226)
        # 광선/전자선
        pts_l = [(cx - 6, 44), (cx - 16, ys[0]), (cx - 3, ys[1] - 2), (cx - 18, ys[2]), (cx + 14, ys[3]), (cx - 30, 262)]
        pts_r = [(cx + 6, 44), (cx + 16, ys[0]), (cx + 3, ys[1] - 2), (cx + 18, ys[2]), (cx - 14, ys[3]), (cx + 30, 262)]
        b += path(pts_l, beam, 1.4) + path(pts_r, beam, 1.4)
        lab = (('집광 렌즈', '대물렌즈', '투사 렌즈') if kind == 'tem' else ('집광 렌즈', '대물렌즈', '접안렌즈'))
        for y_, name in zip((ys[0], ys[2], ys[3]), lab):
            b += (mag_lens(cx, y_, 8, 22, 14, name) if kind != 'light' else glass_lens(cx, y_, 52, 10, name))
        b += rect(cx - 26, ys[1] - 3, 52, 5, '#e8c9a0', '#8b7653', 1, 1) + T(cx + 32, ys[1] + 4, '시료' + ('(아주 얇게)' if kind == 'tem' else ''), 9.5, INK, 'start', 700)
        if kind == 'tem':
            b += rect(cx - 44, 262, 88, 8, GLOW, '#5a8f45', 1, 1) + T(cx + 50, 266, '형광 스크린', 9.5, INK, 'start', 700)
        else:
            b += f'<ellipse cx="{cx}" cy="270" rx="16" ry="8" fill="#fff" stroke="{INK}" stroke-width="1.2"/>' + circle(cx, 270, 3.5, INK, 'none', 0)
            b += T(cx + 24, 274, '눈', 9.5, INK, 'start', 700)
    else:   # sem: 가늘게 모은 전자선으로 두꺼운 시료의 표면을 훑는다
        b += path([(cx - 6, 44), (cx - 14, 80), (cx - 4, 112), (cx - 8, 150)], beam, 1.4)
        b += path([(cx + 6, 44), (cx + 14, 80), (cx + 4, 112), (cx + 8, 150)], beam, 1.4)
        b += mag_lens(cx, 80, 8, 22, 14, '집광 렌즈') + mag_lens(cx, 150, 8, 22, 14, '대물렌즈')
        b += rect(cx - 12, 108, 24, 12, '#e7eaf0', MUTED, 2, 1) + T(cx + 32, 112, '주사 코일', 9.5, INK, 'start', 700)
        b += T(cx + 32, 125, '(전자선을 움직임)', 8.5, MUTED, 'start')

        def surf(x):
            return 230 - 14 * math.exp(-((x - cx + 20) / 12) ** 2) - 22 * math.exp(-((x - cx - 16) / 13) ** 2)
        xs = [cx - 44 + 2 * i for i in range(47)]
        top = ' '.join(f'L{x},{surf(x):.1f}' for x in xs)
        b += (f'<path d="M{cx - 44},250 {top} L{cx + 48},250 Z" fill="#e8c9a0" stroke="#8b7653" '
              f'stroke-width="1.1"/>')
        for xs_ in (cx - 30, cx - 8):      # 조금 전 순간의 전자선(흐리게)
            b += line(cx, 157, xs_, surf(xs_), beam, 1.1, '3 2').replace('stroke=', 'stroke-opacity="0.55" stroke=')
        sx, sy = cx + 16, surf(cx + 16)
        b += poly([(cx - 7, 157), (cx + 7, 157), (sx, sy)], '#c9d6f2', beam, 1.2)
        b += circle(sx, sy, 2.4, GREEN, 'none', 0)
        b += arrow(cx - 30, 176, cx + 28, 176, PURPLE, 1.4, 6)
        b += T(cx - 34, 180, '훑기', 9, PURPLE, 'end', 700)
        b += T(cx + 2, 266, '두꺼운 시료', 9.5, INK, weight=700)
        b += rect(ox + 160, 186, 28, 18, '#5b6578', INK, 3, 1) + T(ox + 174, 222, '검출기', 9.5, INK, weight=700)
        for k in range(3):
            b += arrow(sx + 4 + k * 2, sy - 4 - k * 3, ox + 158, 192 + k * 5, GREEN, 1.1, 5)
        b += T(ox + 102, 284, '표면에서 튀어나온 전자를 검출', 9.5, MUTED)
    b += T(ox + 102, 308, title, 11, INK, weight=700)
    return b


RAY_Y = '#e0a526'


def fig_microscopes():
    b = _column(4, '(가) 광학 현미경', 'light')
    b += _column(216, '(나) 투과 전자 현미경(TEM)', 'tem')
    b += _column(428, '(다) 주사 전자 현미경(SEM)', 'sem')
    return svg(640, 316, b)


# ── 예제·문제 그림 ───────────────────────────────────────
MONO = '#f3d36b'                    # 색을 밝히지 않은 단색광 다발


def _down_lamp(cx, y, label):
    b = rect(cx - 22, y, 44, 20, '#4a5163', INK, 4, 1.2)
    b += f'<ellipse cx="{cx}" cy="{y + 20}" rx="16" ry="4" fill="{MONO}" stroke="#b38f1d" stroke-width="0.8"/>'
    b += T(cx + 27, y + 15, label, 9.5, INK, 'start', 700)
    return b


def fig_ex_photo():
    """예제: 같은 금속판에 단색광 A, B를 비춘 결과(B가 더 세다)."""
    b = ''
    for k, (name, strong) in enumerate((('A', False), ('B', True))):
        ox = 4 + 146 * k
        cx = ox + 62
        b += panel(ox, 4, 138, 128)
        b += _down_lamp(cx, 14, f'단색광 {name}')
        op = 0.75 if strong else 0.38
        b += (f'<polygon points="{cx - 16},{36} {cx + 16},{36} {cx + 40},{98} {cx - 40},{98}" '
              f'fill="{MONO}" opacity="{op}"/>')
        b += metal_block(ox + 10, 98, 118, 18)
        for x in (cx - 30, cx - 10, cx + 10, cx + 30):
            b += electron(x, 107, 4.2)
        if not strong:
            b += flying(cx - 30, 90, -20, -26) + flying(cx + 30, 90, 20, -26)
        b += T(ox + 69, 150, f'({"가나"[k]}) {name}를 비출 때', 10.5, INK, weight=700)
    return svg(292, 156, b)


def fig_ex_pixels():
    """예제: 같은 시간 동안 화소 A, B, C에 쌓인 전자."""
    b = ''
    for k, (name, n) in enumerate((('A', 2), ('B', 7), ('C', 4))):
        x0 = 10 + 80 * k
        b += arrow(x0 + 32, 6, x0 + 32, 30, MONO.replace('f3d36b', 'd9b23a'), 2.4, 8)
        b += rect(x0 + 4, 34, 56, 70, '#b9c0cc', '#7d8799', 2, 1)
        for j in range(n):
            b += electron(x0 + 15 + (j % 3) * 17, 48 + (j // 3) * 17, 5.5)
        b += T(x0 + 32, 124, name, 12, INK, weight=700)
    return svg(254, 132, b)


def fig_q_kgraph():
    """문제: 금속 A, B에서 튀어나온 광전자의 최대 운동 에너지와 빛의 진동수."""
    b = ''
    ox, oy, u = 40, 158, 48
    b += axes(ox, oy, 210, 136, '진동수', '광전자의 최대 운동 에너지', 10)
    slope = 34
    for f0, name, col in ((1, 'A', BLUE), (2, 'B', RED)):
        x1 = ox + f0 * u
        b += path([(x1, oy), (ox + 4.2 * u, oy - slope * (4.2 - f0))], col, 2.4)
        b += T(ox + 4.2 * u + 6, oy - slope * (4.2 - f0) + 4, name, 12, col, 'start', 700)
    for k, lab in ((1, sb('f', '0')), (2, '2' + sb('f', '0')), (3, '3' + sb('f', '0'))):
        x = ox + k * u
        b += line(x, oy - 4, x, oy + 4, INK, 1.2) + T(x, oy + 18, lab, 11, INK, weight=700)
    return svg(276, 184, b)


def fig_q_rings():
    """문제: 속력이 다른 전자선을 같은 금속박에 통과시켰을 때 생긴 회절 무늬."""
    b = ''
    for k, sc in enumerate((1.0, 0.62)):
        ox = 4 + 146 * k
        b += panel(ox, 4, 138, 140)
        b += _rings(ox + 9, 13, 120, 122, tuple(r * sc for r in (16, 26, 38, 47, 58)), '#b8f0a0', _clip_id(),
                    spot=7, width=2.6)
        b += T(ox + 69, 162, f'({"가나"[k]})', 11, INK, weight=700)
    return svg(292, 168, b)
