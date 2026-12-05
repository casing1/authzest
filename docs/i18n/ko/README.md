<p align="center">
  <img src="../../assets/authzest-banner.png" alt="AuthZest, 소스 인식형 접근통제 테스트" width="100%">
</p>

<p align="center">
  <strong>AI가 쓴 FastAPI 인가 수정안을 코드에 넣기 전에 격리 컨테이너에서 증명합니다.</strong>
</p>

<p align="center">
  <a href="https://github.com/casing1/authzest/actions/workflows/ci.yml"><img src="https://github.com/casing1/authzest/actions/workflows/ci.yml/badge.svg?branch=main" alt="CI"></a>
  <a href="https://github.com/casing1/authzest/releases/latest"><img src="https://img.shields.io/github/v/release/casing1/authzest?label=release&color=2ea44f" alt="릴리스"></a>
  <img src="https://img.shields.io/badge/python-3.12-3776AB?logo=python&logoColor=white" alt="Python 3.12">
  <img src="https://img.shields.io/badge/target-FastAPI-009688?logo=fastapi&logoColor=white" alt="대상: FastAPI">
  <img src="https://img.shields.io/badge/OWASP-API1%3A2023%20BOLA-E34F26" alt="OWASP API1:2023, 객체 수준 인가 실패">
  <a href="../../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT 라이선스"></a>
</p>

<p align="center">
  <a href="#동작-방식">동작 방식</a> ·
  <a href="#시연">시연</a> ·
  <a href="#기술-스택">기술 스택</a> ·
  <a href="#프로젝트-구조">구조</a> ·
  <a href="#빠른-시작">빠른 시작</a> ·
  <a href="#기술-설계">기술 설계</a> ·
  <a href="#원래-목표와-로드맵">로드맵</a> ·
  <a href="INDEX.md">문서</a>
</p>

<p align="center">
  <a href="../../../README.md">English</a> ·
  <strong>한국어</strong>
</p>

AuthZest는 FastAPI에서 흔한 인가 버그를 찾아 고칩니다. 소유자를 확인하지 않아 다른 사용자의 객체를
돌려주는 GET 엔드포인트입니다(OWASP API1, 객체 수준 인가 실패). Codex가 PoC 요청과 수정안을 쓰면,
AuthZest는 격리된 컨테이너에서 버그가 실제로 있었는지, 수정이 정상 접근을 깨지 않고 버그를 고치는지를
직접 검토한 기대 답과 비교해 증명합니다. 그 뒤에만 파일 변경을 제안하며 되돌릴 수 있는 백업을
남깁니다.

![대시보드의 수정 전·후 검사: 수정 전 검토 사례 5개 중 5개, 수정 후 5개 중 5개 일치](../../assets/readme/dashboard-cases.ko.png)

<p align="center"><sub>2026-12-01 실제 실행 화면입니다. 수정 전에는 결함이 재현되고 수정 후에는 검토한 사례가 모두 일치합니다.</sub></p>

