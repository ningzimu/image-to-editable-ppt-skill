# Image to Editable PPT Skill

[简体中文](README.md) · [English](README_en.md) · **한국어**

[![문서](https://img.shields.io/badge/%EB%AC%B8%EC%84%9C-%EC%82%AC%EC%9A%A9%20%EC%95%88%EB%82%B4-111827)](https://ningzimu.github.io/image-to-editable-ppt-skill/#/ko/) [![지원](https://img.shields.io/badge/%EC%A7%80%EC%9B%90-%EB%8F%84%EC%9B%80%EB%B0%9B%EA%B8%B0-2CA5E0)](https://t.me/CodexPPT) [![GitHub stars](https://img.shields.io/github/stars/ningzimu/image-to-editable-ppt-skill?style=flat&logo=github&label=stars)](https://github.com/ningzimu/image-to-editable-ppt-skill/stargazers) [![GitHub forks](https://img.shields.io/github/forks/ningzimu/image-to-editable-ppt-skill?style=flat&logo=github&label=forks)](https://github.com/ningzimu/image-to-editable-ppt-skill/forks)

잘 만들어진 슬라이드 캡처나 스캔 PDF, AI가 뽑아 준 이미지 PPT를 받았는데 글자 하나 고칠 수 없어 답답하셨나요? 이 skill은 페이지를 요소별로 뜯어내 **객체 하나씩 직접 고칠 수 있는 `.pptx`**로 다시 조립해 줍니다. 글자는 네이티브 텍스트 상자로, 도형·곡선·일반 표는 PowerPoint 네이티브 객체로, 아이콘과 일러스트·사진은 출처가 기록된 독립 이미지 소재로 깔끔하게 나뉩니다.

https://github.com/user-attachments/assets/6e60b3a1-4fd9-4225-9a12-ace8f2aa67a9

![Image to Editable PPT 프로젝트 개요](assets/image-to-editable-ppt-promo-poster.png)

## 스폰서

<table>
<tr>
<td width="180" align="center"><img src="assets/codia-noteslide-logo.png" alt="Codia NoteSlide" width="64"><br><strong>Codia NoteSlide</strong></td>
<td><strong>대량 이미지의 PPT 변환을 위한 효율적인 선택.</strong> 많은 이미지나 PDF를 편집 가능한 PPT로 변환해야 하나요? Codia NoteSlide는 일괄 처리에 적합한 빠르고 합리적인 가격의 온라인 변환 서비스를 제공합니다. 이미 ChatGPT를 구독하고 있으며 Codex로 슬라이드를 한 장씩 재구성하고 텍스트와 레이아웃을 반복해서 다듬고 싶다면 이 프로젝트를 계속 사용할 수 있습니다. <a href="https://codia.ai/noteslide/r/12daee802"><strong>Codia NoteSlide 사용해 보기 →</strong></a></td>
</tr>
<tr>
<td width="180" align="center"><img src="assets/spire-presentation-logo.png" alt="Spire.Presentation for Python" width="64"><br><strong>Spire.Presentation for Python</strong></td>
<td><strong>생성된 편집 가능한 PPT를 더욱 자동화해 보세요.</strong> Python을 사용하여 PowerPoint 파일을 프로그래밍 방식으로 편집, 변환 및 생성할 수 있으며, AI Agent가 코드를 통해 후속 문서 작업을 직접 처리할 수 있습니다. <a href="https://www.e-iceblue.com/Introduce/presentation-for-python.html?aff_id=420"><strong>Spire.Presentation for Python 사용해 보기 →</strong></a></td>
</tr>
</table>

## 변환 전후 비교

### 사례 1: 멍양 정원 홀 슬라이드 (원본 1장 → 독립 객체 41개)

<table>
  <tr>
    <th width="50%" align="center">원본 슬라이드</th>
    <th width="50%" align="center">변환된 편집 가능 PPT</th>
  </tr>
  <tr>
    <td width="50%" align="center"><img src="assets/showcase-origin-mengyang-garden-hall.jpg" alt="멍양 정원 홀 원본 슬라이드" width="100%"></td>
    <td width="50%" align="center"><img src="assets/showcase-result-mengyang-garden-hall.webp" alt="멍양 정원 홀 변환된 편집 가능 PPT" width="100%"></td>
  </tr>
</table>

![멍양 정원 홀 요소 분해도 (배경 1, 전경 16, 텍스트 상자 16, 도형 8)](assets/showcase-exploded-mengyang-garden-hall.webp)

### 사례 2: 밤의 아름다움 슬라이드 (원본 1장 → 독립 객체 32개)

<table>
  <tr>
    <th width="50%" align="center">원본 슬라이드</th>
    <th width="50%" align="center">변환된 편집 가능 PPT</th>
  </tr>
  <tr>
    <td width="50%" align="center"><img src="assets/showcase-origin-night-wonder.webp" alt="밤의 아름다움 원본 슬라이드" width="100%"></td>
    <td width="50%" align="center"><img src="assets/showcase-result-night-wonder.webp" alt="밤의 아름다움 변환된 편집 가능 PPT" width="100%"></td>
  </tr>
</table>

![밤의 아름다움 요소 분해도 (배경 1, 전경 8, 텍스트 상자 19, 도형 4)](assets/showcase-exploded-night-wonder.webp)

### 사례 3: 투자 플랫폼 인포그래픽 (원본 1장 → 독립 객체 152개)

<table>
  <tr>
    <th width="50%" align="center">원본 슬라이드</th>
    <th width="50%" align="center">변환된 편집 가능 PPT</th>
  </tr>
  <tr>
    <td width="50%" align="center"><img src="assets/showcase-origin-investment-platform.webp" alt="투자 플랫폼 인포그래픽 원본 슬라이드" width="100%"></td>
    <td width="50%" align="center"><img src="assets/showcase-result-investment-platform.webp" alt="투자 플랫폼 인포그래픽 변환된 편집 가능 PPT" width="100%"></td>
  </tr>
</table>

![투자 플랫폼 인포그래픽 요소 분해도 (배경 1, 전경 28, 텍스트 상자 73, 도형 50)](assets/showcase-exploded-investment-platform.webp)

## 두 단계로 바로 시작하기

### 1. Agent에게 설치 맡기기

아래 한 줄을 agent에게 보내면 skill과 필요한 `editppt` CLI까지 알아서 설치합니다(타사 이미지 API를 쓸 계획이 없다면 별도 설정이 필요 없습니다).

```text
image-to-editable-ppt skill을 설치해 주세요. 주소는 https://github.com/ningzimu/image-to-editable-ppt-skill 입니다.
```

나중에 최신 버전으로 올릴 때는 아래처럼 보내면 됩니다.

```text
image-to-editable-ppt skill을 업데이트해 주세요. 주소는 https://github.com/ningzimu/image-to-editable-ppt-skill 입니다.
```

### 2. 이미지나 파일 넘겨주기

skill 선택을 지원하는 agent에서 `image-to-editable-ppt`를 고르고(Codex에서는 `$image-to-editable-ppt`), 대화창에 파일을 붙여 넣거나 로컬 경로를 알려 주세요.

```text
$image-to-editable-ppt 이 이미지를 편집 가능한 PPT로 변환해 주세요.
$image-to-editable-ppt 이 이미지들을 하나의 편집 가능한 PPT로 변환해 주세요.
$image-to-editable-ppt <path-to-deck.pdf>를 편집 가능한 PPT로 변환해 주세요.
$image-to-editable-ppt <path-to-image-based.pptx>를 편집 가능한 PPT로 변환해 주세요.
```

## 시작 전 알아둘 점

- **Codex에서는 “전체 액세스 권한”을 켜 두세요**: 한 번 돌리면 시간이 꽤 걸리며 도중에 이미지 생성·편집, 파일 읽기·쓰기, 하위 agent 실행을 자동으로 처리합니다. “승인 요청” 모드에서는 승인 창이 끊임없이 뜨고, “대신 승인” 모드라도 이미지나 타사 API 호출 단계에서 수동 확인을 기다리며 멈출 수 있습니다.
- **모델 기준**: 시각 이해력과 규칙 준수 능력에 크게 좌우되므로 **`gpt-5.5` 미만 모델에서는 품질을 보장하지 않습니다.**
- **역할 구분과 참고 자료**: 이 skill은 이미 만들어진 시각 페이지를 편집 가능한 PPT로 되살리는 용도입니다. 글·보고서·개요·아이디어에서 새 PPT를 처음부터 만들려면 자매 프로젝트인 [codex-ppt-skill](https://github.com/ningzimu/codex-ppt-skill)을 사용해 주세요. 두 skill의 비교 소개는 [skill_duo_intro.pdf](assets/skill_duo_intro.pdf)(`codex-ppt`로 생성한 20페이지 자료, 프롬프트: “Codex PPT와 Image to Editable PPT 두 skill의 내용을 각각 읽고, Codex PPT로 20페이지짜리 PPT를 만들어 주세요. 각 skill 소개는 10페이지씩 구성해 주세요.”)에서 확인할 수 있으며, AI Skill을 실전 수준으로 다듬어 온 경험담은 중국어 글 [2000 个 GitHub Star 换来的经验：好的 AI Skill 是调出来的，不是写出来的](https://mp.weixin.qq.com/s/LaxWBX-nogHPpSxlk-Vs8Q)에서도 볼 수 있습니다.

## 어디까지 직접 편집할 수 있나요?

**단일 이미지, 여러 이미지(제공한 순서 유지), 다중 페이지 PDF, 이미지 기반 PPT / PPTX**를 모두 `.pptx`로 변환합니다. 원본이 `.pptx`라면 기존 발표자 노트도 번역·수정 없이 해당 페이지에 그대로 옮겨 줍니다.

슬라이드 속 요소가 어떻게 바뀌고 어디에 한계가 있는지 한 표로 정리했습니다.

| 원본 페이지의 요소 | 변환된 `.pptx` 형태 | 실제 경계 |
| --- | --- | --- |
| 제목, 본문, 레이블, 범례, 축 텍스트 | **PowerPoint 네이티브 텍스트 상자** (같은 수준 글자 크기 자동 통일) | 촘촘한 작은 글자·기울어진 글자·대비가 약한 레이블 및 소수점·단위·차트 수치는 직접 확인 권장 |
| 사각형, 카드, 구분선, 연결선, 화살표, 곡선 | **네이티브 도형 및 부드러운 곡선 경로** (점선·끝점 화살표 지원; PowerPoint에서 곡선 우클릭 → **점 편집** → 흰색 핸들로 곡률 조절) | 형태 편집만 가능하며 데이터 연동 차트는 아님 |
| 일반 행·열 표 | **PowerPoint 네이티브 표** (셀 편집, 행·열 비율, 직사각형 병합, 기본 스타일 유지) | 대각선 머리글과 셀 안 이미지는 아직 미지원; 판별이 안 되는 셀이나 병합은 추측하지 않고 오류 보고 |
| 사진, 일러스트, 아이콘, 배지, 손그림 장식, 가려진 복잡한 배경 | **출처가 기록된 독립 이미지 소재** (전체 이동·크기 조절·교체 가능) | 이미지 내부 요소 편집은 미보장; 전경 소재는 단색 소재 보드에서 추출 후 객체 영역별로 자르며(떨어진 작은 획 최대한 보존), 규격 소재를 만들지 못하면 대충 도형이나 “전체 원본 위 글자 덧씌우기”로 넘기지 않고 실패 처리 |
| 수식 | **LaTeX로 렌더링한 독립 수식 이미지** (SVG 우선, 호환성이 불안정하면 PNG) | PowerPoint 네이티브 수식 객체는 아님 |

> 솔직히 말씀드리면 일부 이미지나 글자 위치가 미세하게 어긋날 수 있고, **원본의 100% 무손실 복제나 모든 객체의 완전 편집을 보장하지는 않습니다.** 썸네일이 비슷해 보인다고 끝내지 말고 `.pptx`를 직접 열어 텍스트 편집 가능 여부, 객체 구조, 소재 출처 기록, 미리보기 비교를 함께 살펴보세요.

## 실행 방식과 설정 안내

- **어떤 Agent에서 돌아가나요?**
  skill 로딩, 로컬 파일 읽기·쓰기, CLI 실행만 되면 됩니다. 1페이지 작업은 메인 agent가 `editppt run dispatch --local`로 로컬에서 바로 끝내고, 여러 페이지 작업은 동시 실행 한도(기본 6)에 맞춰 실제 하위 agent에게 병렬로 나눠 맡깁니다. 하위 agent를 띄울 수 없는 환경에서는 다중 페이지 작업을 실행할 수 없습니다.
- **OCR 키가 필요한가요? 완전 오프라인인가요?**
  OCR 키는 전혀 필요 없습니다. 준비 단계에서 로컬 분석으로 글자 줄 위치·높이·크기 그룹만 추정하고(문자 인식 없음), 실제 글자는 모델이 원본 이미지를 직접 보고 읽습니다. 다만 모델 추론과 이미지 생성·편집에는 네트워크가 필요하므로 **완전 오프라인 도구는 아닙니다.**
- **이미지 도구는 어떻게 고르나요? API Key는 언제 넣나요?**
  먼저 호스트의 내장 이미지 도구(예: Codex `image_gen.imagegen`)를 쓰고, 내장 도구가 없거나 오류가 나거나 입력 이미지를 읽지 못하거나 유효한 로컬 파일이 돌아오지 않았을 때만 `editppt image` CLI로 폴백합니다(로컬 Codex OAuth `~/.codex/auth.json` 우선, 그다음 OpenAI 호환 API). `editppt doctor`는 로컬 의존성과 CLI 폴백만 확인하며 호스트 내장 도구의 유무는 알지 못합니다.
  대부분의 Codex 구독자는 따로 설정할 일이 없습니다. 타사 이미지 API/중계 서비스를 쓰고 싶거나, Codex OAuth가 없는 비-Codex 환경(Claude Code, OpenClaw, Hermes Agent 등)이거나, CLI가 자격 증명 부족을 알릴 때만 본인 기기에서 직접 안전하게 설정하세요. 사용자 수준 `~/.editppt/config.yaml`(Windows는 `%USERPROFILE%\.editppt\config.yaml`)에 `OPENAI_API_KEY`(및 필요 시 `OPENAI_BASE_URL`, `IMAGE_TO_EDITABLE_PPT_IMAGE_MODEL`)를 직접 적거나, 로컬 실행 환경이나 비밀 관리 도구에 같은 이름의 환경 변수를 설정하거나(설정 파일보다 우선), 이미 `~/.codex-ppt-skill/.env`가 있다면 로컬에서 `editppt config --import-codex-ppt`로 가져온 뒤 `editppt doctor --check-api`로 확인하세요(출력에서는 키가 자동 마스킹됩니다). **실제 API key를 AI 채팅창, 프롬프트, 터미널 명령 기록이나 프로젝트·작업·skill 폴더에 절대 적지 마세요.**
- **일반 변환 스크립트보다 느린 이유는 뭔가요?**
  페이지마다 「배경 정리 → 전경 소재 추출 → 네이티브 요소 재구성 → 원본 대조 점검 및 부분 수정」 루프를 거치기 때문입니다(실패 시 검증된 소재를 재사용해 필요한 부분만 고치고 통과하면 즉시 종료). 모든 페이지가 통과하면 각 페이지의 `manifest.json`을 기준으로 최종 `.pptx`를 새로 조립하고 전체 검증을 마칩니다.

## 세부 참고와 디렉터리 구조

설치 트러블슈팅, 상세 워크플로, 중단 작업 재개, 바로 쓸 수 있는 프롬프트는 [온라인 사용 설명서](https://ningzimu.github.io/image-to-editable-ppt-skill/#/ko/)에 정리되어 있습니다.

<details>
<summary>단일 변환 작업 폴더 구조 보기 (<code>output/image-to-editable-ppt/{job-id}/</code>)</summary>

```text
output/image-to-editable-ppt/{job-id}/        # 단일 변환 작업 폴더
├── input/                                    # 원본 입력 파일 사본
├── deck_manifest.json                        # 전체 슬라이드 목록과 출력 설정
├── page_jobs.json                            # 페이지별 분배 및 완료 상태
├── run_state.json                            # 작업 전체 진행 상태
├── notes_manifest.json                       # PPTX 발표자 노트 추출 및 매핑 기록
├── final/                                    # 최종 결과물 폴더
│   ├── {origin}_edited.pptx                  # 최종 편집 가능 PPTX
│   ├── validation.json                       # 전체 PPT 검증 결과
│   └── run_summary.json                      # 변환 요약
└── pages/                                    # 페이지별 작업 공간
    ├── page_001/                             # 1페이지 작업 폴더
    │   ├── source.png                        # 정규화된 페이지 원본 이미지
    │   ├── text_hints.json                   # 로컬에서 측정한 텍스트 위치, 글자 높이, 크기 그룹
    │   ├── text_hints.png                    # 텍스트 측정 표시 오버레이 이미지
    │   ├── page_request.json                 # 페이지 설정 및 이미지 백엔드 정보
    │   ├── worker-prompt.md                  # 페이지 담당자용 프롬프트
    │   ├── imagegen-jobs.json                # 이 페이지의 이미지 생성·편집 기록
    │   ├── assets/                           # 분리해 둔 독립 이미지 소재
    │   ├── page.pptx                         # 단일 페이지 PPTX (record 단계 검수용)
    │   ├── preview.png                       # 재구성 미리보기 이미지
    │   ├── split_assets_contact.png          # 원본·미리보기 비교 및 사용된 분리 소재 모음(중복 제외)
    │   ├── manifest.json                     # 페이지 텍스트·도형·소재 목록 (finalize의 기준)
    │   ├── validation.json                   # 페이지 검증 결과
    │   └── page_result.json                  # 페이지 산출물 색인
    └── page_002/                             # 이후 페이지 작업 폴더
        └── ...
```

</details>

<details>
<summary>저장소 구조 보기</summary>

```text
.
├── .github/                              # GitHub 워크플로 및 저장소 점검 설정
├── assets/                               # 문서 예시 이미지 및 소개 자료
├── docs/                                 # 온라인 사용 문서 사이트 (중/영/한)
├── skills/                               # Skill 설치 패키지 폴더
│   └── image-to-editable-ppt/            # 설치 가능한 image-to-editable-ppt skill
│       ├── SKILL.md                      # skill 진입점과 실행 규칙
│       ├── agents/                       # Agent 표시용 메타데이터
│       ├── cli/                          # 자체 포함 `editppt` CLI와 결정적 빌드 모듈
│       ├── references/                   # 페이지 재구성, 상태 머신, QA 규격
│       ├── prompts/                      # 페이지 담당자용 프롬프트 템플릿
│       └── scripts/                      # skill 내부 프롬프트 조립 스크립트
├── AGENTS.md                             # 저장소 협업 및 편집 규칙
├── CHANGELOG.md                          # 버전별 변경 기록
├── LICENSE                               # 오픈 소스 라이선스
├── README.md                             # 중국어 README
├── README_en.md                          # 영어 README
└── README_ko.md                          # 한국어 README
```

</details>

## 지원 및 라이선스

막히는 부분이 있거나 의견이 있다면 [온라인 사용 설명서](https://ningzimu.github.io/image-to-editable-ppt-skill/#/ko/)를 확인하거나 [CodexPPT 텔레그램](https://t.me/CodexPPT)에 참여하거나 [GitHub Issue](https://github.com/ningzimu/image-to-editable-ppt-skill/issues/new)를 남겨 주세요.

이 프로젝트는 **MIT** 라이선스로 배포됩니다.
