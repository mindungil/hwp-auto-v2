# Default Style Baseline (from task.hwpx)

기준 파일: `/home/gil/hwp-auto-v2/task.hwpx`

이 문서는 **task.hwpx**에서 추출한 기본 서식(paraPr/charPr)을 요약한 것입니다.

---

## 1) 스타일 이름 매핑
- 스타일 "본문": `paraPrIDRef=1`, `charPrIDRef=0`
- 스타일 "○": `paraPrIDRef=32`, `charPrIDRef=17`

---

## 2) 제목/헤더 관련 기본값

### Title 영역
- `paraPrIDRef=43`
  - align: `JUSTIFY / BASELINE`
  - lineSpacing: `100%`
  - margin: intent/left/right/prev/next = 0
- `paraPrIDRef=31`
  - align: `CENTER / BASELINE`
  - lineSpacing: `170%`
  - margin: intent/left=0(HWPUNIT), right/prev/next=0(CHAR)

### Section Header 영역
- `paraPrIDRef=0`
  - align: `JUSTIFY / BASELINE`
  - lineSpacing: `160%`
  - margin: intent/left/right/prev/next = 0
- `paraPrIDRef=39`
  - align: `JUSTIFY / BASELINE`
  - lineSpacing: `170%`
  - margin: intent/left/right/prev/next = 0

---

## 3) 글자 스타일 기본값

### charPrIDRef=12 (섹션 헤더에 사용)
- height: `1700`
- textColor: `#151E6F`
- shadeColor: `none`
- spacing: all 0
- fontRef: hangul=8, latin=7, hanja=7, japanese=7, other=7, symbol=7, user=7
- bold: false

### charPrIDRef=17 ("○" 스타일에 사용)
- height: `1600`
- textColor: `#000000`
- shadeColor: `none`
- spacing: all 0
- fontRef: hangul=6, latin=9, hanja=8, japanese=8, other=8, symbol=8, user=8
- bold: false

---

## 4) 참고
- 위 값들은 **task.hwpx의 header.xml**에서 직접 추출한 결과입니다.
- 템플릿과 실제 생성 문서의 서식 차이를 비교할 때 기준값으로 사용합니다.
