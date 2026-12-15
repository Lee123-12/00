"""Ⅳ-2 몰 농도와 용액 만들기: 그림

색 약속: 용질 입자(점) = 초록(Ⅰ-2에서 '몰'의 색. 점 하나가 정해진 양(mol)을 나타낸다), 용액 = 연파랑(Ⅱ-1과 같다).
몰을 중심으로 한 환산은 Ⅰ-2의 색(몰 초록, 입자 수 파랑, 질량 주황, 기체의 부피 보라)에 용액(몰 농도와 부피) 청록을 더한다.
이온은 Ⅳ-1처럼 회색 원(반응에 참여하지 않는 이온)으로 그린다. 황산 구리(Ⅱ) 수용액은 진할수록 진한 파랑.
"""
import math

from draw import *  # noqa: F401,F403
from draw import _gid
from units.fig_u2_1 import WATER, WATER_D
from units.fig_u3_1 import GLASS, _dropper, _drop
from units.fig_u4_1 import _beaker, ion_c

MOLE, COUNT, MASS, VOL, SOLN = GREEN, BLUE, ORANGE, PURPLE, TEAL
DOT, DOT_E = '#43a96f', '#1f6b43'      # 용질 입자
CU1, CU1_D = '#86b9ec', '#4f86c4'      # 0.1 M 황산 구리(Ⅱ) 수용액
CU2, CU2_D = '#d6e8fa', '#9dbfe6'      # 0.01 M 황산 구리(Ⅱ) 수용액
STOP, STOP_D = '#c9ced8', '#6b7385'    # 마개, 저울
SEP = '#d5dae4'                        # 칸 나눔 점선


def dot(x, y, r=5.0):
    return circle(round(x, 1), round(y, 1), r, DOT, DOT_E, 1)


_JIT = [(0.16, -0.2), (-0.18, 0.14), (0.08, 0.22), (-0.14, -0.12), (0.22, 0.04), (-0.06, -0.22),
        (0.18, 0.18), (-0.22, 0.02), (0.04, 0.12), (-0.1, -0.18), (0.14, -0.06), (-0.18, 0.2)]


def _scatter(n, x0, y0, x1, y1, cols):
    """사각형 영역 안에 n개를 고르게(조금씩 흐트러지게) 놓을 자리. 줄마다 조금씩 엇갈린다."""
    rows = math.ceil(n / cols)
    cw, rh = (x1 - x0) / cols, (y1 - y0) / rows
    pts = []
    for k in range(n):
        r, c = divmod(k, cols)
        in_row = min(cols, n - r * cols)
        off = (cols - in_row) * cw / 2
        jx, jy = _JIT[k % len(_JIT)]
        shift = 0.14 if r % 2 else -0.06
        pts.append((x0 + off + (c + 0.5 + jx + shift) * cw, y0 + (r + 0.5 + jy) * rh))
    return pts


def _dots(n, x0, y0, x1, y1, cols, r=5.0):
    return ''.join(dot(x, y, r) for x, y in _scatter(n, x0, y0, x1, y1, cols))


def _in_beaker(cx, top, w, h, level, n, cols, r=5.0):
    """비커와 그 속의 용질 입자(점). 액체 윗면의 높이를 돌려준다."""
    bk, ys = _beaker(cx, top, w, h, level)
    return bk + _dots(n, cx - w / 2 + 5, ys + 2, cx + w / 2 - 5, top + h - 3, cols, r), ys


