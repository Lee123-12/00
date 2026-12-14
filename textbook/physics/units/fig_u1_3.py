"""Ⅰ-3 작용 반작용과 운동량 보존: 그림

색 약속: 힘 = 빨강, 속도 = 파랑, 운동량 = 주황
"""
import math

from draw import *  # noqa: F401,F403

DARK = '#2b3350'
MOM = ORANGE          # 운동량 화살표
GROUND = '#eadfcf'
WATER = '#dbe9f7'


# ── 공용 도구 ─────────────────────────────────────────────
def ellipse(cx, cy, rx, ry, fill, stroke=INK, sw=1.3):
    return (f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx}" ry="{ry}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}"/>')


def cart(x, g, w, name, fill, h=26):
    """수레. g: 바닥 높이(바퀴 아래), x: 왼쪽 끝"""
    return (rect(x, g - h - 10, w, h, fill, INK, 3, 1.3)
            + circle(x + 11, g - 5, 5, INK, INK, 1) + circle(x + w - 11, g - 5, 5, INK, INK, 1)
            + T(x + w / 2, g - 10 - h / 2 + 4, name, 11.5, INK, weight=700))


def vel(x, y, length, label, color=BLUE):
    """수평 화살표와 이름표. length < 0 이면 왼쪽, 0 이면 이름표만 (예: 정지)"""
    if length == 0:
        return T(x, y + 4, label, 11, MUTED, 'middle', 700)
    end = x + length
    anchor = 'start' if length > 0 else 'end'
    return arrow(x, y, end, y, color, 2.4, 10) + T(end + (6 if length > 0 else -6), y + 4, label, 11, color, anchor, 700)


def person(cx, feet, facing=1, arms='push', color=DARK):
    """서 있는 사람. arms='push' 이면 facing 쪽으로 팔을 뻗는다."""
    hip, neck, head = feet - 26, feet - 50, feet - 59
    b = line(cx - 7, feet, cx, hip, color, 3) + line(cx + 7, feet, cx, hip, color, 3)
    b += line(cx, hip, cx, neck, color, 3.4) + circle(cx, head, 8, color, color, 1)
    if arms == 'push':
        b += line(cx, neck + 5, cx + facing * 26, neck + 3, color, 2.6) + line(cx, neck + 8, cx + facing * 26, neck + 8, color, 2.6)
    else:
        b += line(cx, neck + 5, cx - 9, hip + 2, color, 2.6) + line(cx, neck + 5, cx + 9, hip + 2, color, 2.6)
    return b


def skateboard(cx, y):
    """y: 보드 윗면. 바퀴 아래는 y + 14"""
    return (rect(cx - 27, y, 54, 6, '#a1887f', INK, 3, 1)
            + circle(cx - 16, y + 10, 4, INK, INK, 1) + circle(cx + 16, y + 10, 4, INK, INK, 1))


def table(ox, top, x1=70, x2=260, floor_y=206):
    b = rect(ox + x1, top, x2 - x1, 10, '#c8ad8a', INK, 1, 1.2)
    b += rect(ox + x1 + 16, top + 10, 10, floor_y - top - 10, '#c8ad8a', INK, 1, 1)
    b += rect(ox + x2 - 26, top + 10, 10, floor_y - top - 10, '#c8ad8a', INK, 1, 1)
    return b + line(ox + x1 - 30, floor_y, ox + x2 + 30, floor_y, INK, 1.6)


def wall(x, y1, y2, w=16):
    hatch = ''.join(line(x, y, x + w, y + 10, GRAY, 1) for y in range(int(y1), int(y2) - 8, 12))
    return rect(x, y1, w, y2 - y1, '#e4e8f0', INK, 0, 1.2) + hatch


def bell(t, c, s, h):
    return h * math.exp(-((t - c) / s) ** 2)


