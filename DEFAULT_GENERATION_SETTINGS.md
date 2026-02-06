# Default Generation Settings

이 문서는 **hwp-auto-v2**에서 사용하는 기본 생성 설정을 정리한 것입니다.

---

## 1) 기본 섹션 간격
- `section_gap_lines`: **1**
  - 각 섹션의 마지막 항목 뒤에 **빈 문단 1개 추가**
  - `0`이면 줄바꿈 없음

### 예시
```json
"section_gap_lines": 1
```

---

## 2) 기본 서식 (task.hwpx 기준)
기본 서식은 `/home/gil/hwp-auto-v2/DEFAULT_STYLE_FROM_TASK.md`에 정리되어 있음.

---

## 3) API 요청 예시 (기본값 유지)
```bash
curl -X POST "http://localhost:5011/api/report/dynamic?template_name=default" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "기본값 테스트",
    "sections": [
      { "header": "□ 회의 개요", "content": ["○ (목적) ..."] },
      { "header": "□ 논의 사항", "content": ["○ (안건) ..."] }
    ],
    "section_gap_lines": 1
  }' \
  --output default_gap.hwpx
```

---

## 4) API 요청 예시 (서식 + 기본 간격 적용)
```bash
curl -X POST "http://localhost:5011/api/report/dynamic?template_name=default" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "서식+기본 간격",
    "sections": [
      { "header": "□ 회의 개요", "content": ["○ (목적) ..."] }
    ],
    "section_gap_lines": 1,
    "style": {
      "paragraph": { "line_spacing_percent": 160 },
      "character": { "spacing": 2 }
    }
  }' \
  --output styled_gap.hwpx
```
