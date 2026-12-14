"""Ⅰ-1 힘의 평형과 돌림힘: 그림

색 약속: 힘 = 빨강, 돌림힘(회전 방향) = 보라, 무게중심 = 검은 점
"""
from draw import *  # noqa: F401,F403

DARK = '#2b3350'


def cg_dot(x, y, label=None, anchor='start', dx=8, dy=-6):
    """무게중심 표시 (흰 테두리의 검은 점)"""
    s = circle(x, y, 5, DARK, '#fff', 1.6)
    if label:
        s += T(x + dx, y + dy, label, 10.5, DARK, anchor, 700, halo=True)
    return s


def block(x, y, w, h, label='', fill=LORANGE, size=12):
    s = rect(x, y, w, h, fill)
    if label:
        s += T(x + w / 2, y + h / 2 + 4, label, size, INK, weight=700)
    return s


def person(cx, feet, h=56, color=DARK):
    """서 있는 사람(정면). feet: 발 높이(y), h: 키(px)"""
    k = h / 56
    hip, neck, head = feet - 22 * k, feet - 42 * k, feet - 50 * k
    return (line(cx - 6 * k, feet, cx, hip, color, 3) + line(cx + 6 * k, feet, cx, hip, color, 3)
            + line(cx, hip, cx, neck, color, 3.4)
            + line(cx, neck + 4 * k, cx - 10 * k, hip + 2 * k, color, 2.6) + line(cx, neck + 4 * k, cx + 10 * k, hip + 2 * k, color, 2.6)
            + f'<circle cx="{cx}" cy="{head:.1f}" r="{7 * k:.1f}" fill="{color}"/>')


def concept_map():
    def node(x, y, title, sub, color):
        return (rect(x, y, 150, 58, '#fff', color, 9, 2)
                + T(x + 75, y + 25, title, 12.5, color, weight=700) + T(x + 75, y + 45, sub, 10.5, MUTED))
    b = node(20, 18, '① 힘의 합성', '알짜힘 = 0 → 힘의 평형', RED)
    b += node(20, 116, '② 돌림힘', '돌림힘의 합 = 0', PURPLE)
    b += node(245, 67, '③ 평형 조건', '두 조건을 모두 만족', INK)
    b += node(470, 18, '④ 무게중심', '무게가 작용하는 점', BLUE)
    b += node(470, 116, '⑤ 구조물의 안정성', '크레인 · 탑 · 오뚝이', GREEN)
    b += arrow(172, 50, 243, 88, MUTED, 1.8, 9) + arrow(172, 142, 243, 110, MUTED, 1.8, 9)
    b += arrow(397, 88, 468, 52, MUTED, 1.8, 9) + arrow(545, 78, 545, 114, MUTED, 1.8, 9)
    return svg(640, 192, b)


# ── 1. 힘의 합성과 평형 ────────────────────────────────────
def fig_force_sum():
    rows = [('같은 방향', [3, 5], [], '알짜힘 = 3 N + 5 N = 8 N (오른쪽)'),
            ('반대 방향', [8], [3], '알짜힘 = 8 N − 3 N = 5 N (오른쪽)'),
            ('크기가 같고 반대 방향', [5], [5], '알짜힘 = 0 → 힘의 평형')]
    b = ''
    for (label, rights, lefts, result), y in zip(rows, [36, 98, 160]):
        b += T(12, y + 4, label, 11, MUTED, 'start', 700)
        b += rect(230, y - 16, 44, 32, WOOD)
        offs = [-7, 7] if len(rights) == 2 else [0]
        for n, o in zip(rights, offs):
            b += arrow(274, y + o, 274 + 8 * n, y + o, RED, 2.4) + T(278 + 8 * n, y + o + 4, f'{n} N', 10.5, RED, 'start', 700)
        for n in lefts:
            b += arrow(230, y, 230 - 8 * n, y, RED, 2.4) + T(226 - 8 * n, y + 4, f'{n} N', 10.5, RED, 'end', 700)
        b += T(410, y + 5, result, 12, INK, 'start', 700)
    return svg(640, 186, b)