# ── 개념 지도 ─────────────────────────────────────────────
def concept_map():
    def node(x, y, title, sub, color):
        return (rect(x, y, 152, 58, '#fff', color, 9, 2)
                + T(x + 76, y + 25, title, 12.5, color, weight=700) + T(x + 76, y + 45, sub, 10.5, MUTED))
    b = node(16, 18, '① 작용 반작용', '주고받는 두 힘은 크기가 같다', RED)
    b += node(16, 116, '② 운동량', I('p') + ' = ' + I('mv') + ' (질량 × 속도)', MOM)
    b += node(244, 18, '③ 운동량 보존', '충돌·분리 전후 합이 같다', INK)
    b += node(244, 116, '④ 충격량', '= 운동량의 변화량', '#8a5a00')
    b += node(472, 67, '⑤ 생활 속 적용', '스포츠 · 교통수단 · 발사체', GREEN)
    b += arrow(170, 47, 242, 47, MUTED, 1.8, 9) + arrow(170, 132, 242, 64, MUTED, 1.8, 9)
    b += arrow(170, 145, 242, 145, MUTED, 1.8, 9)
    b += arrow(398, 47, 470, 86, MUTED, 1.8, 9) + arrow(398, 145, 470, 106, MUTED, 1.8, 9)
    return svg(640, 192, b)


# ── 1. 작용 반작용 법칙 ────────────────────────────────────
def fig_push():
    g = 170
    b = line(10, g, 310, g, INK, 1.6)
    for cx, fc, name in ((122, 1, 'A'), (174, -1, 'B')):
        b += skateboard(cx, g - 14) + person(cx, g - 14, fc) + T(cx, 80, name, 12, INK, weight=700)
    b += arrow(122, 58, 70, 58, RED, 2.6) + T(88, 44, 'B가 A를 미는 힘', 10.5, RED, weight=700)
    b += arrow(174, 58, 226, 58, RED, 2.6) + T(208, 44, 'A가 B를 미는 힘', 10.5, RED, weight=700)
    b += T(160, 198, '(가) 서로 미는 순간', 11.5, INK, weight=700)
    ox = 330
    b += line(ox + 10, g, ox + 310, g, INK, 1.6)
    for cx, name, d in ((ox + 72, 'A', -1), (ox + 248, 'B', 1)):
        b += skateboard(cx, g - 14) + person(cx, g - 14, d, arms='down') + T(cx, 80, name, 12, INK, weight=700)
        b += arrow(cx, 58, cx + d * 50, 58, BLUE, 2.6) + T(cx + d * 25, 46, '속도', 10.5, BLUE, weight=700)
    b += T(ox + 160, 198, '(나) 민 뒤: 둘 다 뒤로 밀려난다', 11.5, INK, weight=700)
    return svg(640, 206, b)


def fig_pairs_life():
    b = ''
    # (가) 걷기
    b += rect(10, 150, 193, 50, GROUND, 'none', 0, 0) + line(10, 150, 203, 150, INK, 1.6)
    b += rect(62, 66, 26, 66, '#7d8597', INK, 3, 1.2) + rect(52, 128, 80, 22, '#3f4a63', INK, 10, 1.2)
    b += arrow(98, 116, 166, 116, RED, 2.6) + T(134, 104, '땅이 발을 미는 힘', 10, RED, weight=700)
    b += arrow(110, 166, 40, 166, RED, 2.6) + T(80, 190, '발이 땅을 미는 힘', 10, RED, weight=700)
    b += T(106, 228, '(가) 걷기', 11.5, INK, weight=700)
    # (나) 노 젓기
    ox = 213
    b += rect(ox + 6, 128, 201, 82, WATER, 'none', 0, 0) + line(ox + 6, 128, ox + 207, 128, BLUE, 1.4)
    b += poly([(ox + 70, 108), (ox + 194, 108), (ox + 180, 132), (ox + 84, 132)], WOOD, INK, 1.3)
    b += line(ox + 132, 108, ox + 132, 86, DARK, 3.4) + circle(ox + 132, 78, 7, DARK, DARK, 1)
    b += line(ox + 128, 92, ox + 84, 158, DARK, 2.4) + line(ox + 90, 150, ox + 78, 168, DARK, 7)
    b += arrow(ox + 94, 158, ox + 144, 158, RED, 2.6)
    b += T(ox + 148, 156, '물이 노를', 10, RED, 'start', 700) + T(ox + 148, 169, '미는 힘', 10, RED, 'start', 700)
    b += arrow(ox + 78, 182, ox + 28, 182, RED, 2.6) + T(ox + 58, 202, '노가 물을 미는 힘', 10, RED, weight=700)
    b += T(ox + 106, 228, '(나) 노 젓기', 11.5, INK, weight=700)
    # (다) 로켓
    ox = 426
    cx = ox + 78
    b += poly([(cx - 12, 124), (cx + 12, 124), (cx + 24, 168), (cx, 200), (cx - 24, 168)], '#f6c28b')
    b += poly([(cx - 8, 124), (cx + 8, 124), (cx + 13, 160), (cx, 182), (cx - 13, 160)], '#fff1dc')
    b += poly([(cx - 14, 98), (cx - 28, 124), (cx - 14, 122)], '#9aa7c2', INK, 1.2)
    b += poly([(cx + 14, 98), (cx + 28, 124), (cx + 14, 122)], '#9aa7c2', INK, 1.2)
    b += rect(cx - 14, 40, 28, 84, '#eef1f7', INK, 4, 1.3) + poly([(cx - 14, 40), (cx, 14), (cx + 14, 40)], '#9aa7c2', INK, 1.3)
    b += arrow(cx, 120, cx, 50, RED, 2.6) + arrow(cx, 128, cx, 196, RED, 2.6)
    b += T(cx + 32, 70, '가스가 로켓을', 10, RED, 'start', 700) + T(cx + 32, 83, '미는 힘', 10, RED, 'start', 700)
    b += T(cx + 32, 168, '로켓이 가스를', 10, RED, 'start', 700) + T(cx + 32, 181, '미는 힘', 10, RED, 'start', 700)
    b += T(ox + 106, 228, '(다) 로켓 발사', 11.5, INK, weight=700)
    return svg(640, 236, b)


