"""Ⅱ-4 항상성 유지: 그림

색 약속(Ⅱ-3에 이어서): 시상하부 = 사이뇌 색 DIEN(연노랑), 내분비샘 GLAND 살구색(이름 글자 GLAND_T),
표적 세포 = 세포질 CYTO·세포막 MEMB, 수용체 REC 청록 컵, 혈관 VES(Ⅰ-4 순환계 빨강 계열).
호르몬: 인슐린 INS 파랑(혈당량을 낮춘다), 글루카곤 GCG 주황(혈당량을 높인다), 에피네프린 EPI 황갈,
타이록신 THX 자주, TRH·TSH TROP 보라, 항이뇨 호르몬 ADH 물색, 일반 호르몬 점 HORM 주황.
화살표: 촉진 초록, 억제 빨강 점선(−), 교감 신경은 Ⅱ-3의 SYM 주황.
체온: 추울 때 COLD 파랑, 더울 때 WARM 빨강, 열은 물결 화살표(_heat). 정상 범위 NORMAL 초록.
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u1_2 import _lw
from units.fig_u1_6 import HEAT, _heat, carrow, parrow
from units.fig_u1_7 import _axes, _legend, _pl
from units.fig_u2_3 import CER, DIEN, MUSCLE, SKIN, SKIN_D, SYM, _limb

GLAND = ('#ffd6a5', '#c2671b')             # 내분비샘
GLAND_T = '#9a4f12'                        # 내분비샘 이름 글자
REC = '#1f8a80'                            # 수용체
HORM = ('#f4b26a', '#b8621a')              # 호르몬 (일반)
INS = ('#d6e4fb', '#2f62b0')               # 인슐린
GCG = ('#fde0cc', '#c8571c')               # 글루카곤
EPI = ('#fbe9b3', '#a57a10')               # 에피네프린
THX = ('#f6d3ea', '#a2407c')               # 타이록신
TROP = ('#e4dcf6', '#6a50ad')              # TRH·TSH
ADH = ('#d3eef4', '#227f9c')               # 항이뇨 호르몬
VES = ('#fbe1e1', '#c0453b')               # 혈관
KID = ('#f6dcd3', '#9e4f3c')               # 콩팥
NORMAL = ('#e2f2e6', '#2f8a57')            # 정상 범위
COLD = ('#e3eefb', '#3d63b8')              # 추울 때
WARM = ('#fde5e2', '#c63d3d')              # 더울 때
THEME = ('#e3f3f1', '#2a8577')             # 개념 지도


# ── 개념 지도 ─────────────────────────────────────────────
CMAP = [
    ('조절하는 두 체계', [['신경계', '내분비계'], ['빠르고 짧게', '느리고 오래']]),
    ('항상성 유지의 원리', [['음성 피드백'], ['길항 작용']]),
    ('항상성 조절의 예', [['혈당량', '체온', '삼투압'], ['조절 중추: 시상하부']]),
]


def concept_map():
    b = ''
    for k, (title, rows) in enumerate(CMAP):
        x, w = k * 224, 202
        b += rect(x, 0, w, 100, '#fff', THEME[1], 8, 1.4)
        b += path(f'M{x},26 L{x},8 Q{x},0 {x + 8},0 L{x + w - 8},0 Q{x + w},0 {x + w},8 L{x + w},26Z', THEME[0], THEME[1], 1.4)
        b += T(x + w / 2, 18, title, 12, THEME[1], weight=700)
        for j, items in enumerate(rows):
            y = 36 + j * 32
            widths = [_lw(s, 9.5) + 12 for s in items]
            cx = x + (w - sum(widths) - 4 * (len(items) - 1)) / 2
            for s, cw in zip(items, widths):
                b += rect(f'{cx:.1f}', y, f'{cw:.1f}', 22, THEME[0], THEME[1], 11, 0.9) + T(cx + cw / 2, y + 15, s, 9.5, INK)
                cx += cw + 4
        if k < 2:
            b += arrow(x + w + 2, 50, x + 222, 50, THEME[1], 2, 8)
    b += T(650, 113, '다음 단원에서는 병원체로부터 우리 몸을 지키는 방어 작용을 배운다.', 8.5, MUTED, 'end')
    return svg(650, 117, b)


# ── 외분비샘과 내분비샘, 표적 세포 ─────────────────────────
def _cup(x, y, ang, bound=None):
    """세포막의 수용체(컵 모양). ang = 세포 바깥쪽 방향(도), bound = 붙은 호르몬 색"""
    b = path('M-5,9 L-5,3 Q0,-2 5,3 L5,9', 'none', REC, 2.0)
    if bound:
        b += circle(0, 8.6, 3.6, bound[0], bound[1], 0.9)
    return group(b, x, y, 1, ang - 90)


def _hdot(x, y, c=HORM, r=3.6):
    return circle(x, y, r, c[0], c[1], 0.9)


def fig_glands():
    b = ''
    # (가) 외분비샘: 관을 통해 몸 밖으로
    b += rect(14, 28, 172, 14, SKIN, SKIN_D, 2, 1.1) + rect(95, 27, 10, 16, '#fbf3e6', 'none', 0, 0)
    b += T(186, 20, '피부 표면(몸 밖)', 9.5, MUTED, 'end')
    b += line(95, 28, 95, 118, SKIN_D, 1.1) + line(105, 28, 105, 118, SKIN_D, 1.1)
    b += rect(95.6, 42, 8.8, 76, '#fbf3e6', 'none', 0, 0)
    b += circle(100, 142, 27, GLAND[0], GLAND[1], 1.3)
    for k in range(8):
        a = math.radians(22.5 + 45 * k)
        b += line(100 + 9 * math.cos(a), 142 + 9 * math.sin(a), 100 + 27 * math.cos(a), 142 + 27 * math.sin(a), GLAND[1], 0.8)
        b += circle(100 + 19 * math.cos(a + 0.39), 142 + 19 * math.sin(a + 0.39), 2.2, GLAND[1], 'none', 0)
    b += circle(100, 142, 9, '#fbf3e6', GLAND[1], 0.9) + rect(95.6, 112, 8.8, 24, '#fbf3e6', 'none', 0, 0)
    for y in (140, 110, 84, 58, 14):
        b += circle(100, y, 3, '#9cc3ea', '#3d6fb0', 0.8)
    b += arrow(119, 120, 119, 48, '#3d6fb0', 1.6, 8) + T(125, 88, '분비물', 9.5, '#3d6fb0', 'start', 700)
    b += callout(95, 96, 72, 96, '관', 10.5, INK, weight=700)
    b += T(100, 188, '(가) 외분비샘', 11, INK, weight=700)
    b += T(100, 202, '관을 통해 몸 밖이나 소화관으로 분비', 9, MUTED)
    b += line(210, 8, 210, 204, '#dde3ee', 1, '3 3')
    # (나) 내분비샘: 관 없이 혈액으로 → 표적 세포
    b += rect(222, 122, 424, 24, VES[0], 'none', 0, 0)
    b += line(222, 122, 646, 122, VES[1], 1.3) + line(222, 146, 646, 146, VES[1], 1.3)
    b += arrow(602, 160, 640, 160, VES[1], 1.4, 7) + T(598, 164, '혈액의 흐름', 9, VES[1], 'end')
    b += T(226, 162, '혈관', 9.5, VES[1], 'start', 700)
    for i in range(3):
        for j in range(2):
            x, y = 238 + i * 22, 64 + j * 20
            b += rect(x, y, 22, 20, GLAND[0], GLAND[1], 4, 1.0) + circle(x + 11, y + 10, 3.0, GLAND[1], 'none', 0)
    b += T(271, 38, '내분비샘', 10.5, GLAND_T, weight=700) + T(271, 52, '(분비관이 없다)', 9, MUTED)
    for x in (256, 286):
        b += arrow(x, 106, x, 121, HORM[1], 1.4, 6)
    for x, y in ((262, 134), (304, 130), (348, 137), (392, 131), (468, 136), (514, 130), (560, 137), (604, 132)):
        b += _hdot(x, y)
    tx, ty, tr = 420, 68, 30
    b += circle(tx, ty, tr, CYTO, MEMB, 1.6) + nucleus(tx - 3, ty - 5, 9)
    for ang, bound in ((55, HORM), (90, None), (125, HORM)):
        px, py = tx + tr * math.cos(math.radians(ang)), ty + tr * math.sin(math.radians(ang))
        b += _cup(px, py, ang, bound)
    b += _hdot(420, 113) + arrow(436, 121, 436, 104, HORM[1], 1.2, 6)
    b += callout(395, 99, 368, 102, '수용체', 9.5, REC, weight=700)
    b += T(tx, 14, '표적 세포', 10.5, INK, weight=700) + T(tx, 27, '수용체가 있어 반응한다', 9, MUTED)
    nx, ny = 562, 68
    b += circle(nx, ny, 28, CYTO, MEMB, 1.6) + nucleus(nx + 2, ny - 4, 8.5)
    b += _hdot(546, 106) + _hdot(578, 110)
    b += T(nx, 14, '표적 세포가 아닌 세포', 10.5, INK, weight=700) + T(nx, 27, '수용체가 없어 반응하지 않는다', 9, MUTED)
    b += T(434, 188, '(나) 내분비샘', 11, INK, weight=700)
    b += T(434, 202, '관 없이 혈액으로 호르몬을 분비하고, 호르몬은 표적 세포에만 작용', 9, MUTED)
    return svg(650, 208, b)


# ── 사람의 주요 내분비샘 ──────────────────────────────────
def _upper_body(organs=True):
    """앞에서 본 사람의 윗몸(200×270)과 내분비샘. 뇌·콩팥은 흐리게, 내분비샘은 살구색."""
    b = ''
    for side in (-1, 1):
        b += _limb([(100 + side * 58, 104), (100 + side * 74, 170), (100 + side * 78, 226)], 20)
    b += _limb([(100, 64), (100, 98)], 30)
    b += path('M56,96 Q100,88 144,96 Q166,100 166,122 L156,262 Q100,274 44,262 L34,122 Q34,100 56,96Z', SKIN, SKIN_D, 1.3)
    b += circle(100, 38, 34, SKIN, SKIN_D, 1.3)
    if not organs:
        return b
    b += ellipse(100, 31, 25, 18, mix(CER[0], '#ffffff', 0.3), mix(CER[1], '#ffffff', 0.45), 1.0)
    b += ellipse(100, 46, 7.5, 4.5, DIEN[0], DIEN[1], 1.0)                                   # 시상하부
    b += line(100, 50, 100, 55, GLAND[1], 1.2) + circle(100, 58.5, 4.2, GLAND[0], GLAND[1], 1.1)  # 뇌하수체
    b += ellipse(93.5, 84, 5.5, 8.5, GLAND[0], GLAND[1], 1.0, -12) + ellipse(106.5, 84, 5.5, 8.5, GLAND[0], GLAND[1], 1.0, 12)
    b += rect(95, 85, 10, 5, GLAND[0], 'none', 1, 0) + line(95, 90, 105, 90, GLAND[1], 0.9)     # 갑상샘
    for cx in (78, 122):
        b += ellipse(cx, 192, 10, 15, '#f3dcd3', '#cfa595', 1.0)                                # 콩팥 (흐리게)
        b += path(f'M{cx - 8},{cx * 0 + 179} Q{cx},{163} {cx + 8},{179} Z', GLAND[0], GLAND[1], 1.0)   # 부신
    b += path('M80,206 Q82,198 93,199 Q113,201 132,191 Q144,186 144,194 Q140,202 120,207 Q100,212 88,213 Q79,213 80,206Z',
              GLAND[0], GLAND[1], 1.1)                                                          # 이자
    b += path('M80,246 Q90,236 100,243 Q110,236 120,246', 'none', '#e0b9ae', 1.0)
    b += ellipse(75, 247, 7, 5, GLAND[0], GLAND[1], 1.0) + ellipse(125, 247, 7, 5, GLAND[0], GLAND[1], 1.0)  # 난소
    return b


GLAND_PTS = {'시상하부': (100, 46), '뇌하수체': (100, 58.5), '갑상샘': (100, 84), '부신': (122, 174),
             '이자': (136, 194), '생식샘': (75, 247)}


def _gbox(x, y, w, title, lines, size=9):
    """내분비샘 이름과 호르몬 상자. lines의 항목은 글 또는 (작은 이름, 글)."""
    h = 22 + len(lines) * 13.5
    b = rect(x, y, w, h, '#fffaf3', GLAND[1], 6, 1.1) + T(x + 9, y + 15, title, 10.5, GLAND_T, 'start', 700)
    for i, ln in enumerate(lines):
        yy = y + 31 + i * 13.5
        if isinstance(ln, tuple):
            tag, text = ln
            if tag:
                b += T(x + 9, yy, tag, 8.5, MUTED, 'start', 700)
            b += T(x + 38, yy, text, size, INK, 'start')
        else:
            b += T(x + 9, yy, ln, size, INK, 'start')
    return b


ENDO_L = (('시상하부', 2, ['TRH 등을 분비하여 뇌하수체의', '호르몬 분비를 조절한다.']),
          ('뇌하수체', 60, [('전엽', 'TSH: 갑상샘의 호르몬 분비 촉진'), ('', '성장 호르몬: 몸의 생장 촉진'),
                          ('후엽', 'ADH(항이뇨 호르몬): 물 재흡수 촉진'), ('', '옥시토신: 자궁 수축 촉진')]),
          ('생식샘', 192, ['난소: 에스트로젠, 정소: 테스토스테론', '→ 2차 성징이 나타나게 한다.']))
ENDO_R = (('갑상샘', 40, ['타이록신: 물질대사(세포 호흡)를', '촉진하여 열 발생량을 늘린다.']),
          ('부신 속질', 108, ['에피네프린: 혈당량을 높이고', '심장 박동을 촉진한다.']),
          ('이자', 176, [('β세포', '인슐린: 혈당량을 낮춘다.'), ('α세포', '글루카곤: 혈당량을 높인다.')]))


def fig_endocrine():
    X0, Y0, s = 235, 2, 0.9
    b = group(_upper_body(), X0, Y0, s)
    W = 212
    for (title, y, lines), left in [(e, True) for e in ENDO_L] + [(e, False) for e in ENDO_R]:
        x = 0 if left else 650 - W
        b += _gbox(x, y, W, title, lines)
        key = '부신' if title == '부신 속질' else title
        gx, gy = GLAND_PTS[key]
        ex = x + W if left else x
        b += line(ex, y + 11, X0 + gx * s, Y0 + gy * s, GRAY, 0.9) + circle(X0 + gx * s, Y0 + gy * s, 2.0, GRAY, 'none', 0)
    return svg(650, 246, b)


# ── 음성 피드백: TRH → TSH → 타이록신 ──────────────────────
def fig_feedback():
    X, W = 10, 160
    cx = X + W / 2
    b = node(X, 4, W, 36, '시상하부', DIEN[0], DIEN[1], INK, 11.5)
    b += node(X, 66, W, 36, '뇌하수체 전엽', GLAND[0], GLAND[1], GLAND_T, 11.5)
    b += node(X, 128, W, 36, '갑상샘', GLAND[0], GLAND[1], GLAND_T, 11.5)
    b += node(X, 190, W, 40, '온몸의 세포', CYTO, MEMB, INK, 11, sub='물질대사(세포 호흡) 촉진')
    for y0, y1, name, c in ((40, 66, 'TRH', TROP), (102, 128, 'TSH', TROP), (164, 190, '타이록신', THX)):
        b += arrow(cx, y0, cx, y1, GREEN, 2.0, 8) + T(cx - 10, (y0 + y1) / 2 + 4, name, 10, c[1], 'end', 700)
    # 억제(음성 피드백)
    fx = 212
    b += path(f'M{cx},177 L{fx},177 L{fx},22', 'none', RED, 1.6, '5 3')
    b += arrow(fx, 22, X + W + 2, 22, RED, 1.6, 8) + arrow(fx, 84, X + W + 2, 84, RED, 1.6, 8)
    for y in (22, 84):
        b += circle(X + W + 22, y, 7, '#fff', RED, 1.2) + T(X + W + 22, y + 4, '−', 12, RED, weight=700)
    b += T(fx + 8, 116, '타이록신이 많으면', 9.5, RED, 'start', 700) + T(fx + 8, 130, 'TRH·TSH 분비 억제', 9.5, RED, 'start', 700)
    # 오른쪽: 되돌아오는 고리
    cxr, cyr, L, R = 496, 118, 398, 594
    nodes = {'top': (cxr, 28, '혈중 타이록신|농도 증가', THX), 'right': (R, cyr, 'TRH·TSH|분비 감소', WARM),
             'bottom': (cxr, 208, '혈중 타이록신|농도 감소', THX), 'left': (L, cyr, 'TRH·TSH|분비 증가', NORMAL)}
    for (x, y, text, c) in nodes.values():
        b += node(x - 55, y - 18, 110, 36, text, c[0], c[1], INK, 10)
    b += carrow((cxr + 56, 28), (R - 8, 28), (R, 60), (R, 99), MUTED, 1.6)
    b += carrow((R, 137), (R, 176), (R - 8, 208), (cxr + 56, 208), MUTED, 1.6)
    b += carrow((cxr - 56, 208), (L + 8, 208), (L, 176), (L, 137), MUTED, 1.6)
    b += carrow((L, 99), (L, 60), (L + 8, 28), (cxr - 56, 28), MUTED, 1.6)
    b += T(cxr, cyr - 2, '음성 피드백', 11.5, RED, weight=700) + T(cxr, cyr + 14, '일정한 범위 유지', 9, MUTED)
    b += line(332, 8, 332, 228, '#dde3ee', 1, '3 3')
    return svg(650, 234, b)


# ── 혈당량 조절 ───────────────────────────────────────────
def fig_glucose():
    b = ''
    # 혈당량이 높을 때
    b += node(0, 22, 88, 46, '혈당량 높음', '#fff', INK, INK, 10.5, sub='식사 후')
    b += arrow(88, 45, 104, 45, MUTED, 1.6, 7)
    b += node(104, 22, 88, 46, '이자 β세포', GLAND[0], GLAND[1], GLAND_T, 10.5)
    b += line(192, 45, 232, 45, INS[1], 2.0) + T(212, 38, '인슐린', 10, INS[1], weight=700)
    b += parrow([(232, 45), (232, 20), (256, 20)], INS[1], 2.0) + parrow([(232, 45), (232, 70), (256, 70)], INS[1], 2.0)
    b += node(256, 0, 162, 40, '간', '#f6dcd3', '#9e4f3c', INK, 10.5, sub='포도당을 글라이코젠으로 합성')
    b += node(256, 50, 162, 40, '온몸의 세포', CYTO, MEMB, INK, 10.5, sub='혈액의 포도당 흡수 증가')
    b += arrow(418, 20, 446, 38, MUTED, 1.6, 7) + arrow(418, 70, 446, 52, MUTED, 1.6, 7)
    b += node(446, 22, 88, 46, '혈당량 감소', '#fff', INS[1], INS[1], 10.5)
    # 혈당량이 낮을 때
    b += node(0, 150, 88, 46, '혈당량 낮음', '#fff', INK, INK, 10.5, sub='공복, 운동 중')
    b += arrow(88, 173, 104, 173, MUTED, 1.6, 7)
    b += node(104, 150, 88, 46, '이자 α세포', GLAND[0], GLAND[1], GLAND_T, 10.5)
    b += arrow(192, 173, 256, 173, GCG[1], 2.0, 8) + T(222, 166, '글루카곤', 10, GCG[1], weight=700)
    b += node(256, 152, 162, 42, '간', '#f6dcd3', '#9e4f3c', INK, 10.5, sub='글라이코젠을 포도당으로 분해')
    b += arrow(418, 173, 446, 173, MUTED, 1.6, 7)
    b += node(446, 150, 88, 46, '혈당량 증가', '#fff', GCG[1], GCG[1], 10.5)
    # 신경계도 함께: 시상하부 → 교감 신경 → 부신 속질 → 에피네프린
    b += arrow(44, 196, 44, 212, MUTED, 1.6, 7)
    b += node(0, 212, 88, 34, '시상하부', DIEN[0], DIEN[1], INK, 10.5)
    b += arrow(88, 229, 128, 229, SYM, 2.0, 8) + T(108, 222, '교감 신경', 9, SYM, weight=700)
    b += node(128, 212, 80, 34, '부신 속질', GLAND[0], GLAND[1], GLAND_T, 10.5)
    b += parrow([(208, 229), (322, 229), (322, 196)], EPI[1], 2.0) + T(266, 243, '에피네프린', 9.5, EPI[1], weight=700)
    # 길항 작용과 정상 범위
    b += arrow(148, 92, 148, 70, RED, 1.4, 7) + arrow(148, 124, 148, 148, RED, 1.4, 7)
    b += T(148, 112, '길항 작용', 10, RED, weight=700)
    b += arrow(534, 52, 572, 92, MUTED, 1.6, 7) + arrow(534, 166, 572, 132, MUTED, 1.6, 7)
    b += node(566, 88, 84, 50, '정상 혈당량', NORMAL[0], NORMAL[1], INK, 10.5, sub='약 100 mg/dL')
    return svg(650, 250, b)


def _gx(x0, w, t, tmax):
    return x0 + t / tmax * w


def _graph_ticks(x0, y0, w, h, xs, tmax, ys, vmin, vmax, size=8.5):
    b = ''
    oy = y0 + h
    for t in xs:
        x = _gx(x0, w, t, tmax)
        b += line(x, oy, x, oy + 3, INK, 0.9) + T(x, oy + 13, str(t), size, MUTED)
    for v in ys:
        y = oy - (v - vmin) / (vmax - vmin) * h
        b += line(x0 - 3, y, x0, y, INK, 0.9) + T(x0 - 5, y + 3, str(v), size, MUTED, 'end')
    return b


def _curve(x0, y0, w, h, pts, tmax, vmin, vmax, color, width=2.2, dash=None):
    P = [(_gx(x0, w, t, tmax), y0 + h - (v - vmin) / (vmax - vmin) * h) for t, v in pts]
    return smooth(P, 'none', color, width, closed=False, dash=dash)


GLU_CURVE = ((0, 90), (0.5, 90), (0.75, 106), (1.0, 128), (1.25, 139), (1.5, 136), (2.0, 114), (2.5, 98), (3.0, 92),
             (3.5, 90), (4.0, 90))
INS_CURVE = ((0, 1.0), (0.5, 1.0), (0.75, 1.8), (1.0, 3.6), (1.3, 4.8), (1.6, 4.5), (2.0, 3.2), (2.5, 1.9), (3.0, 1.2),
             (3.5, 1.0), (4.0, 1.0))
GCG_CURVE = ((0, 3.5), (0.5, 3.5), (0.75, 3.3), (1.0, 2.7), (1.3, 2.2), (1.6, 2.1), (2.0, 2.4), (2.5, 2.9), (3.0, 3.3),
             (3.5, 3.5), (4.0, 3.5))


def fig_glucose_graph():
    b = ''
    x0, y0, w, h = 56, 26, 226, 112
    wd = w - 34
    b += _axes(x0, y0, w, h, '시간(h)', '혈당량(mg/dL)', 9)
    b += _graph_ticks(x0, y0, wd, h, (0, 1, 2, 3, 4), 4, (80, 100, 120, 140), 60, 150)
    xm = _gx(x0, wd, 0.5, 4)
    b += line(xm, y0 + 4, xm, y0 + h, GRAY, 1, '3 3') + T(xm + 4, y0 + 12, '식사', 9, MUTED, 'start', 700)
    b += _curve(x0, y0, wd, h, GLU_CURVE, 4, 60, 150, INK, 2.2)
    b += T(x0 + w / 2, 172, '(가) 혈당량', 10, INK, weight=700)
    x0 = 384
    b += _axes(x0, y0, w, h, '시간(h)', '혈중 농도(상댓값)', 9)
    b += _graph_ticks(x0, y0, wd, h, (0, 1, 2, 3, 4), 4, (), 0, 6)
    xm = _gx(x0, wd, 0.5, 4)
    b += line(xm, y0 + 4, xm, y0 + h, GRAY, 1, '3 3') + T(xm + 4, y0 + 12, '식사', 9, MUTED, 'start', 700)
    b += _curve(x0, y0, wd, h, INS_CURVE, 4, 0, 6, INS[1], 2.2)
    b += _curve(x0, y0, wd, h, GCG_CURVE, 4, 0, 6, GCG[1], 2.2, '6 3')
    b += _legend(x0 + 112, y0 + 4, [('인슐린', INS[1], None, 2.2), ('글루카곤', GCG[1], '6 3', 2.2)], 9)
    b += T(x0 + w / 2, 172, '(나) 인슐린과 글루카곤의 농도', 10, INK, weight=700)
    return svg(650, 178, b)


# ── 체온 조절 ─────────────────────────────────────────────
def _skin_icon(x, y, wide):
    """피부 단면: 혈관 굵기(수축·확장)와 빠져나가는 열"""
    b = rect(x, y + 16, 64, 28, '#fbe9dc', SKIN_D, 3, 1.0) + line(x, y + 22, x + 64, y + 22, SKIN_D, 0.8)
    hw = 5.0 if wide else 1.8
    b += rect(x + 4, y + 33 - hw, 56, 2 * hw, '#e47b72', '#b8443b', hw, 0.8)
    n = 3 if wide else 1
    for k in range(n):
        xx = x + 32 + (k - (n - 1) / 2) * 18
        b += _heat(xx, y + 15, xx, y - 1, HEAT, 1.3, 2.2, 6)
    return b


def _muscle_icon(x, y):
    b = ellipse(x + 32, y + 24, 24, 10, MUSCLE[0], MUSCLE[1], 1.1)
    for k in range(-2, 3):
        b += line(x + 32 + k * 7, y + 16, x + 32 + k * 7, y + 32, mix(MUSCLE[1], '#ffffff', 0.45), 0.7)
    for sx in (x + 2, x + 62):
        b += path(f'M{sx},{y + 12} l3,4 -3,4 3,4 -3,4 3,4 -3,4', 'none', MUSCLE[1], 1.1)
    return b


def _gland_icon(x, y):
    """갑상샘(나비 모양)과 부신(콩팥 위)"""
    b = ellipse(x + 13, y + 22, 5.5, 9, GLAND[0], GLAND[1], 1.0, -12) + ellipse(x + 25, y + 22, 5.5, 9, GLAND[0], GLAND[1], 1.0, 12)
    b += rect(x + 15, y + 23, 8, 5, GLAND[0], 'none', 1, 0)
    b += ellipse(x + 50, y + 30, 9, 13, '#f3dcd3', '#cfa595', 1.0)
    b += path(f'M{x + 43},{y + 19} Q{x + 50},{y + 5} {x + 57},{y + 19} Z', GLAND[0], GLAND[1], 1.0)
    return b


def _drop(x, y, s=1.0):
    d = 'M0,-7 C3,-2 5,1 5,3.5 A5,5 0 0 1 -5,3.5 C-5,1 -3,-2 0,-7Z'
    return group(path(d, '#bfe0f6', '#3d84b8', 1.0), x, y, s)


def _sweat_icon(x, y):
    b = rect(x, y + 28, 64, 16, '#fbe9dc', SKIN_D, 3, 1.0)
    for dx, dy in ((14, 16), (32, 8), (50, 18)):
        b += _drop(x + dx, y + dy)
    return b


def _flame_icon(x, y, low=True):
    d = 'M0,-14 C6,-6 10,-2 10,5 A10,10 0 0 1 -10,5 C-10,-1 -6,-4 -4,-10 C-2,-5 0,-4 0,-14Z'
    b = group(path(d, '#fde3c8', ORANGE, 1.1), x + 24, y + 28, 0.9 if low else 1.1)
    if low:
        b += arrow(x + 50, y + 12, x + 50, y + 38, COLD[1], 1.8, 7)
    return b


def fig_temp():
    b = node(230, 2, 190, 40, '시상하부', DIEN[0], DIEN[1], INK, 11.5, sub='체온 조절 중추: 체온 변화 감지')
    b += arrow(290, 42, 170, 62, MUTED, 1.6, 7) + arrow(360, 42, 480, 62, MUTED, 1.6, 7)
    b += rect(0, 62, 314, 26, COLD[0], COLD[1], 6, 1.2) + T(157, 80, '체온이 낮아질 때 (추울 때)', 11, COLD[1], weight=700)
    b += rect(336, 62, 314, 26, WARM[0], WARM[1], 6, 1.2) + T(493, 80, '체온이 높아질 때 (더울 때)', 11, WARM[1], weight=700)
    rows_l = ((lambda x, y: _skin_icon(x, y, False), '피부 근처 혈관 수축', '교감 신경 작용 → 열 발산량 감소'),
              (_muscle_icon, '골격근 떨림', '근육이 떨리며 열 발생량 증가'),
              (_gland_icon, '타이록신·에피네프린 분비 증가', '물질대사 촉진 → 열 발생량 증가'))
    rows_r = ((lambda x, y: _skin_icon(x, y, True), '피부 근처 혈관 확장', '교감 신경 작용 약해짐 → 열 발산량 증가'),
              (_sweat_icon, '땀 분비 증가', '땀이 증발하며 열을 빼앗아 열 발산량 증가'),
              (lambda x, y: _flame_icon(x, y, True), '물질대사 감소', '열 발생량 감소'))
    for k in range(3):
        y = 96 + k * 50
        for x0, rows, c in ((0, rows_l, COLD), (336, rows_r, WARM)):
            icon, title, sub = rows[k]
            b += icon(x0 + 4, y)
            b += node(x0 + 76, y, 238, 46, title, '#fff', c[1], INK, 10.5, sub=sub, subsize=9)
    return svg(650, 244, b)


# ── 삼투압 조절 ───────────────────────────────────────────
def fig_osmo():
    b = ''
    xs = ((0, 120), (136, 80), (232, 98), (346, 96), (458, 88))
    rows = ((6, (('혈장 삼투압 높음', '땀을 많이 흘릴 때'), ('시상하부', '변화 감지'), ('뇌하수체 후엽', 'ADH 분비 증가'),
                 ('콩팥', '물의 재흡수 증가'), ('오줌량 감소', '진한 오줌'))),
            (140, (('혈장 삼투압 낮음', '물을 많이 마실 때'), ('시상하부', '변화 감지'), ('뇌하수체 후엽', 'ADH 분비 감소'),
                   ('콩팥', '물의 재흡수 감소'), ('오줌량 증가', '묽은 오줌'))))
    fills = ((('#fff', INK), DIEN, GLAND, KID, ('#fff', INK)))
    for y, items in rows:
        for k, ((x, w), (title, sub), c) in enumerate(zip(xs, items, fills)):
            tc = GLAND_T if c is GLAND else INK
            b += node(x, y, w, 50, title, c[0], c[1], tc, 10.5, sub=sub, subsize=9)
            if k < 4:
                col = ADH[1] if k == 2 else MUTED
                b += arrow(x + w, y + 25, xs[k + 1][0], y + 25, col, 1.8 if k == 2 else 1.6, 7)
    b += arrow(546, 50, 576, 78, MUTED, 1.6, 7) + arrow(546, 146, 576, 118, MUTED, 1.6, 7)
    b += node(562, 73, 88, 50, '혈장 삼투압', NORMAL[0], NORMAL[1], INK, 10.5, sub='정상 범위')
    b += T(290, 94, 'ADH(항이뇨 호르몬)는 콩팥에서 물의 재흡수를 촉진한다.', 9.5, ADH[1], weight=700)
    b += T(290, 110, '물이 많이 재흡수될수록 오줌의 양은 줄고 오줌은 진해진다.', 9, MUTED)
    return svg(650, 194, b)


ADH_LINE = ((0.2, 0.06), (0.96, 0.9))
URINE = ((0, 1.0), (30, 1.0), (45, 1.4), (60, 3.8), (75, 6.8), (90, 7.8), (105, 6.6), (120, 4.4), (150, 1.9), (180, 1.2))


def fig_osmo_graph():
    b = ''
    x0, y0, w, h = 56, 26, 226, 112
    b += _axes(x0, y0, w, h, '혈장 삼투압', '혈중 ADH 농도', 9)
    (ax, ay), (bx, by) = [(x0 + u * w, y0 + h - v * h) for u, v in ADH_LINE]
    b += _pl([(x0 + 2, ay), (ax, ay), (bx, by)], ADH[1], 2.4)
    b += T(x0 + w / 2, 172, '(가) 혈장 삼투압과 혈중 ADH 농도', 10, INK, weight=700)
    x0 = 384
    wd = w - 34
    b += _axes(x0, y0, w, h, '시간(분)', '오줌 생성량(상댓값)', 9)
    b += _graph_ticks(x0, y0, wd, h, (0, 60, 120, 180), 180, (), 0, 9)
    xm = _gx(x0, wd, 30, 180)
    b += line(xm, y0 + 4, xm, y0 + h, GRAY, 1, '3 3') + T(xm + 4, y0 + 12, '물 1 L 마심', 9, MUTED, 'start', 700)
    b += _curve(x0, y0, wd, h, URINE, 180, 0, 9, ADH[1], 2.2)
    b += T(x0 + w / 2, 172, '(나) 물 1 L를 마신 뒤의 오줌 생성량', 10, INK, weight=700)
    return svg(650, 178, b)


# ── 문제용 그림 ───────────────────────────────────────────
def fig_q_glands():
    """윗몸의 내분비샘을 A~D로 표시"""
    s, X0, Y0 = 0.58, 4, 2
    b = group(_upper_body(), X0, Y0, s)
    for key, letter, ty in (('뇌하수체', 'A', 24), ('갑상샘', 'B', 50), ('부신', 'C', 97), ('이자', 'D', 124)):
        gx, gy = GLAND_PTS[key]
        b += callout(X0 + gx * s, Y0 + gy * s, 148, ty, letter, 13, INK, weight=700)
    return svg(162, 162, b)


def fig_q_glucose():
    b = ''
    x0, y0, w, h = 30, 22, 270, 84
    b += _axes(x0, y0, w, h, '시간', '혈중 농도(상댓값)', 9)
    xm = _gx(x0, w, 0.5, 4)
    b += line(xm, y0 + 4, xm, y0 + h, GRAY, 1, '3 3') + T(xm + 4, y0 + 10, '탄수화물 섭취', 9, MUTED, 'start', 700)
    b += _curve(x0, y0, w, h, INS_CURVE, 4, 0, 6, INK, 2.0)
    b += _curve(x0, y0, w, h, GCG_CURVE, 4, 0, 6, '#8a6a3a', 2.0, '6 3')
    for t, name in ((1.3, 't1'), (3.3, 't2')):
        x = _gx(x0, w, t, 4)
        b += line(x, y0 + 20, x, y0 + h, GRAY, 0.9, '2 3')
        b += T(x, y0 + h + 13, f'{I("t")}<tspan dy="3" font-size="0.75em">{name[1]}</tspan>', 10, INK)
    b += T(_gx(x0, w, 2.05, 4) + 8, 60, 'X', 11, INK, 'start', 700) + T(_gx(x0, w, 3.8, 4), 54, 'Y', 11, '#8a6a3a', 'middle', 700)
    return svg(320, 126, b)


def fig_q_temp():
    b = node(0, 44, 58, 32, '시상하부', DIEN[0], DIEN[1], INK, 9.5)
    b += parrow([(58, 54), (78, 54), (78, 21), (98, 21)], PURPLE, 1.6) + T(82, 42, '㉠', 11, PURPLE, 'start', 700)
    b += node(98, 6, 122, 30, '피부 근처 혈관 수축', '#fff', COLD[1], INK, 9.5)
    b += parrow([(58, 66), (78, 66), (78, 99), (88, 99)], MUTED, 1.6)
    b += node(88, 84, 76, 30, '뇌하수체 전엽', GLAND[0], GLAND[1], GLAND_T, 9)
    b += arrow(164, 99, 184, 99, MUTED, 1.6, 7)
    b += node(184, 84, 48, 30, '갑상샘', GLAND[0], GLAND[1], GLAND_T, 9)
    b += arrow(232, 99, 256, 99, MUTED, 1.6, 7) + T(244, 92, '㉡', 11, INK, weight=700)
    b += node(256, 84, 44, 30, '세포', CYTO, MEMB, INK, 9)
    return svg(302, 118, b)


def fig_q_adh():
    b = ''
    x0, y0, w, h = 30, 20, 230, 86
    b += _axes(x0, y0, w, h, '혈장 삼투압', '혈중 ADH 농도', 9)
    (ax, ay), (bx, by) = [(x0 + u * w, y0 + h - v * h) for u, v in ADH_LINE]
    b += _pl([(x0 + 2, ay), (ax, ay), (bx, by)], INK, 2.0)
    for u, k in ((0.42, 1), (0.8, 2)):
        x = x0 + u * w
        y = y0 + h - (ADH_LINE[0][1] + (u - ADH_LINE[0][0]) / (ADH_LINE[1][0] - ADH_LINE[0][0]) * (ADH_LINE[1][1] - ADH_LINE[0][1])) * h
        b += line(x, y, x, y0 + h, GRAY, 0.9, '3 3') + circle(x, y, 2.6, INK, 'none', 0)
        b += T(x, y0 + h + 14, f'{I("p")}<tspan dy="3" font-size="0.75em">{k}</tspan>', 10, INK)
    return svg(276, 126, b)
