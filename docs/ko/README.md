# Image to Editable PPT Skill 사용 설명서

<video controls playsinline preload="none" width="100%" poster="https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/image-to-editable-ppt-promo-poster.png" aria-label="데모 영상">
  <source src="https://github.com/user-attachments/assets/6e60b3a1-4fd9-4225-9a12-ace8f2aa67a9" type="video/mp4">
  <a href="https://github.com/user-attachments/assets/6e60b3a1-4fd9-4225-9a12-ace8f2aa67a9">데모 영상</a>
</video>

Image to Editable PPT는 이미지, PDF, 이미지 기반 PPT를 **객체 단위로 편집할 수 있는 PowerPoint(`.pptx`)**로 되돌려 주는 skill입니다. 읽을 수 있는 글자는 네이티브 텍스트 상자로, 단순 도형·곡선·일반 표는 네이티브 객체로 복원하고, 사진이나 아이콘 같은 복잡한 시각 요소는 출처가 기록된 독립 이미지로 분리하며, 수식은 LaTeX로 렌더링한 독립 수식 이미지로 제공합니다.

## 스폰서

<table>
<tr>
<td width="180" align="center"><img src="https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/codia-noteslide-logo.png" alt="Codia NoteSlide" width="64"><br><strong>Codia NoteSlide</strong></td>
<td><strong>대량 이미지의 PPT 변환을 위한 효율적인 선택.</strong> 많은 이미지나 PDF를 편집 가능한 PPT로 변환해야 하나요? Codia NoteSlide는 일괄 처리에 적합한 빠르고 합리적인 가격의 온라인 변환 서비스를 제공합니다. 이미 ChatGPT를 구독하고 있으며 Codex로 슬라이드를 한 장씩 재구성하고 텍스트와 레이아웃을 반복해서 다듬고 싶다면 이 프로젝트를 계속 사용할 수 있습니다. <a href="https://codia.ai/noteslide/r/12daee802"><strong>Codia NoteSlide 사용해 보기 →</strong></a></td>
</tr>
<tr>
<td width="180" align="center"><img src="https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/spire-presentation-logo.png" alt="Spire.Presentation for Python" width="64"><br><strong>Spire.Presentation for Python</strong></td>
<td><strong>생성된 편집 가능한 PPT를 더욱 자동화해 보세요.</strong> Python을 사용하여 PowerPoint 파일을 프로그래밍 방식으로 편집, 변환 및 생성할 수 있으며, AI Agent가 코드를 통해 후속 문서 작업을 직접 처리할 수 있습니다. <a href="https://www.e-iceblue.com/Introduce/presentation-for-python.html?aff_id=420"><strong>Spire.Presentation for Python 사용해 보기 →</strong></a></td>
</tr>
</table>

## 문서 읽는 방법

지금 필요한 내용에 맞춰 바로 해당 페이지로 이동해 보세요.

| 페이지 | 이럴 때 먼저 보세요 | 핵심 내용 |
| --- | --- | --- |
| [빠른 시작](/ko/quickstart.md) | 처음 써 보며 1페이지부터 빠르게 돌려보고 싶을 때 | 시작 전 확인 사항, 가장 짧은 실행 방법, 검수 포인트, 결과물 요약 |
| [설치 및 구성](/ko/installation.md) | 설치·업데이트, 권한 설정, 타사 이미지 API가 필요할 때 | 한 문장/수동 설치 및 업데이트, Codex 전체 액세스 권한, 실행 조건, 이미지 API 설정 |
| [예시 프롬프트](/ko/prompts.md) | agent에게 바로 복사해 보낼 문장이 필요할 때 | 단일·다중 이미지, PDF, 이미지 기반 PPTX 변환, 품질 점검, 중단 재개, 특정 페이지 수정 |
| [표준 워크플로](/ko/workflow.md) | 단계별 동작과 생성되는 파일을 자세히 알고 싶을 때 | 전체 변환 절차, 편집 가능한 객체 범위, 출력 폴더 구조, 기능 한계 |
| [설계 철학](/ko/design.md) | 왜 이렇게 설계했고 토큰을 많이 쓰는지 궁금할 때 | 3단계 객체 재구성, 로컬 측정과 모델 판독 분담, 자체 점검 루프, `codex-ppt`와의 역할 분담 |
| [자주 묻는 질문](/ko/faq.md) | 한도, 권한, 복원 정밀도, 작업 중단이나 오류를 해결할 때 | 자주 묻는 질문, 기능 경계 안내, 중단 및 실패 문제 해결 순서 |