def _vflask(cx, base, s=1.0, level=0.0, liquid=WATER, edge=WATER_D, stopper=False, label='', mark=True):
    """부피 플라스크(바닥이 평평한 배 모양). level = 바닥에서 표선까지를 1로 본 액체의 높이(1 = 표선까지).
    (그림, 표선의 높이, 목 위 끝의 높이)를 돌려준다."""
    nw, R = 6.5 * s, 30 * s
    top, nb, my = base - 132 * s, base - 58 * s, base - 102 * s
    path = (f'M{cx - nw:.1f},{top:.1f} V{nb:.1f} '
            f'C{cx - nw:.1f},{nb + 16 * s:.1f} {cx - R:.1f},{base - 34 * s:.1f} {cx - R:.1f},{base - 12 * s:.1f} '
            f'Q{cx - R:.1f},{base:.1f} {cx - R + 10 * s:.1f},{base:.1f} H{cx + R - 10 * s:.1f} '
            f'Q{cx + R:.1f},{base:.1f} {cx + R:.1f},{base - 12 * s:.1f} '
            f'C{cx + R:.1f},{base - 34 * s:.1f} {cx + nw:.1f},{nb + 16 * s:.1f} {cx + nw:.1f},{nb:.1f} V{top:.1f}')
    b = ''
    if level:
        ys = base - level * (base - my)
        cid = _gid('vf')
        b += f'<clipPath id="{cid}"><path d="{path} Z"/></clipPath>'
        b += (f'<g clip-path="url(#{cid})"><rect x="{cx - R - 2:.1f}" y="{ys:.1f}" width="{2 * R + 4:.1f}" '
              f'height="{base - ys + 2:.1f}" fill="{liquid}"/>'
              + line(round(cx - R - 2, 1), round(ys, 1), round(cx + R + 2, 1), round(ys, 1), edge, 1) + '</g>')
    b += f'<path d="{path}" fill="none" stroke="{GLASS}" stroke-width="1.5"/>'
    b += (line(round(cx - nw - 2.5 * s, 1), round(top, 1), round(cx - nw, 1), round(top, 1), GLASS, 1.5)
          + line(round(cx + nw, 1), round(top, 1), round(cx + nw + 2.5 * s, 1), round(top, 1), GLASS, 1.5))
    if mark:
        b += line(round(cx - nw - 3 * s, 1), round(my, 1), round(cx + nw + 3 * s, 1), round(my, 1), INK, 1.2)
    if stopper:
        b += rect(round(cx - nw + 0.8, 1), round(top - 4 * s, 1), round(2 * nw - 1.6, 1), round(10 * s, 1), STOP, STOP_D, 1.5, 1)
        b += rect(round(cx - nw - 3 * s, 1), round(top - 12 * s, 1), round(2 * nw + 6 * s, 1), round(9 * s, 1), STOP, STOP_D, 2.5, 1)
    if label:
        b += T(cx, round(base - 15 * s, 1), label, round(9.5 * s, 1), MUTED)
    return b, my, top


def _balance(cx, y, reading, s=1.0, powder='#f7f7f7'):
    """전자저울과 약포지 위의 가루. y = 저울 몸통 위 끝"""
    b = rect(cx - 50 * s, y, 100 * s, 26 * s, '#e4e7ee', GLASS, 4, 1.2)
    b += rect(cx - 36 * s, y + 6 * s, 48 * s, 14 * s, '#26323f', '#26323f', 2, 1)
    b += T(cx - 12 * s, y + 17 * s, reading, 9 * s, '#9be3b0', weight=700)
    b += circle(cx + 26 * s, y + 13 * s, 4 * s, '#cfd5df', GLASS, 1)
    b += rect(cx - 6 * s, y - 7 * s, 12 * s, 7 * s, STOP, GLASS, 1, 1)
    b += rect(cx - 38 * s, y - 13 * s, 76 * s, 6 * s, '#d5dae3', GLASS, 2, 1.2)
    b += rect(cx - 24 * s, y - 16 * s, 48 * s, 3 * s, '#fff', '#b5bcc8', 0.5, 0.8)
    b += (f'<path d="M{cx - 15 * s:.1f},{y - 16 * s:.1f} Q{cx:.1f},{y - 32 * s:.1f} {cx + 15 * s:.1f},{y - 16 * s:.1f} Z" '
          f'fill="{powder}" stroke="#a9b0bd" stroke-width="1"/>')
    return b


def _eye(x, y, s=1.0):
    """오른쪽을 보는 눈"""
    return (f'<path d="M{x - 11 * s:.1f},{y:.1f} Q{x:.1f},{y - 9 * s:.1f} {x + 11 * s:.1f},{y:.1f} '
            f'Q{x:.1f},{y + 9 * s:.1f} {x - 11 * s:.1f},{y:.1f} Z" fill="#fff" stroke="{INK}" stroke-width="1.3"/>'
            + circle(round(x + 3 * s, 1), y, round(3.6 * s, 1), INK, INK, 1))


