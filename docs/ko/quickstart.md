# 빠른 시작

## 대상 사용자

Image to Editable PPT를 처음 써 보는 분을 위한 안내입니다. 슬라이드 이미지 1장 이상, 다중 페이지 PDF, 이미지 기반 `.pptx` 중 하나를 준비해 agent에게 `image-to-editable-ppt` skill로 객체 단위 편집이 가능한 PowerPoint(`.pptx`)로 바꿔 달라고 요청하면 됩니다.

글, 보고서, 개요에서 새 PPT를 처음부터 만들고 싶다면 자매 프로젝트인 [codex-ppt-skill](https://github.com/ningzimu/codex-ppt-skill)을 사용해 주세요.

## 시작 전 확인 사항

- **모델 기준**: 시각 이해력과 규칙 준수 능력에 크게 좌우되므로 **`gpt-5.5` 미만 모델에서는 품질을 보장하지 않습니다.** 처음 사용할 때는 대표 이미지 1장으로 시험해 본 뒤 다중 페이지로 넘어가는 편이 좋습니다.
- **권한 설정**: Codex에서는 **전체 액세스 권한**을 켜 두는 편을 권장합니다. 그렇지 않으면 이미지 호출, 파일 읽기·쓰기, 하위 agent 분배 단계에서 승인 대기로 흐름이 자주 멈춥니다([설치 및 구성](/ko/installation.md) 참고).
- **실행 환경과 네트워크**: 글자 위치·크기 측정은 OCR 키 없이 로컬에서 돌아가지만 모델 추론과 이미지 생성·편집에는 네트워크가 필요할 수 있어 **완전 오프라인 도구는 아닙니다.** 단일 페이지는 메인 agent가 로컬에서 바로 처리하고, 다중 페이지는 page worker/subagent 생성을 지원하는 환경이 필요합니다.

## 가장 간단한 사용 방법

1. 먼저 [설치 및 구성](/ko/installation.md)을 참고해 skill을 설치합니다(가장 빠른 방법은 대화창에 `image-to-editable-ppt skill을 설치해 주세요. 주소는 https://github.com/ningzimu/image-to-editable-ppt-skill 입니다.`라고 보내는 것입니다).
2. Codex에서 `$image-to-editable-ppt`로 변환을 요청합니다. 이미지, PDF, `.pptx`는 대화창에 붙여 넣거나 첨부해도 되고 로컬 파일 경로를 적어 주어도 됩니다.

```text
$image-to-editable-ppt 이 이미지를 편집 가능한 PPT로 변환해 주세요.
```

여러 페이지 파일도 같은 방식입니다.

```text
$image-to-editable-ppt <path-to-deck.pdf>를 편집 가능한 PPT로 변환해 주세요.
```

skill 선택을 지원하는 다른 agent에서는 해당 문법에 맞춰 `image-to-editable-ppt`를 선택하면 됩니다. 여러 이미지 순서 유지, `.pptx` 발표자 노트 보존, 중단 작업 재개, 특정 페이지 부분 수정용 문구는 [예시 프롬프트](/ko/prompts.md)에서 바로 복사해 쓸 수 있습니다.

## 첫 사용 권장 사항

- **1페이지부터 가볍게 시험**: 대표 이미지 1장으로 전체 흐름을 돌려 품질, 소요 시간, 한도 소모를 확인한 뒤 다중 페이지로 넘어가세요. 1페이지만 변환할 때는 메인 agent가 `editppt run dispatch --local`로 로컬에서 동일 흐름을 바로 처리하므로 별도 worker를 띄우지 않습니다.
- **전체 액세스 권한이 꺼져 있다면 자리 지키기**: 수동 승인 창이 떴을 때 자리를 비우면 작업이 그대로 멈춰 서게 됩니다.
- **객체별로 결과물 확인**: 생성된 `.pptx`를 PowerPoint로 열어 읽을 수 있는 글자(네이티브 텍스트 상자), 단순 도형·곡선(네이티브 도형/경로), 일반 행·열 표(네이티브 표)가 따로 편집되는지 살펴보세요. 사진·일러스트·아이콘·배지는 출처가 기록된 독립 이미지로 이동·크기 조절이 가능하지만 내부 요소 편집은 보장하지 않습니다. 수식은 LaTeX로 렌더링한 독립 수식 이미지(SVG 우선, 필요 시 PNG)이며 네이티브 수식 객체는 아닙니다.
- **작은 글자와 수치 재확인**: 로컬 측정은 글자가 어디에 있고 얼마나 큰지만 추정하고, 실제 문구는 모델이 원본 이미지를 직접 읽습니다. 결과물에서 밀집된 작은 글자, 기울어진 글자, 대비가 낮은 레이블과 소수점·단위·차트 수치를 원본과 비교해 확인하세요.

## 변환 결과

작업이 끝나면 독립 폴더 `output/image-to-editable-ppt/{job-id}/` 안에 모든 결과물이 정리됩니다.

- `final/{origin}_edited.pptx`: 최종 편집 가능 PowerPoint 파일(`.pptx` 입력의 기존 발표자 노트는 페이지별로 원문 그대로 복사)
- `final/validation.json`: 전체 PPT 검증 보고서(구조, 텍스트 커버리지, 소재 해시 통과 여부 확인)
- `final/run_summary.json`: 이번 변환 요약
- `pages/page_NNN/`: 페이지별 작업 폴더(`source.png`, `text_hints.png`, `preview.png`, `split_assets_contact.png`, `manifest.json` 등 검수 및 부분 수정용 중간 파일 포함)

전체 단계와 폴더 구조는 [표준 워크플로](/ko/workflow.md)를, 도중에 멈추거나 검증 오류가 나면 [자주 묻는 질문](/ko/faq.md)을 확인하세요.
