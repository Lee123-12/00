"""Usage: python3 badbreak.py PDF FIRST LAST -> 줄 끝 = × ÷ →, 숫자/단위 갈라짐을 찾는다."""
import re, subprocess, sys
pdf, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
UNIT = re.compile(r'^(?:kWh|Wh|kJ|kcal|cal|J|kN|N|kg|km|cm|mm|nm|μm|m/s|m|s|%|kW|W|°C|K|mA|A|V|Ω|Hz|eV|C)(?![A-Za-z가-힣])')
issues = 0
for n in range(a, b + 1):
    t = subprocess.run(['pdftotext', '-f', str(n), '-l', str(n), pdf, '-'], capture_output=True, text=True).stdout
    lines = [l.rstrip() for l in t.split('\n')]
    for i, l in enumerate(lines):
        s = l.strip()
        if not s:
            continue
        if s[-1] in '=×÷→' or s.endswith(' ='):
            print(f'p{n}: line ends with "{s[-1]}": ...{s[-40:]}'); issues += 1
        if i + 1 < len(lines) and re.search(r'[0-9⁰¹²³⁴⁵⁶⁷⁸⁹]$', s):
            nxt = lines[i + 1].strip()
            if UNIT.match(nxt):
                print(f'p{n}: number/unit split: ...{s[-25:]} | {nxt[:20]}'); issues += 1
print('issues:', issues)