def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 10, 148, 56, '#fff', color, 9, 2)
                + T(x + 74, 34, title, 12.5, color, weight=700) + T(x + 74, 53, subt, 10, MUTED))
    b = node_(2, '① 몰 농도', '용액 1 L 속 용질의 양(mol)', SOLN)
    b += node_(168, '② 고체를 녹여 만들기', '질량을 재어 부피 플라스크에', MASS)
    b += node_(334, '③ 묽혀서 만들기', '용질의 양(mol)은 그대로', PURPLE)
    b += node_(500, '④ 반응의 양적 관계', '몰 농도 × 부피 → 계수비', MOLE)
    for x in (150, 316, 482):
        b += arrow(x + 1, 38, x + 17, 38, MUTED, 1.6, 6)
    b += line(4, 76, 646, 76, INK, 1.2)
    b += T(325, 93, '용질의 양(mol) = 몰 농도(M) × 용액의 부피(L)', 10.5, INK, weight=700)
    return svg(650, 100, b)


# ── 1. 몰 농도 ───────────────────────────────────────────
def fig_nmv():
    """용질의 양(mol) = 몰 농도 × 용액의 부피. 점 1개 = 용질 0.01 mol"""
    b = ''
    W, H, TOP = 150, 110, 20
    items = [(110, 0.8, 10, '(가) 0.1 M 용액 1 L', '0.1 M × 1 L = 0.1 mol', '1 L'),
             (325, 0.4, 5, '(나) (가)에서 덜어 낸 0.5 L', '0.1 M × 0.5 L = 0.05 mol', '0.5 L'),
             (540, 0.4, 10, '(다) 0.2 M 용액 0.5 L', '0.2 M × 0.5 L = 0.1 mol', '0.5 L')]
    for cx, lev, n, name, calc, vol in items:
        bk, ys = _in_beaker(cx, TOP, W, H, lev, n, 5)
        b += bk + T(cx - W / 2 - 8, ys + 4, vol, 10, MUTED, 'end')
        b += T(cx, TOP + H + 20, name, 11, INK, weight=700)
        b += T(cx, TOP + H + 38, calc, 11, MOLE, weight=700)
    y = TOP + H + 62
    b += dot(98, y - 4) + T(108, y, '용질 0.01 mol', 10, INK, 'start')
    b += T(400, y, '(가)와 (나)는 몰 농도가 같고, (가)와 (다)는 용질의 양(mol)이 같다', 10, MUTED)
    return svg(640, y + 8, b)


def fig_percent():
    """질량 퍼센트 농도가 같은 두 수용액 100 g: 녹아 있는 용질의 질량은 같지만 분자 수는 다르다"""
    b = ''
    W, H, TOP = 112, 96, 24
    for cx, name, n, note in ((78, '1 % 요소 수용액 100 g', 6, '요소 1 g ≈ 0.017 mol'),
                              (238, '1 % 포도당 수용액 100 g', 2, '포도당 1 g ≈ 0.0056 mol')):
        b += T(cx, 13, name, 10.5, INK, weight=700)
        bk, ys = _in_beaker(cx, TOP, W, H, 0.78, n, 3)
        b += bk + T(cx, TOP + H + 18, note, 10, MOLE, weight=700)
    b += T(158, TOP + H + 40, '녹아 있는 용질은 1 g씩이지만 분자 수는 3 : 1', 10.5, INK, weight=700)
    return svg(316, TOP + H + 48, b)


