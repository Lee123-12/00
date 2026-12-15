"""Ⅳ-4 중화 적정: 그림

색 약속: 뷰렛 속 표준 용액(수산화 나트륨 수용액)과 시료는 연파랑(물·수용액, Ⅱ-1과 같다),
페놀프탈레인 용액을 넣은 용액은 무색 → 연한 붉은색(종말점) → 진한 붉은색(지나침)으로 칠한다(Ⅳ-1 지시약 그림과 같은 색).
이온은 Ⅳ-1, Ⅳ-3과 같다(H+ 빨강, OH- 파랑, 다른 이온 회색, 이온화하지 않은 분자 흰 타원).
헹굼 약속은 주황(담을 용액으로 헹군다)과 초록(증류수로 씻고 물기가 있어도 된다)으로 나눈다.
"""
from draw import *  # noqa: F401,F403
from draw import _gid
from units.fig_u2_1 import WATER, WATER_D
from units.fig_u3_1 import GLASS, eqarrow
from units.fig_u4_1 import _beaker, ion_c, pill
from units.fig_u4_2 import _pipette, _vflask

PP0 = '#f5f6fa'                       # 페놀프탈레인: 무색(산성)
PP1, PP1_D = '#f9d0e1', '#e39abb'     # 연한 붉은색(종말점)
PP2, PP2_D = '#de4f93', '#a8336c'     # 진한 붉은색(지나침)
STAND, STAND_D = '#c9ced8', '#6b7385'
RINSE_S, RINSE_W = ORANGE, GREEN      # 헹굼: 담을 용액 / 증류수


def _eflask(cx, base, s=1.0, level=0.38, liquid=WATER, edge=WATER_D):
    """삼각 플라스크. level = 바닥에서 어깨까지를 1로 본 액체의 높이. (그림, 목 위 끝의 높이)를 돌려준다."""
    nw, bw = 9 * s, 42 * s
    top, sh = base - 100 * s, base - 70 * s
    path = (f'M{cx - nw:.1f},{top:.1f} V{sh:.1f} L{cx - bw:.1f},{base - 8 * s:.1f} '
            f'Q{cx - bw:.1f},{base:.1f} {cx - bw + 7 * s:.1f},{base:.1f} H{cx + bw - 7 * s:.1f} '
            f'Q{cx + bw:.1f},{base:.1f} {cx + bw:.1f},{base - 8 * s:.1f} L{cx + nw:.1f},{sh:.1f} V{top:.1f}')
    b = ''
    if level:
        ys = base - level * (base - sh)
        cid = _gid('ef')
        b += (f'<clipPath id="{cid}"><path d="{path} Z"/></clipPath><g clip-path="url(#{cid})">'
              f'<rect x="{cx - bw - 2:.1f}" y="{ys:.1f}" width="{2 * bw + 4:.1f}" height="{base - ys + 2:.1f}" fill="{liquid}"/>'
              + line(round(cx - bw - 2, 1), round(ys, 1), round(cx + bw + 2, 1), round(ys, 1), edge, 1) + '</g>')
    b += f'<path d="{path}" fill="none" stroke="{GLASS}" stroke-width="1.5" stroke-linejoin="round"/>'
    b += (line(round(cx - nw - 3 * s, 1), round(top, 1), round(cx - nw, 1), round(top, 1), GLASS, 1.5)
          + line(round(cx + nw, 1), round(top, 1), round(cx + nw + 3 * s, 1), round(top, 1), GLASS, 1.5))
    return b, top


