# 설치 및 구성

## 한 문장으로 설치하기

가장 편한 방법은 아래 문장을 agent에게 그대로 보내 자동 설치를 맡기는 것입니다.

```text
image-to-editable-ppt skill을 설치해 주세요. 주소는 https://github.com/ningzimu/image-to-editable-ppt-skill 입니다.
```

AI가 필요한 `editppt` CLI를 알아서 확인하고 설치합니다. 타사 이미지 서비스를 쓸 계획이 있을 때만 로컬에서 API를 추가로 설정하면 됩니다.

## 수동 설치

[GitHub Releases](https://github.com/ningzimu/image-to-editable-ppt-skill/releases)에서 `image-to-editable-ppt-skill-v*.zip`을 내려받아 압축을 푼 뒤, 안의 `image-to-editable-ppt` 폴더를 agent의 skills 폴더(Codex는 `~/.codex/skills/image-to-editable-ppt`)에 넣고 agent를 다시 시작하세요.

이 저장소를 로컬에서 개발하거나 테스트하는 중이라면 심볼릭 링크를 걸어 두면 수정 내용이 바로 반영됩니다.

```bash
mkdir -p ~/.codex/skills
ln -s /path/to/image-to-editable-ppt-skill/skills/image-to-editable-ppt ~/.codex/skills/image-to-editable-ppt
```

평소에는 `editppt` CLI를 직접 깔 필요가 없습니다. AI가 skill을 실행할 때 자동으로 확인하고 설치합니다. 수동으로 CLI를 설치하거나 갱신하고 싶다면 압축을 푼 skill 폴더(`<skill-root>`는 `SKILL.md`가 들어 있는 `image-to-editable-ppt` 폴더) 기준으로 아래 명령을 실행하세요.

```bash
pipx install --force --editable <skill-root>/cli
editppt setup
editppt doctor
```

`pipx`가 없다면 `uv tool install --force --editable <skill-root>/cli`나 `python3 -m pip install --user -e <skill-root>/cli`를 쓰면 됩니다.

## skill 업데이트

마찬가지로 아래 문장을 agent에게 보내면 됩니다.

```text
image-to-editable-ppt skill을 업데이트해 주세요. 주소는 https://github.com/ningzimu/image-to-editable-ppt-skill 입니다.
```

수동으로 업데이트하려면 [GitHub Releases](https://github.com/ningzimu/image-to-editable-ppt-skill/releases)에서 최신 zip을 내려받아 기존 `image-to-editable-ppt` 폴더에 덮어쓴 뒤, CLI를 갱신하고 agent를 다시 시작하세요.

```bash
pipx install --force --editable <skill-root>/cli
editppt doctor
```

업데이트해도 기존 설정은 그대로 남습니다. 이미지 API 자격 증명은 skill 폴더 밖의 `~/.editppt/config.yaml`(Windows는 `%USERPROFILE%\.editppt\config.yaml`)에 보관되기 때문입니다. 버전별 변경 내역은 [Releases 페이지](https://github.com/ningzimu/image-to-editable-ppt-skill/releases)나 저장소 루트의 `CHANGELOG.md`에서 확인할 수 있습니다.

## 실행 권한 권장 사항

**Codex에서 쓸 때는 “전체 액세스 권한”을 켜 두는 편을 강하게 권장합니다.**

변환 작업은 실행 시간이 길며 이미지 생성·편집, 파일 읽기·쓰기, 하위 agent 분배, 상태 폴링을 자동으로 반복합니다. “승인 요청” 모드에서는 승인 창이 계속 떠서 특히 하위 agent 단계가 쉽게 막히고, “대신 승인” 모드라도 이미지 호출이나 타사 API 단계에서 수동 확인을 기다리며 멈출 수 있어 자리를 비우면 작업이 중단됩니다.

## 실행 요구 사항

- **호스트 agent 기본 기능**: skill 로딩, 로컬 파일 읽기·쓰기, CLI 실행을 지원해야 합니다.
- **단일 페이지와 다중 페이지의 차이**:
  - 1페이지만 변환할 때는 메인 agent가 `editppt run dispatch --local`로 로컬에서 바로 처리하므로 page worker가 필요 없습니다.
  - 여러 페이지일 때는 동시 실행 한도(`max_concurrent_pages`, 기본 6)에 맞춰 실제 page worker/subagent에게 병렬로 나눠 맡깁니다. 현재 환경에서 하위 agent를 띄울 수 없다면 다중 페이지 작업은 실행할 수 없으므로 지원하는 환경에서 진행해야 합니다.
- **CLI 도구**: 필요한 `editppt`는 실행 과정에서 AI가 자동으로 확인하고 설치합니다(또는 위 수동 명령으로 설치).
- **모델 요구 사항**: 기본 시각 이해력과 규칙 준수 능력에 따라 **gpt-5.5 미만 모델에서는 결과를 보장하지 않습니다.**
- **네트워크 안내**: 모델 추론과 이미지 생성·편집은 네트워크를 사용할 수 있으며 완전 오프라인 방식이 아닙니다.

## 로컬 텍스트 측정

`editppt prepare`는 별도 OCR 키나 외부 OCR 서비스 없이 로컬에서 페이지별 `text_hints.json`(줄 좌표, 글자 높이, 추정 크기)과 `text_hints.png`(표시 오버레이)를 만들어 둡니다.

- 내장 측정은 **글자가 어디에 있고 얼마나 큰지**만 추정하며 글자 내용은 읽지 않습니다. 실제 문구는 모델이 원본 이미지를 직접 보고 읽습니다.
- `editppt doctor`는 로컬 의존성과 내장 텍스트 측정 환경이 정상인지 점검합니다.
- 촘촘한 작은 글자, 기울어진 글자, 대비가 낮은 레이블은 빠지거나 합쳐질 수 있으니 결과물에서 소수점, 단위, 차트 수치를 원본과 비교해 확인하세요.

## 이미지 Backend 및 타사 API 구성

이미지 생성과 편집은 다음 순서로 도구를 선택합니다.

**호스트 내장 이미지 도구(예: Codex `image_gen.imagegen`) 우선 → `editppt image` CLI 폴백(로컬 Codex OAuth `~/.codex/auth.json` 우선, 그다음 OpenAI 호환 API)**

- **CLI 폴백이 작동하는 조건**: agent가 먼저 내장 이미지 도구를 직접 호출하고, 내장 도구가 없거나 오류가 나거나, 입력 이미지를 읽지 못하거나, 유효한 로컬 이미지를 돌려받지 못했을 때만 `editppt image`로 넘어갑니다. 선택적 옵션이 없다는 이유만으로 폴백하지는 않습니다.
- **CLI 폴백 기본 설정**: `editppt image`는 기본적으로 `gpt-image-2.5-sunburst`를 요청하며 `--model gpt-image-2.5-flare`로 바꿀 수 있습니다. 품질 기본값은 `auto`이고 두 2.5 모델 모두 `--quality xhigh`나 `--quality max`를 지원합니다. 설정 파일에 이미 적어 둔 모델이 있으면 기본값보다 우선합니다. 호스트 내장 도구에는 모델 선택 옵션이 없으며, OAuth 요청의 모델명은 서버가 실제로 실행한 모델을 확정한 값이 아닙니다.
- **`editppt doctor`가 확인하는 범위**: 로컬 Python 의존성, 설정 폴더, CLI 폴백 준비 상태(`editppt doctor --check-api`로 Codex OAuth나 OpenAI 호환 API 자격 증명 유무 확인)만 점검합니다. **호스트 agent에 내장 이미지 도구가 있는지는 감지할 수 없으며** 네트워크 프로브도 보내지 않습니다.

### API 폴백을 설정해야 하는 경우

대부분의 Codex 사용자는 따로 설정할 필요가 없습니다. 아래 경우에만 로컬에서 OpenAI 호환 API 폴백을 설정하세요.

- 타사 이미지 API나 OpenAI 호환 중계 서비스를 직접 쓰고 싶을 때
- Claude Code, OpenClaw, Hermes Agent 같은 비-Codex 환경인데 쓸 만한 Codex OAuth가 없을 때
- `editppt image`가 Codex OAuth와 `OPENAI_API_KEY` 모두 사용할 수 없다고 알릴 때

### 설정 방법 및 자격 증명 관리

**API key는 반드시 본인 기기에서 직접 설정하세요. 실제 API key를 AI 채팅창, 프롬프트, 터미널 명령 기록(명령 인자로 직접 전달)에 남기지 말고, 프로젝트 폴더·작업 폴더·skill 폴더에도 절대 적지 마세요.**

아래 로컬 방법 중 하나를 선택해 설정하세요.

1. **사용자 수준 설정 파일 직접 편집(권장)**: 먼저 `editppt setup`을 실행해 `~/.editppt/config.yaml`(Windows는 `%USERPROFILE%\.editppt\config.yaml`)을 사용자 전용 권한으로 초기화한 뒤(파일을 직접 만들었다면 macOS/Linux에서 `chmod 600 ~/.editppt/config.yaml` 실행), 로컬 편집기에서 필요한 항목을 적어 주세요(`OPENAI_BASE_URL`과 `IMAGE_TO_EDITABLE_PPT_IMAGE_MODEL`은 필요에 따라 생략 가능).

   ```yaml
   OPENAI_API_KEY: "<your-api-key>"
   OPENAI_BASE_URL: "https://example.com/v1"
   IMAGE_TO_EDITABLE_PPT_IMAGE_MODEL: "<image-model>"
   ```

   민감하지 않은 항목은 로컬 CLI로도 언제든 갱신할 수 있습니다(기존 `OPENAI_API_KEY`는 유지됩니다).

   ```bash
   editppt config --base-url "https://example.com/v1" --model "<image-model>"
   ```

2. **로컬 환경 변수로 주입**: 대화형 터미널 기록에 실제 키를 직접 입력하지 말고, 로컬 실행 환경·셸 설정 파일·비밀 관리 도구에 `OPENAI_API_KEY`(및 선택 사항인 `OPENAI_BASE_URL`, `IMAGE_TO_EDITABLE_PPT_IMAGE_MODEL`)를 설정하세요. 실행 시 환경 변수가 `~/.editppt/config.yaml`보다 우선합니다.
3. **기존 로컬 설정에서 가져오기**: 이 기기에 `~/.codex-ppt-skill/.env`가 이미 있다면 로컬 터미널에서 `editppt config --import-codex-ppt`를 실행해 키를 직접 붙여 넣지 않고 호환되는 API 값을 가져올 수 있습니다.

키를 포함하지 않는 유용한 관리·점검 명령:

- `editppt config --clear-base-url`: 저장해 둔 사용자 지정 `OPENAI_BASE_URL`을 지웁니다.
- `editppt doctor --check-api`: CLI 폴백 자격 증명이 제대로 잡히는지 확인합니다(출력에서는 키가 자동 마스킹되며 네트워크 프로브는 보내지 않습니다).

자격 증명은 skill 폴더 밖의 `~/.editppt/config.yaml`에 제한된 권한으로 저장되며, 파일 구문 오류가 나더라도 자격 증명 내용은 출력하지 않고 파일 경로만 알립니다. Codex OAuth 경로는 로컬 `~/.codex/auth.json`과 구독 측 이미지 할당량에, API 폴백 경로는 선택한 OpenAI 호환 서비스의 이미지 생성·편집 기능에 의존합니다.