# ── 2. 고체를 녹여 용액 만들기 ───────────────────────────
def _neck(x, top, bot, m, liq, hw=11, edge=WATER_D, liquid=WATER, mark_w=4):
    """목의 한 부분을 크게 그린 것. m = 표선, liq = 메니스커스 가장 낮은 곳의 높이"""
    d = hw * 0.7
    b = (f'<path d="M{x - hw},{liq - d:.1f} Q{x},{liq + d:.1f} {x + hw},{liq - d:.1f} V{bot} H{x - hw} Z" fill="{liquid}"/>'
         f'<path d="M{x - hw},{liq - d:.1f} Q{x},{liq + d:.1f} {x + hw},{liq - d:.1f}" fill="none" stroke="{edge}" stroke-width="1.2"/>')
    b += line(x - hw, top, x - hw, bot, GLASS, 1.8) + line(x + hw, top, x + hw, bot, GLASS, 1.8)
    b += line(x - hw - mark_w, m, x + hw + mark_w, m, INK, 1.4)
    return b


def fig_flask():
    """부피 플라스크와 표선 맞추기"""
    b = T(80, 14, '(가) 부피 플라스크', 11.5, INK, weight=700)
    fl, my, top = _vflask(70, 192, 1.1, 1.0, stopper=True, label='100 mL')
    b += fl
    b += line(80, top - 8, 98, top - 8, MUTED, 0.9) + T(101, top - 4, '마개', 10, MUTED, 'start')
    b += line(81, my, 98, my, MUTED, 0.9) + T(101, my + 4, '표선', 10, MUTED, 'start')
    b += T(101, my + 22, '표선까지 채우면', 9.5, MUTED, 'start') + T(101, my + 36, '정확히 100 mL', 9.5, MUTED, 'start')
    b += line(176, 8, 176, 196, SEP, 1, '4 3')
    # (나) 표선 맞추기: 목을 크게
    b += T(300, 14, '(나) 표선 맞추기', 11.5, INK, weight=700)
    b += _neck(300, 30, 190, 108, 108, hw=22, mark_w=7)
    b += _eye(216, 108) + line(229, 108, 276, 108, MUTED, 1, '3 3')
    b += T(216, 132, '눈높이를', 10, INK) + T(216, 146, '표선과 같게', 10, INK)
    b += line(306, 106, 338, 70, MUTED, 0.9) + T(340, 62, '메니스커스의', 10, INK, 'start') + T(340, 76, '가장 낮은 곳', 10, INK, 'start')
    b += T(332, 124, '표선', 10, MUTED, 'start')
    b += line(422, 8, 422, 196, SEP, 1, '4 3')
    # (다) 세 경우
    b += T(532, 14, '(다) 표선과 액체의 윗면', 11.5, INK, weight=700)
    for x, liq, t1, t2 in ((464, 112, '모자라다', '→ 더 넣는다'), (532, 92, '알맞다', ''), (600, 72, '넘쳤다', '→ 다시 만든다')):
        b += _neck(x, 36, 150, 92, liq, hw=12)
        b += T(x, 170, t1, 10.5, INK, weight=700)
        if t2:
            b += T(x, 186, t2, 10, MUTED)
    return svg(640, 196, b)


