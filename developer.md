# Developer Guide: Dynamic HWPX Style Customization

이 문서는 **hwp-auto-v2**에서 템플릿 기반 HWPX 생성 시
**글 서식(paraPr/charPr)을 동적으로 커스터마이징**하는 방법을 설명합니다.

---

## 1) 동작 개요
- 문서는 템플릿 폴더를 **복사**한 뒤 생성됩니다.
- 복사본의 `Contents/header.xml`에 있는 **paraPr/charPr**가 기본 서식입니다.
- API 요청의 `style` 파라미터가 있으면 **header.xml을 런타임에 덮어쓰기**합니다.

주요 파일:
- `main.py`: API 엔드포인트, 기본값 처리
- `hwpx_report/style_schema.py`: 서식 파라미터 스키마
- `hwpx_report/style_overrides.py`: header.xml 오버라이드 로직
- `hwpx_report/docheong_report.py`: 본문/섹션 생성 로직

---

## 2) 기본값 동작 규칙
- `style` **미전달** → 템플릿 기본값 그대로 사용
- `style`에 일부 필드만 전달 → 해당 필드만 덮어쓰기
- `section_gap_lines` **미전달** → 기본값 **1** 적용

기본값은 아래에서 변경 가능:
- `main.py`의 `_create_*_hwpx()`에서 `section_gap_lines` 기본값
- 템플릿 `header.xml`의 paraPr/charPr 값

---

## 3) 기본값 변경 방법

### 3-1) 섹션 간격 기본값 변경
- 파일: `main.py`
- 위치: `_create_docheong_hwpx`, `_create_dynamic_hwpx`
- 기본값 처리:
  ```python
  section_gap_lines=section_gap_lines if section_gap_lines is not None else 1
  ```
- 위의 `1`을 원하는 값으로 변경

### 3-2) 템플릿 기본 서식 변경
- 템플릿 폴더: `hwpx_report/template/docheong_template` 또는 `docheong_template2`
- 파일: `Contents/header.xml`
- paraPr/charPr를 직접 수정하면 기본값이 바뀜

> **주의**: 템플릿 구조를 변경하면 섹션 생성 로직이 깨질 수 있습니다.

---

## 4) 서식 커스터마이징(동적)

### 4-1) API 파라미터
요청 body에 `style`을 추가:

```json
"style": {
  "paragraph": { "line_spacing_percent": 160 },
  "character": { "spacing": 2 }
}
```

### 4-2) 특정 ID만 변경
```json
"style": {
  "paragraph_by_id": { "43": { "align_horizontal": "CENTER" } },
  "character_by_id": { "12": { "height": 1700 } }
}
```

### 4-3) 스타일 이름 기반 변경
```json
"style": {
  "style_names": ["○", "본문"],
  "paragraph": { "line_spacing_percent": 150 }
}
```

---

## 5) paraPr/charPr ID 확인 방법

### 템플릿에서 직접 확인
```bash
rg -n "paraPr" hwpx_report/template/docheong_template/Contents/header.xml
rg -n "charPr"  hwpx_report/template/docheong_template/Contents/header.xml
```

### 실제 문서(task.hwpx) 기준 기본값 확인
- 파일: `DEFAULT_STYLE_FROM_TASK.md`

---

## 6) 섹션 간격(빈 문단) 처리
- 위치: `hwpx_report/docheong_report.py`
- 기본 동작: 섹션 끝마다 빈 문단 1개 추가
- 빈 문단은 `NBSP (\u00A0)` 텍스트로 유지

---

## 7) mcp-server 연동 시 주의
- mcp-server는 `HWP_ENDPOINT=/api/report/generate`로 호출
- 사용자의 프롬프트에서 서식 지시 → `style` JSON으로 변환 필요
- 상세 규칙: `MCP_STYLE_PROMPT.md` 참고

---

## 8) 테스트 예시
```bash
curl -X POST "http://localhost:5011/api/report/dynamic?template_name=default" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "테스트",
    "sections": [{"header": "□ 회의 개요", "content": ["○ 내용"]}],
    "section_gap_lines": 1,
    "style": {"paragraph": {"line_spacing_percent": 160}}
  }' \
  --output test.hwpx
```

---

## 9) 확장 포인트
- table/figure 동적 스타일 적용은 추가 구현 필요
- 스타일 파라미터 확장은 `style_schema.py`에 필드 추가 후
  `style_overrides.py`에서 XML 반영 로직 추가
