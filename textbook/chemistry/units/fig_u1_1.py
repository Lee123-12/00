"""Ⅰ-1 화학과 우리 생활: 그림

색 약속: 분야 색 = 식량 초록, 의류 보라, 주거 주황, 의약품 빨강, 첨단 기술 파랑, 환경 청록.
분자 모형은 draw.model(채움 모형)로, 원자 색은 책 앞의 약속(H 흰색, C 검정, N 파랑, O 빨강, Cl 초록)을 따른다.
"""
import math

from draw import *  # noqa: F401,F403

FOOD, CLOTH, HOUSE, MED, TECH, ENV = GREEN, PURPLE, ORANGE, RED, BLUE, TEAL
CONCRETE, REBAR, GLASS, INSUL = '#d5d9e0', '#6b7385', '#cfe4f7', '#f6e08a'
UV = '#7b4fb3'


def _wavy(x1, y1, x2, y2, color=UV, w=1.8, n=4, amp=3.5):
    """물결선 화살표(자외선 등)"""
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    px, py = -uy, ux
    pts = []
    for k in range(41):
        t = k / 40 * (L - 9)
        a = amp * math.sin(2 * math.pi * n * k / 40)
        pts.append(f'{x1 + ux * t + px * a:.1f},{y1 + uy * t + py * a:.1f}')
    return (f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="{w}"/>'
            + arrow(x2 - ux * 10, y2 - uy * 10, x2, y2, color, w, 8))


def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 10, 120, 56, '#fff', color, 9, 2)
                + T(x + 60, 34, title, 12.5, color, weight=700) + T(x + 60, 53, subt, 10, MUTED))
    b = node_(4, '① 식량', '암모니아 합성', FOOD)
    b += node_(134, '② 의류', '합성 섬유', CLOTH)
    b += node_(264, '③ 주거', '철 · 시멘트 · 플라스틱', HOUSE)
    b += node_(394, '④ 현대 기술', '의약품 · 반도체 · 전지', TECH)
    b += node_(524, '⑤ 환경', '양면성과 해결', ENV)
    b += line(8, 76, 380, 76, MUTED, 1.2) + T(194, 92, '인류의 오랜 문제를 해결', 10.5, INK, weight=700)
    b += line(398, 76, 510, 76, TECH, 1.2) + T(454, 92, '과학·기술의 발전', 10.5, TECH, weight=700)
    b += line(528, 76, 640, 76, ENV, 1.2) + T(584, 92, '새 문제도 화학으로', 10.5, ENV, weight=700)
    return svg(648, 100, b)


# ── 1. 식량 ──────────────────────────────────────────────
def _bag(cx, cy, label='질소 비료'):
    """비료 포대"""
    p = (f'<path d="M{cx - 22},{cy - 22} Q{cx},{cy - 28} {cx + 22},{cy - 22} L{cx + 26},{cy + 22} '
         f'Q{cx},{cy + 28} {cx - 26},{cy + 22} Z" fill="#efe2cf" stroke="{INK}" stroke-width="1.3"/>')
    return (p + line(cx - 14, cy - 25, cx + 14, cy - 25, INK, 2)
            + circle(cx, cy + 1, 11, '#fff', FOOD, 1.6) + T(cx, cy + 6, 'N', 13, FOOD, weight=700))


def _wheat(cx, base, h=46, color='#c99a2e'):
    """벼·밀 이삭 세 줄기"""
    b = ''
    for dx, lean in ((-12, -0.22), (0, 0), (12, 0.22)):
        x0, x1, y1 = cx + dx * 0.4, cx + dx + lean * 10, base - h
        b += f'<path d="M{x0:.1f},{base} Q{x0:.1f},{base - h * 0.5:.1f} {x1:.1f},{y1:.1f}" fill="none" stroke="#6f8f3a" stroke-width="1.8"/>'
        for k in range(4):
            gy = y1 + 4 + k * 5.2
            gx = x1 - lean * k * 1.5
            b += (f'<ellipse cx="{gx - 3:.1f}" cy="{gy:.1f}" rx="2.4" ry="4" fill="{color}" transform="rotate(-25 {gx - 3:.1f} {gy:.1f})"/>'
                  f'<ellipse cx="{gx + 3:.1f}" cy="{gy:.1f}" rx="2.4" ry="4" fill="{color}" transform="rotate(25 {gx + 3:.1f} {gy:.1f})"/>')
        b += f'<ellipse cx="{x1:.1f}" cy="{y1 - 1:.1f}" rx="2.2" ry="4" fill="{color}"/>'
    b += f'<path d="M{cx - 4},{base - 12} q-12,-4 -16,-16" fill="none" stroke="#6f8f3a" stroke-width="1.6"/>'
    return b