def fig_make_solid():
    """0.1 M 염화 나트륨 수용액 100 mL 만들기"""
    b = ''
    cap = [('① 질량을 잰다', '염화 나트륨 0.585 g'), ('② 비커에서 녹인다', '증류수를 조금 넣는다'),
           ('③ 플라스크에 옮긴다', '비커를 씻은 물도 넣는다'), ('④ 표선까지 채운다', '끝은 스포이트로 조금씩'),
           ('⑤ 마개를 막고 섞는다', '여러 번 뒤집는다')]
    for k, (t1, t2) in enumerate(cap):
        cx = 64 + 128 * k
        b += T(cx, 164, t1, 10.5, INK, weight=700) + T(cx, 180, t2, 9.5, MUTED)
    # ① 전자저울
    b += _balance(64, 114, '0.585 g')
    # ② 비커에서 녹이기
    bk, ys = _beaker(192, 72, 74, 72, 0.42)
    b += bk + line(214, 58, 182, 140, '#a7b0bf', 3.2)
    # ③ 부피 플라스크에 옮기기 (비커를 기울여 깔때기로 붓는다)
    fx = 336
    fl, my, top = _vflask(fx, 146, 0.62, 0.3)
    b += fl
    b += poly([(fx - 14, top - 13), (fx + 14, top - 13), (fx + 2.4, top + 1), (fx + 2.4, top + 12),
               (fx - 2.4, top + 12), (fx - 2.4, top + 1)], '#f4f6fa', GLASS, 1.2)
    px, py = fx - 15, top - 26
    b += f'<path d="M{px + 2},{py + 1} Q{fx - 4},{py + 2} {fx - 1},{top - 12}" fill="none" stroke="{WATER_D}" stroke-width="2.6"/>'
    b += (f'<g transform="rotate(100 {px} {py})">' + rect(px - 6, py + 4, 5, 24, WATER, 'none', 1, 0) +
          f'<path d="M{px + 4},{py - 3} Q{px},{py} {px},{py + 5} V{py + 31} Q{px},{py + 36} {px - 5},{py + 36} '
          f'H{px - 27} Q{px - 32},{py + 36} {px - 32},{py + 31} V{py}" fill="none" stroke="{GLASS}" stroke-width="1.6"/>'
          '</g>')
    # ④ 표선까지 채우기
    fl, my, top = _vflask(448, 144, 0.72, 0.9)
    b += fl + _dropper(448, top - 14, 0.75) + _drop(448, top - 6, 2.4)
    # ⑤ 마개를 막고 섞기
    fl, my, top = _vflask(576, 136, 0.66, 1.0, stopper=True)
    b += f'<g transform="rotate(-28 576 100)">{fl}</g>'
    b += arc_arrow(576, 96, 54, 200, 250, MUTED, 1.6, 7) + arc_arrow(576, 96, 54, 20, 70, MUTED, 1.6, 7)
    return svg(640, 188, b)


# ── 3. 묽혀서 용액 만들기 ────────────────────────────────
def fig_dilute():
    """묽혀도 용질의 양(mol)은 같다. 점 1개 = 용질 0.01 mol"""
    b = ''
    W, H, TOP = 140, 108, 16
    bk, ys = _in_beaker(100, TOP, W, H, 0.22, 8, 8, 4.6)
    b += bk
    b += T(100, TOP + H + 20, '(가) 0.8 M 용액 100 mL', 11, INK, weight=700)
    b += T(100, TOP + H + 38, '용질 0.08 mol', 11, MOLE, weight=700)
    b += arrow(190, 78, 256, 78, MUTED, 2, 8)
    b += T(223, 68, '증류수를 넣어', 10, INK) + T(223, 96, '400 mL로', 10, INK)
    bk, ys = _in_beaker(352, TOP, W, H, 0.8, 8, 4, 4.6)
    b += bk
    b += T(352, TOP + H + 20, '(나) 0.2 M 용액 400 mL', 11, INK, weight=700)
    b += T(352, TOP + H + 38, '용질 0.08 mol (그대로)', 11, MOLE, weight=700)
    # 식
    b += rect(458, 18, 178, 116, '#f2f8f7', SOLN, 8, 1.5)
    b += T(547, 42, '묽히기 전후 용질의 양(mol)', 10.5, INK, weight=700) + T(547, 58, '이 같으므로', 10.5, INK, weight=700)
    b += T(547, 88, sb('M', '1') + sb('V', '1') + ' = ' + sb('M', '2') + sb('V', '2'), 15, SOLN, weight=700)
    b += T(547, 111, '0.8 M × 0.1 L', 10.5, INK) + T(547, 127, '= 0.2 M × 0.4 L', 10.5, INK)
    y = TOP + H + 62
    b += dot(232, y - 4, 4.6) + T(242, y, '용질 0.01 mol', 10, INK, 'start')
    return svg(640, y + 8, b)