def fig_book_forces():
    b = ''
    for i, (title, show_w, show_n2) in enumerate([('(가) 책이 받는 두 힘 ①, ② → 힘의 평형', True, False),
                                                    ('(나) 책과 책상이 주고받는 두 힘 ②, ③ → 작용 반작용', False, True)]):
        ox = i * 325
        b += table(ox, 140)
        b += rect(ox + 105, 72, 120, 34, LBLUE, INK, 2, 1.3) + T(ox + 120, 94, '책', 12, INK, 'start', 700)
        # ② 책상이 책을 떠받치는 힘 (책에 작용)
        b += arrow(ox + 190, 106, ox + 190, 44, RED, 2.6)
        b += T(ox + 198, 48, '② 책상이 책을', 10.5, RED, 'start', 700) + T(ox + 198, 62, '떠받치는 힘', 10.5, RED, 'start', 700)
        if show_w:   # ① 무게 (책에 작용)
            b += arrow(ox + 150, 89, ox + 150, 136, RED, 2.6)
            b += T(ox + 142, 122, '① 지구가 책을', 10.5, RED, 'end', 700) + T(ox + 142, 136, '당기는 힘(무게)', 10.5, RED, 'end', 700)
        if show_n2:  # ③ 책이 책상을 누르는 힘 (책상에 작용)
            b += arrow(ox + 190, 140, ox + 190, 198, RED, 2.6)
            b += T(ox + 182, 178, '③ 책이 책상을', 10.5, RED, 'end', 700, halo=True)
            b += T(ox + 182, 192, '누르는 힘', 10.5, RED, 'end', 700, halo=True)
        b += T(ox + 160, 230, title, 11.5, INK, weight=700)
    b += T(320, 250, '※ 힘이 어느 물체에 작용하는지 잘 보이도록 책을 책상에서 띄워 그렸다.', 10, MUTED)
    return svg(650, 258, b)


def fig_hang_ex1():
    b = ceiling(70, 190, 16)
    b += line(130, 16, 130, 70, INK, 1.4) + rect(104, 70, 52, 40, LBLUE, INK, 2, 1.3)
    b += arrow(130, 70, 130, 30, RED, 2.6) + T(140, 44, I('T'), 14, RED, 'start', 700)
    b += arrow(130, 92, 130, 146, RED, 2.6) + T(140, 140, I('W'), 14, RED, 'start', 700)
    return svg(260, 154, b)


def truck_side(x, g, facing=1):
    """옆에서 본 트럭. facing = 1 이면 오른쪽을 본다. x: 왼쪽 끝, 폭 116"""
    cab_x = x + 82 if facing > 0 else x
    box_x = x if facing > 0 else x + 36
    b = rect(box_x, g - 62, 80, 46, '#9aa7c2', INK, 2, 1.2) + rect(cab_x, g - 46, 34, 30, '#cfe0ff', INK, 5, 1.2)
    for wx in (x + 18, x + 58, x + 98):
        b += circle(wx, g - 9, 9, INK, INK, 1) + circle(wx, g - 9, 3.5, '#fff', '#fff', 1)
    return b


