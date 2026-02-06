# Dynamic Style Capabilities (HWPX)

이 문서는 **hwp-auto-v2**가 템플릿 기반으로 생성하는 HWPX 문서에서
**동적으로 조정 가능한 서식 항목**을 정리합니다.

적용 위치:
- 요청 body의 `style` 필드
- 템플릿 복사본의 `Contents/header.xml` 내 `hh:paraPr`, `hh:charPr` 오버라이드

---

## 1) 문단 서식 (Paragraph / paraPr)

### 줄 간격
- `paragraph.line_spacing_percent`
  - 예: 120, 160, 200
  - 내부 반영: `hh:lineSpacing type="PERCENT" value="..."`

### 문단 여백 / 들여쓰기
- `paragraph.margin_intent` : 들여쓰기 (HWPUNIT)
- `paragraph.margin_left` : 왼쪽 여백 (HWPUNIT)
- `paragraph.margin_right` : 오른쪽 여백 (HWPUNIT)
- `paragraph.margin_prev` : 문단 전 간격 (HWPUNIT)
- `paragraph.margin_next` : 문단 후 간격 (HWPUNIT)

### 정렬
- `paragraph.align_horizontal` : LEFT / RIGHT / CENTER / JUSTIFY / DISTRIBUTE
- `paragraph.align_vertical` : BASELINE / TOP / CENTER / BOTTOM

### 줄바꿈/묶음
- `paragraph.line_wrap` : BREAK / KEEP_WORD
- `paragraph.keep_with_next` : 0/1
- `paragraph.keep_lines` : 0/1
- `paragraph.page_break_before` : 0/1
- `paragraph.widow_orphan` : 0/1

### 자동 간격
- `paragraph.auto_spacing_easian_eng` : 0/1
- `paragraph.auto_spacing_easian_num` : 0/1

### 문단 테두리
- `paragraph.border_fill_id`
- `paragraph.border_offset_left/right/top/bottom`

---

## 2) 글자 서식 (Character / charPr)

### 글자 크기/간격
- `character.height` : 글자 높이 (HWPUNIT, 1000=10pt)
- `character.spacing` : 자간 (HWPUNIT)
- `character.ratio` : 글자 폭 비율
- `character.rel_size` : 상대 크기
- `character.offset` : 베이스라인 이동

### 글꼴/색상
- `character.font_id` : 템플릿 내 fontRef id
- `character.text_color` : 텍스트 색 (#RRGGBB)
- `character.shade_color` : 배경색 (none/#RRGGBB)

### 강조/장식
- `character.bold` : true/false
- `character.underline_type/shape/color`
- `character.strikeout_shape/color`
- `character.outline_type`
- `character.shadow_type/color/offset_x/offset_y`

### 기타
- `character.use_kerning` : 0/1
- `character.use_font_space` : 0/1

---

## 3) 적용 범위 옵션

### 전체 적용
- `style.paragraph` : 모든 paraPr에 적용
- `style.character` : 모든 charPr에 적용

### 특정 ID에만 적용
- `style.paragraph_by_id` : paraPr id별 오버라이드
- `style.character_by_id` : charPr id별 오버라이드

### 스타일 이름 기준 적용
- `style.style_names` : 템플릿 스타일 이름 목록
- `style.paragraph_by_style` : 스타일 이름별 문단 오버라이드
- `style.character_by_style` : 스타일 이름별 글자 오버라이드

---

## 4) 예시
```json
"style": {
  "paragraph": {
    "line_spacing_percent": 160,
    "align_horizontal": "JUSTIFY"
  },
  "character": {
    "height": 1000,
    "spacing": 5,
    "text_color": "#000000"
  }
}
```

---

## 5) 참고
- 이 목록은 **템플릿의 `header.xml`에 존재하는 속성 기반**이며
  실제 템플릿 구조에 따라 일부 속성은 효과가 제한될 수 있습니다.
- 테이블 구조/스타일은 현재 기본 템플릿 구조를 따라가며,
  별도 테이블 동적 생성은 추가 구현이 필요합니다.