def fig_haber_flow():
    """공기 중 질소 → 하버·보슈법 → 암모니아 → 질소 비료 → 식량"""
    b = ''
    # 원료
    b += rect(6, 8, 112, 58, '#eef4fd', '#b9cbf3', 8, 1)
    b += model('N2', 34, 24, 17) + model('N2', 86, 24, 17) + model('N2', 34, 50, 17) + model('O2', 86, 50, 17)
    b += T(62, 80, '공기 속 질소(' + chs('N2', 10.5) + ')', 10.5, INK, weight=700)
    b += rect(6, 96, 112, 40, '#f5f7fb', '#c9d2e3', 8, 1)
    b += model('H2', 38, 116, 16) + model('H2', 80, 116, 16)
    b += T(62, 150, '수소(' + chs('H2', 10.5) + ')', 10.5, INK, weight=700)
    b += arrow(120, 40, 158, 64, MUTED, 1.8, 8) + arrow(120, 116, 158, 90, MUTED, 1.8, 8)
    # 반응 장치
    b += rect(160, 30, 118, 94, '#e9edf3', INK, 12, 1.4)
    b += T(219, 52, '하버·보슈법', 12, INK, weight=700)
    b += T(219, 72, '400~500 °C', 10, MUTED) + T(219, 87, '약 200기압', 10, MUTED) + T(219, 102, '철 촉매', 10, MUTED)
    b += T(219, 146, chs('N2', 11) + ' + 3' + chs('H2', 11) + ' → 2' + chs('NH3', 11), 11, FOOD, weight=700)
    b += arrow(280, 77, 312, 77, MUTED, 1.8, 8)
    # 암모니아
    b += model('NH3', 356, 74, 24)
    b += T(358, 118, '암모니아(' + chs('NH3', 10.5) + ')', 10.5, INK, weight=700)
    b += arrow(398, 77, 428, 77, MUTED, 1.8, 8)
    b += _bag(462, 76)
    b += T(462, 118, '질소 비료', 10.5, INK, weight=700)
    b += arrow(494, 77, 524, 77, MUTED, 1.8, 8)
    b += _wheat(568, 102)
    b += T(568, 118, '식량 증산', 10.5, FOOD, weight=700)
    return svg(640, 156, b)


def fig_population():
    """세계 인구 변화(UN 추정치를 반올림). 가로축은 1900년부터 센 햇수로 그리고 연도로 적는다."""
    g = Graph(310, 184, (0, 130), (0, 90), '연도', '세계 인구(억 명)', L=40, R=22, Tm=24, B=26)
    data = [(1900, 16), (1910, 17.5), (1920, 18.6), (1930, 20.7), (1940, 23), (1950, 25.4), (1960, 30.2),
            (1970, 37), (1980, 44.4), (1990, 53.3), (2000, 61.5), (2010, 69.9), (2020, 78.4), (2022, 80)]
    g.plot([(yr - 1900, v) for yr, v in data], BLUE, 2.6)
    for y in (20, 40, 60, 80):
        g.ytick(y)
    for x in (50, 100):
        g.xtick(x, str(1900 + x))
    g.back.append(line(g.X(13), g.Y(0), g.X(13), g.Y(66), FOOD, 1.2, '4 3'))
    g.note(15, 76, '1913 암모니아', 10, FOOD, 'start', 700)
    g.note(15, 68, '대량 생산 시작', 10, FOOD, 'start', 700)
    g.front.append(circle(g.X(122), g.Y(80), 3.5, BLUE, 'none', 0))
    g.note(117, 84, '약 80억 명(2022)', 10, BLUE, 'end', 700)
    return svg(310, 184, g.render().replace('>0</text>', '>1900</text>', 1))


