# MCP Prompting Guide: Dynamic HWPX Style Controls

이 문서는 **mcp-server → hwp-auto-v2 API** 호출 시, 사용자의 프롬프트에서 **문서 서식(글간격/줄간격/정렬/폰트 등)을 동적으로 추출**해 `style` 파라미터로 전달하는 방법을 정의합니다.

## 1) 핵심 원칙
- 사용자는 자연어로 “서식 지시”를 포함할 수 있음
- LLM은 해당 지시를 **정형화된 `style` JSON**으로 변환해 API에 전달
- 템플릿 자체는 수정하지 않음
- `style`은 템플릿의 `header.xml`에 있는 **charPr/paraPr**을 동적으로 오버라이드함

## 2) mcp-server가 생성해야 할 API 바디 구조
hwp-auto-v2 API의 요청 바디에 `style` 필드를 추가할 수 있습니다.

```json
{
  "text": "(사용자 입력 텍스트)",
  "title": "(선택)",
  "style": {
    "paragraph": {
      "line_spacing_percent": 160,
      "align_horizontal": "JUSTIFY",
      "margin_intent": -2816,
      "margin_left": 0,
      "margin_right": 0,
      "margin_prev": 0,
      "margin_next": 0
    },
    "character": {
      "height": 1000,
      "spacing": 5,
      "text_color": "#000000",
      "bold": false
    }
  }
}
```

## 3) 사용자가 프롬프트에서 줄 수 있는 예시
- "글 간격 5로 해줘"
- "줄 간격은 160%로, 본문은 양쪽정렬"
- "제목은 14pt, 본문은 10pt"
- "자간은 조금 넓게"
- "문단 간격은 위/아래 0"

## 4) LLM이 추출해야 할 주요 필드

### paragraph (문단 스타일)
- `line_spacing_percent`: 줄 간격 (예: 120, 160)
- `align_horizontal`: LEFT / RIGHT / CENTER / JUSTIFY / DISTRIBUTE
- `align_vertical`: BASELINE / TOP / CENTER / BOTTOM
- `margin_intent`: 들여쓰기 (HWPUNIT)
- `margin_left`, `margin_right`: 좌/우 여백 (HWPUNIT)
- `margin_prev`, `margin_next`: 문단 전/후 간격 (HWPUNIT)
- `line_wrap`: BREAK (기본) 또는 KEEP_WORD

### character (글자 스타일)
- `height`: 글자 크기 (HWPUNIT, 예: 1000=10pt)
- `spacing`: 자간 (HWPUNIT)
- `text_color`: 글자 색 (#RRGGBB)
- `shade_color`: 글자 배경색
- `bold`: true/false
- `font_id`: 템플릿의 폰트 ID
- `underline_type`, `underline_shape`, `underline_color`
- `strikeout_shape`, `strikeout_color`

## 5) “스타일 이름” 기준 적용 (선택)
템플릿에 정의된 hh:style 이름으로 특정 스타일만 변경 가능.

```json
{
  "style": {
    "style_names": ["○", "본문"],
    "paragraph": {"line_spacing_percent": 150},
    "character": {"spacing": 3}
  }
}
```

## 6) 기본값 처리
- 사용자가 명시하지 않으면 기존 템플릿 값 유지
- mcp-server는 안전한 기본값을 넣을 수 있음 (예: line_spacing_percent=160)

## 7) 주의사항
- `style`은 템플릿 **header.xml**의 정의를 수정하는 방식
- 실제 문단은 템플릿의 paraPrIDRef/charPrIDRef를 그대로 사용하므로, 템플릿 구조는 유지되어야 함
- 테이블 스타일은 현재 **기존 템플릿에 포함된 표에 한해 간접적 영향**만 가능

---

필요 시, LLM이 아래와 같이 사용자 지시를 규칙적으로 매핑하도록 프롬프트에 포함하세요:

```
사용자의 서식 지시를 추출해 JSON style로 변환하라.
- "줄 간격 N%" → paragraph.line_spacing_percent = N
- "자간 N" → character.spacing = N
- "본문 Npt" → character.height = N*100
- "양쪽 정렬" → paragraph.align_horizontal = JUSTIFY
```
