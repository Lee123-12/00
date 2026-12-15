"""Ⅱ-4 분자의 구조와 물질의 성질: 그림

색 약속: δ+ 빨강, δ− 파랑, 결합의 쌍극자 모멘트 = 보라 화살표(Ⅱ-2와 같다, 꼬리에 + 표시),
분자 전체의 쌍극자 모멘트(합) = 굵은 짙은 보라 화살표. 극성 분자 = 주황 이름표, 무극성 분자 = 회색 이름표.
물 = 연파랑, 헥세인 = 연노랑, 아이오딘이 녹은 헥세인 = 보라, 황산 구리(II) 수용액 = 파랑.
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u2_1 import WATER, WATER_D
from units.fig_u2_2 import DIP, dl, dtext, _dmol
from units.fig_u2_3 import vsepr, dirs, lewis, struct

NET = '#4b2a80'          # 분자 전체의 쌍극자 모멘트
POLAR = ORANGE           # 극성 분자 이름표
NONPOLAR = '#7d8799'     # 무극성 분자 이름표
HEX, HEX_D = '#fdf4cf', '#d9b84a'        # 헥세인
IODINE = '#c7a0de'                       # 아이오딘이 녹은 헥세인
CUSO4 = '#86b4e8'                        # 황산 구리(II) 수용액


def darrow(x1, y1, x2, y2, color=DIP, w=2.0, head=8):
    """쌍극자 모멘트 화살표: (x1, y1) = δ+ 쪽 꼬리(+ 표시), (x2, y2) = δ− 쪽 머리"""
    L = math.hypot(x2 - x1, y2 - y1) or 1
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    px, py = -uy, ux
    tx, ty = x1 + ux * 6, y1 + uy * 6
    return arrow(x1, y1, x2, y2, color, w, head) + line(tx - px * 5.5, ty - py * 5.5, tx + px * 5.5, ty + py * 5.5, color, w)


def tag(x, y, text, color, anchor='start'):
    """극성 분자·무극성 분자 이름표"""
    w = 11 * len(text) + 14
    x0 = x if anchor == 'start' else x - w / 2
    return rect(x0, y - 13, w, 19, '#fff', color, 9, 1.4) + T(x0 + w / 2, y + 1, text, 10.5, color, weight=700)


def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 10, 148, 56, '#fff', color, 9, 2)
                + T(x + 74, 34, title, 12.5, color, weight=700) + T(x + 74, 53, subt, 10, MUTED))
    b = node_(2, '① 결합의 극성', 'Ⅱ-2: 전기 음성도 차이', RED)
    b += node_(168, '② 분자의 모양', 'Ⅱ-3: 전자쌍 반발 이론', BLUE)
    b += node_(334, '③ 분자의 극성', '쌍극자 모멘트의 합', PURPLE)
    b += node_(500, '④ 물질의 성질', '전기장·용해성·끓는점', ORANGE)
    b += T(159, 42, '+', 16, MUTED, weight=700)
    for x in (316, 482):
        b += arrow(x + 1, 38, x + 17, 38, MUTED, 1.6, 6)
    b += line(4, 76, 646, 76, INK, 1.2)
    b += T(325, 93, '결합의 극성과 분자의 모양을 함께 보면 분자의 극성을 알 수 있고, 분자의 극성은 물질의 성질에 영향을 준다', 10.5, INK, weight=700)
    return svg(650, 100, b)


# ── 1. 분자의 극성 ────────────────────────────────────────
def fig_sum():
    """결합의 쌍극자 모멘트를 더하여 분자의 극성을 판단한다: 이산화 탄소와 물"""
    b = ''
    y = 66
    # (가) CO2
    b += bond(62, y, 130, y, 2, 4) + bond(130, y, 198, y, 2, 4)
    b += ball(62, y, 17, 'O') + ball(130, y, 17, 'C') + ball(198, y, 17, 'O')
    b += dtext(62, y - 26, '−', 12) + dtext(130, y - 26, '+', 12) + dtext(198, y - 26, '−', 12)
    b += darrow(122, y + 32, 70, y + 32) + darrow(138, y + 32, 190, y + 32)
    b += T(262, y - 6, '크기가 같고', 10, MUTED) + T(262, y + 9, '방향이 반대', 10, MUTED)
    b += T(262, y + 30, '합 = 0', 13, NET, weight=700)
    b += T(150, 138, '(가) 이산화 탄소(' + chs('CO2', 11) + '): 무극성 분자', 11, INK, weight=700)
    b += line(320, 14, 320, 150, '#d5dae3', 1.2)
    # (나) H2O
    ox, oy, L = 450, 44, 62
    h = math.radians(52.25)
    hs = [(ox - L * math.sin(h), oy + L * math.cos(h)), (ox + L * math.sin(h), oy + L * math.cos(h))]
    for hx, hy in hs:
        b += bond(ox, oy, hx, hy, 1, 4)
    b += ball(ox, oy, 17, 'O') + ''.join(ball(hx, hy, 11, 'H') for hx, hy in hs)
    b += dtext(ox + 30, oy - 8, '−', 12)
    b += dtext(hs[0][0] - 22, hs[0][1] + 14, '+', 12) + dtext(hs[1][0] + 22, hs[1][1] + 14, '+', 12)
    for k, (hx, hy) in enumerate(hs):
        ux, uy = (ox - hx) / L, (oy - hy) / L
        nx, ny = (-uy, ux) if k == 0 else (uy, -ux)
        off = 15
        b += darrow(hx + nx * off + ux * 10, hy + ny * off + uy * 10, ox + nx * off - ux * 16, oy + ny * off - uy * 16)
    b += darrow(ox, oy + 74, ox, oy + 26, NET, 3.4, 12)
    b += T(ox + 10, oy + 70, '합', 11, NET, 'start', 700)
    b += T(578, y - 6, '두 화살표가 모두', 10, MUTED) + T(578, y + 9, '위쪽(O 쪽)을 향함', 10, MUTED)
    b += T(578, y + 30, '합 ≠ 0', 13, NET, weight=700)
    b += T(470, 138, '(나) 물(' + chs('H2O', 11) + '): 극성 분자', 11, INK, weight=700)
    # 범례
    b += darrow(170, 168, 200, 168) + T(208, 172, '결합의 쌍극자 모멘트', 10, DIP, 'start', 700)
    b += darrow(360, 168, 390, 168, NET, 3.4, 11) + T(398, 172, '분자 전체의 쌍극자 모멘트(합)', 10, NET, 'start', 700)
    return svg(640, 180, b)


def _model(cx, cy, s, center, ligs, orders=None, pitch=0, yaw=0):
    m, P = vsepr(cx, cy, s, center, ligs, yaw=yaw, pitch=pitch, orders=orders)
    return m


def fig_same_shape():
    """모양이 같아도 결합한 원자가 다르면 극성이 달라진다"""
    b = ''
    cols = (110, 320, 530)
    for cx, name in zip(cols, ('직선형', '평면 삼각형', '사면체')):
        b += T(cx, 13, name, 11, INK, weight=700)
    # 띠 배경
    b += rect(2, 20, 636, 104, '#f6f7f9', 'none', 8, 0) + rect(2, 130, 636, 114, '#fff7ef', 'none', 8, 0)
    b += tag(10, 37, '무극성 분자', NONPOLAR) + tag(10, 147, '극성 분자', POLAR)
    s = 40
    y1, y2 = 68, 180
    # 무극성: CO2, BF3, CH4
    b += _model(cols[0], y1, s, 'C', [('O', (-1, 0, 0)), ('O', (1, 0, 0))], [2, 2])
    b += _model(cols[1], y1 + 2, s, 'B', [('F', v) for v in dirs(3)])
    b += _model(cols[2], y1 + 2, s, 'C', [('H', v) for v in dirs(4, 100)], pitch=14)
    for cx, f in zip(cols, ('CO2', 'BF3', 'CH4')):
        b += T(cx, 116, chs(f, 11.5) + '  합 = 0', 11, INK, weight=700)
    # 극성: HCN, HCHO, CH3Cl
    b += _model(cols[0], y2, s, 'C', [('H', (-1, 0, 0)), ('N', (1, 0, 0))], [1, 3])
    b += darrow(cols[0] - 32, y2 + 28, cols[0] + 38, y2 + 28, NET, 3.2, 11)
    v3 = [(0, 1, 0), (math.cos(math.radians(212)), math.sin(math.radians(212)), 0),
          (math.cos(math.radians(328)), math.sin(math.radians(328)), 0)]
    b += _model(cols[1], y2 + 4, s, 'C', [('O', v3[0]), ('H', v3[1]), ('H', v3[2])], [2, 1, 1])
    b += darrow(cols[1] + 58, y2 + 24, cols[1] + 58, y2 - 28, NET, 3.2, 11)
    v4 = dirs(4, 100)
    b += _model(cols[2], y2 + 4, s, 'C', [('Cl', v4[0])] + [('H', v) for v in v4[1:]], pitch=14)
    b += darrow(cols[2] + 58, y2 + 24, cols[2] + 58, y2 - 28, NET, 3.2, 11)
    for cx, f in zip(cols, ('HCN', 'HCHO', 'CH3Cl')):
        b += T(cx, 236, chs(f, 11.5), 11.5, INK, weight=700)
    return svg(640, 246, b)


# ── 2. 분자의 극성과 물질의 성질 ──────────────────────────────
def _burette(x, top, fill, stroke, h=92):
    """뷰렛 아랫부분(액체가 든 관, 꼭지, 끝). 끝은 top + h + 22에 있다."""
    b = rect(x - 8, top, 16, h, fill, '#8a94a6', 2, 1.2)
    b += rect(x - 14, top + h, 28, 7, '#c9ced8', '#6b7385', 2, 1)
    b += poly([(x - 5, top + h + 7), (x + 5, top + h + 7), (x + 2, top + h + 22), (x - 2, top + h + 22)], '#eef0f4', '#8a94a6', 1)
    return b


def _rod(x, y, w=86, sign='−'):
    col = BLUE if sign == '−' else RED
    b = rect(x, y, w, 12, '#eef1f6', '#8a94a6', 6, 1.2)
    for k in range(5):
        b += T(x + 10 + k * (w - 20) / 4, y + 10, sign, 11, col, weight=700)
    return b


def _water_mol(x, y, ang, s=1.0):
    """작은 물 분자(O 빨강, H 흰색). ang = O에서 두 H 사이 방향(도), 0 = 오른쪽"""
    b = ''
    for d in (-52, 52):
        a = math.radians(ang + d)
        b += circle(x + 9 * s * math.cos(a), y + 9 * s * math.sin(a), 4.2 * s, '#f4f5f8', '#9aa3b5', 0.9)
    return b + circle(x, y, 6.5 * s, '#d9534f', '#a33a37', 0.9)


def fig_stream():
    """대전체를 가까이 할 때 물줄기와 헥세인 줄기"""
    b = ''
    # (가) 물
    bx, top = 64, 10
    b += _burette(bx, top, WATER, WATER_D)
    b += f'<path d="M{bx},{top + 114} C{bx},{top + 146} {bx + 8},{top + 170} {bx + 30},{top + 204}" fill="none" stroke="{WATER_D}" stroke-width="3.2" stroke-linecap="round"/>'
    b += _rod(bx + 40, top + 150)
    b += T(bx + 83, top + 182, '(−)대전체', 10, BLUE, weight=700)
    # 확대 그림
    cx, cy, R = 250, 96, 50
    b += line(bx + 18, top + 168, cx - R + 4, cy + 14, MUTED, 0.9, '3 3')
    b += circle(cx, cy, R, '#eef5fd', '#8fb4e3', 1.2)
    b += f'<path d="M{cx + 30},{cy - 40} A{R},{R} 0 0 1 {cx + 30},{cy + 40} Z" fill="#e3e8f2"/>'
    for k in range(3):
        b += T(cx + 40, cy - 18 + k * 20, '−', 12, BLUE, weight=700)
    for mx, my in ((cx - 22, cy - 24), (cx - 26, cy + 2), (cx - 20, cy + 28), (cx + 6, cy - 12), (cx + 4, cy + 16)):
        b += _water_mol(mx, my, 0)
    b += T(cx, cy + R + 16, dl('+', 9.5) + ' 쪽(H)이 대전체를 향한다', 9.5, MUTED)
    b += T(150, 242, '(가) 물(극성 분자): 대전체 쪽으로 휜다', 10.5, INK, weight=700)
    b += line(330, 10, 330, 248, '#d5dae3', 1.2)
    # (나) 헥세인
    bx = 430
    b += _burette(bx, top, HEX, HEX_D)
    b += line(bx, top + 114, bx, top + 206, HEX_D, 3.2)
    b += _rod(bx + 40, top + 150)
    b += T(bx + 83, top + 182, '(−)대전체', 10, BLUE, weight=700)
    b += T(485, 242, '(나) 헥세인(무극성 분자): 곧게 떨어진다', 10.5, INK, weight=700)
    return svg(640, 250, b)


def _tube(x, top, upper, lower, w=34, h=124, split=0.48):
    """시험관과 두 액체 층. upper = 위층 색(헥세인), lower = 아래층 색(물)"""
    r = w / 2
    bot = top + h - r
    ys = top + 22 + (h - 22) * split
    b = f'<path d="M{x - r + 1},{ys} V{bot} A{r - 1},{r - 1} 0 0 0 {x + r - 1},{bot} V{ys} Z" fill="{lower}"/>'
    b += rect(x - r + 1, top + 22, w - 2, ys - top - 22, upper, 'none', 0, 0)
    b += line(x - r + 1, ys, x + r - 1, ys, '#9aa3b5', 0.8)
    b += f'<path d="M{x - r},{top} V{bot} A{r},{r} 0 0 0 {x + r},{bot} V{top}" fill="none" stroke="#6b7385" stroke-width="1.4"/>'
    return b, ys


def fig_layers():
    """물과 헥세인의 두 층에 아이오딘과 황산 구리(II)를 넣었을 때"""
    b = ''
    top = 10
    specs = [(100, HEX, WATER, '(가) 물과 헥세인', ''),
             (320, IODINE, WATER, '(나) 아이오딘을 넣고 흔든 뒤', '헥세인 층이 보라색'),
             (540, HEX, CUSO4, '(다) 황산 구리(II)를 넣고 흔든 뒤', '물 층이 파란색')]
    for x, up, low, cap, note in specs:
        t, ys = _tube(x, top, up, low)
        b += t
        b += line(x + 18, ys - 22, x + 30, ys - 22, MUTED, 0.9) + T(x + 34, ys - 18, '헥세인', 10, MUTED, 'start')
        b += line(x + 18, ys + 30, x + 30, ys + 30, MUTED, 0.9) + T(x + 34, ys + 34, '물', 10, MUTED, 'start')
        b += T(x, 160, cap, 10.5, INK, weight=700)
        if note:
            b += T(x, 177, note, 10, PURPLE if 'I' in cap or '아이오딘' in cap else BLUE, weight=700)
    b += T(100, 177, '섞이지 않고 두 층(헥세인이 위)', 10, MUTED)
    return svg(640, 184, b)


def fig_bp():
    """몰 질량이 비슷한 극성 분자와 무극성 분자의 끓는점, 분자 사이의 인력"""
    b = ''
    x0, x1, yb, yt = 58, 318, 176, 36       # yb = −200 °C, yt = 0 °C
    k = (yb - yt) / 200

    def Y(t):
        return yb - (t + 200) * k
    for t in (-200, -150, -100, -50, 0):
        b += line(x0, Y(t), x1, Y(t), '#e3e7ee', 1) + T(x0 - 6, Y(t) + 4, f'{t}'.replace('-', '−'), 9.5, MUTED, 'end')
    b += T(x0 - 6, yt - 12, '끓는점(°C)', 10, MUTED, 'end')
    data = [(112, 'O2', -183, False), (152, 'H2S', -60, True), (226, 'SiH4', -112, False), (266, 'PH3', -88, True)]
    for x, f, t, pol in data:
        col = POLAR if pol else '#9aa3b5'
        b += f'<path d="M{x - 13},{yb} V{Y(t) + 4} Q{x - 13},{Y(t)} {x - 9},{Y(t)} H{x + 9} Q{x + 13},{Y(t)} {x + 13},{Y(t) + 4} V{yb} Z" fill="{col}"/>'
        b += T(x, Y(t) - 6, f'{t}'.replace('-', '−'), 10, INK, weight=700)
        b += T(x, yb + 15, chs(f, 10.5), 10.5, INK, weight=700)
    b += line(x0, yb, x1, yb, '#6b7385', 1.2)
    b += T(132, yb + 31, '몰 질량 32, 34 g/mol', 9.5, MUTED) + T(246, yb + 31, '몰 질량 32, 34 g/mol', 9.5, MUTED)
    b += rect(80, 6, 12, 10, '#9aa3b5', 'none', 2, 0) + T(96, 15, '무극성 분자', 10, MUTED, 'start')
    b += rect(176, 6, 12, 10, POLAR, 'none', 2, 0) + T(192, 15, '극성 분자', 10, POLAR, 'start', 700)
    # 분자 사이의 인력
    b += line(346, 12, 346, 206, '#d5dae3', 1.2)
    b += T(495, 22, '극성 분자: δ+와 δ−가 서로 끌어당긴다', 10, INK, weight=700)
    for r_ in range(2):
        for c_ in range(3):
            x, y = 410 + c_ * 72, 50 + r_ * 40
            b += _dmol(x, y, 0, 15, 8.5, 9)
            if c_ < 2:
                b += line(x + 16, y, x + 41, y, PURPLE, 1.2, '3 2.5')
        if r_ == 0:
            for c_ in range(3):
                b += line(410 + c_ * 72 - 7, 59, 410 + c_ * 72 + 7, 81, PURPLE, 1.2, '3 2.5')
    b += T(495, 128, '무극성 분자: 끌어당기는 힘이 약하다', 10, INK, weight=700)
    for r_ in range(2):
        for c_ in range(3):
            x, y = 410 + c_ * 72 + (8 if r_ else 0), 150 + r_ * 34
            b += f'<ellipse cx="{x}" cy="{y}" rx="15" ry="8.5" fill="#eef0f4" stroke="#8a94a6" stroke-width="1"/>'
    return svg(640, 212, b)


# ── 3. 분자의 구조와 생활 속 물질 ──────────────────────────────
def _soap(hx, hy, ang, L=30, r=5.5):
    """비누 분자: 극성 머리(원) + 무극성 꼬리(지그재그). ang = 머리에서 꼬리 방향(도)"""
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    px, py = -uy, ux
    pts = []
    n = 8
    for i in range(n + 1):
        d = r + i * (L - r) / n
        z = 2.6 * (1 if i % 2 else -1) if 0 < i < n else 0
        pts.append(f'{hx + ux * d + px * z:.1f},{hy + uy * d + py * z:.1f}')
    b = f'<polyline points="{" ".join(pts)}" fill="none" stroke="#6b7385" stroke-width="1.6" stroke-linejoin="round"/>'
    return b + circle(hx, hy, r, '#f2a57a', '#c0662f', 1.1)


def fig_soap():
    """비누 분자의 구조와 기름때를 씻어 내는 원리"""
    b = ''
    # (가) 비누 분자 하나
    hx, hy = 60, 60
    a_pts = []
    for i in range(13):
        a_pts.append(f'{hx + 14 + i * 16:.0f},{hy + (6 if i % 2 else -6)}')
    b += f'<polyline points="{" ".join(a_pts)}" fill="none" stroke="#6b7385" stroke-width="3" stroke-linejoin="round"/>'
    b += circle(hx, hy, 14, '#f2a57a', '#c0662f', 1.4)
    b += f'<path d="M{hx - 16},{hy + 26} h32" stroke="{ORANGE}" stroke-width="1.4"/>'
    b += T(hx, hy + 42, '극성 부분', 10.5, ORANGE, weight=700) + T(hx, hy + 57, '물과 친하다', 9.5, MUTED)
    b += f'<path d="M{hx + 24},{hy + 26} h184" stroke="#6b7385" stroke-width="1.4"/>'
    b += T(hx + 116, hy + 42, '무극성 부분(탄소와 수소로 된 긴 사슬)', 10.5, '#4a5263', weight=700)
    b += T(hx + 116, hy + 57, '기름과 친하다', 9.5, MUTED)
    b += T(150, 168, '(가) 비누 분자', 10.5, INK, weight=700)
    b += line(316, 10, 316, 176, '#d5dae3', 1.2)
    # (나) 기름때를 둘러싼 비누 분자
    b += rect(336, 10, 296, 142, WATER, 'none', 10, 0)
    cx, cy, R = 484, 80, 32
    b += circle(cx, cy, R, '#f7d774', '#c9a43a', 1.2)
    b += T(cx, cy + 4, '기름때', 10.5, '#7a5d0e', weight=700)
    for i in range(14):
        ang = i * 360 / 14
        a = math.radians(ang)
        b += _soap(cx + (R + 12) * math.cos(a), cy + (R + 12) * math.sin(a), ang + 180, 26)
    b += T(360, 30, '물', 11, '#3d63b8', 'start', 700)
    b += T(484, 168, '(나) 꼬리는 기름때 속으로, 머리는 물 쪽으로', 10.5, INK, weight=700)
    return svg(640, 176, b)


def fig_microwave():
    """전자레인지: 방향이 빠르게 바뀌는 전기장 속에서 물 분자가 회전한다"""
    b = ''
    for k, (x0, left, right) in enumerate(((20, '+', '−'), (346, '−', '+'))):
        cl, cr = (RED, BLUE) if left == '+' else (BLUE, RED)
        b += rect(x0, 14, 8, 88, mix(cl, '#ffffff', 0.55), cl, 1, 1.2) + rect(x0 + 266, 14, 8, 88, mix(cr, '#ffffff', 0.55), cr, 1, 1.2)
        b += T(x0 + 4, 116, left, 13, cl, weight=700) + T(x0 + 270, 116, right, 13, cr, weight=700)
        ang = 0 if left == '+' else 180      # H 쪽이 (−)극을 향한다
        for r_ in range(2):
            for c_ in range(4):
                b += _water_mol(x0 + 52 + c_ * 56 + (14 if r_ else 0), 38 + r_ * 40, ang, 1.15)
    b += arrow(296, 58, 340, 58, PURPLE, 2, 8) + arrow(340, 66, 296, 66, PURPLE, 2, 8)
    b += T(157, 134, '(가) 전기장의 방향이 한쪽일 때', 10.5, INK, weight=700)
    b += T(483, 134, '(나) 전기장의 방향이 바뀌면 분자가 돈다', 10.5, INK, weight=700)
    return svg(640, 142, b)


def fig_isomers():
    """분자식은 같지만 구조가 다른 에탄올과 다이메틸 에테르"""
    y = 58
    eth = [('C', 70, y), ('C', 126, y), ('O', 182, y), ('H', 226, y), ('H', 28, y), ('H', 70, y - 40), ('H', 70, y + 40),
           ('H', 126, y - 40), ('H', 126, y + 40)]
    eb = [(0, 1, 1), (1, 2, 1), (2, 3, 1), (0, 4, 1), (0, 5, 1), (0, 6, 1), (1, 7, 1), (1, 8, 1)]
    b = struct(eth, eb, lone=[(2, 270), (2, 90)], size=17)
    eth2 = [('C', 400, y), ('O', 456, y), ('C', 512, y), ('H', 358, y), ('H', 400, y - 40), ('H', 400, y + 40),
            ('H', 554, y), ('H', 512, y - 40), ('H', 512, y + 40)]
    eb2 = [(0, 1, 1), (1, 2, 1), (0, 3, 1), (0, 4, 1), (0, 5, 1), (2, 6, 1), (2, 7, 1), (2, 8, 1)]
    b += struct(eth2, eb2, lone=[(1, 270), (1, 90)], size=17)
    b += T(128, 126, '(가) 에탄올', 11, INK, weight=700) + T(456, 126, '(나) 다이메틸 에테르', 11, INK, weight=700)
    b += T(128, 142, '분자식 ' + chs('C2H6O', 10) + ', O–H가 있다', 10, MUTED) + T(456, 142, '분자식 ' + chs('C2H6O', 10) + ', O가 두 C 사이에 있다', 10, MUTED)
    b += line(300, 10, 300, 146, '#d5dae3', 1.2)
    return svg(640, 150, b)


# ── 문제 그림 ─────────────────────────────────────────────
def fig_q_lewis():
    """문제: 분자 (가)~(다)의 루이스 전자점식(가상의 원소 W~Z와 수소)"""
    b = ''
    y = 34
    sz = 15
    b += lewis([('X', 54, y), ('Y', 12, y), ('Y', 96, y)], [(0, 1, 2), (0, 2, 2)],
               [(1, 270), (1, 90), (2, 270), (2, 90)], size=sz)
    b += T(54, 98, '(가)', 11, INK, weight=700)
    b += lewis([('Y', 166, y), ('H', 130, y), ('H', 202, y)], [(0, 1, 1), (0, 2, 1)], [(0, 270), (0, 90)], size=sz)
    b += T(166, 98, '(나)', 11, INK, weight=700)
    cx = 276
    b += lewis([('Z', cx, y - 4), ('W', cx - 40, y - 4), ('W', cx + 40, y - 4), ('W', cx, y + 32)], [(0, 1, 1), (0, 2, 1), (0, 3, 1)],
               [(1, 270), (1, 180), (1, 90), (2, 270), (2, 0), (2, 90), (3, 180), (3, 0), (3, 90)], size=sz)
    b += T(cx, 98, '(다)', 11, INK, weight=700)
    return svg(326, 104, b)


def fig_q_stream():
    """문제: 액체 A, B의 줄기에 (−)대전체를 가까이 했을 때"""
    b = ''
    top = 4
    for bx, bend, name in ((34, True, 'A'), (164, False, 'B')):
        b += _burette(bx, top, '#eef0f4', '#8a94a6', 28)
        tip = top + 50
        if bend:
            b += f'<path d="M{bx},{tip} C{bx},{tip + 22} {bx + 6},{tip + 40} {bx + 24},{tip + 62}" fill="none" stroke="#7d8799" stroke-width="3" stroke-linecap="round"/>'
        else:
            b += line(bx, tip, bx, tip + 64, '#7d8799', 3)
        b += _rod(bx + 32, tip + 26, 62)
        b += T(bx + 12, tip + 82, f'액체 {name}', 11, INK, weight=700)
    return svg(262, 140, b)


def fig_q_layers():
    """문제: 물과 헥세인의 두 층에 물질 X, Y를 각각 넣고 흔든 뒤"""
    b = ''
    for x, up, low, cap in ((52, '#f3c1d3', WATER, '(가) X를 넣었을 때'), (170, HEX, '#a9dcb4', '(나) Y를 넣었을 때')):
        t, ys = _tube(x, 6, up, low, 32, 118)
        b += t
        b += line(x + 17, ys - 20, x + 27, ys - 20, MUTED, 0.9) + T(x + 30, ys - 16, '헥세인', 9.5, MUTED, 'start')
        b += line(x + 17, ys + 28, x + 27, ys + 28, MUTED, 0.9) + T(x + 30, ys + 32, '물', 9.5, MUTED, 'start')
        b += T(x + 14, 146, cap, 10, INK, weight=700)
    return svg(250, 152, b)
