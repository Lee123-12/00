"""Ⅱ-3 사람의 신경계: 그림

색 약속(Ⅱ-1·Ⅱ-2에 이어서): 뉴런 NEU 연보라(테두리 보라), 신경 자극의 방향 = 보라 화살표.
뇌의 부분: 대뇌 CER 연분홍, 사이뇌 DIEN 연노랑, 중간뇌 MID 연초록, 다리뇌 PONS 연파랑, 숨골 MED 연보라,
소뇌 CBL 연주황, 척수 SC 회보라, 뇌량 CC 흰색. 뇌줄기(중간뇌·다리뇌·숨골)는 초록·파랑·보라 계열로 묶어 보인다.
회색질 GRAYM(진한 분홍 회색) / 백색질 WHITEM(흰색에 가까움).
신경 전달 물질: 아세틸콜린 ACH 초록 점(Ⅱ-2의 신경 전달 물질과 같은 색), 노르에피네프린 NE 주황 점.
교감 신경 SYM 주황 계열, 부교감 신경 PARA 청록 계열, 체성 신경 SOM 보라.
"""
import math
import re

from draw import *  # noqa: F401,F403
from draw import _gid
from units.fig_u1_2 import _lw
from units.fig_u1_6 import _bolt
from units.fig_u2_1 import NEU, NEU_NUC, _neuron_body
from units.fig_u2_2 import _heart

CER = ('#f8d9df', '#b65770')               # 대뇌
DIEN = ('#fde9b5', '#b0802a')              # 사이뇌
MID = ('#d2ecd0', '#3e8a4b')               # 중간뇌
PONS = ('#cfe2f6', '#3a6fa8')              # 다리뇌
MED = ('#e4d7f4', '#7650ad')               # 숨골
CBL = ('#fbdcc6', '#b9652c')               # 소뇌
SC = ('#ebe7f1', '#6d6480')                # 척수
CC = ('#ffffff', '#b59aa3')                # 뇌량
GRAYM = '#e7b8c3'                          # 회색질(겉질)
WHITEM = '#fdf6f7'                         # 백색질(속질)
ACH = ('#7fd09b', '#23804a')               # 아세틸콜린
NE = ('#f6c08a', '#c0661c')                # 노르에피네프린
SYM = '#d0692a'                            # 교감 신경
PARA = '#1f7f8c'                           # 부교감 신경
SOM = PURPLE                               # 체성 신경

PARTS = {'대뇌': CER, '사이뇌': DIEN, '중간뇌': MID, '다리뇌': PONS, '숨골': MED, '소뇌': CBL, '척수': SC}


# ── 신경계의 구성 ─────────────────────────────────────────
SKIN, SKIN_D = '#fdf3ea', '#d4b8a2'        # 몸 윤곽 (Ⅰ-4와 같은 색)
CNS = ('#dccbf1', PURPLE)                  # 중추 신경계
PNS = '#d08a2a'                            # 말초 신경


def _limb(pts, w):
    """테두리가 있는 굵은 팔다리 (진한 색을 먼저 굵게, 그 위에 밝은 색)."""
    d = 'M' + ' L'.join(f'{x},{y}' for x, y in pts)
    st = ' stroke-linecap="round" stroke-linejoin="round"'
    return path(d, 'none', SKIN_D, w + 2.4, extra=st) + path(d, 'none', SKIN, w, extra=st)


def _body_ns(x0=0, y0=0, s=1.0):
    """앞에서 본 사람과 신경계: 뇌·척수(중추, 보라)와 온몸으로 뻗은 말초 신경(주황)."""
    b = ''
    for side in (-1, 1):
        b += _limb([(60 + side * 28, 66), (60 + side * 42, 110), (60 + side * 48, 150)], 13)
        b += _limb([(60 + side * 13, 150), (60 + side * 16, 200), (60 + side * 18, 244)], 17)
    b += _limb([(60, 44), (60, 58)], 13)
    b += path('M34,58 Q60,52 86,58 Q92,60 92,70 L86,150 Q60,160 34,150 L28,70 Q28,60 34,58Z', SKIN, SKIN_D, 1.2)
    b += circle(60, 26, 21, SKIN, SKIN_D, 1.2)
    st = ' stroke-linecap="round" stroke-linejoin="round"'
    nerves = []
    for side in (-1, 1):
        nerves += [[(60, 64), (60 + side * 26, 68), (60 + side * 40, 110), (60 + side * 47, 148)],
                   [(60 + side * 40, 110), (60 + side * 44, 130)],
                   [(60, 86), (60 + side * 22, 92)], [(60, 104), (60 + side * 22, 112)], [(60, 122), (60 + side * 20, 130)],
                   [(60, 138), (60 + side * 12, 152), (60 + side * 15, 200), (60 + side * 17, 242)],
                   [(60 + side * 15, 200), (60 + side * 10, 222)], [(60 + side * 8, 30), (60 + side * 15, 40)]]
    for n in nerves:
        b += path('M' + ' L'.join(f'{x},{y}' for x, y in n), 'none', PNS, 1.6, extra=st)
    b += ellipse(60, 24, 15, 11, CNS[0], CNS[1], 1.4) + path('M60,35 L60,140', 'none', CNS[1], 4.5, extra=st)
    return group(b, x0, y0, s)