def fig_truck_car():
    g = 104
    b = line(10, g, 290, g, INK, 1.6) + truck_side(20, g, 1) + car(156, g - 31)
    b += T(78, 30, '트럭 2000 kg', 11, INK, weight=700) + T(197, 52, '승용차 1000 kg', 11, INK, weight=700)
    return svg(300, 112, b)


# ── 2. 운동량 ─────────────────────────────────────────────
def fig_momentum_rows():
    b = T(70, 20, '물체', 11, MUTED, weight=700) + T(185, 20, '속도', 11, MUTED, weight=700)
    b += T(350, 20, '운동량 = 질량 × 속도', 11, MUTED, weight=700) + T(540, 20, '운동량', 11, MOM, weight=700)
    b += line(20, 28, 630, 28, '#c9d6f2', 1)
    rows = [('A', 1, 4, LBLUE), ('B', 2, 2, LORANGE), ('C', 2, 4, LGREEN)]
    for k, (name, m, v, col) in enumerate(rows):
        g = 80 + 52 * k
        b += cart(32, g, 76, f'{name}  {m} kg', col)
        y = g - 23
        b += arrow(132, y, 132 + 15 * v, y, BLUE, 2.4, 10) + T(138 + 15 * v, y + 4, f'{v} m/s', 11, BLUE, 'start', 700)
        b += T(350, y + 4, f'{m} kg × {v} m/s = <tspan font-weight="700">{m * v} kg·m/s</tspan>', 12, INK)
        b += arrow(470, y, 470 + 14 * m * v, y, MOM, 3, 11)
    b += T(325, 200, 'A와 B는 질량과 속도가 서로 다르지만 운동량이 같다. C의 운동량은 A의 2배이다.', 11, MUTED)
    return svg(650, 208, b)


def fig_dp_wall():
    b = ''
    mv = I('mv')
    panels = [('(가) 점토 공: 벽에 붙는다', False), ('(나) 고무공: 같은 속력으로 튀어나온다', True)]
    for i, (title, bounce) in enumerate(panels):
        ox = i * 330
        b += T(ox + 150, 16, title, 11.5, INK, weight=700)
        b += wall(ox + 266, 30, 166) + line(ox + 14, 166, ox + 266, 166, INK, 1.4)
        b += arrow(ox + 18, 40, ox + 48, 40, GRAY, 1.4, 7) + T(ox + 54, 44, '(+) 방향', 10, MUTED, 'start')
        b += T(ox + 18, 84, '처음', 11, MUTED, 'start', 700) + T(ox + 18, 140, '나중', 11, MUTED, 'start', 700)
        b += circle(ox + 76, 80, 13, '#c9a27e' if not bounce else '#f28b82', INK, 1.3)
        b += arrow(ox + 94, 80, ox + 184, 80, MOM, 3, 11) + T(ox + 139, 68, '+' + mv, 13, MOM, weight=700)
        if bounce:
            b += circle(ox + 220, 136, 13, '#f28b82', INK, 1.3)
            b += arrow(ox + 202, 136, ox + 112, 136, MOM, 3, 11) + T(ox + 157, 124, '−' + mv, 13, MOM, weight=700)
            b += T(ox + 150, 192, '변화량 = (−' + mv + ') − (+' + mv + ') = −2' + mv, 12, INK, weight=700)
            b += T(ox + 150, 210, '→ 크기는 2' + mv + ', (가)의 2배', 11, MUTED)
        else:
            b += ellipse(ox + 257, 136, 9, 15, '#c9a27e') + T(ox + 160, 140, '0 (멈춤)', 13, MOM, weight=700)
            b += T(ox + 150, 192, '변화량 = 0 − (+' + mv + ') = −' + mv, 12, INK, weight=700)
            b += T(ox + 150, 210, '→ 크기는 ' + mv, 11, MUTED)
    return svg(640, 218, b)


def fig_dp_ex4():
    b = wall(262, 10, 112) + line(10, 112, 262, 112, INK, 1.4)
    b += T(12, 44, '충돌 전', 10.5, MUTED, 'start', 700) + T(12, 90, '충돌 후', 10.5, MUTED, 'start', 700)
    b += circle(84, 40, 11, '#f28b82', INK, 1.2) + vel(98, 40, 72, '6 m/s')
    b += circle(240, 86, 11, '#f28b82', INK, 1.2) + vel(226, 86, -48, '4 m/s')
    return svg(290, 118, b)