def _tip(x, y, s=1.0):
    """뷰렛 아랫부분(꼭지와 끝). y = 관의 아래 끝. 끝의 높이를 돌려준다."""
    b = poly([(x - 6 * s, y), (x + 6 * s, y), (x + 2.6 * s, y + 9 * s), (x - 2.6 * s, y + 9 * s)], '#eef1f6', GLASS, 1.1)
    b += rect(round(x - 2.6 * s, 1), round(y + 9 * s, 1), round(5.2 * s, 1), round(10 * s, 1), '#eef1f6', GLASS, 0.5, 1.1)
    b += rect(round(x - 13 * s, 1), round(y + 11 * s, 1), round(26 * s, 1), round(5 * s, 1), STAND, STAND_D, 2, 1)
    b += circle(x, round(y + 13.5 * s, 1), round(4.2 * s, 1), STAND, STAND_D, 1)
    tip = y + 34 * s
    b += poly([(x - 2.6 * s, y + 19 * s), (x + 2.6 * s, y + 19 * s), (x + 1 * s, tip), (x - 1 * s, tip)], '#eef1f6', GLASS, 1.1)
    return b, tip


def _buret(x, top, h, s=1.0, level=None, liquid=WATER, labels=True):
    """뷰렛 (0이 위, 50 mL가 아래). level = 액체 윗면의 눈금(mL). 끝의 높이를 돌려준다."""
    w = 6 * s
    b = ''
    if level is not None:
        ys = top + h * level / 50
        b += rect(round(x - w, 1), round(ys, 1), round(2 * w, 1), round(top + h - ys, 1), liquid, 'none', 0, 0)
        b += line(round(x - w, 1), round(ys, 1), round(x + w, 1), round(ys, 1), WATER_D, 1)
    b += rect(round(x - w, 1), round(top - 6 * s, 1), round(2 * w, 1), round(h + 6 * s, 1), 'none', GLASS, 1, 1.3)
    for k in range(26):
        y = top + h * k / 25
        b += line(round(x - w, 1), round(y, 1), round(x - w + (5 if k % 5 == 0 else 2.6) * s, 1), round(y, 1), INK, 0.8)
        if labels and k % 5 == 0:
            b += T(round(x - w - 3, 1), round(y + 3, 1), str(k * 2), 7.5, MUTED, 'end')
    t, tip = _tip(x, top + h, s)
    return b + t, tip


def _eye_l(x, y, s=1.0):
    """왼쪽을 보는 눈"""
    return (f'<path d="M{x - 11 * s:.1f},{y:.1f} Q{x:.1f},{y - 9 * s:.1f} {x + 11 * s:.1f},{y:.1f} '
            f'Q{x:.1f},{y + 9 * s:.1f} {x - 11 * s:.1f},{y:.1f} Z" fill="#fff" stroke="{INK}" stroke-width="1.3"/>'
            + circle(round(x - 3 * s, 1), y, round(3.6 * s, 1), INK, INK, 1))


def _closeup(cx, y0, start, reading, H=150, title='', eye=True):
    """뷰렛 눈금을 크게 본 모습: start ~ start + 1 mL (0.1 mL 간격). reading = 메니스커스 아랫면의 눈금"""
    w = 18
    b = ''
    ym = y0 + H * (reading - start)
    # 액체(메니스커스 아래)
    b += (f'<path d="M{cx - w},{ym - 5:.1f} Q{cx},{ym + 5:.1f} {cx + w},{ym - 5:.1f} V{y0 + H + 10} H{cx - w} Z" '
          f'fill="{WATER}"/>')
    b += f'<path d="M{cx - w},{ym - 5:.1f} Q{cx},{ym + 5:.1f} {cx + w},{ym - 5:.1f}" fill="none" stroke="{WATER_D}" stroke-width="1.4"/>'
    b += line(cx - w, y0 - 10, cx - w, y0 + H + 10, GLASS, 1.6) + line(cx + w, y0 - 10, cx + w, y0 + H + 10, GLASS, 1.6)
    for k in range(11):
        y = y0 + H * k / 10
        long_ = k in (0, 5, 10)
        b += line(cx - w, round(y, 1), cx - w + (15 if long_ else 9), round(y, 1), INK, 1.1 if long_ else 0.9)
    b += T(cx - w - 5, y0 + 4, str(start), 10.5, INK, 'end', 700)
    b += T(cx - w - 5, y0 + H + 4, str(start + 1), 10.5, INK, 'end', 700)
    if eye:
        b += line(cx + 4, round(ym, 1), cx + 44, round(ym, 1), GRAY, 1, '3 3') + _eye_l(cx + 56, round(ym, 1), 0.95)
    if title:
        b += T(cx, y0 - 18, title, 11, INK, weight=700)
    return b