def fig_system():
    b = _body_ns(10, 6)
    b += callout(84, 26, 140, 20, '뇌', 10.5, PURPLE, weight=700) + callout(70, 120, 140, 96, '척수', 10.5, PURPLE, weight=700)
    b += callout(102, 128, 140, 150, '말초 신경', 10.5, PNS, weight=700)
    # 오른쪽: 신경계의 구분
    X0 = 196
    L = lambda d: path(d, 'none', MUTED, 1.2)
    b += node(X0, 120, 62, 30, '신경계', '#fff', INK, INK, 12)
    b += node(X0 + 84, 34, 98, 42, '중추 신경계', CNS[0], CNS[1], PURPLE, 11.5, sub='정보 통합·명령')
    b += node(X0 + 84, 186, 98, 42, '말초 신경계', '#fdf0de', PNS, '#a8681a', 11.5, sub='정보 전달')
    b += L(f'M{X0 + 62},135 L{X0 + 72},135 L{X0 + 72},55 L{X0 + 84},55 M{X0 + 72},135 L{X0 + 72},207 L{X0 + 84},207')
    b += node(X0 + 206, 20, 50, 24, '뇌', '#fff', CNS[1], INK, 11) + node(X0 + 206, 54, 50, 24, '척수', '#fff', CNS[1], INK, 11)
    b += L(f'M{X0 + 182},55 L{X0 + 194},55 L{X0 + 194},32 L{X0 + 206},32 M{X0 + 194},55 L{X0 + 194},66 L{X0 + 206},66')
    b += L(f'M{X0 + 182},207 L{X0 + 194},207 L{X0 + 194},138 L{X0 + 206},138 M{X0 + 194},207 L{X0 + 194},226 L{X0 + 206},226')
    b += T(X0 + 208, 116, '구조에 따라', 9, MUTED, 'start', 700) + T(X0 + 208, 196, '기능에 따라', 9, MUTED, 'start', 700)
    b += node(X0 + 206, 124, 86, 28, '뇌 신경 12쌍', '#fff', PNS, INK, 10) + node(X0 + 298, 124, 96, 28, '척수 신경 31쌍', '#fff', PNS, INK, 10)
    b += node(X0 + 206, 204, 78, 26, '구심성 신경', '#fff', PNS, INK, 10) + T(X0 + 290, 221, '(감각 신경)', 9, MUTED, 'start')
    b += node(X0 + 206, 240, 78, 26, '원심성 신경', '#fff', PNS, INK, 10)
    b += L(f'M{X0 + 284},253 L{X0 + 294},253 L{X0 + 294},238 L{X0 + 304},238 M{X0 + 294},253 L{X0 + 294},268 L{X0 + 304},268')
    b += node(X0 + 304, 226, 78, 24, '체성 신경계', '#fff', PURPLE, INK, 10) + T(X0 + 386, 242, '골격근', 9, MUTED, 'start')
    b += node(X0 + 304, 256, 78, 24, '자율 신경계', '#fff', TEAL, INK, 10) + T(X0 + 386, 272, '교감·부교감 신경', 9, MUTED, 'start')
    return svg(650, 284, b)


# ── 뇌의 세로 단면 ────────────────────────────────────────
_CEREBRUM = [(44, 160), (26, 132), (20, 98), (30, 62), (56, 32), (96, 12), (146, 3), (198, 5), (244, 19),
             (280, 46), (300, 84), (304, 122), (294, 152), (272, 167), (246, 168), (226, 162), (210, 160),
             (186, 160), (160, 162), (136, 166), (106, 170), (76, 170), (58, 166)]
# 대뇌 안쪽 면의 고랑: 뇌량을 따라가는 고랑 하나와 가장자리에서 들어오는 짧은 고랑들
_SULCI = [[(70, 128), (70, 96), (96, 70), (150, 58), (204, 60), (244, 80), (262, 108)],
          [(52, 40), (66, 56), (64, 74)], [(104, 18), (112, 34), (106, 52)], [(164, 6), (168, 24), (160, 42)],
          [(226, 14), (222, 32), (230, 48)], [(276, 46), (264, 60), (268, 76)], [(298, 104), (282, 114), (280, 130)],
          [(26, 112), (42, 116), (50, 132)]]