def fig_ex_haber():
    """예제: 암모니아 합성 반응의 분자 모형"""
    b = model('N2', 30, 40, 22)
    b += T(66, 46, '+', 16, INK)
    b += model('H2', 96, 26, 20) + model('H2', 96, 52, 20) + model('H2', 128, 39, 20)
    b += arrow(152, 40, 186, 40, INK, 1.8, 8)
    b += model('NH3', 216, 36, 22) + model('NH3', 278, 36, 22)
    b += T(30, 80, '질소', 10, MUTED) + T(112, 80, '수소', 10, MUTED) + T(247, 80, '암모니아', 10, MUTED)
    return svg(312, 88, b)


# ── 2. 의류 ──────────────────────────────────────────────
def _bead(x, y, r=5.5, fill='#c7b1e6', stroke=CLOTH):
    return circle(x, y, r, fill, stroke, 1.1)


def fig_polymer():
    b = ''
    # (가) 단위체
    b += rect(4, 14, 150, 96, '#faf7fe', '#d9cdee', 8, 1)
    import random
    rnd = random.Random(7)
    spots = [(26, 34), (66, 30), (108, 38), (136, 28), (36, 70), (80, 62), (122, 74), (24, 96), (64, 96), (104, 98), (140, 96)]
    for x, y in spots:
        a = rnd.uniform(-0.8, 0.8)
        dx, dy = 6 * math.cos(a), 6 * math.sin(a)
        b += _bead(x - dx, y - dy, 5) + _bead(x + dx, y + dy, 5)
    b += T(79, 128, '(가) 단위체(작은 분자)', 10.5, INK, weight=700)
    b += arrow(160, 62, 204, 62, MUTED, 1.8, 8) + T(182, 52, '연결', 10, MUTED)
    # (나) 고분자: 구슬 사슬
    pts = []
    for k in range(26):
        t = k / 25
        x = 216 + t * 200
        y = 62 + 26 * math.sin(t * 2.6 * math.pi) * (0.55 + 0.45 * math.sin(t * 5))
        pts.append((x, y))
    b += '<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="none" stroke="{CLOTH}" stroke-width="1.6"/>'
    for x, y in pts:
        b += _bead(x, y, 4.6)
    b += T(206, 66, '…', 13, CLOTH) + T(428, 72, '…', 13, CLOTH)
    b += T(316, 128, '(나) 고분자(길게 이어진 사슬)', 10.5, INK, weight=700)
    b += arrow(444, 62, 488, 62, MUTED, 1.8, 8) + T(466, 52, '뽑기', 10, MUTED)
    # (다) 섬유: 가닥을 모아 꼰 실
    for k in range(5):
        ph = k * 1.25
        p = ' '.join(f'{500 + i * 3.4:.1f},{62 + 9 * math.sin(i * 0.42 + ph) * 0.9 + (k - 2) * 2.2:.1f}' for i in range(40))
        b += f'<polyline points="{p}" fill="none" stroke="{mix(CLOTH, "#ffffff", 0.15 * k)}" stroke-width="2.2"/>'
    b += T(566, 128, '(다) 합성 섬유(실)', 10.5, INK, weight=700)
    return svg(640, 136, b)


# ── 3. 주거 ──────────────────────────────────────────────
def _flame(cx, base, h=16, color='#3d7be0'):
    return (f'<path d="M{cx},{base - h} Q{cx + h * 0.55},{base - h * 0.35} {cx},{base} Q{cx - h * 0.55},{base - h * 0.35} {cx},{base - h} Z" '
            f'fill="{color}" opacity="0.85"/>'
            f'<path d="M{cx},{base - h * 0.5} Q{cx + h * 0.25},{base - h * 0.2} {cx},{base} Q{cx - h * 0.25},{base - h * 0.2} {cx},{base - h * 0.5} Z" fill="#bcd6ff"/>')