def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 10, 148, 56, '#fff', color, 9, 2)
                + T(x + 74, 34, title, 12.5, color, weight=700) + T(x + 74, 53, subt, 10, MUTED))
    b = node_(2, '① 표준 용액', '농도를 정확히 아는 용액', TEAL)
    b += node_(168, '② 시료 덜기', '피펫으로 정확한 부피를', BLUE)
    b += node_(334, '③ 적정', '뷰렛으로 넣은 부피를 잰다', PURPLE)
    b += node_(500, '④ 농도 계산', I('aMV') + ' = ' + I('bM′V′'), ORANGE)
    for x in (150, 316, 482):
        b += arrow(x + 1, 38, x + 17, 38, MUTED, 1.6, 6)
    b += line(4, 76, 646, 76, INK, 1.2)
    b += T(325, 93, '중화점에서 산이 내놓은 ' + chs('H+', 10.5) + '의 양 = 염기가 내놓은 ' + chs('OH-', 10.5) + '의 양',
           10.5, INK, weight=700)
    return svg(650, 100, b)


# ── 1. 중화 적정의 원리 ──────────────────────────────────
def fig_setup():
    """중화 적정 장치와 뷰렛 눈금 읽기"""
    b = ''
    # 스탠드와 흰 종이
    b += rect(24, 240, 232, 10, STAND, STAND_D, 3, 1.1)
    b += rect(50, 16, 6, 224, STAND, STAND_D, 2, 1)
    b += rect(56, 52, 84, 6, STAND, STAND_D, 2, 1) + rect(132, 47, 16, 16, 'none', STAND_D, 3, 1.4)
    b += rect(82, 233, 116, 7, '#ffffff', '#b6bdca', 1, 1)
    # 뷰렛과 삼각 플라스크
    t, tip = _buret(140, 22, 110, 1.0, 12.0, labels=False)
    b += t
    f_, _ = _eflask(140, 233, 0.86, 0.36, WATER, WATER_D)
    b += f_
    # 이름표
    b += line(146, 70, 176, 70, GRAY, 1) + T(180, 66, '뷰렛', 10.5, INK, 'start', 700)
    b += T(180, 81, '표준 용액(0.10 M ' + chs('NaOH', 10) + ')', 10, MUTED, 'start')
    b += line(154, 147, 176, 140, GRAY, 1) + T(180, 144, '꼭지', 10.5, INK, 'start', 700)
    b += line(172, 212, 204, 198, GRAY, 1) + T(208, 196, '삼각 플라스크', 10.5, INK, 'start', 700)
    b += T(208, 211, '시료 + 지시약', 10, MUTED, 'start')
    b += T(40, 266, '스탠드', 10, MUTED, 'start') + T(140, 266, '흰 종이 위에서 색을 본다', 10, MUTED)
    # 눈금 읽기
    b += line(320, 12, 320, 268, '#dfe3ea', 1)
    b += _closeup(400, 50, 0, 0.50, 150, '(가) 적정 전')
    b += _closeup(540, 50, 25, 25.50, 150, '(나) 종말점')
    b += T(400, 228, '처음 눈금 0.50 mL', 10.5, INK, weight=700)
    b += T(540, 228, '나중 눈금 25.50 mL', 10.5, INK, weight=700)
    b += T(470, 252, '넣은 부피 = 25.50 − 0.50 = 25.00 mL', 11, ORANGE, weight=700)
    return svg(640, 272, b)