def _brain(show_sulci=True, thal=True):
    """사람 뇌의 세로 단면(앞 = 왼쪽). 각 부분의 채움 그림과 이름표를 붙일 점을 돌려준다."""
    b = smooth(_CEREBRUM, CER[0], CER[1], 1.5)
    if show_sulci:
        for s in _SULCI:
            b += smooth(s, 'none', mix(CER[1], CER[0], 0.45), 1.3, closed=False)
    # 뇌량: 테두리가 있는 굽은 띠
    cc = [(92, 124), (90, 106), (108, 90), (150, 80), (196, 82), (228, 96), (240, 114)]
    b += smooth(cc, 'none', CC[1], 12.5, closed=False) + smooth(cc, 'none', CC[0], 9.5, closed=False)
    # 소뇌 (뒤쪽 아래, 뇌줄기보다 먼저 그린다)
    b += ellipse(252, 196, 45, 27, CBL[0], CBL[1], 1.5, rot=-8)
    for k, (rx, ry) in enumerate(((34, 19), (24, 12.5), (14, 6.5))):
        b += path(f'M{252 - rx},{198 + k * 1.5} A{rx},{ry} 0 0 1 {252 + rx},{196 - k * 1.5}', 'none',
                  mix(CBL[1], CBL[0], 0.35), 1.1)
    # 사이뇌(시상 + 시상하부)
    b += smooth([(132, 122), (146, 108), (172, 104), (200, 110), (212, 126), (204, 142), (180, 148),
                 (156, 146), (138, 138)], DIEN[0], DIEN[1], 1.4)
    b += path('M146,138 Q160,126 188,124 Q200,124 208,132', 'none', mix(DIEN[1], DIEN[0], 0.4), 1.1, '3 2')
    # 뇌줄기: 중간뇌 → 다리뇌 → 숨골, 그 아래 척수
    b += smooth([(176, 146), (206, 142), (216, 156), (212, 172), (184, 174), (172, 160)], MID[0], MID[1], 1.4)
    b += smooth([(176, 172), (212, 170), (220, 184), (216, 202), (190, 207), (168, 200), (164, 184)], PONS[0], PONS[1], 1.4)
    b += smooth([(186, 204), (214, 201), (218, 218), (212, 236), (194, 238), (184, 222)], MED[0], MED[1], 1.4)
    b += path('M194,236 L194,262 Q203,270 212,262 L212,234', SC[0], SC[1], 1.4)
    if thal:
        b += T(172, 122, '시상', 8.5, DIEN[1], weight=700)
    pts = {'대뇌': (236, 40), '뇌량': (226, 95), '사이뇌': (196, 116), '시상': (170, 116), '시상하부': (150, 138),
           '중간뇌': (192, 158), '다리뇌': (192, 188), '숨골': (200, 220), '소뇌': (268, 202), '척수': (203, 252)}
    return b, pts


def fig_brain():
    b, p = _brain()
    g = b
    # 이름표: 오른쪽(대뇌, 뇌량, 사이뇌, 소뇌, 척수), 왼쪽 아래(시상하부, 중간뇌, 다리뇌, 숨골)
    g += callout(*p['대뇌'], 336, 30, '대뇌', 11.5, CER[1], weight=700)
    g += callout(*p['뇌량'], 336, 70, '뇌량', 11, INK, weight=700)
    g += callout(*p['사이뇌'], 336, 110, '사이뇌', 11.5, DIEN[1], weight=700)
    g += callout(290, 200, 336, 200, '소뇌', 11.5, CBL[1], weight=700)
    g += callout(*p['척수'], 336, 254, '척수', 11.5, SC[1], weight=700)
    g += callout(*p['시상하부'], 100, 190, '시상하부', 9.5, DIEN[1], weight=700)
    g += callout(176, 160, 120, 212, '중간뇌', 11, MID[1], weight=700)
    g += callout(170, 192, 120, 232, '다리뇌', 11, PONS[1], weight=700)
    g += callout(188, 226, 120, 252, '숨골', 11, MED[1], weight=700)
    g += path('M60,206 L54,206 L54,258 L60,258', 'none', MUTED, 1.2) + T(48, 236, '뇌줄기', 10.5, INK, 'end', 700)
    g += T(20, 6, '← 앞(이마 쪽)', 9, MUTED, 'start') + T(304, 6, '뒤(뒤통수 쪽) →', 9, MUTED, 'end')
    return svg(650, 280, group(g, 150, 12))


# ── 대뇌: 겉질과 속질, 겉질의 기능 분담 ─────────────────────
def _coronal(cx, cy, rx, ry, notches, t=0.0):
    """대뇌의 앞 단면 윤곽. notches = (각도, 깊이, 폭) 고랑 목록(각도는 위가 -90도).
    t만큼 안쪽으로 들어간 같은 모양을 주면 겉질 두께가 고른 속질 경계가 된다."""
    pts = []
    for i in range(360):
        a = math.radians(i - 180)
        dep = t
        for ang, d, w in notches:
            da = (math.degrees(a) - ang + 180) % 360 - 180
            dep += d * math.exp(-(da / w) ** 2)
        x, y = rx * math.cos(a), ry * math.sin(a)
        r = math.hypot(x, y)
        k = max(r - dep, 0) / r
        pts.append((cx + x * k, cy + y * k))
    return pts


