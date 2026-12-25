#!/usr/bin/env python3
"""body.pdf에서 소단원 표시(@@…@@)를 찾아 쪽수를 build/pages.json에 적는다. 차례의 쪽수에 쓰인다."""
import json
import re
import subprocess
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'build'
text = subprocess.run(['pdftotext', '-enc', 'UTF-8', str(OUT / 'body.pdf'), '-'],
                      capture_output=True, text=True, check=True).stdout
pages = {'book': json.loads((OUT / 'book.json').read_text())['title']}
for i, pg in enumerate(text.split('\f'), start=1):
    for key in re.findall(r'@@(.+?)@@', pg):
        pages.setdefault(key, i)
(OUT / 'pages.json').write_text(json.dumps(pages, ensure_ascii=False, indent=1))
print('pages:', pages)