def fig_endpoint():
    """페놀프탈레인 용액을 넣은 산에 수산화 나트륨 수용액을 떨어뜨릴 때"""
    b = ''
    data = ((80, PP0, '#c9ced8', '(가) 적정 전', '무색', ''),
            (240, PP0, '#c9ced8', '(나) 종말점 전', '떨어진 곳만 붉어졌다가', '흔들면 사라진다'),
            (400, PP1, PP1_D, '(다) 종말점', '연한 붉은색이 30초 넘게', '남으면 멈춘다'),
            (560, PP2, PP2_D, '(라) 지나침', '진한 붉은색:', '너무 많이 넣었다'))
    for k, (cx, col, edge, name, l1, l2) in enumerate(data):
        t, tip = _tip(cx, 8, 0.9)
        b += rect(cx - 5.4, 0, 10.8, 8, WATER, GLASS, 0, 1.1) + t
        f_, _ = _eflask(cx, 150, 0.82, 0.42, col, edge)
        b += f_
        if k == 1:
            b += f'<ellipse cx="{cx + 2}" cy="128" rx="16" ry="6" fill="{PP1}" stroke="{PP1_D}" stroke-width="0.8"/>'
            b += f'<path d="M{cx},{tip + 6:.1f} q-3,6 0,9 q3,-3 0,-9 Z" fill="{WATER_D}"/>'
        b += T(cx, 170, name, 11, INK, weight=700)
        b += T(cx, 187, l1, 10, MUTED)
        if l2:
            b += T(cx, 202, l2, 10, MUTED)
    return svg(640, 208, b)


# ── 2. 기구와 과정 ─────────────────────────────────────
def fig_tools():
    """중화 적정에 쓰는 기구와 헹구는 방법"""
    b = ''
    t, _ = _buret(70, 22, 116, 1.0, 30.0)
    b += t
    p, _ = _pipette(232, 176, 0.86, 'mark')
    b += p
    v, _, _ = _vflask(392, 176, 1.0, 1.0)
    b += v
    e, _ = _eflask(552, 176, 1.0, 0.36)
    b += e
    for cx, name, role, rinse, col in ((70, '뷰렛', '넣은 용액의 부피를 잰다', '넣을 용액으로 헹군다', RINSE_S),
                                       (232, '홀 피펫', '정해진 부피를 덜어 낸다', '덜어 낼 용액으로 헹군다', RINSE_S),
                                       (392, '부피 플라스크', '정확한 부피의 용액을 만든다', '증류수 · 물기 괜찮다', RINSE_W),
                                       (552, '삼각 플라스크', '시료를 담고 흔들며 적정한다', '증류수 · 물기 괜찮다', RINSE_W)):
        b += T(cx, 196, name, 11, INK, weight=700)
        b += T(cx, 212, role, 10, MUTED)
        b += rect(cx - 66, 220, 132, 18, '#fff', col, 9, 1.3) + T(cx, 233, rinse, 9.5, col, weight=700)
    return svg(640, 242, b)


