# 자습서 검사 도구

물리학·화학·생명과학 자습서 PDF를 만든 뒤 쪽 배치와 줄바꿈을 점검하는 스크립트.

```bash
python3 fill.py out/physics.pdf 247 258        # 쪽마다 채움 비율, /tmp/chk/pairNN.png(두 쪽씩)
python3 badbreak.py out/physics.pdf 1 297      # 줄 끝의 = × ÷ →, 숫자와 단위가 갈라진 곳
node ../tools/blocks.js . Ⅲ-4                   # (책 폴더에서, build.py 뒤) 단원의 블록 위치·높이(px)
node ../tools/blocks.js . Ⅳ-2 > /tmp/b.txt && python3 ../tools/pagesim.py /tmp/b.txt   # 쪽 나눔 흉내
```

- `blocks.js`: 쪽 본문 높이는 약 994px. 쪽 끝에 남은 높이와 다음 상자·그림 높이를 비교해, 무엇을 몇 px 줄이거나
  옮기면 빈 곳이 메워지는지 미리 계산한다(화학 Ⅲ-4: 문단 하나 빼고 상자·표를 한두 줄씩 줄여 본문 10쪽 → 9쪽).

- `pagesim.py`: blocks.js 출력으로 쪽 나눔을 흉내 내어 쪽마다 채움 비율을 찍는다. 블록 순서를 바꾸거나
  (`0-20,25,21-24,26-`) 블록 하나를 줄여(`--shrink 12=-46`) 보면 PDF를 다시 만들지 않고 결과를 미리 안다.
  이 책에서는 문단이 쪽 끝에서 아무 줄에서나 나뉜다(2/1, 1/1도). 화학 Ⅳ-2에서 실제 PDF 채움 비율과 0.03 안에서 맞았다.
- `fill.py`: 0.6 아래인 쪽은 빈 곳이 많다. 단원 본문 마지막 쪽(뒤에 마무리 문제 쪽 나눔)과 마무리 문제 마지막 쪽은 비어도 된다.
- `badbreak.py`: 가운데 놓은 식(→), 분수(pdftotext가 분자·분모를 다른 줄로 읽음), 그림 속 글자도 걸린다.
  물리학 책에서 남은 경고(Ⅰ-1 무게중심 식, Ⅱ-1 E = ΔV/d, Ⅱ-2 P = E/t, Ⅱ-4 그림 글자, Ⅱ-1 풀이 분수)는 모두 이런 경우라 고치지 않는다.
- 앞 쪽이 그대로인지 볼 때는 쪽마다 단어를 정렬해 비교한다(그림 글자의 아주 작은 위치 변화에 흔들리지 않음):
  `pdftotext -f p -l p PDF - | grep -v '^[0-9]*$' | grep -v '개념 자습서' | tr -s ' \n' '\n\n' | sort | md5sum`
- SVG id가 겹치지 않는지: `grep -o 'id="[^"]*"' build/body.html | sort | uniq -d`