def _pipette(x, tip, s=1.0, level=None, liquid=WATER):
    """홀 피펫과 피펫 필러. tip = 끝의 높이. (그림, 표선의 높이)를 돌려준다."""
    bulb_b, bulb_t = tip - 52 * s, tip - 96 * s
    top = tip - 160 * s
    m = tip - 132 * s
    pw, bw = 2.6 * s, 9 * s
    path = (f'M{x - 0.9 * s:.1f},{tip:.1f} L{x - pw:.1f},{tip - 14 * s:.1f} V{bulb_b:.1f} '
            f'C{x - pw:.1f},{bulb_b - 6 * s:.1f} {x - bw:.1f},{bulb_b - 6 * s:.1f} {x - bw:.1f},{bulb_b - 16 * s:.1f} V{bulb_t + 16 * s:.1f} '
            f'C{x - bw:.1f},{bulb_t + 6 * s:.1f} {x - pw:.1f},{bulb_t + 6 * s:.1f} {x - pw:.1f},{bulb_t:.1f} V{top:.1f} '
            f'H{x + pw:.1f} V{bulb_t:.1f} '
            f'C{x + pw:.1f},{bulb_t + 6 * s:.1f} {x + bw:.1f},{bulb_t + 6 * s:.1f} {x + bw:.1f},{bulb_t + 16 * s:.1f} V{bulb_b - 16 * s:.1f} '
            f'C{x + bw:.1f},{bulb_b - 6 * s:.1f} {x + pw:.1f},{bulb_b - 6 * s:.1f} {x + pw:.1f},{bulb_b:.1f} V{tip - 14 * s:.1f} '
            f'L{x + 0.9 * s:.1f},{tip:.1f} Z')
    b = ''
    if level is not None:
        ys = m if level == 'mark' else level
        cid = _gid('pp')
        b += (f'<clipPath id="{cid}"><path d="{path}"/></clipPath><g clip-path="url(#{cid})">'
              f'<rect x="{x - bw - 1:.1f}" y="{ys:.1f}" width="{2 * bw + 2:.1f}" height="{tip - ys:.1f}" fill="{liquid}"/></g>')
    b += f'<path d="{path}" fill="none" stroke="{GLASS}" stroke-width="1.3"/>'
    b += line(round(x - pw - 3 * s, 1), round(m, 1), round(x + pw + 3 * s, 1), round(m, 1), INK, 1.2)
    # 피펫 필러(고무)
    b += rect(round(x - 3.5 * s, 1), round(top - 10 * s, 1), round(7 * s, 1), round(12 * s, 1), '#c45a52', '#8f3d37', 1.5, 1)
    b += circle(x, round(top - 22 * s, 1), round(13 * s, 1), '#e0736b', '#a04a43', 1.2)
    return b, m


def fig_pipette():
    """피펫으로 진한 용액을 정확히 덜어 부피 플라스크에 넣는다"""
    b = ''
    pp, m = _pipette(64, 196, 1.0, 'mark', '#bcd6f4')
    b += pp
    b += line(78, 14, 96, 14, MUTED, 0.9) + T(99, 18, '피펫 필러', 10, MUTED, 'start')
    b += line(70, m, 96, m, MUTED, 0.9) + T(99, m + 4, '표선', 10, MUTED, 'start')
    b += line(74, 122, 96, 122, MUTED, 0.9) + T(99, 118, '홀 피펫', 10, MUTED, 'start') + T(99, 132, '(10.0 mL)', 10, MUTED, 'start')
    b += arrow(150, 170, 196, 170, MUTED, 1.8, 7) + T(173, 160, '넣는다', 9.5, MUTED)
    fl, my, top = _vflask(248, 196, 0.98, 0.25, label='100 mL')
    b += fl
    return svg(290, 204, b)


def fig_mix():
    """같은 용질의 두 용액을 섞으면: 용질의 양(mol)을 더하고 부피를 더한다. 점 1개 = 0.01 mol"""
    b = ''
    W, H, TOP = 76, 96, 14
    for cx, lev, n, cols, m_, v_, mol_ in ((44, 0.32, 2, 2, '0.1 M', '200 mL', '0.02 mol'),
                                           (150, 0.48, 12, 4, '0.4 M', '300 mL', '0.12 mol'),
                                           (262, 0.8, 14, 4, '? M', '500 mL', '0.14 mol')):
        bk, ys = _in_beaker(cx, TOP, W, H, lev, n, cols, 4.2)
        b += bk
        b += T(cx, TOP + H + 18, m_ + ', ' + v_, 10.5, INK, weight=700)
        b += T(cx, TOP + H + 34, mol_, 10.5, MOLE, weight=700)
    b += T(97, 70, '+', 18, MUTED, weight=700)
    b += arrow(196, 64, 216, 64, MUTED, 1.8, 7)
    b += T(160, TOP + H + 58, '섞은 용액: 0.14 mol ÷ 0.5 L = 0.28 M', 11, SOLN, weight=700)
    return svg(316, TOP + H + 66, b)