# ── 3. 운동량 보존 법칙 ────────────────────────────────────
def fig_collision():
    b = ''
    va, vb = sb('v', 'A'), sb('v', 'B')
    rows = [(62, '① 충돌 전'), (142, '② 충돌하는 동안'), (222, '③ 충돌 후')]
    for g, label in rows:
        b += line(140, g, 630, g, GRAY, 1.2) + T(16, g - 18, label, 11.5, INK, 'start', 700)
    # ① 충돌 전
    b += cart(160, 62, 60, 'A', LBLUE) + vel(190, 16, 80, va)
    b += cart(360, 62, 72, 'B', LORANGE) + vel(396, 16, 34, vb)
    # ② 충돌하는 동안
    b += cart(268, 142, 60, 'A', LBLUE) + cart(328, 142, 72, 'B', LORANGE)
    b += arrow(298, 104, 238, 104, RED, 2.6) + T(268, 94, '−' + I('F'), 13, RED, weight=700)
    b += arrow(364, 104, 424, 104, RED, 2.6) + T(394, 94, '+' + I('F'), 13, RED, weight=700)
    b += T(446, 112, '시간 ' + I('t') + ' 동안 같은 크기의 힘을', 11, INK, 'start') + T(446, 128, '반대 방향으로 주고받는다', 11, INK, 'start')
    # ③ 충돌 후
    b += cart(300, 222, 60, 'A', LBLUE) + vel(330, 176, 38, va + '′')
    b += cart(470, 222, 72, 'B', LORANGE) + vel(506, 176, 70, vb + '′')
    return svg(640, 230, b)


def fig_two_carts(a_name, a_v, b_name, b_label='정지', aw=64, bw=56, w=320, h=104):
    g = h - 8
    b = floor(14, w - 10, g)
    b += cart(40, g, aw, a_name, LBLUE) + vel(40 + aw / 2, g - 50, 64, a_v)
    b += cart(200, g, bw, b_name, LORANGE) + vel(200 + bw / 2, g - 50, 0, b_label)
    return svg(w, h, b)


def fig_ex6():
    b = ''
    for g, label in ((78, '충돌 전'), (166, '충돌 후')):
        b += floor(14, 310, g) + T(14, g - 58, label, 10.5, MUTED, 'start', 700)
    b += cart(24, 78, 56, 'A 1 kg', LBLUE) + vel(52, 32, 72, '6 m/s')
    b += cart(226, 78, 70, 'B 2 kg', LORANGE) + vel(261, 32, -24, '2 m/s')
    b += cart(56, 166, 56, 'A', LBLUE) + vel(84, 120, -24, '2 m/s')
    b += cart(226, 166, 70, 'B', LORANGE) + vel(261, 120, 0, '?')
    return svg(320, 176, b)


# ── 4. 분리와 발사체 ──────────────────────────────────────
def spring(x1, x2, y, n=7, amp=7):
    pts = [(x1, y)]
    step = (x2 - x1) / (n * 2)
    for k in range(1, n * 2):
        pts.append((x1 + step * k, y + (amp if k % 2 else -amp)))
    pts.append((x2, y))
    p = ' '.join(f'{x:.1f},{yy:.1f}' for x, yy in pts)
    return f'<polyline points="{p}" fill="none" stroke="{INK}" stroke-width="1.6"/>'


def fig_separation():
    g = 132
    b = floor(16, 304, g)
    b += cart(66, g, 80, 'A 2 kg', LBLUE) + cart(184, g, 56, 'B 1 kg', LORANGE)
    b += spring(146, 184, g - 23, 6, 6) + line(140, g - 40, 190, g - 40, MUTED, 1, '3 2')
    b += T(165, 64, '압축한 용수철을 실로 묶었다', 10, MUTED)
    b += T(160, 172, '(가) 실을 끊기 전: 정지', 11.5, INK, weight=700)
    b += T(160, 190, '운동량의 합 = 0', 11, MOM, weight=700)
    ox = 330
    b += floor(ox + 6, ox + 314, g)
    b += cart(ox + 40, g, 80, 'A', LBLUE) + cart(ox + 170, g, 56, 'B', LORANGE)
    b += vel(ox + 80, g - 52, -30, '1 m/s') + vel(ox + 198, g - 52, 60, '2 m/s')
    b += T(ox + 160, 172, '(나) 실을 끊은 뒤', 11.5, INK, weight=700)
    b += T(ox + 160, 190, '운동량의 합 = (−2) + (+2) = 0 kg·m/s', 11, MOM, weight=700)
    return svg(640, 198, b)