def fig_house():
    """건물 단면: 철근 콘크리트, 단열재, 유리와 창틀, 배관, 보일러"""
    b = ''
    X0, X1, G = 196, 444, 208          # 벽 바깥 왼쪽·오른쪽, 땅
    b += rect(150, G, 340, 10, '#e3d5bf', 'none', 0, 0) + line(150, G, 490, G, INK, 1.4)
    # 바닥판·지붕판(콘크리트)
    for y in (G - 8, 124, 40):
        b += rect(X0 - 6, y, X1 - X0 + 12, 10, CONCRETE, MUTED, 1, 1)
        b += line(X0, y + 5, X1, y + 5, REBAR, 1.2, '6 3')
    # 벽: 바깥 콘크리트 + 단열재 + 안쪽 마감(페인트)
    for x, side in ((X0, 1), (X1 - 12, -1)):
        for y0, y1 in ((50, 124), (134, G - 8)):
            b += rect(x, y0, 12, y1 - y0, CONCRETE, MUTED, 0, 1)
            b += line(x + 6, y0 + 2, x + 6, y1 - 2, REBAR, 1.2, '6 3')
            ix = x + 12 if side == 1 else x - 8
            b += rect(ix, y0, 8, y1 - y0, INSUL, '#c9a93a', 0, 0.8)
            px = ix + 8 if side == 1 else ix - 3
            b += rect(px, y0, 3, y1 - y0, '#f3c9b4', 'none', 0, 0)
    # 창문(유리 + 플라스틱 창틀)
    for wx, wy in ((248, 70), (338, 70), (248, 152)):
        b += rect(wx, wy, 54, 34, '#f4f4f4', '#9aa3b5', 2, 2.2)
        b += rect(wx + 4, wy + 4, 46, 26, GLASS, '#9aa3b5', 0, 0.8)
        b += line(wx + 27, wy + 4, wx + 27, wy + 30, '#9aa3b5', 2)
        b += line(wx + 10, wy + 10, wx + 18, wy + 22, '#ffffff', 1.4)
    # 배관(PVC)
    b += rect(400, 50, 9, G - 58, '#e8e8ec', '#8a94a6', 2, 1)
    b += rect(372, 160, 37, 8, '#e8e8ec', '#8a94a6', 2, 1)
    # 보일러
    b += rect(326, 150, 40, 48, '#ffffff', INK, 3, 1.2) + _flame(346, 190, 18)
    b += rect(334, 156, 24, 6, '#e5e8ee', 'none', 0, 0)
    # 지붕 위 방수층
    b += rect(X0 - 6, 34, X1 - X0 + 12, 6, '#7d8597', 'none', 1, 0)
    # 이름표
    def lab(x1, y1, x2, y2, s, color=INK, anchor='end'):
        return circle(x1, y1, 2.2, color, 'none', 0) + line(x1, y1, x2, y2, GRAY, 0.9) + T(x2 + (-4 if anchor == 'end' else 4), y2 + 4, s, 10.5, color, anchor, 700)
    b += lab(X0 + 6, 96, 140, 70, '철근 콘크리트 벽', INK)
    b += lab(300, G - 3, 140, 186, '철근 콘크리트 바닥', INK)
    b += lab(X0 + 16, 160, 140, 128, '단열재(발포 플라스틱)', '#8a6a00')
    b += lab(X0 + 22, 110, 140, 99, '페인트', '#b0603c')
    b += lab(X0 + 120, 32, 140, 36, '방수 재료', MUTED)
    b += lab(282, 76, 500, 56, '유리(창문)', BLUE, 'start')
    b += lab(339, 102, 500, 84, '플라스틱 창틀', MUTED, 'start')
    b += lab(409, 120, 500, 112, '플라스틱(PVC) 배관', MUTED, 'start')
    b += lab(366, 182, 500, 150, '도시가스 보일러', '#3d63b8', 'start')
    b += T(504, 170, chs('CH4', 10) + ' + 2' + chs('O2', 10) + ' → ' + chs('CO2', 10) + ' + 2' + chs('H2O', 10), 10, '#3d63b8', 'start')
    return svg(640, 222, b)