def fig_two_forces():
    b = ''
    # (가) 한 직선 위의 두 힘
    b += line(20, 80, 300, 80, GRAY, 1, '4 3') + rect(100, 60, 120, 40, WOOD)
    b += arrow(220, 80, 290, 80, RED) + T(255, 70, I('F'), 14, RED, weight=700)
    b += arrow(100, 80, 30, 80, RED) + T(65, 70, I('F'), 14, RED, weight=700)
    b += T(160, 136, '(가) 한 직선 위에서 반대 방향', 11.5, INK, weight=700)
    b += T(160, 155, '→ 평형: 움직이지도 돌지도 않는다', 11, MUTED)
    # (나) 작용선이 다른 두 힘
    ox = 330
    b += line(ox + 20, 64, ox + 300, 64, GRAY, 1, '4 3') + line(ox + 20, 96, ox + 300, 96, GRAY, 1, '4 3')
    b += rect(ox + 100, 60, 120, 40, WOOD)
    b += arrow(ox + 220, 64, ox + 290, 64, RED) + T(ox + 262, 56, I('F'), 14, RED, weight=700)
    b += arrow(ox + 100, 96, ox + 30, 96, RED) + T(ox + 58, 116, I('F'), 14, RED, weight=700)
    b += arc_arrow(ox + 160, 80, 48, -150, -32, PURPLE, 2.4)
    b += T(ox + 160, 136, '(나) 작용선이 서로 다를 때', 11.5, INK, weight=700)
    b += T(ox + 160, 155, '→ 알짜힘은 0이지만 회전한다', 11, MUTED)
    return svg(640, 162, b)


def fig_books(top='A (1 kg)', bottom='B (2 kg)'):
    b = rect(50, 140, 240, 10, '#c8ad8a', INK, 1, 1.2)                     # 책상 윗면
    b += rect(66, 150, 10, 40, '#c8ad8a', INK, 1, 1) + rect(264, 150, 10, 40, '#c8ad8a', INK, 1, 1)
    b += block(110, 100, 120, 40, bottom, LBLUE) + block(130, 70, 80, 30, top, LORANGE, 11)
    b += T(170, 172, '책상', 11, MUTED)
    return svg(340, 194, b)


def fig_ex_forces():
    """예제 1: 두 칸 배치에 맞춘 좁은 그림 (1 N = 7 px)"""
    b = rect(112, 50, 54, 44, WOOD)
    b += arrow(166, 62, 236, 62, RED, 2.4) + T(242, 66, '10 N', 11, RED, 'start', 700)
    b += arrow(166, 84, 208, 84, RED, 2.4) + T(214, 88, '6 N', 11, RED, 'start', 700)
    b += arrow(112, 72, 28, 72, RED, 2.4) + T(70, 62, '12 N', 11, RED, 'middle', 700)
    b += line(40, 94, 250, 94, INK, 1.4)
    return svg(290, 104, b)


# ── 2. 돌림힘 ─────────────────────────────────────────────
def fig_door():
    b = rect(60, 70, 330, 12, '#d9c2a3', INK, 2, 1.2)
    b += circle(60, 76, 7, '#9aa7c2', INK, 1.2) + T(60, 52, '경첩(회전축)', 11, INK, weight=700)
    b += arrow(130, 18, 130, 66, RED, 2.6) + T(140, 34, I('F'), 14, RED, 'start', 700)
    b += arrow(370, 18, 370, 66, RED, 2.6) + T(380, 34, I('F'), 14, RED, 'start', 700)
    b += arc_arrow(60, 76, 26, 22, 84, PURPLE, 2.2, 8)
    b += dim(60, 130, 126, sb('r', '1'), below=False)
    b += dim(60, 370, 156, sb('r', '2'), below=False)
    b += T(225, 190, '문을 위에서 본 모습: 같은 힘이라도 경첩에서 멀리 밀수록 잘 열린다', 11, MUTED)
    return svg(460, 198, b)


