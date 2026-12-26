"""통합과학2 Ⅲ 과학과 미래 사회에서 되풀이해 쓰는 그림: 로봇, 화면, 돋보기, 자물쇠, 지도 핀, 주사기, 수도꼭지, 톱니바퀴.

따로 적지 않으면 (cx, cy) = 가운데, s = 크기 배율이다.
"""
import math

from draw import INK, circle, group, line, path, poly, rect, svg

STEEL, STEEL_D, GLASS = '#c9d3e2', '#5b6578', '#dcebfb'
AI = '#4b57b8'          # 인공지능과 디지털 정보
WARN = '#c2392b'        # 위험, 문제점
GOOD = '#2f8f5b'        # 좋은 점


def robot(cx, cy, s=1.0, body='#dfe7f3', eye='#2f7fb8'):
    """가슴에 화면이 있는 로봇. (cx, cy) = 바닥 가운데, s = 1일 때 키 약 62"""
    b = line(0, -62, 0, -54, STEEL_D, 1.6) + circle(0, -64, 2.6, '#f2a93b', STEEL_D, 1)
    b += rect(-15, -54, 30, 20, body, STEEL_D, 6, 1.4) + rect(-10.5, -49, 21, 10, '#27324f', 'none', 4, 0) + circle(-5, -44, 2.2, eye, 'none', 0) + circle(5, -44, 2.2, eye, 'none', 0)
    b += rect(-3, -34, 6, 4, STEEL_D, 'none', 0, 0) + path('M-14,-26 Q-24,-20 -22,-10 M14,-26 Q24,-20 22,-10', 'none', STEEL_D, 3.4) + circle(-22, -9, 3, body, STEEL_D, 1.2) + circle(22, -9, 3, body, STEEL_D, 1.2)
    b += path('M-15,-30 H15 L12,-8 H-12Z', body, STEEL_D, 1.4) + rect(-8, -26, 16, 11, '#9fd0ee', STEEL_D, 2, 1)
    return group(b + rect(-13, -8, 26, 6, STEEL, STEEL_D, 3, 1.2) + circle(-8, -2, 2.6, INK, 'none', 0) + circle(8, -2, 2.6, INK, 'none', 0), cx, cy, s)


def monitor(cx, cy, w, h, body='', screen='#f7faff'):
    """받침이 있는 화면. (cx, cy) = 화면의 가운데, body = 화면 왼쪽 위를 (0, 0)으로 그린 그림"""
    x, y = cx - w / 2, cy - h / 2
    b = path(f'M{cx - 6},{y + h} L{cx - 9},{y + h + 9} H{cx + 9} L{cx + 6},{y + h}', STEEL, STEEL_D, 1.1) + rect(cx - 15, y + h + 8, 30, 3, STEEL_D, 'none', 1.5, 0)
    return b + rect(round(x, 1), round(y, 1), w, h, screen, 'none', 4, 0) + group(body, x, y) + rect(round(x, 1), round(y, 1), w, h, 'none', '#27324f', 3, 2.4)


def magnifier(cx, cy, r=12, body='', c='#5b6578'):
    """돋보기. 손잡이는 오른쪽 아래로 뻗는다. body = 렌즈의 가운데를 (0, 0)으로 그린 그림"""
    u = r * 0.72
    return line(cx + u, cy + u, cx + u + r * 0.85, cy + u + r * 0.85, c, max(3, r * 0.3)) + circle(cx, cy, r, '#ffffff', c, max(1.8, r * 0.16)) + group(body, cx, cy)


def lock(cx, cy, s=1.0, c='#d9a02b'):
    """잠긴 자물쇠"""
    return group(path('M-6,-3 V-8 A6,6 0 0 1 6,-8 V-3', 'none', STEEL_D, 2.6) + rect(-9.5, -3, 19, 14, c, '#7a5a14', 2.5, 1.2) + circle(0, 2.6, 2, '#5b4210', 'none', 0) + line(0, 3, 0, 7, '#5b4210', 1.7), cx, cy, s)


def pin(cx, cy, s=1.0, c='#d2453b'):
    """지도 핀. (cx, cy) = 뾰족한 끝"""
    return group(path('M0,0 C-3,-7 -8,-10 -8,-16 A8,8 0 0 1 8,-16 C8,-10 3,-7 0,0Z', c, '#7c1f18', 1) + circle(0, -16, 3, '#ffffff', 'none', 0), cx, cy, s)


def syringe(cx, cy, s=1.0, rot=0, c='#7fc3e8'):
    """주사기. rot = 0일 때 바늘이 왼쪽을 향한다."""
    b = line(-31, 0, -19, 0, STEEL_D, 1.4) + poly([(-20, -2.4), (-15, -4), (-15, 4), (-20, 2.4)], STEEL, STEEL_D, 0.8) + rect(-15, -6.5, 30, 13, '#ffffff', STEEL_D, 2, 1.3) + rect(-14, -5.4, 18, 10.8, c, 'none', 1, 0)
    b += ''.join(line(u, -6, u, -2.5, STEEL_D, 0.9) for u in (-9, -4, 1, 6, 11)) + rect(4, -5.4, 2.6, 10.8, STEEL_D, 'none', 0, 0) + line(6, 0, 23, 0, STEEL_D, 2.2) + line(23, -5, 23, 5, STEEL_D, 2.6) + line(15, -9, 15, 9, STEEL_D, 2)
    return group(b, cx, cy, s, rot)


def tap(cx, cy, s=1.0, drops=2):
    """물이 떨어지는 수도꼭지. (cx, cy) = 물이 나오는 끝"""
    b = path('M-34,-20 H-8 Q4,-20 4,-8 V-2 H-5 V-7 Q-5,-11 -9,-11 H-34Z', STEEL, STEEL_D, 1.3) + line(-17, -20, -17, -28, STEEL_D, 3) + line(-25, -29, -9, -29, STEEL_D, 3.4)
    b += ''.join(path(f'M-0.5,{4 + 14 * k} C-5,{10 + 14 * k} -4.4,{14 + 14 * k} -0.5,{14 + 14 * k} C3.4,{14 + 14 * k} 4,{10 + 14 * k} -0.5,{4 + 14 * k}Z', '#5ea6e0', '#2f6fb8', 0.8) for k in range(drops))
    return group(b, cx, cy, s)


def gear(cx, cy, r=12, n=8, c=STEEL, ln=STEEL_D, hole=0.36):
    """톱니바퀴"""
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n
        for u, q in ((-0.30, 0.78), (-0.17, 1), (0.17, 1), (0.30, 0.78)):
            t = a + u * 2 * math.pi / n * 1.35
            pts.append((cx + r * q * math.cos(t), cy + r * q * math.sin(t)))
    return poly(pts, c, ln, 1.1) + circle(cx, cy, round(r * hole, 1), '#ffffff', ln, 1.1)


def fig_tools():
    """도구를 한눈에 본다: python3 preview.py tech"""
    b = robot(50, 78) + monitor(140, 36, 84, 52, path('M8,42 Q30,38 44,24 T76,8', 'none', AI, 2)) + magnifier(218, 34, 18) + lock(276, 36, 1.6) + pin(326, 56, 1.5)
    return svg(680, 100, b + syringe(400, 36, 1.2, -30) + tap(490, 40, 1.2) + gear(560, 38, 22))