def fig_furnace():
    """용광로: 위로 철광석·코크스·석회석, 아래로 뜨거운 공기, 쇳물과 슬래그"""
    cx = 104
    body = [(cx - 30, 44), (cx + 30, 44), (cx + 56, 132), (cx + 44, 206), (cx - 44, 206), (cx - 56, 132)]
    b = poly(body, '#ece3d8', INK, 1.6)
    # 층: 위쪽 원료 층
    for k, y in enumerate(range(54, 120, 12)):
        f = '#a7785a' if k % 2 == 0 else '#4a4f5c'
        half = 30 + (y + 6 - 44) * 26 / 88
        b += rect(cx - half + 3, y, 2 * half - 6, 9, f, 'none', 2, 0, ' opacity="0.75"')
    # 녹는 곳과 쇳물
    b += f'<path d="M{cx - 50},{160} L{cx + 50},{160} L{cx + 44},{206} L{cx - 44},{206} Z" fill="#f3b26b" opacity="0.6"/>'
    b += rect(cx - 43, 186, 86, 20, '#e2572b', 'none', 0, 0)
    b += rect(cx - 43, 176, 86, 10, '#b9a48c', 'none', 0, 0)
    b += T(cx, 200, '쇳물(Fe)', 10, '#fff', weight=700) + T(cx, 185, '슬래그', 8.5, INK)
    # 원료 넣기
    b += arrow(cx, 10, cx, 40, INK, 1.8, 8)
    b += T(cx + 8, 16, '철광석(' + chs('Fe2O3', 10) + '), 코크스(C), 석회석', 10, INK, 'start', 700)
    # 뜨거운 공기
    b += arrow(cx - 92, 166, cx - 52, 166, RED, 2, 8) + T(cx - 94, 158, '뜨거운', 9.5, RED, 'start') + T(cx - 94, 180, '공기', 9.5, RED, 'start')
    b += arrow(cx + 92, 166, cx + 52, 166, RED, 2, 8)
    # 반응
    rx = cx + 100
    b += line(cx + 30, 148, rx - 4, 148, GRAY, 0.9) + T(rx, 152, chs('C', 10.5) + ' + ' + chs('O2', 10.5) + ' → ' + chs('CO2', 10.5), 10.5, INK, 'start')
    b += line(cx + 40, 126, rx - 4, 120, GRAY, 0.9) + T(rx, 124, chs('CO2', 10.5) + ' + C → 2CO', 10.5, INK, 'start')
    b += line(cx + 26, 84, rx - 4, 84, GRAY, 0.9) + T(rx, 80, chs('Fe2O3', 10.5) + ' + 3CO', 10.5, ORANGE, 'start', 700)
    b += T(rx + 14, 96, '→ 2Fe + 3' + chs('CO2', 10.5), 10.5, ORANGE, 'start', 700)
    b += T(rx, 58, '위로 갈수록 온도가 낮다', 9, MUTED, 'start')
    b += T(rx, 176, '아래쪽이 가장 뜨겁다', 9, MUTED, 'start')
    b += T(rx, 190, '(1500 °C 이상)', 9, MUTED, 'start')
    return svg(334, 214, b)