def fig_torque_def():
    b = rect(50, 96, 330, 12, WOOD, INK, 2, 1.2)
    b += circle(62, 102, 6, '#9aa7c2', INK, 1.2) + T(62, 136, '회전축', 11, INK, weight=700)
    b += arrow(320, 166, 320, 111, RED, 2.6) + T(330, 156, I('F'), 14, RED, 'start', 700)
    b += line(320, 96, 320, 64, GRAY, 1, '3 3')
    b += dim(62, 320, 56, I('r') + ' : 회전축에서 힘이 작용하는 점까지의 거리', size=11)
    b += arc_arrow(62, 102, 38, -8, -72, PURPLE, 2.4)
    b += T(110, 82, '회전', 11, PURPLE, 'start', 700)
    return svg(420, 176, b)


def fig_rot_dir():
    b = ''
    for i, (title, right) in enumerate([('(가) 시계 방향 돌림힘', True), ('(나) 시계 반대 방향 돌림힘', False)]):
        ox = i * 330
        b += rect(ox + 40, 66, 240, 10, WOOD, INK, 2, 1.2) + pivot(ox + 160, 76, 16)
        x = ox + 262 if right else ox + 58
        b += arrow(x, 14, x, 64, RED, 2.6) + T(x + (10 if right else -10), 30, I('F'), 14, RED, 'start' if right else 'end', 700)
        if right:
            b += arc_arrow(ox + 160, 66, 42, -150, -34, PURPLE, 2.4)
        else:
            b += arc_arrow(ox + 160, 66, 42, -30, -146, PURPLE, 2.4)
        b += T(ox + 160, 124, title, 12, INK, weight=700)
    return svg(640, 132, b)