def fig_launch():
    b = ''
    # (가) 대포
    g = 150
    b += line(10, g, 310, g, INK, 1.6)
    b += rect(70, 92, 118, 22, '#5b6578', INK, 8, 1.2) + rect(62, 108, 74, 26, '#8d6e63', INK, 3, 1.2)
    b += circle(100, g - 16, 16, '#5d4037', INK, 1.2) + circle(100, g - 16, 4, '#fff', '#fff', 1)
    b += ellipse(232, 103, 14, 8, DARK, INK, 1)
    b += arrow(248, 103, 300, 103, BLUE, 2.4, 10) + T(274, 90, '포탄', 10.5, BLUE, weight=700)
    b += arrow(66, 72, 30, 72, BLUE, 2.4, 10) + T(48, 60, '대포(반동)', 10.5, BLUE, weight=700)
    b += arrow(232, 172, 292, 172, MOM, 3, 11) + arrow(100, 172, 40, 172, MOM, 3, 11)
    b += T(166, 176, '운동량', 10.5, MOM, weight=700)
    b += T(160, 204, '(가) 대포: 포탄과 대포는 반대 방향으로', 11.5, INK, weight=700)
    b += T(160, 222, '크기가 같은 운동량을 얻는다', 11.5, INK, weight=700)
    # (나) 로켓
    ox, cx = 330, 430
    b += poly([(cx - 12, 124), (cx + 12, 124), (cx + 22, 160), (cx, 186), (cx - 22, 160)], '#f6c28b')
    b += poly([(cx - 14, 98), (cx - 28, 124), (cx - 14, 122)], '#9aa7c2', INK, 1.2)
    b += poly([(cx + 14, 98), (cx + 28, 124), (cx + 14, 122)], '#9aa7c2', INK, 1.2)
    b += rect(cx - 14, 40, 28, 84, '#eef1f7', INK, 4, 1.3) + poly([(cx - 14, 40), (cx, 14), (cx + 14, 40)], '#9aa7c2', INK, 1.3)
    b += arrow(cx + 50, 110, cx + 50, 40, MOM, 3, 11) + T(cx + 60, 74, '로켓의 운동량', 10.5, MOM, 'start', 700)
    b += arrow(cx + 50, 130, cx + 50, 196, MOM, 3, 11) + T(cx + 60, 170, '뿜어낸 가스의 운동량', 10.5, MOM, 'start', 700)
    b += T(ox + 160, 222, '(나) 로켓: 가스를 뒤로 뿜어 앞으로 나아간다', 11.5, INK, weight=700)
    return svg(640, 230, b)


# ── 5. 충격량 ─────────────────────────────────────────────
def fig_impulse_area():
    g1 = Graph(310, 200, (0, 1.25), (0, 1.15), '시간 ' + I('t'), '힘 ' + I('F'))
    g1.fill([(0, 0), (0, 0.75), (0.9, 0.75), (0.9, 0)], LORANGE)
    g1.plot([(0, 0.75), (0.9, 0.75), (0.9, 0)], RED)
    g1.ytick(0.75, I('F')).xtick(0.9, I('t'))
    g1.note(0.45, 0.42, '넓이 = ' + I('F') + ' × ' + I('t'), 12, INK, weight=700).note(0.45, 0.26, '= 충격량', 12, INK, weight=700)
    g2 = Graph(310, 200, (0, 1.25), (0, 1.15), '시간 ' + I('t'), '힘 ' + I('F'), ox=330)
    curve = [(k / 60 * 0.9, math.sin(math.pi * k / 60)) for k in range(61)]
    avg = 2 / math.pi
    g2.fill(curve, LORANGE).plot(curve, RED).plot([(0, avg), (0.9, avg)], MUTED, 1.6, '5 4')
    g2.note(0.93, avg - 0.02, '평균 힘', 10.5, MUTED, 'start', 700).xtick(0.9, I('t'))
    g2.note(0.45, 0.3, '넓이 = 충격량', 12, INK, weight=700)
    b = g1.render() + g2.render()
    b += T(155, 222, '(가) 힘이 일정할 때', 11.5, INK, weight=700)
    b += T(485, 222, '(나) 힘이 변할 때 (실제 충돌)', 11.5, INK, weight=700)
    return svg(640, 230, b)