# ── 3. 약산의 적정 ──────────────────────────────────────
def fig_weak():
    """몰 농도와 부피가 같은 염산과 아세트산 수용액: 처음 H+의 양은 다르지만 필요한 OH-의 양은 같다"""
    b = ''
    rows = ((0, '(가) 염산', 'strong'), (112, '(나) 아세트산 수용액', 'weak'))
    for y0, name, kind in rows:
        bk, _ = _beaker(100, y0 + 18, 170, 84, 0.86)
        b += bk + T(100, y0 + 12, name, 11, INK, weight=700)
        if kind == 'strong':
            for k, dx in enumerate((-60, -20, 20, 60)):
                b += ion_c(100 + dx, y0 + 52 + (k % 2) * 4, 'H+', 'h', 11, 8)
                b += ion_c(100 + dx, y0 + 82 - (k % 2) * 4, 'Cl-', 's', 11, 8)
        else:
            b += pill(64, y0 + 50, 'CH3COOH', w=60, size=8) + pill(136, y0 + 50, 'CH3COOH', w=60, size=8)
            b += pill(64, y0 + 82, 'CH3COOH', w=60, size=8) + ion_c(112, y0 + 82, 'H+', 'h', 11, 8)
            b += pill(150, y0 + 82, 'CH3COO-', True, w=56, size=8)
        b += arrow(194, y0 + 62, 250, y0 + 62, MUTED, 1.8, 7)
        b += T(222, y0 + 54, chs('OH-', 9.5) + ' 4개', 9.5, MUTED, weight=700)
    tx = 262
    b += T(tx, 44, chs('H+', 10.5) + ' 4개가 처음부터 이온으로 있다.', 10.5, INK, 'start')
    b += T(tx, 64, '넣은 ' + chs('OH-', 10.5) + ' 4개와 모두 반응하여 물 분자 4개가 생긴다.', 10.5, INK, 'start')
    b += T(tx, 88, '→ ' + chs('OH-', 10.5) + ' 4개가 들어가야 완전히 중화된다.', 10.5, ORANGE, 'start', 700)
    y = 112
    b += T(tx, y + 32, '처음에는 ' + chs('H+', 10.5) + '이 1개뿐이지만, ' + chs('H+', 10.5) + '이 반응하여 줄면', 10.5, INK, 'start')
    b += T(tx, y + 54, chs('CH3COOH', 10.5), 10.5, INK, 'start') + eqarrow(tx + 66, y + 50.2, 24, 2.6, 6)
    b += T(tx + 96, y + 54, chs('CH3COO-', 10.5) + ' + ' + chs('H+', 10.5) + '의 평형이 오른쪽으로 이동하여', 10.5, INK, 'start')
    b += T(tx, y + 76, '다시 ' + chs('H+', 10.5) + '이 생긴다(Ⅲ-4). 결국 ' + chs('CH3COOH', 10.5) + ' 4개가 모두 반응한다.', 10.5, INK, 'start')
    b += T(tx, y + 100, '→ 염산과 같이 ' + chs('OH-', 10.5) + ' 4개가 들어가야 완전히 중화된다.', 10.5, ORANGE, 'start', 700)
    return svg(640, 222, b)


def fig_vinegar():
    """탐구: 식초를 10배 묽혀 수산화 나트륨 수용액으로 적정한다"""
    b = ''
    VIN = '#f4ead2'
    p, _ = _pipette(44, 168, 0.8, 'mark', VIN)
    b += p + T(44, 186, '식초 10.0 mL', 10, INK, weight=700)
    b += arrow(66, 120, 104, 120, MUTED, 1.8, 7)
    v, _, _ = _vflask(150, 168, 0.95, 1.0, '#f8f2e4', '#d9c79c', stopper=True)
    b += v + T(150, 186, '100 mL로 묽힌다', 10, INK, weight=700) + T(150, 201, '(10배)', 10, MUTED)
    b += arrow(194, 120, 232, 120, MUTED, 1.8, 7)
    p, _ = _pipette(258, 168, 0.8, 'mark', '#f8f2e4')
    b += p + T(258, 186, '묽힌 식초 20.0 mL', 10, INK, weight=700)
    b += arrow(282, 120, 330, 120, MUTED, 1.8, 7)
    t, tip = _buret(400, 18, 84, 0.9, 6.0)
    b += t
    e, _ = _eflask(400, 168, 0.72, 0.42, PP0, '#c9ced8')
    b += e + T(400, 186, '+ 페놀프탈레인 2~3방울', 10, INK, weight=700)
    b += line(408, 50, 436, 50, GRAY, 1) + T(440, 46, '0.10 M ' + chs('NaOH', 10) + ' 수용액', 10, INK, 'start', 700)
    b += T(440, 61, '(표준 용액)', 10, MUTED, 'start')
    b += T(470, 128, '연한 붉은색이 30초 동안', 10, MUTED, 'start')
    b += T(470, 143, '사라지지 않으면 멈춘다', 10, MUTED, 'start')
    return svg(640, 206, b)


# ── 문제 그림 ───────────────────────────────────────────
def fig_q_burette():
    """문제: 적정 전과 종말점의 뷰렛 눈금"""
    b = _closeup(70, 34, 0, 0.80, 120, '적정 전', False)
    b += _closeup(190, 34, 16, 16.80, 120, '종말점', False)
    return svg(250, 168, b)
