"""Ⅰ-6 열효율과 영구기관: 그림

색 약속: 열의 이동 = 굵은 주황색 화살표, 일 = 굵은 보라색 화살표, 변위·회전 = 보라
열기관 그림에서 화살표의 굵기는 에너지의 양에 비례한다.
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u1_5 import (COLD, DARK, FLOW, FLOW_LINE, FLOW_TEXT, HOT, PART, STEAM, WATER,
                            flame, molecule, waves)

WORK, WORK_LINE, WORK_TEXT = '#cdb8ee', PURPLE, '#5a3591'
COLD_TEXT = '#2b4f86'


# ── 공용 도구 ─────────────────────────────────────────────
def block_arrow(x1, y1, x2, y2, w, fill, stroke):
    """굵기 w인 띠 화살표. 화살촉은 띠보다 조금 넓다."""
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    px, py = -uy, ux
    head = max(9.0, w * 0.6)
    bw, hw = w / 2, max(w * 0.75, w / 2 + 5)
    bx, by = x2 - ux * head, y2 - uy * head
    pts = [(x1 + px * bw, y1 + py * bw), (bx + px * bw, by + py * bw), (bx + px * hw, by + py * hw), (x2, y2),
           (bx - px * hw, by - py * hw), (bx - px * bw, by - py * bw), (x1 - px * bw, y1 - py * bw)]
    return poly(pts, fill, stroke, 1.2)


def heat_flow(x1, y1, x2, y2, w):
    return block_arrow(x1, y1, x2, y2, w, FLOW, FLOW_LINE)


def work_flow(x1, y1, x2, y2, w):
    return block_arrow(x1, y1, x2, y2, w, WORK, WORK_LINE)


def reservoir(cx, y, hot, title, sub):
    fill, stroke, tc = (HOT, FLOW_LINE, FLOW_TEXT) if hot else (COLD, BLUE, COLD_TEXT)
    return (rect(cx - 80, y, 160, 36, fill, stroke, 6, 1.4)
            + T(cx, y + 16, title, 12, tc, weight=700) + T(cx, y + 30, sub, 10, MUTED))


def engine(cx, top, q1, w, q2, scale, labels, name='열기관', wlen=72):
    """열기관 에너지 흐름: 고열원 → 열기관 → 저열원, 일은 오른쪽으로. 높이 244."""
    r = 28
    ey = top + 36 + 58 + r
    b = reservoir(cx, top, True, '고열원', '온도가 높은 곳')
    b += heat_flow(cx, top + 36, cx, ey - r, q1 * scale)
    b += heat_flow(cx, ey + r, cx, ey + r + 58, q2 * scale)
    b += work_flow(cx + r, ey, cx + r + wlen, ey, w * scale)
    b += circle(cx, ey, r, '#e9edf3', INK, 1.5) + T(cx, ey + 4, name, 11, INK, weight=700)
    b += reservoir(cx, ey + r + 58, False, '저열원', '온도가 낮은 곳')
    b += T(cx + max(q1 * scale * 0.75, q1 * scale / 2 + 5) + 8, top + 36 + 26, labels[0], 11.5, FLOW_TEXT, 'start', 700)
    b += T(cx + r + wlen + 6, ey + 4, labels[1], 11.5, WORK_TEXT, 'start', 700)
    b += T(cx + max(q2 * scale * 0.75, q2 * scale / 2 + 5) + 8, ey + r + 26, labels[2], 11.5, FLOW_TEXT, 'start', 700)
    return b


def beaker(x, y, w, h, fill, level=0.75):
    """비커: (x, y) 왼쪽 위, 물 높이는 level"""
    wy = y + h * (1 - level)
    return (rect(x + 1, wy, w - 2, y + h - wy - 1, fill, 'none', 0, 0)
            + f'<path d="M{x},{y} L{x},{y + h} L{x + w},{y + h} L{x + w},{y}" fill="none" stroke="{INK}" stroke-width="1.4"/>')


# ── 개념 지도 ─────────────────────────────────────────────
def concept_map():
    def node(x, y, title, sub, color):
        return (rect(x, y, 152, 58, '#fff', color, 9, 2)
                + T(x + 76, y + 25, title, 12.5, color, weight=700) + T(x + 76, y + 45, sub, 10.5, MUTED))
    b = node(16, 67, '① 열기관', '열 → 일 + 내보내는 열', FLOW_LINE)
    b += node(244, 18, '② 열효율', '받은 열 중 일로 바뀐 비율', WORK_LINE)
    b += node(244, 116, '③ 자연 현상의 방향', '열은 저절로 고온 → 저온', BLUE)
    b += node(472, 67, '④ 영구기관', '만들 수 없다', INK)
    b += arrow(170, 86, 242, 52, MUTED, 1.8, 9) + arrow(170, 106, 242, 140, MUTED, 1.8, 9)
    b += arrow(398, 47, 470, 86, MUTED, 1.8, 9) + arrow(398, 145, 470, 106, MUTED, 1.8, 9)
    return svg(640, 192, b)


# ── 1. 열기관 ─────────────────────────────────────────────
def _cylinder(ox, py, gas, mol_len, weight_on_piston=True, weight_on_shelf=False):
    b = rect(ox + 60, py + 12, 80, 190 - py - 12, gas, 'none', 0, 0)
    mols = [(76, 0.35, 30), (104, 0.55, 150), (124, 0.3, 250), (86, 0.8, 300), (118, 0.85, 40)]
    for mx, f, a in mols:
        b += molecule(ox + mx, py + 12 + (190 - py - 12) * f, a, mol_len, 5)
    b += rect(ox + 54, 56, 6, 140, '#c9ced8', INK, 0, 1) + rect(ox + 140, 56, 6, 140, '#c9ced8', INK, 0, 1)
    b += rect(ox + 54, 190, 92, 6, '#c9ced8', INK, 0, 1)
    b += rect(ox + 60, py, 80, 12, '#9aa7c2', INK, 1, 1.2)
    b += line(ox + 100, py, ox + 100, py - 24, INK, 4) + rect(ox + 80, py - 28, 40, 4, INK, INK, 0, 0)
    if weight_on_piston:
        b += rect(ox + 84, py - 50, 32, 22, WOOD, INK, 2, 1.2) + T(ox + 100, py - 35, '추', 11, INK, weight=700)
    # 선반 (피스톤이 가장 높이 올라갔을 때의 받침대 높이)
    b += rect(ox + 146, 66, 46, 4, '#8a6d4b', INK, 0, 1) + line(ox + 146, 88, ox + 168, 70, '#8a6d4b', 2)
    if weight_on_shelf:
        b += rect(ox + 154, 44, 32, 22, WOOD, INK, 2, 1.2) + T(ox + 170, 59, '추', 11, INK, weight=700)
    return b


def fig_piston():
    b = _cylinder(0, 130, '#eef2f8', 9)
    b += T(100, 246, '(가) 처음 상태', 11.5, INK, weight=700) + T(100, 262, '피스톤 위에 추가 있다', 10.5, MUTED)
    ox = 214
    b += line(ox + 60, 130, ox + 140, 130, GRAY, 1, '4 3') + _cylinder(ox, 94, '#fde7dc', 16)
    b += arrow(ox + 36, 132, ox + 36, 96, PURPLE, 2.2, 9)
    b += flame(ox + 100, 234, 30, 14) + T(ox + 120, 226, '열을 받는다', 10.5, FLOW_TEXT, 'start', 700)
    b += T(ox + 100, 246, '(나) 열을 받아 팽창', 11.5, INK, weight=700) + T(ox + 100, 262, '추를 들어 올린다 (일)', 10.5, MUTED)
    ox = 428
    b += _cylinder(ox, 130, '#e3edfb', 5, weight_on_piston=False, weight_on_shelf=True)
    b += rect(ox + 60, 200, 80, 22, COLD, BLUE, 3, 1.2) + T(ox + 100, 215, '찬물', 10.5, COLD_TEXT, weight=700)
    b += T(ox + 54, 215, '열을 내보낸다', 10.5, FLOW_TEXT, 'end', 700)
    b += T(ox + 100, 246, '(다) 열을 내보내며 수축', 11.5, INK, weight=700) + T(ox + 100, 262, '들어 올린 추는 선반에 남는다', 10.5, MUTED)
    return svg(640, 234, f'<g transform="translate(0,-36)">{b}</g>')


def fig_engine_flow():
    lab = (sb('Q', '1') + ' 받은 열', I('W') + ' 한 일', sb('Q', '2') + ' 내보낸 열')
    b = engine(130, 8, 100, 35, 65, 0.42, lab)
    b += rect(330, 104, 150, 52, '#fff', MUTED, 6, 1.2)
    b += T(405, 126, sb('Q', '1') + ' = ' + I('W') + ' + ' + sb('Q', '2'), 15, INK, weight=700)
    b += T(405, 146, '(에너지 보존)', 10.5, MUTED)
    return svg(500, 256, b)


# ── 2. 열효율 ─────────────────────────────────────────────
def fig_eff_compare():
    b = T(110, 14, '(가) 열효율 20 %', 12, INK, weight=700) + engine(110, 24, 100, 20, 80, 0.42, ('100 J', '20 J', '80 J'))
    b += T(420, 14, '(나) 열효율 40 %', 12, INK, weight=700) + engine(420, 24, 100, 40, 60, 0.42, ('100 J', '40 J', '60 J'))
    return svg(620, 272, b)


# ── 3. 자연 현상의 방향 ────────────────────────────────────
def _both_ways(ox):
    """가운데의 두 화살표: 위 = 저절로 일어난다, 아래 = 저절로 일어나지 않는다"""
    b = arrow(ox + 90, 64, ox + 124, 64, GREEN, 2.4, 9) + T(ox + 107, 52, '저절로 ○', 10, GREEN, weight=700)
    b += arrow(ox + 124, 100, ox + 90, 100, GRAY, 2.4, 9) + T(ox + 107, 118, '저절로 ✗', 10, RED, weight=700)
    return b


def fig_direction():
    b = ''
    # (가) 섞이는 물
    b += beaker(10, 56, 32, 44, '#f8c6b4') + beaker(48, 56, 32, 44, '#cfe0f8')
    b += T(26, 116, '뜨거운', 10, MUTED) + T(64, 116, '차가운', 10, MUTED)
    b += _both_ways(0)
    b += beaker(138, 50, 58, 50, '#ecd9e6') + T(167, 116, '미지근한 물', 10, MUTED)
    b += T(105, 156, '(가) 뜨거운 물과 찬물 섞기', 11.5, INK, weight=700)
    # (나) 마찰로 멈추는 상자
    ox = 218
    b += line(ox + 6, 100, ox + 84, 100, INK, 1.6) + rect(ox + 16, 76, 30, 24, WOOD) + arrow(ox + 50, 70, ox + 80, 70, BLUE, 2.2, 8)
    b += T(ox + 45, 116, '운동 에너지', 10, MUTED)
    b += _both_ways(ox)
    b += line(ox + 132, 100, ox + 206, 100, INK, 1.6) + rect(ox + 160, 76, 30, 24, WOOD) + waves(ox + 146, 98, 2, 8)
    b += T(ox + 170, 116, '열', 10, MUTED)
    b += T(ox + 105, 156, '(나) 마찰로 멈추는 상자', 11.5, INK, weight=700)
    # (다) 퍼지는 잉크
    ox = 436
    b += beaker(ox + 14, 50, 58, 50, '#dbe8fa') + circle(ox + 43, 76, 5, '#3b3f8f', 'none', 0)
    b += T(ox + 43, 116, '잉크 한 방울', 10, MUTED)
    b += _both_ways(ox)
    b += beaker(ox + 140, 50, 58, 50, '#b9bde6') + T(ox + 169, 116, '고르게 퍼짐', 10, MUTED)
    b += T(ox + 105, 156, '(다) 물에 떨어뜨린 잉크', 11.5, INK, weight=700)
    return svg(650, 128, f'<g transform="translate(0,-38)">{b}</g>')


def fig_fridge():
    cx, top, r = 230, 8, 28
    ey = top + 36 + 58 + r
    s = 0.42
    b = reservoir(cx, top, True, '부엌 공기', '온도가 높은 곳')
    b += heat_flow(cx, ey - r, cx, top + 36, 85 * s)
    b += heat_flow(cx, ey + r + 58, cx, ey + r, 60 * s)
    b += work_flow(cx - r - 72, ey, cx - r, ey, 25 * s)
    b += circle(cx, ey, r, '#e9edf3', INK, 1.5) + T(cx, ey + 4, '냉장고', 11, INK, weight=700)
    b += reservoir(cx, ey + r + 58, False, '냉장고 안', '온도가 낮은 곳')
    b += T(cx + 85 * s * 0.75 + 8, top + 36 + 34, sb('Q', '1') + ' 부엌으로 내보낸 열', 11.5, FLOW_TEXT, 'start', 700)
    b += T(cx + 60 * s * 0.75 + 8, ey + r + 34, sb('Q', '2') + ' 냉장고 안에서 빼낸 열', 11.5, FLOW_TEXT, 'start', 700)
    b += T(cx - r - 78, ey + 4, I('W') + ' 전기 에너지', 11.5, WORK_TEXT, 'end', 700)
    return svg(460, 256, b)


# ── 4. 영구기관 ───────────────────────────────────────────
def _mill():
    b = rect(30, 40, 110, 46, '#fff', INK, 2, 1.4) + rect(31, 52, 108, 33, WATER, 'none', 0, 0)
    b += rect(140, 68, 24, 8, '#c9ced8', INK, 1, 1)
    b += f'<path d="M164,72 C182,74 192,88 194,110" fill="none" stroke="#7aa6d8" stroke-width="6" stroke-linecap="round"/>'
    cx, cy, R = 210, 154, 40
    for k in range(8):
        a = math.radians(22.5 + 45 * k)
        c, s = math.cos(a), math.sin(a)
        b += line(cx, cy, cx + R * c, cy + R * s, '#8a6d4b', 2)
        b += line(cx + (R - 2) * c, cy + (R - 2) * s, cx + (R + 11) * c, cy + (R + 11) * s, '#8a6d4b', 6)
    b += circle(cx, cy, R, 'none', '#8a6d4b', 2.4) + circle(cx, cy, 6, INK, INK, 1)
    b += arc_arrow(cx, cy, 62, 300, 205, PURPLE, 2.2, 9)
    b += line(176, 196, 172, 212, '#7aa6d8', 3) + line(186, 200, 184, 212, '#7aa6d8', 3)
    b += rect(120, 214, 200, 24, WATER, INK, 2, 1.2)
    # 펌프와 벨트, 물을 올리는 관
    b += line(210, 148, 281, 171, INK, 1.2) + line(210, 160, 281, 183, INK, 1.2)
    b += rect(258, 160, 46, 34, '#e9edf3', INK, 3, 1.2) + circle(281, 177, 6, '#fff', INK, 1)
    b += T(281, 156, '펌프', 10.5, INK, weight=700)
    b += f'<polyline points="296,214 296,194" fill="none" stroke="#9aa7c2" stroke-width="5"/>'
    b += f'<polyline points="296,160 296,16 60,16 60,40" fill="none" stroke="#9aa7c2" stroke-width="5" stroke-linejoin="round"/>'
    b += arrow(308, 120, 308, 84, STEAM, 2, 8) + arrow(200, 8, 150, 8, STEAM, 2, 8)
    b += T(150, 36, '펌프가 물을 다시 위로 올린다', 10.5, MUTED, 'start')
    b += T(30, 106, '떨어지는 물이', 10.5, MUTED, 'start') + T(30, 120, '물레방아를 돌린다', 10.5, MUTED, 'start')
    b += T(170, 258, '(가) 물레방아와 펌프', 11.5, INK, weight=700)
    return b


def _wheel(ox):
    cx, cy, R = ox + 150, 128, 72
    b = line(cx, cy, cx - 40, 236, '#8a94a6', 4) + line(cx, cy, cx + 40, 236, '#8a94a6', 4)
    b += line(ox + 40, 236, ox + 260, 236, INK, 1.6)
    b += circle(cx, cy, R, 'none', INK, 2)
    for k in range(8):
        a = math.radians(22.5 + 45 * k)
        c, s = math.cos(a), math.sin(a)
        px, py = cx + R * c, cy + R * s
        b += line(cx, cy, px, py, INK, 1.2)
        sign = 1 if c > 0 else -1
        ex, ey = px + sign * 30 * c, py + sign * 30 * s
        b += line(px, py, ex, ey, '#8a6d4b', 2.4) + circle(ex, ey, 8, DARK, INK, 1)
    b += circle(cx, cy, 7, INK, INK, 1)
    b += arc_arrow(cx, cy, 118, 236, 316, PURPLE, 2.4, 10) + T(cx + 96, 20, '계속 돈다?', 11, PURPLE, 'start', 700)
    b += T(ox + 296, 200, '펼쳐진 추', 10.5, MUTED, 'end', 700)
    b += line(ox + 58, 190, cx - 46, cy + 20, MUTED, 1) + T(ox + 20, 202, '접힌 추', 10.5, MUTED, 'start', 700)
    b += T(cx, 258, '(나) 추를 단 바퀴', 11.5, INK, weight=700)
    return b


def fig_perpetual():
    return svg(660, 266, _mill() + _wheel(350))


def fig_ex_motor():
    b = line(60, 60, 60, 24, INK, 1.4) + line(60, 24, 230, 24, INK, 1.4) + line(230, 24, 230, 60, INK, 1.4)
    for k in range(8):
        a = math.radians(45 * k)
        b += line(145 + 13 * math.cos(a), 24 + 13 * math.sin(a), 145 + 18 * math.cos(a), 24 + 18 * math.sin(a), '#e0a800', 1.6)
    b += circle(145, 24, 10, '#fde68a', INK, 1.2) + T(168, 16, '전구', 10.5, INK, 'start', 700)
    b += rect(20, 60, 80, 44, '#e9edf3', INK, 4, 1.3) + T(60, 87, '전동기', 11.5, INK, weight=700)
    b += rect(190, 60, 80, 44, '#e9edf3', INK, 4, 1.3) + T(230, 87, '발전기', 11.5, INK, weight=700)
    b += line(100, 82, 190, 82, '#8a94a6', 6)
    b += arc_arrow(145, 82, 16, 205, 335, PURPLE, 1.8, 7)
    b += T(145, 122, '전동기와 발전기가 한 축에 연결되어 있다', 10.5, MUTED)
    return svg(290, 130, b)


# ── 단원 마무리 문제 ──────────────────────────────────────
def fig_q3_engines():
    b = T(110, 14, '열기관 A', 12, INK, weight=700) + engine(110, 24, 500, 100, 400, 0.08, ('500 J', '100 J', '?'))
    b += T(420, 14, '열기관 B', 12, INK, weight=700) + engine(420, 24, 400, 120, 280, 0.08, ('400 J', '?', '280 J'))
    return svg(620, 272, b)