def _poly_d(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + 'Z'


def _smooth_d(pts):
    """smooth()가 만드는 곡선의 경로 글(d)만 꺼낸다 (clipPath용)."""
    return re.search(r' d="([^"]+)"', smooth(pts)).group(1)


def fig_cerebrum():
    b = T(4, 14, '(가) 대뇌의 단면 (앞에서 본 모습)', 10.5, INK, 'start', 700)
    notches = [(-90, 50, 1.6), (90, 30, 7)]
    for ang, d in ((-122, 13), (-148, 15), (-172, 11), (164, 19), (138, 11), (116, 9)):
        notches += [(ang, d, 2.6), (-180 - ang, d, 2.6)]
    cx, cy = 128, 120
    outer = _coronal(cx, cy, 112, 84, notches)
    inner = _coronal(cx, cy, 112, 84, notches, 10)
    b += path(_poly_d(outer), GRAYM, CER[1], 1.3) + path(_poly_d(inner), WHITEM, mix(CER[1], '#ffffff', 0.5), 0.8)
    band = [(cx - 50, cy - 8), (cx - 24, cy - 24), (cx, cy - 27), (cx + 24, cy - 24), (cx + 50, cy - 8)]
    b += smooth(band, 'none', '#dcc5cb', 11, closed=False) + smooth(band, 'none', '#f6eef0', 8, closed=False)
    b += T(72, 132, '좌반구', 10, MUTED, weight=700) + T(184, 132, '우반구', 10, MUTED, weight=700)
    b += callout(cx, cy - 20, cx, 224, '뇌량', 10, INK, 'middle', weight=700)
    b += callout(30, 72, 22, 50, '', 9) + T(4, 30, '겉질(회색질)', 9.5, CER[1], 'start', 700)
    b += T(4, 42, '신경 세포체가 모임', 8.5, MUTED, 'start')
    b += callout(56, 150, 30, 190, '', 9) + T(4, 202, '속질(백색질)', 9.5, INK, 'start', 700)
    b += T(4, 214, '축삭 돌기가 모임', 8.5, MUTED, 'start')
    # (나) 옆에서 본 왼쪽 반구: 운동령, 감각령, 연합령
    b += T(292, 14, '(나) 대뇌 겉질의 기능 분담 (왼쪽 반구)', 10.5, INK, 'start', 700)
    lat = [(40, 150), (22, 120), (18, 86), (30, 52), (58, 24), (100, 7), (150, 2), (200, 6), (246, 20), (280, 46),
           (298, 82), (300, 118), (288, 146), (266, 160), (238, 160), (212, 156), (196, 166), (176, 178), (146, 184),
           (114, 180), (92, 168), (84, 150), (64, 154)]
    cid = _gid('brainclip')
    h = ellipse(246, 186, 42, 18, '#eef0f4', '#a4abb8', 1.1) + path('M188,168 L193,206 Q201,215 209,206 L212,164', '#eef0f4', '#a4abb8', 1.1)
    h += T(246, 190, '소뇌', 8.5, MUTED)
    h += smooth(lat, CER[0], 'none', 0)
    clip = f'<clipPath id="{cid}"><path d="{_smooth_d(lat)}"/></clipPath>'
    areas = (path('M154,0 L168,0 L128,122 L114,122Z', '#e58f9f', 'none', 0)          # 운동령
             + path('M168,0 L182,0 L142,122 L128,122Z', '#f3be6b', 'none', 0)        # 감각령(피부 감각)
             + ellipse(298, 112, 26, 34, '#f3be6b', 'none', 0)                         # 시각
             + ellipse(162, 140, 26, 8, '#f3be6b', 'none', 0, rot=-16))               # 청각
    h += f'<defs>{clip}</defs><g clip-path="url(#{cid})">{areas}</g>'
    h += path('M88,152 Q140,128 204,112', 'none', CER[1], 1.3)                               # 가쪽 고랑
    h += line(168, 1, 128, 122, CER[1], 1.3)                                                    # 중심 고랑
    h += path('M252,20 Q246,90 238,158', 'none', CER[1], 0.9, '3 3')
    h += smooth(lat, 'none', CER[1], 1.5)
    for x, y, s in ((66, 84, '이마엽'), (220, 60, '마루엽'), (272, 66, '뒤통수엽'), (186, 164, '관자엽')):
        h += T(x, y, s, 9, mix(CER[1], '#ffffff', 0.15), weight=700)
    h += callout(140, 20, 112, -6, '운동령', 9.5, '#b4475c', 'end', weight=700)
    h += callout(176, 20, 200, -6, '감각령(피부 감각)', 9.5, '#a8681a', 'start', weight=700)
    h += callout(298, 104, 318, 80, '시각', 9.5, '#a8681a', 'start', weight=700)
    h += callout(152, 143, 112, 204, '청각', 9.5, '#a8681a', 'end', weight=700)
    b += group(h, 300, 30, 0.95)
    # 범례
    lx, ly = 300, 244
    for k, (c, s) in enumerate((('#e58f9f', '운동령: 수의 운동 명령'), ('#f3be6b', '감각령: 감각 정보 받기'),
                                (CER[0], '연합령: 판단·기억·언어 등'))):
        x = lx + k * 118
        b += rect(x, ly - 9, 12, 10, c, CER[1], 2, 0.8) + T(x + 16, ly, s, 8.5, INK, 'start')
    return svg(650, 252, b)


# ── 척수와 반사 ───────────────────────────────────────────
_BUTTERFLY = [(-36, -52), (-24, -44), (-12, -16), (0, -12), (12, -16), (24, -44), (36, -52), (40, -42), (30, -14),
              (40, 4), (54, 24), (52, 44), (34, 50), (20, 30), (8, 14), (0, 14), (-8, 14), (-20, 30), (-34, 50),
              (-52, 44), (-54, 24), (-40, 4), (-30, -14), (-40, -42)]
MUSCLE = ('#f4c7c0', '#b5544a')            # 근육(반응기)


def _cord(cx, cy, s=1.0):
    """척수의 가로 단면: 바깥 백색질, 안쪽 나비 모양 회색질, 가운데 중심관. 위 = 등 쪽."""
    b = ellipse(cx, cy, 88 * s, 66 * s, WHITEM, SC[1], 1.5)
    b += smooth([(cx + x * s, cy + y * s) for x, y in _BUTTERFLY], GRAYM, mix(CER[1], '#ffffff', 0.35), 1.1)
    b += circle(cx, cy + 1 * s, 2.6 * s, '#fff', mix(CER[1], '#ffffff', 0.35), 0.8)
    return b


def _soma(x, y, r=6.5, fill=NEU[0], stroke=PURPLE):
    return circle(x, y, r, fill, stroke, 1.4) + circle(x + 0.6, y - 0.4, r * 0.38, NEU_NUC, 'none', 0)


def _pline(pts, color=PURPLE, w=2.0, dash=None):
    st = ' stroke-linecap="round" stroke-linejoin="round"'
    return path('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts), 'none', color, w, dash, extra=st)


def _ends(x, y, angles, L=7, color=PURPLE):
    """축삭 돌기 말단의 가지와 단추."""
    b = ''
    for a in angles:
        r = math.radians(a)
        x2, y2 = x + L * math.cos(r), y + L * math.sin(r)
        b += line(x, y, x2, y2, color, 1.5) + circle(x2, y2, 2.3, color, 'none', 0)
    return b


def _reflex_arc(cx=470, cy=118, labels=True, letters=None):
    """회피 반사의 경로: 피부(감각기) → 감각 뉴런 → 척수(연합 뉴런) → 운동 뉴런 → 근육(반응기)."""
    b = ''
    # 피부와 근육
    b += rect(18, 30, 132, 16, SKIN, SKIN_D, 3, 1.2) + rect(18, 30, 132, 5, '#f3d9c4', 'none', 0, 0)
    b += ellipse(84, 190, 60, 15, MUSCLE[0], MUSCLE[1], 1.3)
    for k in range(5):
        b += line(40 + k * 22, 184, 46 + k * 22, 196, mix(MUSCLE[1], MUSCLE[0], 0.4), 0.9)
    # 신경 다발(후근, 전근, 척수 신경)
    tube = '#fbeedc'
    st = ' stroke-linecap="round" stroke-linejoin="round"'
    for d in (f'M{cx - 62},{cy - 40} Q{cx - 110},{cy - 56} {cx - 150},{cy - 46} Q{cx - 190},{cy - 30} {cx - 206},{cy - 12}',
              f'M{cx - 62},{cy + 40} Q{cx - 110},{cy + 52} {cx - 150},{cy + 42} Q{cx - 190},{cy + 26} {cx - 206},{cy - 4}',
              f'M{cx - 206},{cy - 8} L{cx - 300},{cy - 8}'):
        b += path(d, 'none', '#e3c49a', 15, extra=st) + path(d, 'none', tube, 12, extra=st)
    b += ellipse(cx - 140, cy - 50, 21, 12, tube, '#e3c49a', 1.3, rot=-8)             # 후근의 부푼 곳(감각 뉴런 세포체)
    b += path(f'M{cx - 300},{cy - 10} Q{cx - 340},{cy - 30} {cx - 370},{cy - 72}', 'none', '#e3c49a', 9, extra=st)
    b += path(f'M{cx - 300},{cy - 10} Q{cx - 340},{cy - 30} {cx - 370},{cy - 72}', 'none', tube, 6.5, extra=st)
    b += path(f'M{cx - 300},{cy - 6} Q{cx - 340},{cy + 20} {cx - 372},{cy + 58}', 'none', '#e3c49a', 9, extra=st)
    b += path(f'M{cx - 300},{cy - 6} Q{cx - 340},{cy + 20} {cx - 372},{cy + 58}', 'none', tube, 6.5, extra=st)
    b += _cord(cx, cy)
    # 감각 뉴런: 피부 → 후근 → 척수 등 쪽
    b += _pline([(cx - 384, cy - 76), (cx - 340, cy - 32), (cx - 300, cy - 11), (cx - 206, cy - 11),
                 (cx - 172, cy - 38), (cx - 140, cy - 52), (cx - 100, cy - 52), (cx - 62, cy - 42), (cx - 34, cy - 30)])
    b += _ends(cx - 34, cy - 30, (10, 50))
    b += line(cx - 140, cy - 52, cx - 140, cy - 46, PURPLE, 1.5) + _soma(cx - 140, cy - 44, 5.5)
    b += _ends(cx - 384, cy - 76, (-120, -150, -90), 6)
    # 연합 뉴런 (회색질 안)
    b += _soma(cx - 14, cy - 10, 6) + _pline([(cx - 22, cy - 22), (cx - 16, cy - 14)], PURPLE, 1.5)
    b += _pline([(cx - 12, cy - 3), (cx - 14, cy + 20)], PURPLE, 1.8) + _ends(cx - 14, cy + 20, (100, 150))
    # 운동 뉴런: 척수 배 쪽 → 전근 → 근육
    b += _soma(cx - 30, cy + 34, 7.5)
    for a in (-60, 20, 80):
        r = math.radians(a)
        b += line(cx - 30 + 7 * math.cos(r), cy + 34 + 7 * math.sin(r), cx - 30 + 16 * math.cos(r), cy + 34 + 16 * math.sin(r), PURPLE, 1.4)
    b += _pline([(cx - 37, cy + 37), (cx - 62, cy + 42), (cx - 100, cy + 50), (cx - 150, cy + 40), (cx - 206, cy - 5),
                 (cx - 300, cy - 5), (cx - 340, cy + 22), (cx - 380, cy + 64)])
    b += _ends(cx - 380, cy + 64, (60, 100, 130), 8)
    # 신경 자극의 방향
    for x1, y1, x2, y2 in ((cx - 272, cy - 22, cx - 240, cy - 22), (cx - 96, cy - 60, cx - 70, cy - 53),
                           (cx - 240, cy + 6, cx - 272, cy + 6), (cx - 84, cy + 57, cx - 116, cy + 58)):
        b += arrow(x1, y1, x2, y2, PURPLE, 1.6, 6)
    if labels:
        b += _bolt(cx - 400, 0, 0.5) + T(cx - 384, 14, '뜨거운 자극', 9, ORANGE, 'start', 700)
        b += T(18, 62, '피부(감각기)', 9.5, '#8a6a52', 'start', 700) + T(84, 220, '근육(반응기)', 9.5, MUSCLE[1], weight=700)
        b += T(cx - 256, cy - 30, '감각 뉴런(구심성)', 9.5, PURPLE, weight=700)
        b += T(cx - 256, cy + 24, '운동 뉴런(원심성)', 9.5, PURPLE, weight=700)
        b += callout(cx - 140, cy - 62, cx - 140, cy - 92, '후근 (등 쪽)', 9.5, '#a8681a', 'middle', weight=700)
        b += callout(cx - 120, cy + 52, cx - 120, cy + 86, '전근 (배 쪽)', 9.5, '#a8681a', 'middle', weight=700)
        b += callout(cx - 8, cy - 10, cx + 104, cy - 6, '연합 뉴런', 10, PURPLE, 'start', weight=700)
        b += callout(cx + 30, cy + 30, cx + 104, cy + 34, '회색질(속질)', 9.5, CER[1], 'start', weight=700)
        b += callout(cx + 70, cy - 36, cx + 104, cy - 50, '백색질(겉질)', 9.5, MUTED, 'start', weight=700)
    return b


def fig_reflex():
    b = _reflex_arc()
    b += T(470, 22, '척수의 단면', 10.5, INK, weight=700)
    b += _pline([(476, 92), (476, 58)], PURPLE, 1.6, '3 3') + arrow(476, 66, 476, 46, PURPLE, 1.6, 6)
    b += T(484, 46, '대뇌로(뜨겁다고 느낌)', 8.5, PURPLE, 'start')
    return svg(650, 230, b)


def fig_paths():
    """의식적 반응과 반사의 경로 비교"""
    b = ''
    rows = (('(가) 의식적 반응', '날아오는 공을 보고 손으로 잡는다.', '대뇌가 판단한 뒤 명령 → 반사보다 느리다',
             [('눈', '감각기', SKIN, SKIN_D), ('감각 신경', '', '#fdf0de', PNS), ('대뇌', '판단·명령', CER[0], CER[1]),
              ('운동 신경', '척수를 거쳐 감', '#fdf0de', PNS), ('팔 근육', '반응기', MUSCLE[0], MUSCLE[1])]),
            ('(나) 반사', '뜨거운 냄비에 손이 닿자 바로 손을 뗀다.', '대뇌를 거치지 않음 → 매우 빠르다',
             [('피부', '감각기', SKIN, SKIN_D), ('감각 신경', '', '#fdf0de', PNS), ('척수', '바로 명령', SC[0], SC[1]),
              ('운동 신경', '', '#fdf0de', PNS), ('팔 근육', '반응기', MUSCLE[0], MUSCLE[1])]))
    for r, (title, ex, note, boxes) in enumerate(rows):
        y = 6 + r * 92
        b += T(4, y + 12, title, 10.5, INK, 'start', 700) + T(110 if r == 0 else 72, y + 12, ex, 9.5, MUTED, 'start')
        b += T(646, y + 12, note, 9, PURPLE, 'end', 700)
        x = 4
        for k, (name, sub, fill, stroke) in enumerate(boxes):
            w = 100 if k != 2 else 114
            core = k == 2
            b += node(x, y + 24, w, 42, name, fill, stroke, INK, 11.5 if core else 10.5, sub=sub or None, sw=2.2 if core else 1.2)
            if k < 4:
                b += arrow(x + w + 3, y + 45, x + w + 25, y + 45, PURPLE, 2, 8)
            x += w + 29
    # 반사에서도 대뇌로 정보가 간다
    cx = 4 + 2 * 129 + 57
    b += path(f'M{cx},{98 + 66} L{cx},{98 + 80} L{cx + 24},{98 + 80}', 'none', PURPLE, 1.3, '3 3')
    b += arrow(cx + 20, 178, cx + 30, 178, PURPLE, 1.3, 6)
    b += T(cx + 34, 181, '반사가 일어난 뒤에 대뇌로도 전달되어 뜨거움을 느낀다.', 9, PURPLE, 'start')
    return svg(650, 188, b)


# ── 말초 신경계: 체성 신경과 자율 신경 ─────────────────────
def _tx(x, y, kind, n=4):
    """축삭 돌기 말단에서 분비되는 신경 전달 물질 점 (ACH 초록, NE 주황)."""
    c = ACH if kind == 'ach' else NE
    b = ''
    for k in range(n):
        dx, dy = 5 + (k % 2) * 5, -6 + k * 4
        b += circle(x + dx, y + dy, 2.2, c[0], c[1], 0.8)
    return b


def _neuron_row(y, x_soma, x_gang, x_end, gang=True):
    """중추의 세포체 → (신경절) → 반응기 쪽 말단까지 이어진 뉴런 한 줄."""
    b = _soma(x_soma, y, 6.5) + line(x_soma + 6.5, y, (x_gang - 4) if gang else x_end, y, PURPLE, 2)
    if gang:
        b += ellipse(x_gang + 14, y, 24, 14, '#fdf0de', PNS, 1.2)
        b += _ends(x_gang - 4, y, (-25, 25), 6)
        b += _soma(x_gang + 20, y, 5.5) + line(x_gang + 25.5, y, x_end, y, PURPLE, 2)
    b += _ends(x_end, y, (-30, 0, 30), 6)
    return b


def fig_efferent():
    b = rect(4, 16, 86, 176, CNS[0], CNS[1], 10, 1.3)
    b += T(36, 98, '중추', 11, PURPLE, weight=700) + T(36, 113, '신경계', 11, PURPLE, weight=700)
    b += T(36, 128, '(뇌·척수)', 8.5, MUTED)
    rows = ((44, '체성 신경', SOM, None), (110, '교감 신경', SYM, 170), (176, '부교감 신경', PARA, 420))
    X_END = 510
    for y, name, c, xg in rows:
        b += T(100, y - 16, name, 10.5, c, 'start', 700)
        b += _neuron_row(y, 74, xg or 0, X_END, xg is not None)
        if xg is None:
            b += _tx(X_END + 4, y, 'ach')
            b += T(300, y + 18, '하나의 뉴런이 중추에서 골격근까지 이어진다.', 9, MUTED)
        else:
            b += _tx(xg - 2, y, 'ach', 3)
            b += _tx(X_END + 4, y, 'ne' if c == SYM else 'ach')
            pre, post = ('짧다', '길다') if c == SYM else ('길다', '짧다')
            b += T((90 + xg) / 2, y + 18, f'이전 뉴런({pre})', 9, MUTED)
            b += T((xg + 34 + X_END) / 2, y + 18, f'이후 뉴런({post})', 9, MUTED)
        organ = ('골격근', MUSCLE) if xg is None else ('내장 기관', ('#fde3c8', '#c46a1c'))
        b += node(X_END + 22, y - 18, 96, 36, organ[0], organ[1][0], organ[1][1], INK, 10.5,
                  sub='팔다리 등' if xg is None else '심장, 위, 방광 등')
    b += callout(184, 98, 214, 76, '신경절', 9.5, '#a8681a', 'start', weight=700)
    # 범례
    b += circle(98, 206, 3, ACH[0], ACH[1], 0.8) + T(106, 210, '아세틸콜린', 9, INK, 'start')
    b += circle(186, 206, 3, NE[0], NE[1], 0.8) + T(194, 210, '노르에피네프린', 9, INK, 'start')
    b += T(296, 210, '(축삭 돌기 말단에서 분비되는 신경 전달 물질)', 8.5, MUTED, 'start')
    return svg(650, 216, b)


def _eye(cx, cy, pupil, s=1.0):
    """눈 (동공 크기 pupil = 동공의 반지름)"""
    b = path('M-20,0 Q0,-14 20,0 Q0,14 -20,0Z', '#fff', '#8a6a52', 1.2)
    b += circle(0, 0, 8.5, '#8fb4d8', '#4a6fa5', 0.9) + circle(0, 0, pupil, '#1f2430', 'none', 0)
    b += circle(-2.5, -2.5, 1.4, '#fff', 'none', 0)
    return group(b, cx, cy, s)


def _bronchi(cx, cy, s=1.0, c='#7f9cc4'):
    st = ' stroke-linecap="round" stroke-linejoin="round"'
    d = 'M0,-14 L0,-2 M0,-2 L-9,6 L-14,14 M-9,6 L-6,14 M0,-2 L9,6 L14,14 M9,6 L6,14'
    return group(path(d, 'none', c, 3.2, extra=st), cx, cy, s)


def _stomach(cx, cy, s=1.0):
    d = 'M-4,-15 L-2,-8 Q-14,-4 -12,6 Q-8,16 4,14 Q16,12 15,0 Q14,-10 6,-10 Q2,-10 2,-15Z'
    return group(path(d, '#f6d0b4', '#b9652c', 1.2), cx, cy, s)


def _bladder(cx, cy, s=1.0):
    d = 'M0,-13 Q14,-13 13,0 Q12,9 3,11 L3,16 L-3,16 L-3,11 Q-12,9 -13,0 Q-14,-13 0,-13Z'
    return group(path(d, '#fbeaa6', '#b59a2a', 1.2), cx, cy, s)


def fig_ans():
    """교감 신경과 부교감 신경의 작용 (길항 작용)"""
    CX, LX, RX = 325, 262, 388
    b = rect(4, 4, 236, 38, '#fdf0de', SYM, 6, 1.2) + rect(410, 4, 236, 38, '#dff1f1', PARA, 6, 1.2)
    b += T(122, 19, '교감 신경', 11.5, SYM, weight=700) + T(122, 34, '긴장하거나 위급할 때 작용', 9, MUTED)
    b += T(528, 19, '부교감 신경', 11.5, PARA, weight=700) + T(528, 34, '편안하게 쉴 때 작용', 9, MUTED)
    b += T(CX, 19, '같은 기관에 서로 반대로', 9, INK, weight=700) + T(CX, 33, '작용한다(길항 작용).', 9, INK, weight=700)
    rows = (('동공', '확대', '축소'), ('숨관가지', '이완(넓어짐)', '수축(좁아짐)'), ('심장', '박동 촉진(빨라짐)', '박동 억제(느려짐)'),
            ('소화관', '소화 운동 억제', '소화 운동 촉진'), ('방광', '이완(오줌을 참음)', '수축(오줌을 눔)'))
    for k, (organ, sym, para) in enumerate(rows):
        y = 66 + k * 33
        if k % 2 == 0:
            b += rect(4, y - 16, 642, 32, '#f6f7fa', 'none', 0, 0)
        b += T(LX, y + 4, sym, 10, INK, 'end', 700) + T(RX, y + 4, para, 10, INK, 'start', 700)
        if k == 0:
            b += _eye(LX - 66, y, 6.2) + _eye(RX + 62, y, 2.6) + T(CX, y + 4, '동공', 10, MUTED, weight=700)
        else:
            icon = {1: _bronchi, 2: lambda x, y_, s_: _heart(x, y_ + 2, s_), 3: _stomach, 4: _bladder}[k]
            b += icon(CX - 26, y, 0.82) + T(CX + 10, y + 4, organ, 10, MUTED, weight=700)
    b += line(LX + 14, 50, LX + 14, 214, '#d5dae3', 1) + line(RX - 14, 50, RX - 14, 214, '#d5dae3', 1)
    b += T(122, 232, '척수의 가운데 부분에서 나온다.', 9, SYM, weight=700)
    b += T(528, 232, '중간뇌, 숨골, 척수의 아래 끝에서 나온다.', 9, PARA, weight=700)
    b += T(CX, 232, '나오는 곳', 9.5, MUTED, weight=700)
    return svg(650, 240, b)


# ── 개념 지도 ─────────────────────────────────────────────
CMAP = [
    ('중추 신경계', [['뇌', '척수'], ['정보 통합', '→', '명령']]),
    ('말초 신경계', [['뇌 신경 12쌍', '척수 신경 31쌍'], ['체성 신경계', '자율 신경계']]),
    ('반응의 경로', [['의식적 반응', '반사'], ['대뇌', '척수·숨골·중간뇌']]),
]


def concept_map():
    b = ''
    for k, (title, rows) in enumerate(CMAP):
        x, w = k * 224, 202
        b += rect(x, 0, w, 100, '#fff', PURPLE, 8, 1.4)
        b += path(f'M{x},26 L{x},8 Q{x},0 {x + 8},0 L{x + w - 8},0 Q{x + w},0 {x + w},8 L{x + w},26Z', NEU[0], PURPLE, 1.4)
        b += T(x + w / 2, 18, title, 12, PURPLE, weight=700)
        for j, items in enumerate(rows):
            y = 36 + j * 32
            widths = [(_lw(s, 9.5) + (0 if s.startswith(('→', '=')) else 12)) for s in items]
            cx = x + (w - sum(widths) - 4 * (len(items) - 1)) / 2
            for s, cw in zip(items, widths):
                if s.startswith(('→', '=')):
                    b += T(cx + cw / 2, y + 15, s, 9.5, MUTED, weight=700)
                else:
                    b += rect(f'{cx:.1f}', y, f'{cw:.1f}', 22, NEU[0], PURPLE, 11, 0.9) + T(cx + cw / 2, y + 15, s, 9.5, INK)
                cx += cw + 4
        if k < 2:
            b += arrow(x + w + 2, 50, x + 222, 50, PURPLE, 2, 8)
    b += T(650, 113, '다음 단원에서는 신경계와 내분비계가 함께 항상성을 유지하는 과정을 배운다.', 8.5, MUTED, 'end')
    return svg(650, 117, b)


# ── 문제용 그림 ───────────────────────────────────────────
def fig_q_brain():
    """뇌의 세로 단면, 부분을 A~F로 표시"""
    g, p = _brain(thal=False)
    marks = (((226, 34), (330, 30), 'A'), ((198, 120), (330, 112), 'B'), ((180, 158), (110, 172), 'C'),
             ((176, 190), (110, 200), 'D'), ((192, 222), (110, 228), 'E'), ((288, 200), (330, 200), 'F'))
    for (px, py), (tx, ty), letter in marks:
        g += callout(px, py, tx, ty, letter, 17, INK, weight=700)
    return svg(250, 186, group(g, 6, 4, 0.66))


def fig_q_reflex():
    b = _reflex_arc(labels=False)
    b += T(254, 84, 'A', 26, INK, weight=700) + T(490, 106, 'B', 26, INK, weight=700) + T(254, 150, 'C', 26, INK, weight=700)
    b += T(84, 70, '피부', 20, '#8a6a52', weight=700) + T(84, 224, '근육', 20, MUSCLE[1], weight=700)
    return svg(326, 120, group(b, 0, 0, 0.5))


def fig_q_ans():
    """심장에 연결된 자율 신경 A, B"""
    b = rect(2, 8, 54, 104, CNS[0], CNS[1], 8, 1.2) + T(29, 56, '중추', 10, PURPLE, weight=700) + T(29, 70, '신경계', 10, PURPLE, weight=700)
    for y, xg, name in ((36, 92, 'A'), (88, 212, 'B')):
        b += _soma(46, y, 5.5) + line(51.5, y, xg - 4, y, PURPLE, 1.8)
        b += ellipse(xg + 12, y, 20, 12, '#fdf0de', PNS, 1.1) + _ends(xg - 4, y, (-25, 25), 5)
        b += _soma(xg + 17, y, 4.8) + line(xg + 22, y, 268, y, PURPLE, 1.8) + _ends(268, y, (-30, 0, 30), 5)
        b += T(xg + 12, y - 16, name, 13, INK, weight=700)
    b += _heart(298, 62, 1.25)
    b += T(298, 100, '심장', 10, MUTED, weight=700)
    return svg(330, 116, b)