## 변환 결과 예시

### 사례 1: 멍양 정원 홀 슬라이드 (원본 1장 → 독립 객체 41개)

| 원본 이미지 | 변환된 편집 가능 PPT |
| :---: | :---: |
| ![멍양 정원 홀 원본 슬라이드](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-origin-mengyang-garden-hall.jpg) | ![멍양 정원 홀 변환된 편집 가능 PPT](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-result-mengyang-garden-hall.webp) |

![멍양 정원 홀 요소 분해도 (배경 1, 전경 16, 텍스트 상자 16, 도형 8)](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-exploded-mengyang-garden-hall.webp)

### 사례 2: 밤의 아름다움 슬라이드 (원본 1장 → 독립 객체 32개)

| 원본 이미지 | 변환된 편집 가능 PPT |
| :---: | :---: |
| ![밤의 아름다움 원본 슬라이드](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-origin-night-wonder.webp) | ![밤의 아름다움 변환된 편집 가능 PPT](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-result-night-wonder.webp) |

![밤의 아름다움 요소 분해도 (배경 1, 전경 8, 텍스트 상자 19, 도형 4)](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-exploded-night-wonder.webp)

### 사례 3: 투자 플랫폼 인포그래픽 (원본 1장 → 독립 객체 152개)

| 원본 이미지 | 변환된 편집 가능 PPT |
| :---: | :---: |
| ![투자 플랫폼 인포그래픽 원본 슬라이드](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-origin-investment-platform.webp) | ![투자 플랫폼 인포그래픽 변환된 편집 가능 PPT](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-result-investment-platform.webp) |

![투자 플랫폼 인포그래픽 요소 분해도 (배경 1, 전경 28, 텍스트 상자 73, 도형 50)](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/showcase-exploded-investment-platform.webp)

## 주요 기능

- **다양한 입력, 안정적인 페이지 순서**: 단일 이미지, 여러 이미지, 다중 페이지 PDF, 이미지 기반 PPT / PPTX를 모두 편집 가능한 `.pptx`로 변환합니다. 여러 이미지는 제공한 순서를, PDF와 `.pptx`는 원본 페이지 순서를 그대로 지킵니다. `.pptx`의 기존 발표자 노트는 번역·수정 없이 해당 페이지에 원문 그대로 복사합니다.
- **요소 성격에 맞춘 객체 재구성**:
  - **네이티브 텍스트 상자**: 읽을 수 있는 글자는 네이티브 텍스트 상자로 복원하며 같은 수준의 글자 크기를 자동으로 통일합니다.
  - **네이티브 도형과 곡선**: 단순 도형과 부드러운 곡선 경로를 네이티브 객체로 만들고 점선 스타일과 끝점 화살표도 지원합니다. PowerPoint에서 곡선을 우클릭해 **점 편집**을 누른 뒤 흰색 조절 핸들을 드래그하면 곡률을 바꿀 수 있습니다(형태 편집만 지원하며 데이터 연동 차트는 아닙니다).
  - **네이티브 표**: 일반 행·열 표는 편집 가능한 셀, 행·열 비율, 직사각형 셀 병합과 기본 스타일을 갖춘 PowerPoint 네이티브 표로 복원합니다(대각선 머리글과 셀 안 이미지는 아직 미지원).
  - **독립 이미지와 수식**: 사진, 일러스트, 아이콘, 배지, 손그림 장식과 가려진 복잡한 배경은 출처가 기록된 독립 이미지로 분리합니다(이동과 크기 조절은 자유롭지만 내부 요소 편집은 보장하지 않습니다). 수식은 모델이 LaTeX로 옮겨 적은 뒤 `editppt formula render-latex`로 독립 수식 이미지(SVG 우선, 호환성이 불안정하면 PNG)로 렌더링하며 PowerPoint 네이티브 수식 객체는 아닙니다.
