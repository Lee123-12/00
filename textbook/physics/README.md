# 물리학 개념 자습서 (2022 개정 교육과정 · 물리학)

과외 수업용 물리학 자습서의 소스입니다. 지금은 샘플 단원 「힘과 운동」만 들어 있습니다.

| 파일 | 내용 |
| --- | --- |
| `build.py` | 본문, 예제, 단원 마무리 문제, 정답과 풀이 (HTML 생성) |
| `figures.py` | 모든 그림 (코드로 그린 SVG) |
| `style.css` | A4 인쇄용 스타일 (상자 색, 글꼴 등) |
| `render.js` | 표지와 본문을 PDF로 출력해 한 권으로 합침 |

## PDF 만들기

```bash
python3 build.py && node render.js   # → out/physics-sample-force-and-motion.pdf
```

필요한 것: Python 3, Node.js + Playwright(Chromium), `pdfunite`(poppler-utils),
한글 글꼴 Noto Sans CJK KR (`apt-get install fonts-noto-cjk`).

## 구성 원칙

- 개념마다: 핵심 개념 요약 → 그림 설명 → (필요할 때만) 비유 → 오개념 바로잡기 → 예제
- 예제는 개념을 배운 자리에 두고, 풀이는 모두 책 맨 뒤 「정답과 풀이」에 모은다.
- 그림 속 화살표 색: 파랑 = 속도, 초록 = 가속도, 빨강 = 힘, 보라 = 변위
- 내용과 문제는 2022 개정 교육과정 성취기준을 참고해 새로 작성했다. 교과서나 문제집 문장을 옮기지 않는다.
- 수준: 통합과학 2~3등급 학생, 내신 대비. 계산은 g = 10 m/s².