# ── 4. 몰 농도와 화학 반응 ───────────────────────────────
def fig_ion_conc():
    """이온의 몰 농도: 화학식에 이온이 몇 개 들어 있는지에 따라 다르다"""
    b = ''
    W, H, TOP = 132, 108, 10
    cy = 72
    for cx, ions, name, l1, l2 in (
            (74, [(-40, -22, 'Na+'), (2, -16, 'Cl-'), (42, -24, 'Na+'), (-30, 18, 'Cl-'), (12, 24, 'Na+'), (46, 14, 'Cl-')],
             '(가) 0.1 M ' + chs('NaCl', 11), chs('Na+', 10) + ' 0.1 M', chs('Cl-', 10) + ' 0.1 M'),
            (230, [(-42, -27, 'Cl-'), (-2, -30, 'Ca^2+'), (40, -25, 'Cl-'), (-46, 2, 'Cl-'), (-8, 4, 'Cl-'), (34, 0, 'Ca^2+'),
                   (-36, 29, 'Ca^2+'), (4, 30, 'Cl-'), (44, 28, 'Cl-')],
             '(나) 0.1 M ' + chs('CaCl2', 11), chs('Ca^2+', 10) + ' 0.1 M', chs('Cl-', 10) + ' 0.2 M')):
        bk, ys = _beaker(cx, TOP, W, H, 0.84)
        b += bk
        for dx, dy, f in ions:
            b += ion_c(cx + dx, cy + dy, f, 's', 12, 8)
        b += T(cx, TOP + H + 18, name, 11, INK, weight=700)
        b += T(cx, TOP + H + 35, l1 + ', ' + l2, 10.5, INK)
    return svg(306, TOP + H + 42, b)


def fig_rxn_flow():
    """수용액 반응의 양적 관계: 몰 농도와 부피 → 몰 → 계수비 → 몰 → 기체의 부피"""
    s = 13
    b = T(320, 18, eq_t('Mg', 's', s) + ' + ' + eq_t('HCl', 'aq', s, '2') + ' → ' + eq_t('MgCl2', 'aq', s)
          + ' + ' + eq_t('H2', 'g', s), s)
    boxes = [('염산', '0.2 M, 100 mL', SOLN), (chs('HCl', 12), '0.02 mol', MOLE),
             (chs('H2', 12), '0.01 mol', MOLE), (chs('H2', 12) + '의 부피', '0.224 L', VOL)]
    for k, (t1, t2, col) in enumerate(boxes):
        x = 6 + 170 * k
        b += rect(x, 34, 120, 52, '#fff', col, 9, 2)
        b += T(x + 60, 56, t1, 12, col, weight=700) + T(x + 60, 76, t2, 11, INK, weight=700)
    for k, (a1, a2, col) in enumerate((('× 0.1 L', '', SOLN), ('계수비', '2 : 1', MOLE), ('× 22.4', 'L/mol', VOL))):
        x = 128 + 170 * k
        b += arrow(x, 60, x + 44, 60, col, 2, 8)
        b += T(x + 22, 52, a1, 10, col, weight=700)
        if a2:
            b += T(x + 22, 76, a2, 10, col, weight=700)
    b += T(576, 102, '(0 °C, 1 atm)', 9.5, MUTED)
    return svg(640, 108, b)