def _egg_graph(ox, narrow, title, sub):
    g = Graph(184, 150, (0, 1.0), (0, 1.12), I('t'), I('F'), ox=ox + 124, oy=0, L=26, R=16)
    if narrow:
        pts = [(k / 100, bell(k / 100, 0.3, 0.06, 0.95)) for k in range(101)]
    else:
        pts = [(k / 100, bell(k / 100, 0.42, 0.2, 0.95 * 0.06 / 0.2)) for k in range(101)]
    g.fill([(0, 0)] + pts + [(1, 0)], LORANGE).plot(pts, RED, 2.4)
    b = g.render()
    b += T(ox + 158, 176, title, 11.5, INK, weight=700) + T(ox + 158, 194, sub, 11, MUTED)
    return b


def fig_egg():
    b = ''
    for i, (title, sub, soft) in enumerate([('(가) 딱딱한 바닥', '충돌 시간이 짧다 → 큰 힘 → 깨진다', False),
                                             ('(나) 푹신한 방석', '충돌 시간이 길다 → 작은 힘 → 안 깨진다', True)]):
        ox = i * 324
        b += ellipse(ox + 60, 34, 12, 16, '#fff8ec', INK, 1.3)
        b += arrow(ox + 60, 56, ox + 60, 92, BLUE, 2.2, 9)
        b += floor(ox + 14, ox + 110, 132)
        if soft:
            b += rect(ox + 22, 112, 80, 20, '#f6c9d3', INK, 9, 1.2)
        b += _egg_graph(ox, not soft, title, sub)
    b += T(320, 214, '두 그래프 아래의 넓이(충격량)는 같다. 달걀의 운동량 변화량이 같기 때문이다.', 11, MOM, weight=700)
    return svg(640, 222, b)


def fig_ft_ex9():
    g = Graph(320, 200, (0, 4.7), (0, 10.5), '시간(s)', '힘(N)')
    g.plot([(0, 0), (1, 8), (3, 8), (4, 0)], RED).guide(1, 8, True, False).guide(3, 8, True, False)
    for t in (1, 2, 3, 4):
        g.xtick(t)
    g.ytick(8)
    g.back.append(line(g.X(0), g.Y(8), g.X(1), g.Y(8), GRAY, 1, '4 3'))
    return svg(320, 200, g.render())


def fig_airbag_ex10():
    g = Graph(320, 196, (0, 1.0), (0, 1.12), '시간', '힘', L=30)
    a = [(k / 100, bell(k / 100, 0.28, 0.06, 0.95)) for k in range(101)]
    bb = [(k / 100, bell(k / 100, 0.45, 0.2, 0.95 * 0.06 / 0.2)) for k in range(101)]
    g.plot(a, RED, 2.4).plot(bb, BLUE, 2.4)
    g.note(0.34, 0.9, 'A', 13, RED, 'start', 700).note(0.66, 0.36, 'B', 13, BLUE, 'start', 700)
    return svg(320, 196, g.render())


# ── 단원 마무리 ───────────────────────────────────────────
def fig_q3_ft():
    g = Graph(320, 196, (0, 0.025), (0, 460), '시간(s)', '힘(N)')
    g.plot([(0, 0), (0.01, 400), (0.02, 0)], RED).guide(0.01, 400)
    g.xtick(0.01, '0.01').xtick(0.02, '0.02').ytick(400)
    return svg(320, 196, g.render())


def fig_q7_vt():
    g = Graph(330, 210, (0, 5.6), (0, 4.8), '시간(s)', '속도(m/s)')
    g.plot([(0, 4), (2, 4), (3, 1), (5, 1)], BLUE, 2.6).plot([(0, 0.04), (2, 0.04), (3, 2), (5, 2)], ORANGE, 2.6)
    for t in (1, 2, 3, 4, 5):
        g.xtick(t)
    for v in (1, 2, 4):
        g.ytick(v)
    g.guide(2, 4, True, False).guide(3, 2, True, False)
    g.back.append(line(g.X(0), g.Y(1), g.X(3), g.Y(1), GRAY, 1, '4 3'))
    g.back.append(line(g.X(0), g.Y(2), g.X(3), g.Y(2), GRAY, 1, '4 3'))
    g.note(5.1, 0.6, 'A', 12, BLUE, 'start', 700).note(5.1, 2.25, 'B', 12, ORANGE, 'start', 700)
    return svg(330, 210, g.render())
