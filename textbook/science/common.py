"""단원 원고를 쓸 때 쓰는 HTML 도구 (상자, 수식, 화학식, 반응식, 보기, 문제, 풀이)."""
import re


class Unit:
    """단원 하나. 그림 번호는 단원마다 1부터 다시 센다."""

    def __init__(self):
        self.n = 0

    def fig(self, svg, caption):
        self.n += 1
        return f'<figure>{svg}<figcaption><b>그림 {self.n}</b> {caption}</figcaption></figure>'


def frac(a, b):
    return f'<span class="frac"><span>{a}</span><span>{b}</span></span>'


def box(kind, tag, body, title=''):
    t = f'<span class="title">{title}</span>' if title else ''
    return f'<div class="box {kind}"><span class="tag">{tag}</span>{t}{body}</div>'


def mis(*items):
    body = ''.join(f'<div class="item"><span class="wrong">✗ {w}</span><span class="right">✓ {r}</span> {e}</div>'
                   for w, r, e in items)
    return box('mis', '오개념 바로잡기', body)


def recall(body, title=''):
    """중학교 복습: 이 소단원에 필요한 중학교 내용을 짧게 되짚는 상자"""
    return box('recall', '중학교 복습', body, title)


def bogi(items, choices, head='보 기'):
    """보기 상자와 선택지. head=None이면 머리글 없는 상자(대화 문제 등)"""
    li = '<br>'.join(items)
    ch = ''.join(f'<span>{c}</span>' for c in choices)
    h = f'<div class="h">{head}</div>' if head else ''
    return f'<div class="bogi">{h}{li}</div><div class="choices">{ch}</div>'


def prob(n, kind, body):
    return f'<div class="prob"><span class="num">{n}</span><span class="kind">{kind}</span> {body}</div>'


def sol(name, ans, body):
    return f'<div class="sol"><span class="head">{name}</span><span class="ans">{ans}</span><div>{body}</div></div>'


def sec(n, title, first=False):
    return f'<h2 class="sec{"" if first else " page-break"}"><span class="n">{n}</span>{title}</h2>'


def two(*boxes):
    return '<div class="two-ex">' + ''.join(boxes) + '</div>'


def side(figure, text):
    """그림을 왼쪽에, 글(보기 등)을 오른쪽에 나란히 놓는다. 문제의 높이를 줄일 때 쓴다."""
    return f'<div class="side"><div class="side-fig">{figure}</div><div class="side-txt">{text}</div></div>'


# 보기 선택지. 정답이 들어 있는 쪽을 쓰고, 한 소단원 안에서 정답 번호가 몰리지 않게 섞는다.
CH5 = ['① ㄱ', '② ㄴ', '③ ㄱ, ㄷ', '④ ㄴ, ㄷ', '⑤ ㄱ, ㄴ, ㄷ']
CH5B = ['① ㄱ', '② ㄷ', '③ ㄱ, ㄴ', '④ ㄴ, ㄷ', '⑤ ㄱ, ㄴ, ㄷ']

# 자주 쓰는 기호 (양을 나타내는 문자는 기울임꼴)
HALF = frac('1', '2')

_SUBNUM = re.compile(r'(?<=[A-Za-z\)\]])(\d+)')
_STATE = re.compile(r'\((s|l|g|aq)\)$')


def ch(f):
    """본문 속 화학식. 'H2O' → H₂O, 'Ca^2+' → 칼슘 이온, 'NH4+', 'Cl-', 'H2O(l)'(상태 표시)
    2가 이상의 전하는 ^ 뒤에 쓴다. 끝에 붙은 + 나 - 하나는 1가 전하로 본다. 앞의 숫자는 계수이다."""
    state = ''
    m = _STATE.search(f)
    if m:
        state, f = f'<span class="st">({m.group(1)})</span>', f[:m.start()]
    charge = ''
    if '^' in f:
        f, charge = f.split('^', 1)
    elif len(f) > 1 and f[-1] in '+-' and not f[-2].isspace():
        f, charge = f[:-1], f[-1]
    sup = f'<sup>{charge.replace("-", "−")}</sup>' if charge else ''
    return _SUBNUM.sub(r'<sub>\1</sub>', f) + sup + state


def sci(m, e):
    """본문 속 m×10^e (줄바꿈 없이)"""
    return f'<span class="nw">{m}×10<sup>{str(e).replace("-", "−")}</sup></span>'


def ten(e):
    """본문 속 10의 거듭제곱. ten(-10) → 10⁻¹⁰"""
    return f'<span class="nw">10<sup>{str(e).replace("-", "−")}</sup></span>'


ARROWS = {'->': '→', '<=>': '⇌', '<-': '←'}


def rxn(eq, nw=True):
    """화학 반응식. 'N2(g) + 3H2(g) -> 2NH3(g)' (항은 ' + '로, 화살표는 -> 또는 <=>로 띄어 쓴다)"""
    out = []
    for tok in eq.split(' '):
        if tok in ARROWS:
            out.append(f' {ARROWS[tok]} ')
        elif tok == '+':
            out.append(' + ')
        elif tok:
            out.append(ch(tok))
    s = ''.join(out).replace('  ', ' ').strip()
    return f'<span class="nw">{s}</span>' if nw else s


def unit_open(code, goals, concept=''):
    """소단원 첫머리: 대단원·중단원 이름, 소단원 번호와 이름, 학습 목표, 관련 성취기준(원문). 항상 새 쪽에서 시작."""
    from books import STANDARDS, find
    _, (roman, ptitle), ch_no, ch_title, name, stds, _ = find(code)
    path = f'{roman}. {ptitle}' + (f' <span class="gt">›</span> {ch_no}. {ch_title}' if ch_no else '')
    gl = ''.join(f'<li>{g}</li>' for g in goals)
    st = '<br>'.join(f'<b>성취기준 [{s}]</b> {STANDARDS[s]}' for s in stds)
    return (f'<div class="unit-head page-break">'
            f'<div class="no"><span class="marker">@@{code}@@</span>{path}</div><h1><span class="code">{code}</span>{name}</h1></div>'
            + box('goal', '학습 목표', f'<ul>{gl}</ul><p class="std">{st}</p>')
            + concept)