def fig_wrench(r_label='0.25 m', f_label='40 N'):
    hexagon = [(60 + 18 * math.cos(math.radians(a)), 80 + 18 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
    b = rect(60, 72, 250, 16, '#cfd6e4', INK, 7, 1.2)
    b += poly(hexagon, '#9aa7c2', INK, 1.2) + circle(60, 80, 5, '#fff', INK, 1)
    b += arrow(300, 18, 300, 70, RED, 2.6) + T(310, 34, f_label, 12, RED, 'start', 700)
    b += dim(60, 300, 116, r_label, below=True)
    b += T(60, 50, '볼트', 11, MUTED)
    return svg(380, 140, b)


def fig_ex_torque_sum():
    """예제 4: 두 칸 배치에 맞춘 좁은 그림 (0.1 m = 40 px)"""
    b = rect(30, 66, 270, 10, WOOD, INK, 2, 1.2) + pivot(110, 76, 16)
    b += arrow(270, 14, 270, 64, RED, 2.6) + T(280, 30, '10 N', 12, RED, 'start', 700)
    b += arrow(70, 14, 70, 64, RED, 2.6) + T(60, 30, '20 N', 12, RED, 'end', 700)
    b += dim(70, 110, 116, '0.1 m', below=False) + dim(110, 270, 116, '0.4 m', below=False)
    b += T(110, 136, '회전축', 10.5, MUTED)
    return svg(320, 142, b)


# ── 3. 평형 조건 ──────────────────────────────────────────
def seesaw(lx, rx, l_label, r_label, l_mass, r_mass, l_dim, r_dim, weights=True, formula=None):
    """시소. lx, rx: 왼쪽·오른쪽 물체의 x 좌표(회전축은 260)"""
    b = line(200, 128, 320, 128, INK, 1.4)
    b += rect(40, 100, 440, 10, WOOD, INK, 2, 1.2) + pivot(260, 110, 18)
    b += block(lx - 20, 64, 40, 36, l_mass, LBLUE, 11) + block(rx - 24, 56, 48, 44, r_mass, LORANGE, 11)
    if weights:
        b += arrow(lx, 110, lx, 160, RED, 2.4) + T(lx - 8, 152, l_label, 12, RED, 'end', 700)
        b += arrow(rx, 110, rx, 160, RED, 2.4) + T(rx + 8, 152, r_label, 12, RED, 'start', 700)
    b += dim(lx, 260, 184, l_dim) + dim(260, rx, 184, r_dim)
    if formula:
        b += T(260, 212, formula, 12.5, '#24386b', weight=700)
    return svg(520, 220 if formula else 194, b)


def fig_seesaw():
    return seesaw(110, 360, sb('m', '1') + I('g'), sb('m', '2') + I('g'), sb('m', '1'), sb('m', '2'),
                  sb('r', '1'), sb('r', '2'),
                  formula=sb('m', '1') + I('g') + ' × ' + sb('r', '1') + ' (시계 반대 방향)  =  '
                  + sb('m', '2') + I('g') + ' × ' + sb('r', '2') + ' (시계 방향)')


def fig_seesaw_num(lm, lr, rm, rr, lx=80, rx=400):
    return seesaw(lx, rx, '', '', lm, rm, lr, rr, weights=False)


def beam(L_label, a_label='A', b_label='B', obj=None, person_x=None, dims=(), forces=False, axis_mark=False,
         obj_label='', w=560, beam_w_label='막대의 무게'):
    """양 끝을 받침대로 받친 막대. obj=(x, 폭, 높이, 글자), dims=[(x1, x2, 글자, y)]"""
    b = rect(60, 96, 440, 14, WOOD, INK, 2, 1.2)
    b += pivot(72, 110, 16) + pivot(488, 110, 16) + line(40, 126, 520, 126, INK, 1.4)
    b += T(72, 146, a_label, 13, INK, weight=700) + T(488, 146, b_label, 13, INK, weight=700)
    if obj:
        ox, ow, oh, ol = obj
        b += block(ox - ow / 2, 96 - oh, ow, oh, ol, LBLUE, 11)
    if person_x is not None:
        b += person(person_x, 96, 58)
    for x1, x2, lab, y in dims:
        b += dim(x1, x2, y, lab)
    if forces:
        b += arrow(72, 176, 72, 112, RED, 2.6) + T(84, 170, sb('N', 'A'), 13, RED, 'start', 700)
        b += arrow(488, 176, 488, 112, RED, 2.6) + T(476, 170, sb('N', 'B'), 13, RED, 'end', 700)
        b += arrow(280, 103, 280, 160, RED, 2.4) + T(288, 154, beam_w_label, 11, RED, 'start', 700)
        if obj:
            b += arrow(obj[0], 96 - obj[2] / 2, obj[0], 160, RED, 2.4) + T(obj[0] - 8, 154, obj_label, 11, RED, 'end', 700)
    if axis_mark:
        b += circle(72, 103, 6, '#fff', PURPLE, 2.2) + T(72, 82, '회전축', 10.5, PURPLE, weight=700)
    return svg(w, 186, b)


def fig_beam_concept():
    return beam('', obj=(200, 44, 36, '물체'), forces=True, axis_mark=True, obj_label='물체의 무게')


def fig_beam_ex6():
    return beam('', obj=(176, 44, 36, '400 N'), dims=[(72, 176, '1 m', 30), (72, 488, '4 m (막대 무게 200 N)', 14)])


def fig_sol_ex6():
    return beam('', obj=(176, 44, 36, '400 N'), forces=True, axis_mark=True, obj_label='400 N', beam_w_label='200 N')


def fig_bridge_q3():
    return beam('', person_x=211, dims=[(72, 211, '2 m', 30), (72, 488, '6 m (다리 무게 300 N)', 12)])


# ── 4. 무게중심 ───────────────────────────────────────────
SHAPE = [(0, 0), (96, -14), (150, 24), (132, 92), (60, 118), (8, 74)]


def _centroid(pts):
    a = cx = cy = 0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        c = x0 * y1 - x1 * y0
        a += c
        cx += (x0 + x1) * c
        cy += (y0 + y1) * c
    a /= 2
    return cx / (6 * a), cy / (6 * a)


def _hang(pts, pidx, hx, hy):
    """pidx 꼭짓점에 매달면 무게중심이 그 바로 아래로 오도록 돌린다."""
    gx, gy = _centroid(pts)
    px, py = pts[pidx]
    th = math.pi / 2 - math.atan2(gy - py, gx - px)
    c, s = math.cos(th), math.sin(th)

    def tf(x, y):
        dx, dy = x - px, y - py
        return hx + c * dx - s * dy, hy + s * dx + c * dy
    return tf, tf(gx, gy)


def fig_cg_hang():
    b = ''
    for i, (pidx, title) in enumerate([(0, '(가) 점 P에 매달기'), (2, '(나) 점 Q에 매달기')]):
        hx, hy = 150 + i * 320, 44
        tf, (gx, gy) = _hang(SHAPE, pidx, hx, hy)
        b += ceiling(hx - 50, hx + 50, 18) + line(hx, 18, hx, hy, INK, 1.4)
        b += poly([tf(x, y) for x, y in SHAPE], '#e9eefb', INK, 1.4)
        b += circle(hx, hy, 3.5, INK, INK, 1)
        b += line(hx, hy, hx, hy + 200, BLUE, 1.6, '6 4')
        # 꼭짓점 이름
        for k, name in [(0, 'P'), (2, 'Q')]:
            x, y = tf(*SHAPE[k])
            b += T(x + (12 if x >= hx - 1 else -12), y + 4, name, 12, INK, 'start' if x >= hx - 1 else 'end', 700)
        if i == 1:
            # (가)에서 그은 선(P와 무게중심을 지나는 선)을 (나)의 모습에 옮겨 그린다
            g0 = _centroid(SHAPE)
            p0 = SHAPE[0]
            x1, y1 = tf(*p0)
            x2, y2 = tf(p0[0] + (g0[0] - p0[0]) * 1.9, p0[1] + (g0[1] - p0[1]) * 1.9)
            b += line(x1, y1, x2, y2, ORANGE, 1.6, '6 4')
            b += cg_dot(gx, gy, '무게중심', 'start', 10, -8)
        b += T(hx, 268, title, 12, INK, weight=700)
    b += T(320, 290, '매단 점을 지나는 연직선은 반드시 무게중심을 지난다 → 두 선이 만나는 점이 무게중심', 11, MUTED)
    return svg(640, 298, b)


def fig_cg_rod():
    b = rect(60, 76, 360, 8, '#cfd6e4', INK, 2, 1)
    b += circle(60, 80, 20, LBLUE, INK, 1.4) + T(60, 85, sb('m', '1'), 12, INK, weight=700)
    b += circle(420, 80, 14, LORANGE, INK, 1.4) + T(420, 85, sb('m', '2'), 11, INK, weight=700)
    b += pivot(180, 84, 16) + cg_dot(180, 80)
    b += T(180, 62, '무게중심', 11, DARK, weight=700)
    b += dim(60, 180, 128, sb('r', '1')) + dim(180, 420, 128, sb('r', '2'))
    b += T(240, 156, sb('m', '1') + ' = 2' + sb('m', '2') + '일 때  ' + sb('r', '1') + ' : ' + sb('r', '2') + ' = 1 : 2', 12, '#24386b', weight=700)
    return svg(480, 164, b)


def fig_rod_masses(lm, rm, L_label, lsize=20, rsize=15):
    b = ceiling(60, 420, 16)
    b += line(240, 16, 240, 70, INK, 1.4, '5 4') + T(250, 46, '실 (어디에?)', 11, MUTED, 'start')
    b += rect(60, 72, 360, 8, '#cfd6e4', INK, 2, 1)
    b += circle(60, 76, lsize, LBLUE, INK, 1.4) + T(60, 80, lm, 10, INK, weight=700)
    b += circle(420, 76, rsize, LORANGE, INK, 1.4) + T(420, 80, rm, 10, INK, weight=700)
    b += dim(60, 420, 124, L_label + ' (막대의 질량은 무시)')
    return svg(480, 140, b)


# ── 5. 안정성 ────────────────────────────────────────────
def _tilted_box(px, g, w, h, deg, fill=LBLUE):
    """밑면 오른쪽 모서리 (px, g)를 축으로 시계 방향으로 deg만큼 기울인 상자"""
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)

    def tf(x, y):
        return px + c * x - s * y, g + s * x + c * y
    corners = [tf(-w, 0), tf(0, 0), tf(0, -h), tf(-w, -h)]
    return poly(corners, fill, INK, 1.4), tf(-w / 2, -h / 2), tf(-w, 0)


def tilt_panel(ox, deg, title=None, sub=None, arcs=True, base_mark=True, w=70, h=110):
    g, px = 176, ox + 190
    shape, (cx, cy), (blx, bly) = _tilted_box(px, g, w, h, deg)
    b = line(ox + 20, g, ox + 300, g, INK, 1.6)
    if base_mark:
        b += rect(px - w, g - 3, w, 6, '#f6b36b', 'none', 1) + T(px - w / 2, g + 18, '처음 받침면', 10, '#b5651d', weight=700)
    b += shape + line(cx, cy, cx, g, BLUE, 1.6, '6 4') + cg_dot(cx, cy)
    b += arrow(cx, cy + 6, cx, cy + 44, RED, 2.4)
    b += circle(px, g, 4.5, '#fff', PURPLE, 2) + T(px + 8, g + 18, '회전축', 10, PURPLE, 'start', 700)
    if arcs:
        top_ang = -90 + deg
        if cx < px:   # 되돌아온다
            b += arc_arrow(px, g, h * 0.95, top_ang - 4, top_ang - 26, PURPLE, 2.2, 9)
        else:         # 넘어진다
            b += arc_arrow(px, g, h * 0.95, top_ang + 4, top_ang + 26, PURPLE, 2.2, 9)
    if title:
        b += T(ox + 160, 214, title, 12, INK, weight=700)
    if sub:
        b += T(ox + 160, 232, sub, 11, MUTED)
    return b


def fig_tilt():
    b = tilt_panel(0, 18, '(가) 조금 기울였을 때', '무게중심의 연직선이 받침면 안 → 되돌아온다')
    b += tilt_panel(330, 45, '(나) 많이 기울였을 때', '무게중심의 연직선이 받침면 밖 → 넘어진다')
    return svg(660, 240, b)


def fig_tilt_q5():
    return svg(330, 196, tilt_panel(0, 20, arcs=False, base_mark=False))


def fig_stability_compare():
    b = ''
    for i, (w, h, title, sub) in enumerate([(130, 64, '(가) 낮고 넓은 물체', '많이 기울여야 넘어진다 → 안정하다'),
                                            (54, 136, '(나) 높고 좁은 물체', '조금만 기울여도 넘어진다 → 불안정하다')]):
        ox = i * 330
        g = 176
        x0 = ox + 160 - w / 2
        b += line(ox + 30, g, ox + 300, g, INK, 1.6) + rect(x0, g - h, w, h, LBLUE, INK, 2, 1.4)
        cx, cy = x0 + w / 2, g - h / 2
        px = x0 + w
        b += line(cx, cy, cx, g, BLUE, 1.4, '6 4') + line(cx, cy, px, g, PURPLE, 1.8)
        b += cg_dot(cx, cy)
        th = math.degrees(math.atan2(w / 2, h / 2))
        # 각 θ 표시 (연직선과 모서리로 가는 선 사이)
        r = 24
        a0, a1 = math.radians(90), math.radians(90 - th)
        b += (f'<path d="M{cx + r * math.cos(a0):.1f},{cy + r * math.sin(a0):.1f} A{r},{r} 0 0 0 '
              f'{cx + r * math.cos(a1):.1f},{cy + r * math.sin(a1):.1f}" fill="none" stroke="{PURPLE}" stroke-width="1.6"/>')
        b += T(cx + 10, cy + 40, 'θ', 13, PURPLE, 'start', 700, halo=True)
        b += T(ox + 165, 204, title, 12, INK, weight=700) + T(ox + 165, 222, sub, 11, MUTED)
        b += T(ox + 165, 18, f'넘어지기 시작하는 각 θ ≈ {round(th)}°', 11, PURPLE, weight=700)
    return svg(660, 230, b)


def truck(ox, heavy_bottom, title):
    g = 170
    b = line(ox + 10, g, ox + 310, g, INK, 1.6)
    b += rect(ox + 40, 118, 190, 14, '#9aa7c2', INK, 2, 1.2)               # 짐칸 바닥
    b += rect(ox + 232, 86, 56, 46, '#cfe0ff', INK, 6, 1.2)                 # 운전석
    b += rect(ox + 250, 94, 26, 16, '#fff', INK, 2, 1)
    for x in (ox + 80, ox + 190, ox + 262):
        b += circle(x, 150, 15, INK, INK, 1) + circle(x, 150, 5, '#fff', '#fff', 1)
    heavy, light = ('#7d8597', '#fde3c8')
    rows = [(heavy, '무거운 짐'), (light, '가벼운 짐')] if heavy_bottom else [(light, '가벼운 짐'), (heavy, '무거운 짐')]
    for k, (col, lab) in enumerate(rows):
        y = 118 - 40 * (k + 1)
        b += rect(ox + 50, y, 170, 40, col, INK, 2, 1.2) + T(ox + 62, y + 25, lab, 11, '#fff' if col == heavy else INK, 'start', 700)
    b += cg_dot(ox + 150, 98 if heavy_bottom else 66)
    b += T(ox + 160, 196, title, 12, INK, weight=700)
    return b


def fig_trucks():
    return svg(660, 204, truck(0, True, '(가) 무거운 짐을 아래에') + truck(335, False, '(나) 무거운 짐을 위에'))


def crane(cw_label, load_label, r1_label, r2_label, forces=True, title=None):
    g = 250
    b = line(150, g, 590, g, INK, 1.6) + rect(272, g - 14, 56, 14, '#9aa7c2', INK, 1, 1.2)
    # 탑 (격자)
    b += rect(288, 70, 24, g - 84, 'none', INK, 0, 1.4)
    for y in range(70, g - 20, 24):
        b += line(288, y, 312, y + 24, INK, 0.9) + line(312, y, 288, y + 24, INK, 0.9)
    # 팔(지브)
    b += rect(140, 62, 430, 10, '#f2c14e', INK, 1, 1.2) + rect(290, 40, 20, 22, '#f2c14e', INK, 1, 1)
    b += rect(290, 72, 28, 18, '#cfe0ff', INK, 2, 1)  # 운전석
    # 평형추
    b += rect(152, 72, 52, 44, '#7d8597', INK, 2, 1.2) + T(178, 99, cw_label, 11, '#fff', weight=700)
    # 짐
    b += line(520, 72, 520, 170, INK, 1.2) + rect(496, 170, 48, 40, LORANGE, INK, 2, 1.2) + T(520, 195, load_label, 11, INK, weight=700)
    b += dim(178, 300, 28, r1_label) + dim(300, 520, 28, r2_label)
    if forces:
        b += arrow(178, 118, 178, 168, RED, 2.4) + T(170, 160, '평형추의 무게', 11, RED, 'end', 700)
        b += arrow(520, 212, 520, 246, RED, 2.4) + T(530, 238, '짐의 무게', 11, RED, 'start', 700)
    if title:
        b += T(370, 276, title, 11.5, '#24386b', weight=700)
    return svg(640, 286 if title else 262, b)


def fig_crane():
    return crane('평형추', '짐', sb('r', '1'), sb('r', '2'),
                 title='평형추의 무게 × ' + sb('r', '1') + ' = 짐의 무게 × ' + sb('r', '2') + ' 이면 팔이 기울지 않는다')


def fig_crane_num(cw, load, r1, r2):
    return crane(cw, load, r1, r2, forces=False)


def fig_toys():
    b = line(20, 196, 300, 196, INK, 1.6)
    # (가) 오뚝이: 아랫부분 반지름 R인 공 모양, 무게중심이 공의 중심보다 아래
    R, alpha, d = 48, math.radians(24), 22
    cx, cy = 150, 196 - R
    ux, uy = math.sin(alpha), -math.cos(alpha)           # 몸의 위쪽 방향
    hx, hy = cx + ux * (R + 20), cy + uy * (R + 20)
    b += circle(hx, hy, 24, '#ffd6d6', INK, 1.4)
    b += circle(hx - 8 * math.cos(alpha), hy - 8 * math.sin(alpha) - 2, 2.6, INK, INK, 1)
    b += circle(hx + 8 * math.cos(alpha), hy + 8 * math.sin(alpha) - 2, 2.6, INK, INK, 1)
    b += circle(cx, cy, R, '#f7a8a8', INK, 1.4)
    gx, gy = cx - ux * d, cy - uy * d
    b += line(cx, 196, cx, 120, GRAY, 1.2, '4 3')
    b += circle(cx, 196, 4, '#fff', PURPLE, 2) + cg_dot(gx, gy)
    b += arrow(gx, gy + 6, gx, gy + 27, RED, 2.4, 8)
    b += arc_arrow(cx, 196, 152, -60, -82, PURPLE, 2.2, 9) + T(162, 40, '되돌아온다', 10.5, PURPLE, 'end', 700)
    b += line(86, 142, gx - 6, gy - 3, DARK, 1)
    b += T(60, 120, '무게중심이', 10.5, DARK, 'middle', 700) + T(60, 135, '아주 낮다', 10.5, DARK, 'middle', 700)
    b += T(160, 224, '(가) 오뚝이: 기울여도 되돌아온다', 12, INK, weight=700)
    # (나) 기울어진 탑 (기울기는 과장)
    ox = 330
    b += line(ox + 20, 196, ox + 300, 196, INK, 1.6)
    w, h, deg = 54, 170, 9
    a = math.radians(deg)
    px = ox + 186

    def tf(x, y):
        return px + math.cos(a) * x - math.sin(a) * y, 196 + math.sin(a) * x + math.cos(a) * y
    b += poly([tf(-w, 0), tf(0, 0), tf(0, -h), tf(-w, -h)], '#f3efe4', INK, 1.4)
    for k in range(1, 7):
        x1, y1 = tf(-w, -h * k / 7)
        x2, y2 = tf(0, -h * k / 7)
        b += line(x1, y1, x2, y2, GRAY, 1)
    gx, gy = tf(-w / 2, -h / 2)
    b += line(gx, gy, gx, 196, BLUE, 1.6, '6 4') + cg_dot(gx, gy)
    b += rect(px - w, 193, w, 6, '#f6b36b', 'none', 1)
    b += T(ox + 165, 224, '(나) 기울어진 탑: 연직선이 밑면 안에 있다', 12, INK, weight=700)
    b += T(ox + 165, 242, '(기울기는 실제보다 크게 그렸다)', 10, MUTED)
    return svg(660, 250, b)


# ── 단원 마무리 ───────────────────────────────────────────
def fig_hang2():
    b = ceiling(40, 460, 16)
    b += line(70, 16, 70, 80, INK, 1.4) + line(430, 16, 430, 80, INK, 1.4)
    b += T(60, 50, '실 1', 11, MUTED, 'end') + T(440, 50, '실 2', 11, MUTED, 'start')
    b += rect(60, 80, 380, 12, WOOD, INK, 2, 1.2)
    b += line(160, 92, 160, 112, INK, 1.2) + block(140, 112, 40, 30, '20 N', LBLUE, 10.5)
    b += dim(70, 160, 172, '0.5 m') + dim(70, 430, 196, '2 m (막대 무게 40 N)')
    return svg(500, 204, b)