**AuthZest 0.1.1은 2026-12-05에 릴리스했습니다.**
[릴리스와 다운로드](https://github.com/casing1/authzest/releases/tag/v0.1.1) ·
[릴리스 노트](releases/0.1.1.md) · [변경 기록](CHANGELOG.md)

> [!IMPORTANT]
> **실행 환경.** `repo-fix`는 Apple silicon Mac이나 arm64 Linux에서 Docker와 함께 동작합니다. Windows나
> Intel·AMD PC에서는 설계상 실행을 거부합니다. 이런 환경에서도
> [릴리스 페이지](https://github.com/casing1/authzest/releases/latest)의 Windows 실행 파일로 정적 검사를 돌려 볼 수 있습니다. 실제 실행 결과는
> [시연](#시연)에 있습니다. 이렇게 제한한 이유는 [지원 플랫폼](#지원-플랫폼)을 보세요.

## 목차

1. [왜 AuthZest인가](#왜-authzest인가)
2. [핵심 기능](#핵심-기능)
3. [동작 방식](#동작-방식)
4. [시연](#시연)
5. [기술 스택](#기술-스택)
6. [프로젝트 구조](#프로젝트-구조)
7. [지원 플랫폼](#지원-플랫폼)
8. [Codex와 Docker 없이 확인하기](#codex와-docker-없이-확인하기)
9. [빠른 시작](#빠른-시작)
10. [결과 읽기](#결과-읽기)
11. [내 파일에 쓰기](#내-파일에-쓰기)
12. [기술 설계](#기술-설계)
13. [범위와 한계](#범위와-한계)
14. [그 밖의 기능](#그-밖의-기능)
15. [원래 목표와 로드맵](#원래-목표와-로드맵)
16. [개발과 검증](#개발과-검증)
17. [사용한 오픈소스](#사용한-오픈소스)
18. [참고 자료](#참고-자료)
19. [라이선스](#라이선스)
20. [보안](#보안)

## 왜 AuthZest인가

객체 수준 인가 실패(BOLA)는 OWASP API Security Top 10(2023)의 첫 번째 위험입니다. 핸들러마다 객체의
소유자와 호출자를 직접 비교해야 해서 빠뜨리기 쉽습니다. 확인이 빠져도 응답은 평범한 200이라 눈에 잘
띄지도 않습니다.

AI 코딩 도구는 몇 초 만에 수정안을 내놓습니다. 하지만 그 수정이 실제로 맞는지는 아직 아무도 확인하지
않았습니다. 버그를 놓치거나 정상 사용자를 막거나 다른 동작을 바꿀 수도 있는데, 모델의 설명만으로는
어느 쪽인지 알 수 없습니다.

AuthZest는 모델을 신뢰하지 않는 작성자로 다룹니다. 수정안은 격리 컨테이너에서 직접 검토한 답을 기준으로
두 가지를 증명해야 합니다. 버그가 실제로 있었다는 것, 그리고 수정이 정상 접근은 그대로 두고 버그만
없앤다는 것입니다. 그 뒤에만 파일을 고칠 수 있으며 고친 내용은 되돌릴 수 있습니다.

## 핵심 기능

<table>
  <tr>
    <td width="50%" align="center" valign="top">
      <strong>🧪 검토한 사례로 판정</strong><br>
      수정 전에는 버그가 재현되고 수정 후에는 모든 사례가 일치해야 통과합니다. 모델의 설명은 판정에 쓰지 않습니다.
    </td>
    <td width="50%" align="center" valign="top">
      <strong>📦 격리 실행</strong><br>
      대상 앱은 네트워크가 끊기고 파일이 읽기 전용인 고정 컨테이너에서 실행됩니다. 기대 답은 내 컴퓨터를 벗어나지 않습니다.
    </td>
  </tr>
  <tr>
    <td width="50%" align="center" valign="top">
      <strong>✋ 단계마다 직접 승인</strong><br>
      공유, 복사, 실행, 쓰기 단계마다 일회용 코드를 입력해야 넘어갑니다. Enter는 거절이며 코드는 300초 뒤 만료됩니다.
    </td>
    <td width="50%" align="center" valign="top">
      <strong>↩️ 되돌리기 가능</strong><br>
      다른 편집이 없었는지 확인한 뒤 원본을 원자적으로 교체하고 백업을 남깁니다. <code>authzest repo-restore</code>로 되돌립니다.
    </td>
  </tr>
</table>

## 동작 방식

```mermaid
flowchart LR
    A["Your FastAPI file<br/>and policy"] -->|share| B["Codex writes<br/>PoC and repair"]
    B -->|copy, run-before| C["Before check<br/>bug must reproduce"]
    C -->|apply-private, run-after| D["After check<br/>every case must match"]
    D -->|apply-original| E["Original written<br/>with a backup"]
    E -.->|repo-restore| F["Original<br/>restored"]
    R[("Reviewed cases<br/>stay on the host")] -.-> C
    R -.-> D
```

`authzest repo-fix`는 다른 폴더의 독립 FastAPI 파일 하나, 직접 쓴 정책, 수정 전·후 기대 답을 적은 GET
사례 4–8개를 받습니다. 위 그림의 화살표마다 일회용 코드를 입력해야 넘어갑니다.

1. 공유: Codex는 선택한 파일과 정책만 받아 HTTP PoC 요청과 한 파일 수정안을 돌려줍니다. AuthZest는 이
   출력을 신뢰하지 않는 데이터로 다루며 기대 답은 내 컴퓨터를 벗어나지 않습니다.
2. 버그 증명: 원래 소스를 격리 컨테이너(네트워크 없음, 읽기 전용 파일)에서 실행하고 모든 사례를 수정 전
   답과 비교합니다. 지정 회귀 사례가 재현돼야 합니다.
3. 수정 증명: 수정한 소스도 같은 방식으로 실행하며 모든 사례가 수정 후 답과 일치해야 합니다. 접근이
   계속 허용돼야 하는 사례도 포함합니다.
4. 원본 쓰기: 그사이 아무도 파일을 고치지 않았는지 확인한 뒤 권한을 유지한 채 원자적으로 교체합니다.
   백업과 복구 기록을 남깁니다.
5. 되돌리기: 파일이 수정본 그대로라면 `authzest repo-restore`로 원래대로 돌립니다.

## 시연

아래 화면은 2026-12-01에 main 브랜치로 실행한 결과입니다. 노트 예제를 `gpt-5.6-sol` 모델과 Apple
silicon Mac의 Docker Desktop으로 돌렸습니다.

터미널은 단계마다 코드를 받은 뒤에 진행하고 파일을 쓴 다음 요청하면 복구합니다. 아래 화면은 기록한
출력에서 긴 JSON을 `…` 줄로 줄이고 홈 폴더를 `~`로 바꾼 발췌입니다. 녹화할 때는 보조 스크립트가 화면에
나온 코드를 입력했습니다.

![repo-fix 터미널 발췌: 코드 여섯 개 입력, original-applied, 이어서 repo-restore가 restored를 보고](../../assets/readme/repo-fix-terminal.png)

대시보드는 저장한 결과를 읽기 전용으로 엽니다. 수정 전에는 `other` 사례(`test-bob`이 노트 1을 읽음)가
200을 받아 결함이 재현됐습니다. 수정 후에는 `other`가 403을 받고 나머지 네 사례는 그대로입니다. 재구성한
diff에는 소유자 확인이 들어갑니다. 모델이 모듈 docstring 문구도 바꿨지만 동작은 달라지지 않습니다.

![노트 소유자가 x-user와 다르면 403을 돌려주도록 app.py를 고친 대시보드 diff](../../assets/readme/dashboard-diff.ko.png)

실제 모델(`gpt-5.6-sol`)과 Apple silicon Mac의 Docker Desktop으로 확인한 실행입니다.

| 예제                                             | 결함                             | 수정 전(재현) | 수정 후 | 원본 쓰기와 복구 | 실행                                |
| ------------------------------------------------ | -------------------------------- | ------------- | ------- | ---------------- | ----------------------------------- |
| [노트 앱](../../../examples/external_notes_app)  | 로그인한 누구나 아무 노트나 읽음 | 5/5           | 5/5     | 쓰기 후 복구     | 2026-11-25(소스·설치본), 2026-12-01 |
| [주문 앱](../../../examples/external_orders_app) | 고객 누구나 아무 주문이나 읽음   | 6/6           | 6/6     | 쓰기 후 복구     | 2026-11-27                          |

주문 앱은 일부러 다르게 만들었습니다. 사용자를 `Depends` 헬퍼로 받고 지원팀은 모든 주문을 읽을 수
있으며 없는 주문은 계속 404여야 합니다. 수정안은 이 동작을 모두 지켜야 합니다.

## 기술 스택

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white" alt="Python 3.12">
  <img src="https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=black" alt="React 19">
  <img src="https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white" alt="TypeScript">
  <img src="https://img.shields.io/badge/Vite-646CFF?logo=vite&logoColor=white" alt="Vite">
  <img src="https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white" alt="Docker">
  <img src="https://img.shields.io/badge/OpenAI%20Codex-412991?logo=openai&logoColor=white" alt="OpenAI Codex">
  <img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?logo=githubactions&logoColor=white" alt="GitHub Actions">
  <img src="https://img.shields.io/badge/pytest-0A9EDC?logo=pytest&logoColor=white" alt="pytest">
</p>

| 분야       | 기술                                                                                        |
| ---------- | ------------------------------------------------------------------------------------------- |
| 언어와 CLI | Python 3.12, Typer                                                                          |
| 정적 분석  | Python 표준 라이브러리 `ast`                                                                |
| AI 모델    | OpenAI Codex CLI `0.153.0`, App Server(stdio 위 JSON-RPC)로 연동                            |
| 격리       | `linux/arm64` 고정 이미지를 쓰는 Docker, 컨테이너 안에서는 FastAPI와 Uvicorn이 대상 앱 실행 |
| 대시보드   | FastAPI·Uvicorn 백엔드, React 19·TypeScript·Vite 프런트엔드                                 |
| 패키징     | setuptools wheel, SHA-256 체크섬을 붙인 PyInstaller 실행 파일                               |
| 품질과 CI  | pytest, Ruff, ESLint, Prettier, Node 테스트 러너, GitHub Actions와 CodeQL                   |

## 프로젝트 구조

```text
authzest/
├── src/authzest/
│   ├── cli.py            # Typer 명령과 대화형 승인
│   ├── parser/           # AST 기반 라우트·의존성 탐지
│   ├── analyzer/         # no-follow 입력 캡처와 선언 정리
│   ├── codex/            # 모델 계약과 App Server 클라이언트
│   ├── runner/           # repo-fix 단계, A/B 검사, 원본 쓰기와 복구
│   └── api/              # 대시보드용 FastAPI 백엔드
├── runtime/              # 컨테이너용 guest 스크립트와 고정 이미지 레시피
├── frontend/             # React + TypeScript(Vite) 대시보드
├── examples/             # repo-fix 시연 앱과 scan 예제
├── tests/                # pytest 테스트와 fixture
├── scripts/              # runtime 준비, 릴리스 스모크 검사, 문서·포맷 검사
├── docs/                 # 안내서, 참조 문서, 릴리스 노트, 한국어 번역
└── .github/workflows/    # CI, 네이티브 미리보기 빌드, 릴리스 파이프라인
```

`src/`의 Python 코드는 4만 줄쯤입니다. 실행에 꼭 필요한 의존성은 Typer 하나이고 파서는 표준 라이브러리만
씁니다.

## 지원 플랫폼

`repo-fix`는 호스트에 두 가지를 요구합니다. 파일을 no-follow 핸들로만 읽고 쓰므로 POSIX 운영체제여야
합니다. 또 고정 runtime 이미지가 `linux/arm64`용뿐이라 Docker 엔진도 `linux/arm64`를 실행해야 합니다.

| 호스트                              | `repo-fix`와 `repo-restore` | 비고                                                                            |
| ----------------------------------- | --------------------------- | ------------------------------------------------------------------------------- |
| Apple silicon macOS, Docker Desktop | ✅ 확인 완료                | 두 예제로 실제 실행 네 번                                                       |
| arm64 Linux, Docker Engine          | ⚠️ 미확인                   | 위 두 조건은 맞지만 아직 실행해 보지 않았습니다                                 |
| Intel·AMD(x86_64) Linux와 macOS     | ❌ 0.1.1 미지원             | 엔진이 x86_64로 보고되며 고정 이미지는 `linux/arm64`뿐입니다                    |
| Windows                             | ❌ 0.1.1 미지원             | 일반 Windows는 파일 검사에서 거부되고 x86_64 PC의 WSL2는 이미지 제약에 걸립니다 |

정적 검사는 Python 3.12가 도는 곳이면 어디서나 씁니다. 순수 Python이며 Linux·macOS·Windows용 릴리스
실행 파일은 CI에서 빌드한 뒤 `scan`으로 스모크 테스트합니다. x86_64 지원은
[로드맵](#원래-목표와-로드맵)에 있습니다.

## Codex와 Docker 없이 확인하기

모델 호출, 컨테이너, 로그인 없이 몇 분 안에 AuthZest가 동작하는지 확인하는 명령입니다. 정적 검사는 모든
OS에서 돌며 미리보기와 테스트에는 macOS나 Linux가 필요합니다.

```bash
git clone https://github.com/casing1/authzest.git
cd authzest
python3.12 -m venv .venv
.venv/bin/python -m pip install -e '.[dev]'
.venv/bin/authzest scan examples/fastapi_inventory
.venv/bin/authzest repo-fix examples/external_notes_app --source app.py --policy policy.txt --model EXPLICIT_MODEL --preview-only
.venv/bin/python -m pytest tests/test_repository_http_*.py
```

- `scan`은 예제의 GET 라우트 3개를 파일, 줄 번호, 등록 ID와 함께 보여 줍니다.
- `--preview-only`는 Codex에 보낼 내용과 사례 파일에 들어가야 할 해시를 그대로 출력합니다. 아무것도
  보내거나 쓰지 않습니다.
- 테스트는 `repo-fix` 경로 전체를 다룹니다. 1,583개이고 1분 안에 끝납니다.

Windows에서는 [릴리스 페이지](https://github.com/casing1/authzest/releases/latest)에서 실행 파일을 받아 `scan PATH`로 실행합니다.

## 빠른 시작

필요한 것: 위 표의 처음 두 줄에 해당하는 호스트, Python 3.12, Docker, 대시보드용 Node.js 22.13 이상(22.x)
또는 24, ChatGPT 계정으로 로그인한 Codex CLI `0.153.0`. 아래 명령은 POSIX 셸(macOS 터미널이나 Linux
셸) 기준입니다.

소스 checkout에서 설치합니다.

```bash
git clone https://github.com/casing1/authzest.git
cd authzest
python3.12 -m venv .venv
.venv/bin/python -m pip install -e '.[ui]'
npm --prefix frontend ci
npm --prefix frontend run build
```

격리 runtime은 한 번만 준비합니다. 고정 wheel 14개를 내려받아 모든 바이트를 확인하고 대상 코드를 실행하지
않은 채 컨테이너 이미지 두 개를 빌드한 뒤 비공개 프로필을 씁니다.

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
따옴표 안 문구 전체를 입력합니다. Enter를 누르면 거절되고 코드는 300초 뒤 만료됩니다. 나중에 쓰기를
되돌리려면:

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
복구 명령을 알려 줍니다. `verified_fix: true`는 수정 후 검사가 검토한 사례와 일치했다는 뜻이며
사례로 적지 않은 요청에 대해서는 아무것도 알려 주지 않습니다.

## 내 파일에 쓰기

먼저 `repo-fix`를 `--preview-only`로 실행합니다. 두 파일만 읽어 공유될 내용을 그대로 보여 주고 사례
파일에 복사해야 할 `case_basis`를 출력합니다. 그다음 소유자, 비소유자(지정 회귀), 익명 사용자, 정상
사용을 다루는 사례 4–8개를 씁니다. 사례 형식은 [외부 수정 안내](guides/REPOSITORY_HTTP_FIX.md)에 있습니다.

## 기술 설계

0.1.1이 어떻게 만들어졌는지 설명합니다. 전체 계약은 [참조 문서](INDEX.md)에 있습니다.

### 파서

파서는 Python 표준 `ast` 모듈로 소스를 읽습니다. 검사 대상 코드는 import하지도 실행하지도 않습니다. 지원하는
형태는 [파서 참조 문서](reference/PARSER_SCOPE.md)에 모두 있습니다.

- **소유 객체.** `fastapi` import로 만든 객체만 앱이나 router로 인정합니다. `APIRouter as Router` 같은 별칭도
  따라갑니다. 다른 객체의 `get` 메서드는 무시합니다.
- **라우트.** `get`, `post`, `put`, `patch`, `delete`, `options`, `head` 데코레이터에 리터럴 경로 문자열이
  하나 있는 경우입니다. 라우트마다 메서드, 함수, 파일, 줄 번호를 기록합니다.
- **prefix.** 리터럴 `APIRouter(prefix=...)`와 `include_router(..., prefix=...)` 값을 중첩·반복 등록까지
  그대로 이어 붙입니다. 파일 사이 import는 `sys.path`나 설치된 패키지가 아니라 검사 대상 트리로 만든 모듈
  색인에서 찾습니다.
- **의존성.** 매개변수 기본값, `Annotated` 메타데이터, 데코레이터 `dependencies` 목록의 `Depends`·`Security`
  호출과, 앱·router·include 위치에서 물려받은 의존성을 모읍니다.
- **추측 금지.** 동적 경로, 조건부 등록, import 순환, 알 수 없는 인자는 라우트를 지어내지 않고 진단 코드를
  남긴 뒤 보고서를 `partial`로 표시합니다.
- **식별자.** 등록마다 근거를 정렬된 JSON으로 만든 뒤 SHA-256을 붙여 `route-` 식별자를 만듭니다. 선언을
  옮기거나 바꾸면 식별자도 바뀝니다.

`repo-fix`는 선택한 파일에 같은 파서를 돌려 찾은 라우트를 모델에 보내는 근거에 넣습니다.

### 입력 캡처와 식별자

- 소스(≤16 KiB)와 정책(≤8 KiB)은 미리 연 디렉터리를 기준으로 no-follow 파일 핸들로 읽습니다. 그래서
  심볼릭 링크나 바꿔치기한 경로로 읽기를 돌릴 수 없습니다.
- 요청, 응답, 사례 묶음, 계획, 단계 결과는 모두 정렬된 JSON(키 정렬, 공백 없는 구분자, `NaN` 금지, 중복 키
  거부)에 SHA-256을 적용한 값으로 식별합니다.
- 사례 파일의 `basis`에는 소스와 정책 바이트의 해시가 들어갑니다. 둘 중 하나라도 고치면 해시가 달라져 예전
  사례 파일은 거부됩니다.

### 모델과의 계약

AuthZest는 Codex App Server 프로토콜, 곧 stdio 위의 JSON-RPC(`codex app-server --listen stdio://`)로 Codex와
통신하며 Codex CLI는 `0.153.0`으로 고정합니다.

- **세션 설정.** 요청마다 새 일회성(ephemeral) 스레드를 열고 읽기 전용 샌드박스에 네트워크를 끕니다. 웹 검색,
  도구, 메모리, 기록, 다른 모델로의 대체도 끕니다. 프롬프트를 보내기 전에 스레드가 이 설정을 그대로
  돌려주는지 확인합니다.
- **보내는 것.** 선택한 파일, 정책, 파서가 찾은 라우트, HTTP 인터페이스, 고정 지시문입니다. 검토한 사례와
  기대 답은 보내지 않습니다.
- **출력 스키마.** 모델은 엄격한 스키마에 맞는 JSON 객체 하나(≤256 KiB)를 돌려줘야 합니다.
  - `status`는 `proposed-change`, `no-change`, `unknown`, `refused` 중 하나입니다.
  - `before_sha256`은 현재 파일의 해시와 같아야 합니다. 다른 버전을 보고 쓴 수정안은 거부합니다.
  - `after_text`(≤16 KiB)는 `ast.parse`로 파싱돼야 하고 AST 노드 4,096개, 깊이 64를 넘지 않으며 원본과
    달라야 합니다.
  - PoC는 데이터입니다. `GET` 하나, 리터럴 상대 경로, `x-user`·`x-user-id`·`x-role` 중에서 고른 헤더 세 개
    이하로 이뤄지고 헤더 값은 `test-`로 시작해야 합니다.

### 격리된 A/B 검사

검사는 매번 새로 만든 비공개 사본에서 하며 원본 파일은 건드리지 않습니다. 컨테이너 두 개가 참여합니다.

| 역할 | 실행 내용                                                                                                        | 한도                              |
| ---- | ---------------------------------------------------------------------------------------------------------------- | --------------------------------- |
| A    | Uvicorn으로 `127.0.0.1:8765`에 앱을 띄움(lifespan off, 인증 우회 없음). 소스는 읽기 전용 마운트, 네트워크 `none` | 512 MiB, CPU 1개, 프로세스 64개   |
| B    | 요청 중계기. 파일 마운트 없이 A의 네트워크 공간에만 들어가며 사례 요청만 stdin으로 받음(기대 답은 받지 않음)     | 128 MiB, CPU 0.5개, 프로세스 32개 |

두 컨테이너 모두 UID 65532로 돌고 루트 파일 시스템은 읽기 전용입니다. Linux capability는 모두 버리고
`no-new-privileges`를 켜며 포트 공개, 로그, 실행 가능한 임시 폴더(`noexec`)가 없습니다. 두 이미지는 digest로
고정한 Python 기본 이미지와 `pip --require-hashes`로 오프라인 설치한 wheel 14개로 한 번만 빌드하고 컨테이너는
`--pull=never`로 만듭니다. 단계마다 Docker 엔진과 두 이미지 ID가 저장된 runtime 프로필과 같은지 먼저
확인합니다.

한 단계는 40초 안에 끝나야 하며 그중 준비는 10초까지 쓸 수 있습니다. 정리에는 그 뒤로 10초가 더 주어집니다. B는
사례마다 새 연결을 열고 redirect를 따라가지 않으며 재시도도 하지 않습니다. 두 컨테이너가 삭제되고 그 삭제가
확인돼야 합니다.

### 판정 규칙

1. **PoC 일치.** 모델의 PoC(헤더를 맵으로 바꾼 것)가 지정 회귀 요청과 정확히 같아야 합니다. 다르면
   `poc-not-covered`로 멈춥니다.
2. **사례 결과.** 응답 상태는 2xx나 4xx여야 합니다. 상태와 본문을 정렬된 JSON으로 만들어 해당 단계의 기대 답과
   바이트 단위로 비교하므로 `true`, `1`, `1.0`은 서로 다른 값입니다.
3. **수정 전 통과 조건.** 모든 사례가 수정 전 답과 일치하고 정리가 확인돼야 합니다. 또 지정 회귀 사례의 응답이
   수정 후 답과 달라야 하는데, 이 조건이 결함이 실제로 있었다는 증명입니다.
4. **수정 후 통과 조건.** 모든 사례가 수정 후 답과 일치하고 정리가 확인돼야 합니다.
5. `verified_fix`는 두 단계가 모두 통과했을 때만 `true`입니다.

### 승인 코드

여섯 단계마다 동작 이름과 Python `secrets` 모듈로 만든 16진수 여섯 자리를 합친 코드가 나옵니다(예:
`run-before 11a9a5`). 정확히 그 문구를 입력해야 넘어갑니다. Enter는 거절이며 코드는 300초 뒤 만료됩니다.

### 원본 쓰기와 복구

1. `~/.authzest/recovery/` 아래 비공개 복구 폴더에 원본 바이트, 수정본 바이트, 쓰기 의도 기록을 저장하고
   디스크에 동기화합니다.
2. 미리 연 디렉터리 핸들로 같은 폴더에 임시 파일을 만들어 수정본을 쓰고 원본의 권한, 그룹, 확장 속성을
   복사합니다.
3. 원본을 다시 읽어 바이트나 파일 식별 정보(장치, inode, 권한, 소유자, 링크 수, 크기, 시각)가 캡처 때와
   달라졌으면 `original-conflict`로 멈춥니다.
4. 임시 파일을 원본 위로 원자적 rename하고 디렉터리를 동기화한 뒤, 파일을 다시 읽어 바이트와 메타데이터를
   대조합니다.
5. `authzest repo-restore`는 파일이 수정본 바이트 그대로일 때만 백업을 되돌립니다. 그 뒤에 편집이 있으면
   거부하므로 직접 고친 내용을 덮어쓰지 않습니다.

### 테스트

- pytest 테스트 10,980개(파일 201개)가 파서, 계약, App Server 프로토콜 처리, 검사 단계, 파일 안전장치, CLI를
  다룹니다.
- Node 테스트가 대시보드, 문서 검사기, 포맷 가드를 다룹니다.
- CI는 pull request마다 Linux에서 Python 테스트와 프런트엔드 검사를, Windows에서 이식성 검사를 돌리고
  CodeQL도 실행합니다.
- [시연 표](#시연)의 실제 모델 실행이 전체 흐름을 처음부터 끝까지 확인합니다.

## 범위와 한계

- module 수준 `app`이 있는 평면 `.py` 앱 파일 하나(≤16 KiB)와 정책 파일(≤8 KiB).
- 고정 이미지에 든 패키지(FastAPI, Starlette, Pydantic, Uvicorn과 그 의존성)만 쓰며 메모리 데이터만
  다룹니다. 데이터베이스, 외부 서비스, 환경 설정, 시작 lifespan은 지원하지 않습니다.
- GET 객체 소유권만 다루며 쿼리 문자열 없는 상대 경로와 합성 `x-user`, `x-user-id`, `x-role` 헤더를
  씁니다. `Authorization`/JWT, 쿠키, 실제 로그인은 다루지 않습니다.
- 응답은 4 KiB 이하의 JSON 또는 빈 본문입니다. 기대 답은 직접 쓰며 모델의 PoC는 지정 회귀 요청과 같아야
  합니다.
- 사례 일치는 유한한 관찰입니다. 다중 파일 프로젝트, 다른 모듈의 router, 데이터베이스 기반 의존성, 다른
  HTTP 메서드는 0.1.1에서 지원하지 않습니다.
- 외부 수정은 소스 checkout이나 이를 빌드한 wheel에서 실행합니다. 릴리스 페이지의 독립 실행 파일은 정적
  검사와 오프라인 미리보기만 지원합니다.

## 그 밖의 기능

- 정적 검사: `authzest scan PATH`는 코드를 import하거나 실행하지 않고 FastAPI·router 라우트, prefix,
  의존성을 텍스트나 JSON으로 보여 줍니다. Linux, macOS, Windows에서 모두 동작합니다.
- 대시보드: 정적 목록을 보고 저장 결과를 읽기 전용으로 엽니다.
- owner-read 예제: 동봉한 보관 노트 시나리오를 단계별로 고치는 이전 흐름으로, CLI와 선택형 GUI 작업
  공간에서 쓸 수 있습니다. [결과 화면 안내](guides/RESULT_VIEWER.md)를 보세요.

## 원래 목표와 로드맵

AuthZest는 범용 FastAPI 프로젝트의 인가 결함을 분석하고 자동으로 패치하는 것을 목표로 시작했습니다.
그런데 AI가 쓴 코드를 안전하게 실행하고 독립된 정답으로 수정 여부를 판단하는 데 대부분의 노력이
들었습니다. 그래서 0.1은 결함 유형 하나만 다루되 그 흐름은 처음부터 끝까지 검증하도록 완성했습니다.

1. 기존 정적 검사를 바탕으로 파일을 넘나드는 라우트 → 의존성 → 핸들러 → 데이터 접근 그래프.
2. 그 그래프에서 문맥을 고르는 다중 파일 수정 제안.
3. 실제 프로젝트의 runtime 자동 준비: 의존성, 데이터베이스, 데이터 시드.
4. JWT 테스트 신원 같은 인증 어댑터와 다른 HTTP 메서드.
5. `linux/amd64` runtime 이미지. Intel·AMD 컴퓨터와 WSL2를 쓰는 Windows에서도 `repo-fix`가 돌게 합니다.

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

CI는 pull request마다 Python 테스트, 프런트엔드 검사, CodeQL을 실행하고 이식성 검사는 Windows에서도
돌립니다. [기여 안내](CONTRIBUTING.md)와 [문서 색인](INDEX.md)을 참고하세요.

## 사용한 오픈소스

AuthZest는 다른 프로젝트의 코드를 복사하지 않았습니다. 아래 오픈소스 패키지에 의존하며 각 패키지는 자체
라이선스를 따릅니다.

| 구성 요소                             | 라이선스               | 역할                                             |
| ------------------------------------- | ---------------------- | ------------------------------------------------ |
| Typer, Click, Rich                    | MIT, BSD-3-Clause      | CLI                                              |
| FastAPI, Starlette, Pydantic, Uvicorn | MIT, BSD-3-Clause      | 대시보드 API와 대상 앱 컨테이너                  |
| React                                 | MIT                    | 대시보드(빌드 결과물에 포함)                     |
| Vite, TypeScript, ESLint, Prettier    | MIT, Apache-2.0        | 프런트엔드 빌드·품질 도구(배포물에 미포함)       |
| PyInstaller                           | GPL-2.0(부트로더 예외) | 독립 실행 파일                                   |
| pytest, Ruff                          | MIT                    | 테스트와 lint                                    |
| OpenAI Codex CLI                      | Apache-2.0             | 외부 도구(번들하지 않음, 사용자 로그인으로 실행) |
| Docker                                | 자체 약관              | 외부 도구(번들하지 않음)                         |

전체 패키지와 라이선스, 쓰이는 곳은 [서드파티 목록](reference/THIRD_PARTY.md)에 있습니다.

## 참고 자료

- OWASP API Security Top 10 2023의 [API1: Broken Object Level Authorization](https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/):
  `repo-fix`가 다루는 결함 유형.
- MITRE [CWE-639: Authorization Bypass Through User-Controlled Key](https://cwe.mitre.org/data/definitions/639.html).
- 라우트, 의존성, 헤더 처리는 [FastAPI 문서](https://fastapi.tiangolo.com/)를 참고했습니다.
- 파서는 Python [`ast` 모듈 문서](https://docs.python.org/3.12/library/ast.html)를 참고했습니다.
- 컨테이너 격리, 네트워크, 이미지 빌드는 [Docker 문서](https://docs.docker.com/)를 참고했습니다.
- 릴리스 기록은 [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)와
  [Semantic Versioning](https://semver.org/spec/v2.0.0.html)을 따릅니다.

이 저장소의 코드는 모두 AuthZest를 위해 작성했으며 다른 프로젝트의 코드를 복사하지 않았습니다. 의존하는
오픈소스 패키지는 [사용한 오픈소스](#사용한-오픈소스)와 [서드파티 목록](reference/THIRD_PARTY.md)에 모두
있습니다.

이 프로젝트는 AI 코딩 도구의 도움을 받아 개발했습니다.

## 라이선스

AuthZest는 [MIT 라이선스](../../../LICENSE)로 배포합니다(Copyright (c) 2026 AuthZest contributors). 의존성과
함께 배포되는 runtime 구성 요소는 각자의 라이선스를 따르며 [사용한 오픈소스](#사용한-오픈소스)에
정리했습니다.

## 보안

문제를 신고하는 방법과 `repo-fix`의 보안 경계는 [보안 정책](SECURITY.md)에 있습니다.
