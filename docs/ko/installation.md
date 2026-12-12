# 설치 및 구성

## 한 문장으로 설치하기

아래 문장을 agent에게 보내 설치를 맡기는 방법을 권장합니다.

```text
image-to-editable-ppt skill을 설치해 주세요. 주소는 https://github.com/ningzimu/image-to-editable-ppt-skill 입니다.
```

AI는 필요한 `editppt` CLI를 자동으로 확인하고 설치합니다. 타사 이미지 서비스를 사용할 때만 해당 API 정보를 제공하세요.

## 수동 설치

[GitHub Releases](https://github.com/ningzimu/image-to-editable-ppt-skill/releases)에서 `image-to-editable-ppt-skill-v*.zip`을 내려받아 압축을 풉니다. 그 안의 `image-to-editable-ppt` 폴더를 agent의 skills 디렉터리(Codex는 `~/.codex/skills/image-to-editable-ppt`)에 넣고 agent를 다시 시작하세요.

이 저장소를 로컬에서 개발하는 경우 skill 디렉터리를 skills 디렉터리에 심볼릭 링크해 변경 사항을 실시간으로 테스트할 수 있습니다.

```bash
mkdir -p ~/.codex/skills
ln -s /path/to/image-to-editable-ppt-skill/skills/image-to-editable-ppt ~/.codex/skills/image-to-editable-ppt
```

## skill 업데이트

아래 문장을 agent에게 보내 업데이트를 맡기는 방법을 권장합니다.

```text
image-to-editable-ppt skill을 업데이트해 주세요. 주소는 https://github.com/ningzimu/image-to-editable-ppt-skill 입니다.
```

수동으로 업데이트하려면 [GitHub Releases](https://github.com/ningzimu/image-to-editable-ppt-skill/releases)에서 최신 zip을 내려받아 압축을 풀고 기존 `image-to-editable-ppt` 디렉터리를 교체하세요. 업데이트 후 agent를 다시 시작하면 적용됩니다.

업데이트는 안전합니다. 이미지 API 자격 증명은 skill 설치 디렉터리 밖의 `~/.editppt/config.yaml`(Windows에서는 `%USERPROFILE%\.editppt\config.yaml`)에 저장되므로 업데이트하거나 다시 설치해도 사라지지 않습니다. 각 버전의 변경 사항은 [Releases 페이지](https://github.com/ningzimu/image-to-editable-ppt-skill/releases) 또는 저장소의 `CHANGELOG.md`에서 확인할 수 있습니다.

## 실행 권한 권장 사항

**Codex에서 이 skill을 실행할 때는 “전체 액세스 권한” 사용을 권장합니다.**

이 skill은 실행 시간이 길며 이미지 생성/편집, 파일 읽기·쓰기, 하위 agent 분배, 장시간 폴링 등의 단계를 자동으로 수행합니다. “승인 요청” 모드는 실행을 자주 중단해 일부 단계를 막을 수 있으며, 특히 하위 agent 환경에서 문제가 될 수 있습니다. “대신 승인” 모드도 이미지 생성/편집 또는 타사 API 호출 단계에서 요청을 차단하고 수동 승인을 요구할 수 있습니다. 사용자가 컴퓨터 앞에 없으면 변환 흐름이 멈출 수 있습니다.

![Codex 전체 액세스 권한 설정 예시](https://raw.githubusercontent.com/ningzimu/image-to-editable-ppt-skill/main/assets/codex-full-access-permission.png)

## 실행 요구 사항

- 단일 페이지/이미지 입력은 page worker를 만들 필요가 없으며 메인 agent가 동일한 페이지 재구성 흐름을 로컬에서 수행합니다.
- 다중 페이지 입력은 agent가 page worker/subagent를 분배할 수 있어야 합니다. 현재 환경에서 page worker를 만들 수 없다면 지원되는 환경에서 실행해야 합니다.
- 이 skill이 의존하는 `editppt` 명령줄 도구는 AI가 skill 실행 과정에서 자동으로 설치하므로 사용자가 명령을 직접 실행할 필요가 없습니다.
- 모델의 기본 이해 능력과 skill 준수 능력에 따라 gpt-5.5 미만 모델의 사용 결과는 보장하지 않습니다.

## 로컬 텍스트 측정

텍스트 측정은 OCR 키 없이 로컬에서 실행됩니다. 기존 설정으로 원격 OCR이 실행되지 않습니다.

내장 감지기가 겹치는 영역을 분석해 줄 위치, 글자 높이와 크기 그룹을 추정합니다. AI가 원본에서 글자를 직접 읽습니다. 작거나 기울어진 글자와 대비가 낮은 레이블은 누락되거나 합쳐질 수 있으므로 소수점, 단위와 차트 수치를 확인하세요. 모델 호출과 이미지 생성 및 편집은 네트워크를 사용할 수 있습니다.

## 이미지 Backend 및 타사 API 구성

이미지 생성과 편집은 현재 agent의 내장 `image_gen.imagegen` 도구를 우선 사용합니다. 정해진 폴백 조건을 충족할 때만 `editppt image` CLI로 전환하며, CLI는 로컬 Codex OAuth(`~/.codex/auth.json`)를 우선 사용하고 사용할 수 없으면 `~/.editppt/config.yaml` 또는 환경 변수의 OpenAI-compatible API 설정을 읽습니다.

CLI의 기본 요청 모델은 `gpt-image-2.5-sunburst`이며 `--model gpt-image-2.5-flare`로 전환할 수 있습니다. 기본 품질은 `auto`이고 두 2.5 모델 모두 `--quality xhigh` 또는 `--quality max`를 지원합니다. 기존 모델 설정이 기본값보다 우선합니다. 내장 도구에는 모델 선택 매개변수가 없으며 OAuth 요청 모델명은 서버의 실제 모델을 확인한 결과가 아닙니다.

일반적으로 직접 구성할 필요는 없습니다. 다음 경우에만 AI에게 API 폴백 구성을 요청하세요.

- 타사 API 또는 OpenAI 호환 중계 서비스를 사용하도록 명시적으로 요청한 경우
- Claude Code, OpenClaw, Hermes Agent 등 Codex가 아닌 환경에서 사용하며 Codex OAuth auth를 사용할 수 없는 경우
- `editppt image`가 Codex OAuth와 `OPENAI_API_KEY`를 모두 사용할 수 없다고 보고한 경우

타사 API 폴백이 필요하면 사용할 서비스, base URL, 모델명, API key를 AI에게 알려 주세요. AI가 실행 중 환경 확인과 설정 기록을 완료하고, 자격 증명을 사용자 수준 설정 `~/.editppt/config.yaml`에 저장하며 출력에서는 민감한 값을 가립니다. API key를 프로젝트 디렉터리, run 디렉터리 또는 skill 디렉터리에 기록하지 마세요.

Codex OAuth 경로는 로컬 Codex auth와 구독 측 이미지 할당량에 의존하고, API 폴백은 선택한 OpenAI-compatible 서비스의 이미지 생성/편집 기능에 의존합니다.