# ── 4. 현대 과학·기술 ─────────────────────────────────────
def fig_timeline():
    x0, x1, ay = 26, 618, 84

    def X(yr):
        return x0 + (yr - 1850) * (x1 - x0) / (2030 - 1850)
    b = arrow(x0 - 6, ay, x1 + 14, ay, INK, 1.4, 8)
    for yr in range(1850, 2031, 50):
        b += line(X(yr), ay - 4, X(yr), ay + 4, INK, 1.2)
    b += T(X(1850), ay + 16, '1850', 9, MUTED) + T(X(2000) - 6, ay + 16, '2000', 9, MUTED)
    events = [
        (1856, '합성 염료', '(모브)', CLOTH, -1),
        (1897, '아스피린', '합성', MED, 1),
        (1913, '암모니아', '대량 생산', FOOD, -1),
        (1938, '나일론', '발표', CLOTH, 1),
        (1943, '페니실린', '대량 생산', MED, -1),
        (1987, '몬트리올', '의정서', ENV, -1),
        (1991, '리튬 이온', '전지 상용화', TECH, 1),
        (2025, 'MOF', '노벨 화학상', ENV, -1),
    ]
    for yr, a, c, col, side in events:
        x = X(yr)
        y_lab = ay - 52 if side < 0 else ay + 34
        b += line(x, ay, x, (y_lab + 24) if side < 0 else (y_lab - 12), col, 1.1)
        b += circle(x, ay, 4.2, col, '#fff', 1.2)
        yr_s = '1940년대' if yr == 1943 else str(yr)
        b += T(x, y_lab - 2 if side < 0 else y_lab + 2, yr_s, 10, col, weight=700)
        b += T(x, y_lab + 11 if side < 0 else y_lab + 15, a, 10, INK)
        b += T(x, y_lab + 23 if side < 0 else y_lab + 27, c, 10, INK)
    ly = 172
    for i, (s, col) in enumerate([('식량', FOOD), ('의류', CLOTH), ('의약품', MED), ('첨단 기술', TECH), ('환경', ENV)]):
        lx = 150 + i * 76
        b += circle(lx, ly - 4, 4.2, col, '#fff', 1.2) + T(lx + 8, ly, s, 10, INK, 'start')
    return svg(640, 180, b)


def fig_newmat():
    """(가) 그래핀 (나) 금속-유기 골격체(MOF)"""
    b = ''
    # (가) 그래핀: 벌집 격자
    r, ox, oy = 15, 40, 34
    pts = set()
    for i in range(-1, 6):
        for j in range(-1, 4):
            cx = ox + i * r * math.sqrt(3) + (j % 2) * r * math.sqrt(3) / 2
            cy = oy + j * r * 1.5
            for k in range(6):
                a = math.radians(90 + 60 * k)
                pts.add((round(cx + r * math.cos(a), 1), round(cy + r * math.sin(a), 1)))
    pts = [p for p in pts if 14 <= p[0] <= 266 and 10 <= p[1] <= 126]
    bonds_ = ''
    for (xa, ya) in pts:
        for (xb, yb) in pts:
            if (xa, ya) < (xb, yb) and abs(math.hypot(xa - xb, ya - yb) - r) < 1:
                bonds_ += line(xa, ya, xb, yb, '#8a94a6', 2.2)
    b += bonds_ + ''.join(ball(x, y, 4.6, 'C', False) for x, y in pts)
    b += T(140, 146, '(가) 그래핀: 탄소 원자가 벌집 모양으로 한 층', 10.5, INK, weight=700)
    b += T(140, 162, '얇지만 강하고, 전기가 잘 통한다', 10, MUTED)
    # (나) MOF: 금속(주황 공)과 유기 연결체(막대)
    mx, my, d = 360, 18, 82
    for i in range(3):
        for j in range(3):
            x, y = mx + i * d, my + j * (d * 0.55 + 4)
            if i < 2:
                b += rect(x, y - 3.5, d, 7, '#c3c9d4', '#6b7385', 3.5, 1)
                b += poly([(x + d / 2 + 8 * math.cos(math.radians(a)), y + 8 * math.sin(math.radians(a))) for a in range(0, 360, 60)], '#ffffff', '#6b7385', 1.3)
            if j < 2:
                y2 = y + d * 0.55 + 4
                b += rect(x - 3.5, y, 7, y2 - y, '#c3c9d4', '#6b7385', 3.5, 1)
                b += poly([(x + 8 * math.cos(math.radians(a + 30)), (y + y2) / 2 + 8 * math.sin(math.radians(a + 30))) for a in range(0, 360, 60)], '#ffffff', '#6b7385', 1.3)
    for i in range(3):
        for j in range(3):
            x, y = mx + i * d, my + j * (d * 0.55 + 4)
            b += circle(x, y, 9, '#f0a25a', '#a85b17', 1.3)
    for i in range(2):
        for j in range(2):
            x, y = mx + i * d + d / 2, my + j * (d * 0.55 + 4) + (d * 0.55 + 4) / 2
            b += model('CO2', x, y, 15)
    b += T(mx + d, 146, '(나) 금속-유기 골격체(MOF)', 10.5, INK, weight=700)
    b += T(mx + d, 162, '금속 이온(주황)과 유기 분자 사이의 빈 공간에 이산화 탄소를 가둔다', 10, MUTED)
    return svg(640, 170, b)


