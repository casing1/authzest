<p align="center">
  <img src="../../assets/authzest-banner.png" alt="AuthZest, 소스 인식형 접근통제 테스트" width="100%">
</p>

<p align="center">
  <a href="../../../README.md">English</a> ·
  <strong>한국어</strong>
</p>

# AuthZest

AuthZest는 FastAPI에서 흔한 인가 버그를 찾아 고칩니다. 소유자를 확인하지 않아 다른 사용자의 객체를
돌려주는 GET 엔드포인트입니다(OWASP API1, 객체 수준 인가 실패). Codex가 PoC 요청과 수정안을 쓰면,
AuthZest는 격리된 컨테이너에서 버그가 실제로 있었는지, 수정이 정상 접근을 깨지 않고 버그를 고치는지를
직접 검토한 기대 답과 비교해 증명합니다. 그 뒤에만 파일 변경을 제안하며, 되돌릴 수 있는 백업을
남깁니다.

**AuthZest 0.1.0은 2026-11-26에 릴리스했습니다.**
[릴리스와 다운로드](https://github.com/casing1/authzest/releases/tag/v0.1.0) ·
[릴리스 노트](releases/0.1.0.md) · [변경 기록](CHANGELOG.md)

## 0.1.0이 하는 일

`authzest repo-fix`는 다른 폴더의 독립 FastAPI 파일 하나, 직접 쓴 정책, 수정 전·후 기대 답을 적은 GET
사례 4–8개를 받습니다. 그리고 아래 단계를 진행하는데, 단계마다 한 번만 쓰는 코드를 입력해야 넘어갑니다.

1. 공유: Codex는 선택한 파일과 정책만 받아 HTTP PoC 요청과 한 파일 수정안을 돌려줍니다. 기대 답은
   내 컴퓨터를 벗어나지 않습니다.
2. 버그 증명: 원래 소스를 격리 컨테이너(네트워크 없음, 읽기 전용 파일)에서 실행하고 모든 사례를 수정 전
   답과 비교합니다. 지정 회귀 사례가 재현돼야 합니다.
3. 수정 증명: 수정한 소스를 같은 방식으로 실행해 모든 수정 후 답과 일치해야 합니다. 접근이 계속
   허용돼야 하는 사례도 포함합니다.
4. 원본 쓰기: 그사이 아무도 파일을 고치지 않았는지 확인한 뒤 권한을 유지한 채 원자적으로 교체합니다.
   백업과 복구 기록을 남깁니다.
5. 되돌리기: 파일이 수정본 그대로라면 `authzest repo-restore`로 원래대로 돌립니다.

모델 출력은 신뢰하지 않는 데이터로 다룹니다. 판정은 모델의 설명이 아니라 직접 검토한 사례로 합니다.

## 시연

아래 화면은 2026-12-01에 main 브랜치로 실행한 결과입니다. 노트 예제를 `gpt-5.6-sol` 모델과 macOS
arm64의 Docker Desktop으로 돌렸습니다.

터미널은 단계마다 코드를 받은 뒤에 진행하고, 파일을 쓴 다음 요청하면 복구합니다. 아래 화면은 기록한
출력에서 긴 JSON을 `…` 줄로 줄이고 홈 폴더를 `~`로 바꾼 발췌입니다. 녹화할 때는 보조 스크립트가 화면에
나온 코드를 입력했습니다.

![repo-fix 터미널 발췌: 코드 여섯 개 입력, original-applied, 이어서 repo-restore가 restored를 보고](../../assets/readme/repo-fix-terminal.png)

대시보드는 저장한 결과를 읽기 전용으로 엽니다. 수정 전에는 검토한 사례 다섯 개가 모두 수정 전 답과
일치해 결함이 재현됐습니다. `other` 사례에서 `test-bob`이 노트 1을 읽으면 200을 받습니다. 수정 후에는
다섯 개 모두 수정 후 답과 일치하고, `other`는 이제 403을 받습니다.

![대시보드의 수정 전·후 검사, 둘 다 검토한 사례 5개 중 5개 일치](../../assets/readme/dashboard-cases.ko.png)

재구성한 diff에는 소유자 확인이 들어갑니다. 모델이 모듈 docstring 문구도 바꿨지만 동작은 달라지지
않습니다.

![노트 소유자가 x-user와 다르면 403을 돌려주도록 app.py를 고친 대시보드 diff](../../assets/readme/dashboard-diff.ko.png)

실제 모델(`gpt-5.6-sol`), Docker Desktop, macOS arm64로 확인한 실행입니다.

| 예제                                             | 결함                             | 수정 전(재현) | 수정 후 | 원본 쓰기와 복구 | 실행                                |
| ------------------------------------------------ | -------------------------------- | ------------- | ------- | ---------------- | ----------------------------------- |
| [노트 앱](../../../examples/external_notes_app)  | 로그인한 누구나 아무 노트나 읽음 | 5/5           | 5/5     | 쓰기 후 복구     | 2026-11-25(소스·설치본), 2026-12-01 |
| [주문 앱](../../../examples/external_orders_app) | 고객 누구나 아무 주문이나 읽음   | 6/6           | 6/6     | 쓰기 후 복구     | 2026-11-27                          |

주문 앱은 일부러 다르게 만들었습니다. 사용자를 `Depends` 헬퍼로 받고, 지원팀은 모든 주문을 읽을 수
있으며, 없는 주문은 계속 404여야 합니다. 수정안은 이 동작을 모두 지켜야 합니다.

## 빠른 시작

필요한 것: macOS arm64, Python 3.12, Node.js 22.13 이상(22.x) 또는 24, Docker Desktop, ChatGPT 계정으로
로그인한 Codex CLI `0.153.0`.

소스 checkout에서 설치합니다.

```bash
git clone https://github.com/casing1/authzest.git
cd authzest
python3.12 -m venv .venv
.venv/bin/python -m pip install -e '.[ui]'
npm --prefix frontend ci
npm --prefix frontend run build
```

격리 runtime은 한 번만 준비합니다. 고정 wheel 14개를 내려받아 모든 바이트를 확인하고, 대상 코드를 실행하지
않고 컨테이너 이미지 두 개를 빌드한 뒤 비공개 프로필을 씁니다.

```bash
mkdir -p -m 700 ~/.authzest ~/.authzest/runtime
.venv/bin/python -m scripts.repository_http_runtime_setup wheels --output ~/.authzest/runtime/wheels
.venv/bin/python -m scripts.repository_http_runtime_setup build --wheelhouse ~/.authzest/runtime/wheels
.venv/bin/python -m scripts.repository_http_runtime_setup profile
```

예제를 저장소 밖으로 복사하고 수정을 실행합니다. Codex 계정에 표시되는 모델 ID를 쓰세요.

```bash
cp -R examples/external_notes_app ~/authzest-demo-notes
umask 077
.venv/bin/authzest repo-fix ~/authzest-demo-notes --source app.py --policy policy.txt --model EXPLICIT_MODEL --cases examples/external_notes_app/cases.json --runtime-profile ~/.authzest/runtime/runtime.json --json > ~/authzest-demo-result.json
```

터미널이 share, copy, run-before, apply-private, run-after, apply-original 코드 여섯 개를 차례로 묻습니다.
따옴표 안 문구 전체를 입력하고, Enter는 거절이며, 코드는 300초 뒤 만료됩니다. 나중에 쓰기를 되돌리려면:

```bash
.venv/bin/authzest repo-restore "$(.venv/bin/python -c "import json, pathlib; print(json.loads(pathlib.Path('~/authzest-demo-result.json').expanduser().read_text())['original']['record_path'])")"
```

저장한 결과는 대시보드를 띄우고 [http://127.0.0.1:8000](http://127.0.0.1:8000)에서 Workflow results를 골라
`~/authzest-demo-result.json`을 열어 봅니다.

```bash
.venv/bin/authzest ui --workspace examples/fastapi_inventory
```

단계마다 무엇을 보여 줄지는 [과제 시연 안내](guides/COURSE_DEMO.md)에 있습니다.

## 결과 읽기

| 상태                    | 뜻                                                           |
| ----------------------- | ------------------------------------------------------------ |
| `original-applied`      | 두 검사가 사례와 일치했고 원본에 수정이 들어갔습니다.        |
| `original-declined`     | 두 검사는 일치했지만 원본은 그대로 두기로 했습니다.          |
| `before-not-reproduced` | 원래 소스에서 회귀 사례가 말하는 결함이 나타나지 않았습니다. |
| `after-not-verified`    | 수정이 검토한 사례 하나 이상을 깨거나 통과하지 못했습니다.   |
| `poc-not-covered`       | 모델의 PoC가 지정 회귀 요청과 다릅니다.                      |
| `original-conflict`     | 캡처 이후 파일이나 정책이 바뀌어 아무것도 쓰지 않았습니다.   |

쓰기 전에 멈춘 상태는 모두 원본을 건드리지 않습니다. 쓰는 도중 실패하면 `original-recovery-required`와
복구 명령을 알려 줍니다. `verified_fix: true`는 수정 후 검사가 검토한 사례와 일치했다는 뜻이며, 적지
않은 요청에 대해서는 아무것도 말하지 않습니다.

## 내 파일에 쓰기

먼저 `repo-fix`를 `--preview-only`로 실행합니다. 두 파일만 읽고 공유될 내용을 그대로 보여 주며, 사례
파일에 복사해야 할 `case_basis`를 출력합니다. 그다음 소유자, 비소유자(지정 회귀), 익명 사용자, 정상
사용을 다루는 사례 4–8개를 씁니다. 사례 형식은 [외부 수정 안내](guides/REPOSITORY_HTTP_FIX.md)에 있습니다.

## 범위와 한계

- module 수준 `app`이 있는 평면 `.py` 앱 파일 하나(≤16 KiB)와 정책 파일(≤8 KiB).
- 고정 이미지에 든 패키지(FastAPI, Starlette, Pydantic, Uvicorn과 그 의존성)만 쓰며 메모리 데이터만
  다룹니다. 데이터베이스, 외부 서비스, 환경 설정, 시작 lifespan은 지원하지 않습니다.
- GET 객체 소유권만 다루며 쿼리 문자열 없는 상대 경로와 합성 `x-user`, `x-user-id`, `x-role` 헤더를
  씁니다. `Authorization`/JWT, 쿠키, 실제 로그인은 다루지 않습니다.
- 응답은 4 KiB 이하의 JSON 또는 빈 본문입니다. 기대 답은 직접 쓰고, 모델의 PoC는 지정 회귀 요청과 같아야
  합니다.
- 사례 일치는 유한한 관찰입니다. 다중 파일 프로젝트, 다른 모듈의 router, 데이터베이스 기반 의존성, 다른
  HTTP 메서드는 0.1.0에서 지원하지 않습니다.
- 외부 수정은 소스 checkout이나 이를 빌드한 wheel에서 실행합니다. 릴리스 페이지의 독립 실행 파일은 정적
  검사와 오프라인 미리보기만 지원합니다.

## 그 밖의 기능

- 정적 검사: `authzest scan PATH`는 코드를 import하거나 실행하지 않고 FastAPI·router 라우트, prefix,
  의존성을 텍스트나 JSON으로 보여 줍니다.
- 대시보드: 정적 목록을 보고 저장 결과를 읽기 전용으로 엽니다.
- owner-read 예제: 동봉한 보관 노트 시나리오를 단계별로 고치는 이전 흐름으로, CLI와 선택형 GUI 작업
  공간에서 쓸 수 있습니다. [결과 화면 안내](guides/RESULT_VIEWER.md)를 보세요.

## 원래 목표와 로드맵

AuthZest는 범용 FastAPI 프로젝트의 인가 결함을 분석하고 자동으로 패치하는 것을 목표로 시작했습니다.
그런데 AI가 쓴 코드를 안전하게 실행하고 독립된 정답으로 수정 여부를 판단하는 데 대부분의 노력이
들었습니다. 그래서 0.1.0은 넓지만 검증되지 않은 주장 대신, 한 가지 결함 유형에 대해 이 흐름을 끝까지
완성했습니다. 다음 단계는 이렇습니다.

1. 기존 정적 검사를 바탕으로 파일을 넘나드는 라우트 → 의존성 → 핸들러 → 데이터 접근 그래프.
2. 그 그래프에서 문맥을 고르는 다중 파일 수정 제안.
3. 실제 프로젝트의 runtime 자동 준비: 의존성, 데이터베이스, 데이터 시드.
4. JWT 테스트 신원 같은 인증 어댑터와 다른 HTTP 메서드.

## 개발과 검증

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest
ruff check .
npm --prefix frontend ci
npm --prefix frontend test
node scripts/check_docs.mjs
```

CI는 pull request마다 Python 테스트, 프런트엔드 검사, CodeQL을 실행합니다. [기여 안내](CONTRIBUTING.md)와
[문서 색인](INDEX.md)을 참고하세요.

## 보안, 참고 자료, 라이선스

- [보안 정책](SECURITY.md): `repo-fix`의 보안 경계를 포함합니다.
- [참고 자료·서드파티 소프트웨어](reference/THIRD_PARTY.md): 복사한 코드는 없으며 의존성과 함께 배포되는
  runtime 구성 요소는 각자의 라이선스를 따릅니다.
- [MIT 라이선스](../../../LICENSE).