def fig_mole_map2():
    """몰을 중심으로 한 환산 (Ⅰ-2의 환산 지도에 용액을 더했다)"""
    b = ''
    cx, cy = 320, 114
    b += circle(cx, cy, 38, '#e3f3e9', MOLE, 2.4)
    b += T(cx, cy - 2, '몰', 17, MOLE, weight=700) + T(cx, cy + 17, '(mol)', 11, MOLE, weight=700)

    def node_(x, y, t1, t2, col):
        return (rect(x - 72, y - 22, 144, 44, '#fff', col, 9, 2)
                + T(x, y - 3, t1, 12.5, col, weight=700) + T(x, y + 14, t2, 10, MUTED))
    b += node_(84, cy, '입자 수', '원자·분자·이온의 개수', COUNT)
    b += node_(556, cy, '질량', 'g', MASS)
    b += node_(cx, 24, '용액의 부피', 'L (몰 농도를 알 때)', SOLN)
    b += node_(cx, 204, '기체의 부피', 'L (0 °C, 1 atm)', VOL)
    b += arrow(158, cy - 10, 278, cy - 10, COUNT, 2, 9) + T(218, cy - 18, '÷ ' + sci_t('6.02', 23, 11), 11, COUNT, weight=700)
    b += arrow(278, cy + 10, 158, cy + 10, COUNT, 2, 9) + T(218, cy + 28, '× ' + sci_t('6.02', 23, 11), 11, COUNT, weight=700)
    b += arrow(482, cy - 10, 362, cy - 10, MASS, 2, 9) + T(422, cy - 18, '÷ 몰 질량', 11, MASS, weight=700)
    b += arrow(362, cy + 10, 482, cy + 10, MASS, 2, 9) + T(422, cy + 28, '× 몰 질량', 11, MASS, weight=700)
    b += arrow(330, 47, 330, 75, SOLN, 2, 9) + T(338, 65, '× 몰 농도(M)', 10.5, SOLN, 'start', 700)
    b += arrow(310, 75, 310, 47, SOLN, 2, 9) + T(302, 65, '÷ 몰 농도(M)', 10.5, SOLN, 'end', 700)
    b += arrow(310, 181, 310, 153, VOL, 2, 9) + T(302, 171, '÷ 22.4 L/mol', 10.5, VOL, 'end', 700)
    b += arrow(330, 153, 330, 181, VOL, 2, 9) + T(338, 171, '× 22.4 L/mol', 10.5, VOL, 'start', 700)
    return svg(640, 228, b)


# ── 탐구 ─────────────────────────────────────────────────
def fig_cuso4():
    """탐구: 황산 구리(Ⅱ) 오수화물 2.50 g → (가) 0.1 M 100 mL → 홀 피펫으로 10.0 mL를 덜어 (나) 100 mL"""
    b = _balance(44, 128, '2.50 g', 0.8, '#9cc6f0')
    b += T(44, 172, '2.50 g', 10.5, INK, weight=700)
    b += arrow(88, 110, 104, 110, MUTED, 1.6, 6)
    fl, my, top = _vflask(140, 156, 0.8, 1.0, CU1, CU1_D, label='100 mL')
    b += fl + T(140, 172, '(가) 0.1 M', 10.5, INK, weight=700)
    pp, m = _pipette(199, 154, 0.72, 'mark', CU1)
    b += pp + T(199, 172, '10.0 mL', 10, MUTED)
    b += arrow(168, 110, 186, 110, MUTED, 1.4, 5) + arrow(212, 110, 230, 110, MUTED, 1.4, 5)
    fl, my, top = _vflask(258, 156, 0.8, 1.0, CU2, CU2_D, label='100 mL')
    b += fl + T(258, 172, '(나) ?', 10.5, INK, weight=700)
    return svg(296, 180, b)


# ── 마무리 문제 ──────────────────────────────────────────
def fig_q_mix():
    """문제: 포도당 수용액 (가), (나)와 둘을 섞은 (다) (점 없이)"""
    b = ''
    W, H, TOP = 78, 92, 8
    for cx, lev, name, l2 in ((48, 0.2, '(가)', '0.2 M, 100 mL'), (150, 0.6, '(나)', '0.1 M, 300 mL'), (252, 0.8, '(다)', '(가) + (나)')):
        bk, ys = _beaker(cx, TOP, W, H, lev)
        b += bk + T(cx, TOP + H + 18, name, 11, INK, weight=700) + T(cx, TOP + H + 34, l2, 10, INK)
    return svg(300, TOP + H + 40, b)