# ── 5. 화학의 양면성 ──────────────────────────────────────
def fig_ozone():
    """프레온이 오존층을 파괴하는 과정(간단히)"""
    b = ''
    els = ['C', 'F', 'Cl', 'Cl', 'Cl']
    atoms = [(el, p, {'C': 9.5, 'F': 9, 'Cl': 11.5}[el]) for el, p in zip(els, shape_atoms('tetra', 90))]
    cy = 100
    b += mol(atoms, [(0, k, 1) for k in range(1, 5)], 60, cy - 4, 30, 0, 20, 3.2)
    b += T(60, cy + 52, '프레온(CFC)', 10.5, INK, weight=700)
    b += _wavy(24, 34, 46, 62) + _wavy(76, 28, 82, 58)
    b += T(92, 38, '자외선', 10, UV, 'start', 700)
    b += arrow(112, cy, 160, cy, MUTED, 1.8, 8) + T(136, cy - 10, '분해', 10, MUTED)
    cl_x, clo_x = 214, 440
    mid = (cl_x + clo_x) / 2
    b += atom_ball(cl_x, cy, 'Cl', 26)
    b += model('ClO', clo_x, cy, 24)
    b += T(cl_x, cy + 36, '염소 원자(Cl)', 10, INK, weight=700) + T(clo_x, cy + 36, '일산화 염소(ClO)', 10, INK, weight=700)
    # 위쪽: Cl + O3 → ClO + O2 (오존이 부서진다)
    b += (f'<path d="M{cl_x + 16},{cy - 20} Q{mid},{cy - 84} {clo_x - 22},{cy - 22}" fill="none" stroke="{RED}" stroke-width="2"/>'
          + arrow(clo_x - 33, cy - 33, clo_x - 22, cy - 22, RED, 2, 9))
    b += model('O3', mid - 46, 18, 15) + arrow(mid - 40, 30, mid - 26, 46, RED, 1.4, 7)
    b += model('O2', mid + 46, 18, 15) + arrow(mid + 24, 46, mid + 38, 30, MUTED, 1.4, 7)
    b += T(mid - 72, 22, '오존', 10, RED, 'end', 700) + T(mid + 66, 22, '산소', 10, MUTED, 'start', 700)
    b += T(mid, cy - 22, '오존(' + chs('O3', 10) + ')이 산소(' + chs('O2', 10) + ')로', 10, RED, weight=700)
    # 아래쪽: ClO + O → Cl + O2 (염소 원자가 다시 풀려난다)
    b += (f'<path d="M{clo_x - 20},{cy + 46} Q{mid},{cy + 92} {cl_x + 22},{cy + 44}" fill="none" stroke="{BLUE}" stroke-width="2"/>'
          + arrow(cl_x + 32, cy + 52, cl_x + 22, cy + 44, BLUE, 2, 9))
    b += T(mid, cy + 82, '산소 원자(O)를 만나 염소 원자가 다시 풀려난다', 10, BLUE, weight=700)
    b += T(mid, cy + 8, '되풀이', 10.5, MUTED, weight=700)
    b += arc_arrow(mid, cy + 4, 22, 200, 520, MUTED, 1.4, 7)
    b += T(530, cy - 8, '염소 원자 하나가', 10, INK, 'start') + T(530, cy + 7, '이 과정을 되풀이하며', 10, INK, 'start')
    b += T(530, cy + 22, '오존 분자를 수만 개', 10, INK, 'start') + T(530, cy + 37, '파괴할 수 있다', 10, INK, 'start')
    return svg(640, 196, b)