- **로컬 글자 크기 측정 + 모델 직접 판독**: `editppt prepare`는 OCR 키 없이 로컬에서 `text_hints.json`과 `text_hints.png`를 생성합니다. 내장 측정은 글자가 어디에 있고 얼마나 큰지만 추정하며 문자를 읽지 않습니다. 실제 글자는 모델이 원본을 직접 보고 읽으므로 밀집된 작은 글자·기울어진 글자·대비가 약한 레이블 및 소수점·단위·차트 수치는 꼭 다시 확인해 주세요.
- **1페이지는 로컬에서, 여러 페이지는 병렬로**: 단일 페이지 입력은 메인 agent가 `editppt run dispatch --local`로 로컬에서 동일 흐름을 직접 처리하고, 다중 페이지 입력은 동시 실행 한도(기본 6)에 맞춰 실제 page worker/subagent에게 병렬로 나눠 맡깁니다. 진행 상태와 해시가 기록되어 중단 후 이어서 실행할 수 있습니다.
- **이미지 도구 자동 폴백과 명확한 네트워크 경계**: 이미지 생성·편집은 호스트 내장 이미지 도구(예: Codex `image_gen.imagegen`)를 우선 쓰고, 내장 도구가 없거나 오류가 나거나 입력을 읽지 못하거나 유효한 로컬 이미지를 받지 못했을 때만 `editppt image` CLI로 폴백합니다(로컬 Codex OAuth `~/.codex/auth.json` 우선, 그다음 OpenAI 호환 API). `editppt doctor`는 호스트 내장 도구를 감지하지 못하며, 모델 추론과 이미지 처리에는 네트워크가 필요할 수 있어 완전 오프라인 도구는 아닙니다.

## 중요 안내

- **Codex 전체 액세스 권한 권장**: 변환 작업은 실행 시간이 길고 이미지 호출, 파일 읽기·쓰기, 하위 agent 분배를 자동으로 수행하므로 전체 액세스 권한을 켜지 않으면 승인 대기로 자주 멈출 수 있습니다([설치 및 구성](/ko/installation.md) 참고).
- **모델 기준**: 시각 이해력과 규칙 준수 능력에 크게 좌우되므로 **`gpt-5.5` 미만 모델에서는 품질을 보장하지 않습니다.**
- **역할 구분**: 이 skill은 이미 만들어진 시각 페이지를 편집 가능한 PPT로 되살리는 도구입니다. 글·보고서·개요·아이디어에서 새 PPT를 처음부터 만들려면 [codex-ppt-skill](https://github.com/ningzimu/codex-ppt-skill)을 사용해 주세요.
- **복원 정밀도에 대한 현실적인 기대**: 원본을 100% 똑같이 복제하거나 모든 객체 내부를 무손실 편집할 수 있다고 보장하지 않습니다. 검수할 때는 PPTX 객체 구조, 편집 가능한 텍스트 비율, 소재 출처 기록, 미리보기 비교를 함께 확인하세요.

## 관련 링크

- GitHub 저장소: https://github.com/ningzimu/image-to-editable-ppt-skill
- 프로젝트 홈페이지: https://ppt-skill.ningzimu.vip
- 커뮤니티 지원(Telegram): https://t.me/CodexPPT
- PPT 생성 skill(자매 프로젝트): https://github.com/ningzimu/codex-ppt-skill
- 두 skill 비교 소개 자료: [skill_duo_intro.pdf](https://github.com/ningzimu/image-to-editable-ppt-skill/blob/main/assets/skill_duo_intro.pdf)
- 설계 및 조정 이야기(중국어): [2000 个 GitHub Star 换来的经验：好的 AI Skill 是调出来的，不是写出来的](https://mp.weixin.qq.com/s/LaxWBX-nogHPpSxlk-Vs8Q)
- 라이선스: MIT
