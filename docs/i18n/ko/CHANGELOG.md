<p align="center">
  <a href="../../../CHANGELOG.md">English</a> ·
  <strong>한국어</strong>
</p>

# 변경 이력

[문서 목차](INDEX.md) · [릴리스 가이드](releases/RELEASING.md)

AuthZest의 주요 변경사항을 기록합니다.

[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) 형식을 따르며 초기 개발 중에도 버전은
[Semantic Versioning](https://semver.org/spec/v2.0.0.html)을 기준으로 합니다.

## [Unreleased]

### 변경

- README 첫머리에 `repo-fix`의 실행 환경(Docker가 있는 Apple silicon Mac이나 arm64 Linux)과 Windows나
  Intel·AMD PC에서 해 볼 수 있는 확인 방법을 알리는 안내를 넣었습니다.
- 배지 아래의 절 이동 링크 줄을 없앴습니다. 목차가 같은 역할을 합니다.

## [0.1.1] - 2026-12-05

과제 제출을 위해 현재 `main`을 낸 패치 릴리스입니다([#239](https://github.com/casing1/authzest/issues/239)).
기능과 계약 변경은 없으며 `repo-fix`, `repo-restore`, `scan`, 대시보드는 0.1.0과 똑같이 동작합니다.
[릴리스 노트](releases/0.1.1.md)를 참고하세요.

### 변경

- HTTP 파일 세션과 generated-repair 세션은 다시 확인할 때마다 요청, 응답, 사례, 계획 계약을 모두 새로
  만들어 검증했습니다. 이제 입력 바이트가 그대로이면 재검증을 건너뛰고, 하나라도 바뀌면 처음부터 다시
  검증합니다([#230](https://github.com/casing1/authzest/issues/230)). HTTP 세션·phase 테스트는 3.6배
  빨라졌고, 실제 `repo-fix`의 phase마다 CPU 시간이 4초쯤 줄어듭니다.
- 모듈 사이에 복사돼 있던 헬퍼를 하나씩만 남겼습니다. 파일 `stat` 식별, JSON 중복 키 거부, LF 기준
  unified diff, 확인 문구 입력, 두 runtime이 함께 쓰는 Engine 메타데이터 관찰, App Server 요청 검사가
  대상입니다. 결과, 오류 코드와 메시지는 그대로이고 이미지에 고정된 파일도 바뀌지 않았습니다.
- README를 `repo-fix` 중심으로 다시 쓰고, 2026-12-01에 노트 예제와 `gpt-5.6-sol`로 실제 실행한
  터미널 발췌와 대시보드 화면을 넣었습니다. 수정 전 5/5, 수정 후 5/5였고 원본을 쓴 뒤 복구했습니다
  ([#232](https://github.com/casing1/authzest/issues/232)). 없어진 README 제목을 가리키던 안내 문서
  링크는 새 제목으로 고쳤습니다.
- README에 지원 플랫폼 표를 넣었습니다([#234](https://github.com/casing1/authzest/issues/234)).
  `repo-fix`는 Apple silicon macOS에서 확인했고 arm64 Linux에서는 확인하지 않았습니다. POSIX 호스트와
  `linux/arm64` Docker 엔진이 필요해 이번 릴리스에서는 x86_64 호스트와 Windows에서 돌지 않습니다. 정적 검사는
  어디서나 됩니다. 배지, 절 이동 링크, 핵심 기능 카드, 흐름도도 더했습니다.
- README에 기술 설계 절을 넣었습니다([#237](https://github.com/casing1/authzest/issues/237)). 구조, AST 파서와
  규칙, 입력 캡처와 해시 식별자, Codex App Server 계약, 격리된 A/B 컨테이너, 통과·실패 판정 규칙, 승인 코드,
  원본 쓰기와 복구 단계, 테스트를 다룹니다.
- README를 과목 전시회 형식에 맞췄습니다([#241](https://github.com/casing1/authzest/issues/241)). 목차, 배경,
  기술 스택, 설명을 붙인 프로젝트 트리, 사용한 오픈소스와 라이선스를 넣었습니다. 참고 자료·라이선스·보안을
  각각 별도 절로 나눴습니다. Codex와 Docker 없이 확인하는 방법과 AI 코딩 도구의 도움을 받았다는 점도
  밝혔습니다.

### 보안

- 프런트엔드 개발 의존성의 Dependabot 알림 5개를 고쳤습니다([#245](https://github.com/casing1/authzest/issues/245)).
  - cross-spawn을 7.0.6에서 7.1.2로 올려 Windows 명령·인자 주입 세 건을 막았습니다.
  - minimatch 고정값을 11.0.1에서 11.0.9로 올려 컴파일 시간 급증과 `escape()` 불일치를 고쳤습니다.
  - 두 패키지는 ESLint만 쓰며 실행 파일과 대시보드에는 들어가지 않습니다.
  - 의존성 테스트는 minimatch 11.0.9가 여전히 작업량을 제한하는지 확인합니다.

### 제거

- 일본어·러시아어 README 번역을 지웠습니다([#232](https://github.com/casing1/authzest/issues/232)).
  README는 영어와 한국어로만 두고, 문서 검사도 이 두 개만 요구합니다.
- 어떤 CLI 명령에서도 쓰이지 않던 이전 단계 소스 모듈과 그 테스트를 지웠습니다
  ([#228](https://github.com/casing1/authzest/issues/228)). S2–S4 외부 저장소 모듈과 `runtime/repository/`, 소유 사례 계획을 포함한 #80·#81
  소유 정책 검사, 생성 수정 생명주기 모델과 endpoint bootstrap입니다. `repo-fix`, `repo-restore`,
  `codex-owner-repair`를 비롯한 다른 명령과 이미지에 고정된 파일은 바뀌지 않았습니다. 해당 문서는
  설계 기록으로 남겨 둡니다.

## [0.1.0] - 2026-11-26

`v0.1.0` 태그는 릴리스 커밋을 가리킵니다. 파일과 체크섬은
[GitHub Releases](https://github.com/casing1/authzest/releases)에 있습니다.
[릴리스 노트](releases/0.1.0.md)와 [준비 상태](releases/0.1.0-READINESS.md)에 지원 범위와 기록한 결정이 있습니다.

### alpha.4 이후 주요 변경사항

- **외부 단일 파일 수정.** `repo-fix`는 다른 폴더의 독립 FastAPI 파일 하나, 사용자 정책, 검토한 GET
  사례 4–8개를 받습니다. 공유를 따로 승인하면 Codex에 HTTP PoC 요청과 수정안을 받고 정확한 수정
  전·후 소스를 격리된 A/B 컨테이너에서 검토한 답과 비교합니다. 추가 승인 뒤에만 백업과 함께 원본에
  씁니다. `repo-restore`는 이후 편집이 없을 때 원본을 되돌립니다. 2026-11-25 동봉 시연이 소스
  checkout과 설치한 wheel 모두에서 실제 모델로 끝까지 통과했습니다(수정 전·후 5/5).
  [외부 수정 안내](guides/REPOSITORY_HTTP_FIX.md)
- **외부 수정 결과 보기.** 대시보드에서 저장한 `repo-fix` JSON을 읽기 전용으로 엽니다. 기록한 소스로
  diff를 다시 만들고 모순되거나 변조된 결과는 거절합니다. [GUI 안내](guides/RESULT_VIEWER.md)
- **관리 예제 제안.** 소스 CLI에서 요청을 오프라인으로 먼저 확인하고 관리하는 FastAPI 소유권 예제의
  새 회귀 테스트와 단일 파일 수정안을 공유 승인 후 Codex에 요청할 수 있습니다. 실행 흐름은 각
  단계에서 결정을 받고 비공개 복사본에서 변경을 검사하며 복구 상태를 기록합니다. 실행 파일로 묶지
  않은 POSIX 소스 설치와 검토한 Linux 런타임 이미지가 필요합니다.
- **대화형 로컬 GUI.** `authzest ui --ai-runtime-config PATH`로 owner-read 작업 공간을 켭니다.
  CLI 엔진·기존 Codex 로그인과 별도의 현재 런타임/공유/복사/before/diff/적용/after/복구 결정을
  공유합니다. 전체 계획·소스/테스트/diff·제한된 호스트 활동·변경 전후·복구를 확인하고 전체 JSON을
  내려받습니다. 일반 실행은 정적 라우트 목록과 읽기 전용 결과 가져오기를 지원하며 현재 워크플로
  결과의 스키마는 `1.0`입니다. 편집 가능 소스 설치와 프런트엔드 빌드가 필요합니다.
  [PR #190](https://github.com/casing1/authzest/pull/190) · [GUI 안내](guides/RESULT_VIEWER.md)
- **설치와 시연.** 영한 과제 안내는 외부 수정 시연을 중심으로 하고 owner-read GUI는 선택 절로 둡니다.
  정확한 소스 `80b574d`의 사전 검증에서 설치형 CLI 검사 39개·읽기 전용 UI 검사 7개와
  Linux x64·macOS arm64·Windows x64의 네이티브 사전 검증 작업 7개를 모두 통과했습니다.
  설치·오프라인 검사이며 모델이나 제품 guest는 실행하지 않았습니다.
  [사전 검증 #197](https://github.com/casing1/authzest/issues/197) · [과제 안내](guides/COURSE_DEMO.md)
- **개발 포맷 도구.** Prettier 3.10.1의 내장 brace-expansion은 #89에서 추적하는 권고 세 건의
  수정 버전 기준을 충족합니다. 별도 picomatch 권고/CVE 상태·경고와 남은 후보별 판단은 #171에서
  추적합니다. [포맷 안내](development/FORMATTING.md)

### 외부 단일 파일 경로

2026-11-23 노트 이후 [#151](https://github.com/casing1/authzest/issues/151),
[#152](https://github.com/casing1/authzest/issues/152), [#210](https://github.com/casing1/authzest/issues/210)에서
전달했습니다. 이 묶음의 앞선 항목은 오프라인 단계 기록이며 그때 남은 일로 적은 내용은 이후 PR로
완료했습니다.

- HTTP 경로의 직접 A/B phase: 사전 검사, 소유한 컨테이너와 정확한 정리, 요청 전용 제한 stdin, phase
  시간 예산을 추가했습니다. CLI가 공유·비공개 복사·수정 전 검사·정확한 diff·비공개 적용·수정 후 검사를
  잇고 효과마다 한 번만 쓰는 코드를 따로 받습니다. [PR #217](https://github.com/casing1/authzest/pull/217)
- 승인형 원본 적용: 보유한 원본을 다시 확인하고 원자적으로 쓰며 메타데이터·ACL·확장 속성을
  유지하고 내구성 있는 백업을 기록합니다. 바뀐 원본은 거절하며 복구는 파일이 적용한 바이트를
  그대로 가질 때만 합니다. [PR #218](https://github.com/casing1/authzest/pull/218)
- runtime 준비 스크립트(고정 wheel 다운로드, 로컬 이미지 빌드, 비공개 runtime 프로필)와 유지보수자가
  검토한 사례 5개를 가진 시연 앱. [PR #217](https://github.com/casing1/authzest/pull/217) ·
  [PR #218](https://github.com/casing1/authzest/pull/218)
- `repo-fix` 읽기 전용 저장 결과 보기: diff를 다시 만들고 각 검사를 검토 사례·캡처한 입력·phase
  프레임·정리 기록에 묶으며 모순된 기록은 거절합니다. [PR #219](https://github.com/casing1/authzest/pull/219)
- 네 언어 README, 외부 수정 안내, 설치 후보 실행을 포함한 범위 기록.
  [PR #219](https://github.com/casing1/authzest/pull/219) · [PR #220](https://github.com/casing1/authzest/pull/220)

- 별도 HTTP 비공개 프로필·client 연속성, 네 문서의 제한된 Engine reader와 전체 A/B 시작 전
  container 비교를 추가합니다. 기존 T/A/B 계약을 넓히지 않고 낮은 수준의 기본 도구를 공유합니다.
  비활성 파일·메모리 소켓·제공 보고 검사는 실제 이미지/runtime/수정 수용이 아니며 직접 phase·
  CLI 조정·원본 쓰기는 미완료입니다. [#210](https://github.com/casing1/authzest/issues/210)

- HTTP 소스 전용 복사 계획·비공개 파일 세션·현재 발급자/revision checkpoint·A manifest/소스
  봉인 입력을 추가합니다. 정확한 diff/적용/복구 결정·만료·파일 연속성·실패/정리 근거를 보존하며
  생성 테스트/T 수용·원본 쓰기는 하지 않습니다. Engine/직접 phase·CLI 조작·실제 수용은 후속입니다.
  [#210](https://github.com/casing1/authzest/issues/210)

- HTTP 전용 A/B 이미지 입력·wheel 검사, 새 최소 비공개 context와 제한된 비활성 rootfs 비교를
  추가합니다. 기존 검증기를 유지하고 고정 base·의존성·새 guest/recipe 바이트를 결합합니다.
  이미지 빌드·Engine/runtime 활성화·원본 최종 수정은 포함하지 않습니다.
  [#210](https://github.com/casing1/authzest/issues/210)

- HTTP 전용 독립 사례·계획·제공 phase 계약, 정확한 모델 PoC 대응과 요청 전용 제한 관찰을 추가합니다.
  소스 전용 A/B manifest·생성 계획·guest 소스·arm64 이미지 입력 선언을 비활성 파일·가짜
  stream/kernel/도구로 검사합니다. 이미지는 미빌드이며 Engine·대상·live staging/조작 흐름·원본
  쓰기 수용은 아닙니다. [#210](https://github.com/casing1/authzest/issues/210)

- 외부 FastAPI 한 파일을 위한 `repo-suggest --http-poc`: 별도 schema 2.0 요청, 제한된 GET PoC
  데이터·수정 소스 검증, 한 파일 diff와 전용 Codex 진입점을 추가합니다. 새 공유·재캡처·단일 시도
  제한과 기존 v1.0 기본 동작을 유지합니다. 오프라인·가짜 peer 검사는 실제 제공자 수용, A/B 실행,
  GUI 가져오기나 원본 최종 수정 완료가 아닙니다. [#210](https://github.com/casing1/authzest/issues/210)

- 외부 런타임 기반: 현재 복사본 checkpoint, 별도 봉인한 T/A 선택 입력, 명시적 guest 진입점/client
  fixture와 제한된 GET 관찰을 구현합니다. 미실행 생성 계획·소스/recipe pin과 비활성 파일·가짜 peer
  검사를 추가하며 이미지 시작·프로젝트 실행·CLI/GUI 실행 활성화·원본 수정은 하지 않습니다.
  [#208](https://github.com/casing1/authzest/issues/208)

- 순수 외부 테스트 인터페이스 요청 `1.1`, 호스트 전용 독립 사례, 선언한 산출물 식별자 결합과 제공 frame
  비교를 추가합니다. v1.0 기본 동작은 유지하며 관찰자에는 요청만 투영하고 잘못된 입력에서도 모든 계획
  사례를 보존합니다. 모든 비교 결과는 미검증이며 모델·전송·대상/guest 실행·파일 조작 흐름 연결·쓰기 권한은
  추가하지 않습니다. [#206](https://github.com/casing1/authzest/issues/206)

- 외부 비공개 파일 세션 Python API: 최초 원본 descriptor·식별자 유지, 현재 단일 사용 복사·diff·적용·복구
  계획 검토, 새 비공개 선택 소스 트리 생성과 부분 쓰기·복구 필요 상태 보존을 구현합니다. 정확한 journal
  자체 commit 검사와 최종 만료 확인으로 편집·오래된 입력·재사용을 거부합니다. 검증은 직접 관리하는 비활성
  파일·주입 실패 기반이며 외부 CLI/GUI 조작 흐름·런타임·원본 프로젝트 쓰기·실제 수용은 포함하지 않습니다.
  [#204](https://github.com/casing1/authzest/issues/204)

- 순수 외부 `RepositoryCopyPlan` API: 현재 검증한 요청·응답 식별자를 선택 소스 바이트 해시,
  정확한 diff 식별자와 제한된 비공개 배치에 결합합니다. 파일 읽기·생성, 결정 발급, 코드 실행 없이
  경로 충돌과 메타데이터 변조를 거부합니다. 영한 [파일 흐름 설계](development/REPOSITORY_FILE_WORKFLOW.md)는
  외부 실행·비공개 적용/복구·원본 최종 수정·GUI/실제 수용을 이후 조건으로 유지합니다.
  [#202](https://github.com/casing1/authzest/issues/202)

- 외부 프로젝트 제안 CLI `repo-suggest`: 명시한 Python 수정 대상 하나·정책 문서·Python 문맥
  최대 4개를 캡처하고 그 바이트에서 정적 근거를 만듭니다. 전체 요청 미리보기와 새 만료형 공유
  결정을 요구합니다. 별도 Codex 요청·adapter 진입점으로 미실행 테스트·소스·정확한 diff를 반환합니다.
  외부 복사본 적용·런타임 검증·GUI 연결은 이번 단계에 포함하지 않습니다. 검증은 오프라인·모의·
  신뢰한 가짜 peer 기반이며 새 실제 모델 실행이 아닙니다.
  [#200](https://github.com/casing1/authzest/issues/200)
- 읽기 쉬운 제안 출력·단일 JSON 모드와 외부 프로젝트 영한 사용 안내를 추가했습니다.
  외부 프로젝트 지원 완성과 새 후보 검토까지 정식 발행을 보류합니다.

### 2026-11-23 노트 이후 수정

- 기존 취소 회귀 검사의 신뢰한 자식 PID 기록을 완료한 뒤 원자적으로 공개합니다. 파일 생성만
  기다리면 PID 기록 전에 작성 프로세스를 종료해 CI가 간헐적으로 빈 파일을 읽었습니다.
  프로세스 그룹·후손 종료와 정리 확인 조건은 유지합니다.

- Typer 최소 지원을 0.27.3으로 올리고 cold-start CI에서 해당 버전의 CLI 도움말을 검사합니다.
  이전에 허용한 Typer 0.9.0 설치본은 CLI의 union 타입 표기를 처리하지 못해 명령 처리 전에 실패했습니다.
  패키지 바이트 검사만으로는 이 문제를 발견하지 못했습니다.

### 최종 소스 수정

- 완료·실패 상태를 수용하면 GUI의 반복 세션 조회를 중단합니다. 새 활성 실행이나 복구 가능한 연결
  오류에는 갱신을 재개하고 결과/다운로드를 유지하며 불명확한 시작 결과는 변경 요청을 다시 보내지
  않고 재동기화합니다. [PR #192](https://github.com/casing1/authzest/pull/192)
- 유한한 릴리스 검증 제한을 45분으로 조정하고 잠금 파일 기반 의존성 설치 뒤 기존 프런트엔드
  테스트를 포함합니다. 태그·권한·산출물·발행 조건은 유지합니다.
  [PR #194](https://github.com/casing1/authzest/pull/194)

이하 항목은 이전 구현 단계를 보존하며 버전·수용에 관한 설명은 해당 단계에 속합니다. 과거 설치형
관찰은 당시 기록한 소스 리비전에 해당하며 이후 후보의 실제 통합 실행을 입증하지 않습니다. 최종
수용과 발행은 [릴리스 체크리스트](https://github.com/casing1/authzest/issues/150)에서 추적합니다.

### 추가

- 소스 `codex-generate --model EXPLICIT_MODEL`에 명시적
  `--file-workflow --runtime-profile PATH`를 연결합니다. 공유 전 새 로컬 profile 검토, 개별
  복사/before/diff/적용/after/복구 계획, 직접 phase 결과 결합과 읽기 쉬운/단일 JSON 결과를 제공합니다.
  기본 생성 전용·비공개 복사 범위·실패/복구 보존을 유지합니다. 현재 recipe/lock profile 검사와 필수
  pre-import guest 커널 제어 거부를 추가하여 모든 guest 자산/recipe 6개 pin이 바뀌고 현재 재빌드 이미지가
  필요합니다. 오프라인/mock/신뢰 회귀 테스트 범위이며 새 실제 AI/Docker/생성 실행이나 설치형 수용이
  아닙니다. #152/#150은 열어 두고 공개 alpha.4·패키지/리포트 버전은 유지합니다.

- 기존 고정 소유 가짜 프로세스 peer에 `BatchCoordinator`를 연결하는 테스트 전용 통합을 추가합니다.
  예약/송신/ack 순서·합성 원래 예산 만료·실패/취소·정리 거부·예정 분모 보존을 검사하고 phase
  finish 전에 pipe 닫힘과 자식 회수를 요구합니다. 합성 `Clock` 값과 fixture watchdog은 운영 시간
  강제가 아닙니다. 운영 script/recipe/schema/fixture/고정 버전/데이터/과거 자료 변경·새 CLI/제공자
  launcher·실제 AI/계정/모델/네트워크/정책 worker 호출·채점·trial 수용·실제 동결은 없습니다.
  제품 `0.1.0a4` / 리포트 `1.2`·#84 미완료 체크 7개를 유지하며 위험 수용·릴리스도 없습니다.

- 기존 recipe·JSONL/preflight/session/turn validator를 변경하지 않고 확장한 dispatch ledger와 조합하는
  순수 `SlotCoordinator`·`BatchCoordinator` 상태 계층을 추가합니다. 새 `Batch.fail`은 관찰한 첫 slot
  실패를 정리 전까지 즉시 고정하여 늦은 timeout이 원인을 덮지 못하게 하고 정리·2차 clock 실패는
  별도로 유지합니다. 제공된 바이트/EOF/종료/정리로
  discovery·generation 순서를 연결하고 `turn/start`에서만 모델 송신을 표시하며 정확한 RPC ack·
  원래 시계/예산·실패/skipped 전체 분모를 유지합니다. POSIX에서 고정 소유 가짜 자식만 테스트하고
  기존 Windows CI 설정에는 이식 가능한 순수 테스트 2개를 포함하며 CI 통과 기록은 아닙니다.
  Launcher/I/O/실제 timer/제공자 신원 인증·실제 평가/준비/trial 수용/동결은 추가하지 않습니다.
  제품/고정 버전/데이터/v1/수학/과거 자료/버전·#84 미완료 체크 7개는 그대로이며 실제 Codex/계정/
  모델/정책 worker/네트워크 호출·위험 수용·릴리스는 없습니다.

- 제한된 detached 후보/선언 경계·좁은 session/계정/목록/thread/settings 검사·서로 연결된 합성
  final-answer 순서와 기존 invocation decoder를 사용하는 순수 선택 응답 의미 helper를 추가합니다.
  미지원 변형은 프로토콜 무효나 전체 recipe 검증 완료의 주장이 아닙니다. 기존 Windows CI 설정에
  순수 테스트 파일 3개를 포함하며 CI 통과 기록은 아닙니다. 제공자/프로세스/I/O/coordinator/CLI/
  Batch 연결·실제 평가·신원 인증/새로움/사용 권한/준비 완료·수용한 trial은 추가하지 않습니다.
  제품/고정 버전/recipe/codec/preflight/데이터/v1/수학/과거 자료/버전·#84 미완료 체크 7개는 그대로며
  실제 동결은 false이고 실제 호출·위험 수용·릴리스는 없습니다.

- `scripts/evaluation_jsonl.py`에 공유 입력/notification 예산을 제한하고 닫힌 envelope/연결을
  검사하는 순수 점진적 JSONL framer·직렬 RPC inbox를 추가합니다. 허용 notification의 payload
  의미는 아직 검증하지 않습니다. 소유한 고정 Python 가짜 서버만 stdio로 사용하는 종료/timeout/
  정리 테스트를 추가하며 제공자 launcher·운영 transport·OS sandbox·평가 슬롯 예산 강제가 아닙니다.
  기존 Windows CI 명령에는 순수 테스트 파일만 포함하며 POSIX 프로세스 테스트나 CI 통과 기록은
  추가하지 않습니다.
  CLI/로그 import·Batch/preflight 연결·실제 계정/모델/서버/정책 worker·채점·런타임 근거는
  추가하지 않습니다. 다음은 설정/목록/thread/turn 의미 검증과 coordinator 생명주기입니다.
  제품/고정 버전/recipe/codec/v1/수학/과거 자료/버전·#84 미완료 체크 7개는 그대로이며 실제/
  준비/승인/동결 flag는 false이고 위험 수용·릴리스도 없습니다.

- `scripts/evaluation_preflight.py`에 제한된 JSON 입력·정확한 소유 recipe 값·닫힌 지원 경로·명시적
  제한 MCP map·식별정보 없는 개수를 사용하는 순수 오프라인 설정 검사와 discovery/generation 비교를
  추가합니다. 알 수 없는 추가 값은 미지원이지 프로토콜 무효 판정이 아니며 opaque origins/MCP 내용은
  전체 스키마·런타임 출처를 입증하지 않습니다. CLI·실행/RPC/계정/모델/timer/worker 접근·로그 import·
  Batch 연결을 추가하지 않고 기존 recipe descriptor도 변경하지 않습니다. 시작 동작/소스 검토는
  제공된 설정 검사와 구분하며 별도 가짜 JSONL/파서/생명주기 작업에서도 이 경계를 명시해야 합니다.
  제품/고정 버전/v1/수학/과거 자료·실제 동결 false·#84 미완료 체크 7개는 그대로이며 실제 AI/worker
  호출·위험 수용·준비 완료 승인·릴리스는 없습니다.

- 순수 오프라인 `evaluation_dispatch_recipe` descriptor/프레임 후보와 새 미리보기·revision ticket·
  명시적 reserve/send/ack/finish 전이·실패/skipped 분모를 보존하는 `evaluation_dispatch` 직렬
  시뮬레이션 ledger를 추가합니다. 호출자가 제공한 정수 나노초 시계로 확인 TTL 300초·고정 dispatch
  시간창·원래 preview 기준점·초기화하지 않는 슬롯 예산을 검증하며 합성 결정/정리는 런타임 근거나
  인증된 승인이 아닙니다. 직접 관리하는 생성 스키마 projection 대조로 `remoteControl/status/read`
  params를 `{}`에서 `null`로 정정하고 `initialized`에는 params를 두지 않습니다. 전체 프로토콜/
  제공자 호환성의 증거는 아닙니다. 계정/RPC/프로세스/timer/취소/정리 강제·영속적 프로세스 간
  승인 경계·채점·실제 동결은 추가하지 않습니다. 다음은 유효 설정/discovery 의미 검토, 이후 별도
  가짜 프로세스 transport 작업입니다. 제품/고정 버전/v1/수학/과거 자료·#84 미완료 체크 7개는
  그대로이며 실제 AI/worker 호출·위험 수용·릴리스는 없습니다.

- [평가 전용 transport recipe와 전체 batch 결정](development/EVALUATION_TRANSPORT_DESIGN.md)을
  명세합니다. 로컬에서 생성한 `0.153.0` 일반/`--experimental` 프로토콜 스키마는 서버/계정/모델
  RPC 없이 필드 구문만 검토하며 런타임 설정·도구 격리·중첩 `outputSchema`·제공자 호환성은
  미확인입니다. 확인 TTL 300초·제한된 batch dispatch 시간창·순차 슬롯·첫 nonvalid에서 중단·
  재시도/재개/연장 없음을 제안합니다. 실행 가능한 transport/결정 상태/API는 여전히 미구현이며
  다음은 순수 오프라인 batch 결정/상태 테스트, 이후 별도 가짜 프로세스 transport 테스트입니다.
  기존 codec/고정 버전/제품/v1/수학/과거 자료·실제 동결 false·#84 미완료 체크 7개는 그대로이며
  실제 AI/worker 호출·위험 수용·릴리스는 없습니다. 설계 전달은 실제 실행 승인·벤치마크 동결이 아닙니다.

- `scripts/evaluation_invocation.py`에 직접 관리하는 순수 오프라인 invocation codec을 구현합니다.
  모델-visible `0.2` 후보 미리보기·엄격한 외부 응답과 기존 내부 `0.1` 답 검증·제공자 capture 없는
  합성 dry-run만 제공합니다. 원래/최종 메시지 해시·스키마 해시를 구분하고 제한된 UTF-8 응답 원문은
  반환값 메모리에 보존하며 로그 import나 canonical 내부 JSON을 원문으로 표시하지 않습니다.
  Schema shaping은 부분집합이며 strict decoder가 검증의 기준이고 고정 App Server 지원도 미확인입니다.
  Echo/이전 답 재포장으로 제공자 응답 새로움을 입증하지 않으며 출처는 호출자 제공/미확인·런타임
  관찰은 false입니다. 원래 transport 제안은 역사로 보존하고 상단에 현재 codec 단계를 덧붙입니다.
  다음은 버전별 transport recipe/batch 만료 검토·이후 가짜 프로세스 테스트입니다. 실제 transport·
  계정/네트워크/프로세스/정답 접근·채점·실제 동결·위험 수용·릴리스는 추가하지 않습니다. 기존 `0.1`
  모듈/제품 adapter/고정 `0.153.0`·v1/수학/과거 자료·제품 `0.1.0a4` / 리포트 스키마 `1.2`·#84
  미완료 체크 7개는 그대로이며 검증/전달 결과는 별도입니다.

- 영한 [평가 제공자 capture 경계 설계](development/EVALUATION_TRANSPORT_DESIGN.md)를 제안합니다.
  모델에 보이는 invocation/요청·응답 `0.2` 후보가 기존 내부 `0.1` 답을 감싸며 직접 런타임 capture·
  격리·실패 처리는 제안이지 구현된 transport가 아닙니다. Nonce echo는 신원 인증/제공자 응답 새로움이
  아니고 설계 CI/병합도 제안 전달이지 실행 승인·벤치마크 동결이 아닙니다. 다음은 순수 오프라인 codec,
  이후 별도 transport/가짜 프로세스 lifecycle 테스트입니다. 제품 adapter/고정 `0.153.0`·v1/수학/과거
  자료·제품 `0.1.0a4` / 리포트 스키마 `1.2`·실제 동결 false·#84 미완료 체크 7개는 그대로이며 실제
  호출·위험 수용·릴리스를 추가하지 않습니다.

- `scripts/evaluation_collection.py`에 필수 dry-run/planner 설정·새 로컬 namespace·엄격한 예상
  슬롯/내부 `0.1` 연결을 사용하는 합성 호스트 receipt batch 검증을 추가합니다. Missing/invalid/보고된
  실패를 보존하고 내용이 같은 invocation 중복도 거부하며 unmatched 라우팅을 분모 변경 없이 별도
  보고합니다. Receipt/batch 바이트·제출 수를 제한합니다. 이전 receipt 전체는 거부하지만 이전 내부
  JSON을 다시 감싸면 통과할 수 있으므로 호출자 제공 출처는 미확인·제공자 응답 새로움은 false입니다.
  영속적 일회용 강제나 신원 인증/동의가 아닙니다. 제공자 capture/모델 확인·실제 수집·정답 채점·
  receipt/log 파일 import·실제 동결·실행·위험 수용·릴리스를 추가하지 않습니다. 기존 payload/응답 계약·v1/수학/과거
  자료/제품 버전과 #84 미완료 체크 항목 7개는 그대로이며 검증·정상 전달은 별도입니다.

- 소스 checkout 전용 `scripts/evaluation_trial_plan.py`로 명시적 모델/effort/반복/timeout 후보와
  내용 해시·바이트 길이가 있는 두 모드 canonical 애플리케이션 메시지를 준비합니다. 설정 네 개가 모두
  필수이며 label 구문만 확인하고 모델 목록/계정은 조회하지 않습니다. 사례 7개/AI 모드 2개에서 반복
  1/2/3회는 슬롯 14/28/42개를 계획할 뿐 실제 호출하지 않습니다. 결정적 순서는 무작위/완전한 순서
  균형이 아니며 명목 timeout 합계도 실제 시간/사용량 상한이 아닙니다. ID는 메타데이터이지 동의나
  스키마 `0.1`의 설정/반복별 새로움 증명이 아닙니다. Transport/수집·새 context/도구 제한 강제·실제
  wire/context 검증·실제 설정/프롬프트/반복 동결·공유/실행·독립 평가·모델 결과를 추가하지 않습니다.
  기존 payload/계약·v1/수학/과거 자료/제품 버전·위험/릴리스 결정·#84 미완료 체크 항목 7개는 그대로이며
  검증·정상 전달 결과는 별도입니다.

- 고정한 직접 관리 평가 작업 7개용 소스 전용 등록 정적 답 adapter를 추가합니다. 작업 전용 digest
  registry에는 예상 정답이 아닌 명시적 선언 query를 저장하고 기존 메모리 내 파서 관찰에서 소스 개수/
  직접 `Security` scope를 계산합니다. Coverage/진단/조합의 불확실성·미등록 작업·모든 정책/런타임
  질문에는 유보합니다. 상속 scope/provider 그래프는 제외하고 deferred factory를 포함한 서로 다른
  소스 선언을 런타임 주장과 구분합니다. `python -m scripts.evaluation_comparison --static-only`와
  `--static-only --json`을 추가하며 모든 응답을 만든 뒤 참고 정답을 읽습니다. 기본 명령은 계속 계획을
  준비하고 두 AI 입력과 합성 전용 dry-run 동작은 유지합니다. Static-only와 dry-run/fault 삽입은
  결합하지 않습니다. 공개 v1 작업/
  정답에 노출된 개발 매핑이므로 독립/블라인드/미노출 holdout이 아니며 정답 읽기 전 응답 구성도
  이 한계를 없애지 않습니다. 이 항목은 측정 결과를 기록하지 않으며 모델 품질·실제 비교·독립 검토
  증명·실제 동결·AI/worker 실행·패치·위험 수용·릴리스·#84 기준
  완료를 주장하지 않습니다. v1/원본 정답/수학/과거 기록/제품 소스/스키마/버전은 그대로이며 검증/전달
  결과는 별도입니다.

- 오프라인 평가 응답 계약(`scripts/evaluation_response.py`, 스키마 `0.1`)과
  `python -m scripts.evaluation_comparison`의 짝지은 비교 계획을 추가합니다. 엄격한 사례 전체 JSON
  응답을 작업 전용 task ID·모드/payload 파생 request ID에 연결하고 canonical 빈 CSV와 null,
  누락/무효 실패 종류를 구분합니다. 소스/정책/질문/답 형식/개발 초안 지시를 공유하며 근거 보조에만
  partial 메모리 내 단일 모듈 선언 근거를 추가하고 평가자 정답/메타데이터는 제공자 payload에서
  제외합니다. 평가자 계획 자체도 제공자 입력이 아닙니다. `--dry-run`은 참고 정답을 읽기 전에 세
  모드의 합성 null 응답을 모두 구성하며 선택적 누락/무효 fault는 모드마다 사례 하나에 적용하고
  분모를 버리거나 무효 unknown에 점수를 주지 않습니다. 해당
  [PR #137](https://github.com/casing1/authzest/pull/137) 단계에서는 실제 정적 답 adapter·모델 품질 결과·실제
  설정/반복 동결·독립 검토 증명·제공자 호출·소스 실행을 추가하지 않았습니다. v1/원본 정답/수학/과거
  기록/제품 스키마/버전과 #84 체크 항목 7개는 그대로이며 위험 수용·릴리스도 없습니다. 검증·정상
  PR 전달 결과는 별도입니다.

- 11월 6일 현재 정확한 정답 값 21개에 대한 사용자의 직접 확정을 기록하고
  `tests/fixtures/evaluation_reference/v1/`에 작업/정답 원본 복사본과 별도 고정 결정 manifest를
  추가합니다. Assistant 작성·제안 당시 검토 대기 메타데이터는 보존하며 현재 정답 값 수용을 별도로
  기록합니다. 신원 인증·서명/사람 작성·모든 인용 확인·독립 검토가 아니며
  `independent_review_attested`는 false를 유지합니다. 소스/질문/분할/정답 값/수학을 고정하고
  변경에는 새로 검토한 v2를 요구합니다. 소스 전용 `python -m scripts.evaluate_reference` 사전
  검사와 정답 로드 전 작업 전용 all-unknown 합성 응답을 구성하는 `--control`을 추가합니다.
  정적 baseline/모델 결과나 실제 벤치마크 전체 동결이 아니며 프롬프트/모델/설정/반복 예산은 미고정,
  `live_benchmark_ready`는 false입니다. 실제 AI/소스/worker/워크플로 실행·릴리스·위험 수용·
  #84 체크 항목 완료는 추가하지 않으며 검증/전달 결과는 별도입니다.

- 소스 checkout 전용 `scripts/evaluation_metrics.py`에 후보와 독립적인 순수 측정 수학을 추가합니다.
  정확한 canonical 답·사례 전체 무효 처리와 분모 보존·개수로 가중한 종류/분할 요약·미측정 null
  필드를 사용합니다. `python -m pytest tests/test_evaluation_metrics.py`의 단위 테스트는 무관한
  합성 데이터로 한정합니다. 영한 문서에서 앞선 유보를 명확히 합니다. 해당 시점 실제 후보 연동/채점·
  동결·비교 하니스는 개별 정답 검토 대기였으며 독립 수학은 정답을 승인하거나 실제 7사례·21질문
  후보를 사용하지 않았습니다. 데이터/연결 값·과거 자료·제품 명령/스키마·제공자/실행기 연동·실제 비교·측정한 모델 결과·
  릴리스·#84 수용 항목 완료는 추가하지 않습니다. 검증·정상 전달 결과는 별도입니다.

- 유지관리자 요청에 따라 평가 동결 전에 공개 의도 대조 항목을 추가하고 이 초안에서는 평가 예약용으로
  배치합니다. 기존 시나리오
  6개/정답 제안 18개의 내용과 각 분할을 그대로 보존하며 수정 후보는 시나리오 7개·assistant 작성
  정답 21개, 개발용 3개·예약용 4개입니다. 정책 제안은 restricted 4개·mixed 2개·public 1개로
  균형 잡힌 분포가 아닙니다. 영한 검토 상태·측정 분모를 갱신합니다. 해당 시점 정답 21개 모두 개별
  검토 대기였으며 앞선 긍정적인 반응은 기존 18개나 새 3개 정답의 승인이 아니었습니다. 해당 대조 항목 추가
  단계에서는 동결·채점기/비교 하니스 구현·측정 결과·실제 호출·릴리스·#84 완료를 추가하지 않았습니다.

- [PR #133](https://github.com/casing1/authzest/pull/133)에서 처음 준비한
  [#84](https://github.com/casing1/authzest/issues/84)의 소스 checkout 전용 평가 초안으로 새 소유 소스
  데이터 시나리오 6개·assistant 작성 정답 제안 18개를 준비합니다. 모두 정확한 maintainer 검토 대기이며
  동결하지 않았습니다. 읽기 상한이 있는 비변경 사전 검사·사람/JSON 검토 자료를 추가하고 정답과
  분리한 작업 전용 입력의 canonical 식별자에 각 초안을 연결합니다. 세 모드 비교·고정 분모와
  선언/의도/unknown·인용·워크플로 지표 구분을 영한 문서로 정합니다. 과거 평가 바이트·승인은
  보존합니다. 벤치마크 결과·새 scorer/실제 adapter·제품 AI/worker 호출·정답 승인·릴리스·#84 조건
  완료를 추가하지 않습니다.

### 수정

- 네이티브 패키징 도구가 실행 파일과 체크섬을 쓰기 전에 요청한 버전을 설치된 패키지 버전과
  대조합니다. 릴리스 이름의 버전이 다르면 패키징을 중단합니다.

- 엄격한 lo-only guest guard를 유지하고 관리하는 정확한 이름/type/flag, non-loopback 관리상/
  operstate DOWN·iflink0·양수이며 서로 다른 index를 요구하는 닫힌 기본 tunnel fallback 경로를 추가합니다.
  고정 proc/sysfs의 제한된 전후 사실이 같아야 하며 미확인·활성·변경·잘못된 관찰은 target import 전
  종료 78로 거부합니다. socket/netlink·NET_ADMIN·sysctl·network template 변경은 없습니다. 주장은
  진입 시 활성 non-loopback interface가 관찰되지 않음뿐이며 주소/route 부재·실제 외부 연결성 측정·
  격리 증명이 아닙니다. 공통 자산/recipe6개 pin이 바뀌어 현재 재빌드/검토 T/A/B 이미지와 설치형 수용이
  필요합니다. 기본 생성·고정 의존성·버전·공개 릴리스는 유지합니다.

- [#130](https://github.com/casing1/authzest/issues/130)의 오프라인 가짜 Codex 서버가 append 중인
  로그를 polling 독자에게 노출하지 않고 완성된 JSONL 이벤트 로그 스냅샷을 원자적으로 공개합니다.
  부모 독자와 후속 가짜 서버 세대에서 엄격한 UTF-8·줄바꿈 framing·완성된 JSON 기록 검증을
  공유합니다. 취소·단계 진단·자식 정리 assertion을 유지하고 결정적 공개 시점·실패·잘못된 기록
  회귀 사례를 추가합니다. 순차적 단일 작성자에 대한 테스트 전용 계약이며 원자적 가시성만 제공하고
  fsync 내구성·다중 작성자 조정·sandbox를 보장하지 않습니다. 운영 Codex 파서·제품 런타임·
  패키지/스키마 버전·공개 alpha.4 태그/산출물은 바꾸지 않고 과거 태그 실패를 소급 수정하거나
  새 실제 AI 수용을 입증하지 않습니다. 새 결정적 로그 테스트 25개를 모두 통과했으며 transport/전체
  회귀 검사와 정상 PR/CI 전달 결과는 #130에 별도로 기록합니다.

### 변경

- alpha.4의 태그·패키지/스키마 버전·산출물을 바꾸지 않는 발행 후 문서 후속 작업으로 검증한
  발행을 기록합니다. README 네 언어·영한 릴리스 기록/index·현재 개발/모델 우선순위를 맞추고
  과거 관찰·소스 전용 실제 파일 한계를 보존합니다. 11월 10–11일 RC·12–13일 정식판 예상 일정은
  당시의 계획에 해당합니다. [현재 릴리스 안내](releases/RELEASING.md)에서 남은 검사를 추적합니다.
  #89 결정은 alpha.4에 적용됩니다. 공개 릴리스 바이트를 바꾸지 않는
  정상 문서 전달은 #83에서 추적합니다.

## [0.1.0-alpha.4] - 2026-11-05

[v0.1.0-alpha.4](https://github.com/casing1/authzest/releases/tag/v0.1.0-alpha.4)를 2026-11-05
03:02:07 UTC에 `090002d64d1ec5072c4e2ddf403a0e73e35d61ce`에서 발행했습니다. 패키지는
`0.1.0a4`, 스캔 스키마는 기존 `1.2`이며 불변 태그의 11월 2일은 발행일이 아닌 패키지 준비일입니다.
[태그 실행 41957416243](https://github.com/casing1/authzest/actions/runs/41957416243)의 attempt 2가
job 8개·Python 4,924개·Node 71개를 통과했습니다. attempt 1은 4,923개 통과·fake-server JSONL
race 1개 실패였고 [#130](https://github.com/casing1/authzest/issues/130)에서 별도로 추적하며 같은 태그
재실행으로 수정된 것은 아닙니다. 공개 파일 6개는 체크섬·태그 산출물과 일치했고 공개 macOS 파일의
스캔/미리보기 13개·고정 런타임 1개도 통과했습니다.
[정확한 기록과 한계](releases/RELEASING.md#alpha4-발행과-공개-파일-검증-2026-11-05-kst)를 참고하세요.
이 릴리스 검사에는 실제 모델 호출·임의 대상 실행·사용자 소스 패치가 없었습니다. 패키징 근거와
`c868152`의 과거 실제 수용·독립적인 #84/#85 평가/과목 근거는 구별합니다. #89는 alpha.4 한정
잔여 도구 판단 아래 OPEN을 유지합니다.

아래 항목은 각 개발 체크포인트의 범위와 당시 상태를 보존합니다. 앞선 미완료 이슈·미출시 단계
설명은 당시 상황이며 새 실행이나 최종 릴리스 상태를 뜻하지 않습니다.

### 변경

- 11월 5일 관리자가 명시적 경고를 조건으로 다가오는 alpha.4의 #89 개발용 포맷터 가용성 잔여
  위험만 수용한 결정을 기록하고 README 네 언어·영한 기여/포맷 안내에 경고를 추가합니다.
  보호 명령의 가정·직접 CLI/에디터/API 공백을 유지하고 #89 OPEN·`needs_review` / medium을
  바꾸지 않으며 수정 완료나 사용자 귀책으로 표시하지 않습니다. 업스트림 배포 바이트 수정·새 노출/
  영향/보호 우회·관련 도구 변경·다음 릴리스 때 재판단합니다. 정상 병합 뒤 판단 기준
  `7509a6a821947b516f543222d7cd620ab2ad8e83`와 non-Markdown 바이트를 대조하고 #83에 정확한
  경고 후보를 연결합니다. 향후 포괄 면제·의존성/코드 변경·새 제품 AI/worker·태그/발행이 아니며
  다른 릴리스 조건은 별도로 유지합니다.

- 11월 5일 정확한 후보 `b5f3eb8`의 비배포 사전 검사를 기록합니다.
  [Native preview](https://github.com/casing1/authzest/actions/runs/41946366368) attempt 1의 7/7 job을
  통과했고 Linux x64/macOS arm64/Windows x64 각각 바이너리 26개·패키징 13개·새 다운로드 13개의
  오프라인 scan/preview 검사와 세 다운로드 실행 파일 manifest의 체크섬 대조를 통과했습니다.
  host 한 대의 임시 새 소스 설치·실제 alpha.3 → alpha.4 교체도 각각 설치 CLI 13/13을 통과하고
  noneditable provenance·전체 패키지 바이트를 대조했습니다. 범위가 다른 과거 기록을 보존하며
  이번 관찰을 문서 병합이나 최종 릴리스 커밋으로 옮기지 않습니다. README 네 언어·영한 릴리스
  계획·핵심 완료 index 상태를 갱신합니다. 조건부 11월 4일은 발행 없이 지났고 #83/#89·최종
  release/runtime·다른 사용자 경로·공개 파일 조건은 유지합니다. 제품 AI/정책 worker 호출·위험 수용·
  패키지/스키마 변경·태그·릴리스는 추가하지 않습니다.

### 릴리스 범위

- CLI는 기본으로 읽기 쉬운 결과를 출력하고 스크립트는 명시적으로 `--json`을 선택하며 대화형
  미리보기를 분리합니다.
- 오프라인 제안/선언 미리보기와 제한된 Codex 소유 정책 추천/파일 흐름을 제공합니다.
  수용한 핵심은 등록 합성 정책 한 쌍·검토된 사례 8개·Codex의 등록 템플릿 선택·POSIX non-frozen
  소스 설치입니다. 일반 FastAPI 저장소의 새 PoC나 임의 수정 소스를 생성하지 않으며 native
  실행파일과 Windows에서는 활성 소유 파일 실행을 지원하지 않습니다.
- PR #123과 2026-11-02 KST의 #82→#81→#35 순차 완료로 제한된 핵심 전달을 마쳤습니다.
  독립 평가·과목 시연 근거·배포 수용은 별도 작업입니다.
- PR #125는 새 제공자/정책 실행·의존성 변경·위험 수용·태그·릴리스 없이 미사용 패키지 버전과
  README 네 언어를 준비했습니다. 이후 아래 minimatch 정비는 후보의 의존성 그래프를 바꾸며
  기존 승인/거절 경계는 유지합니다.

아래 항목은 alpha.3 이후 각 개발 체크포인트의 범위와 당시 상태를 보존합니다. 패키지 버전이
그대로라는 설명·미완료 이슈·미출시 단계는 현재 후보가 아닌 당시 상태를 뜻합니다. 과거 관찰을
이 후보에서 다시 실행한 것으로 해석하지 않습니다.

### 추가

- PR #123의 검토된 전달과 #82→#81→#35 순차 완료 이후의
  [alpha.4 준비 상태](releases/RELEASING.md)를 정리합니다. 수용한 POSIX 소스 CLI 핵심 근거를
  portable 스캔/미리보기·최종 버전 후보·사용자 설치/업데이트·발행 조건과 구분합니다.
  날짜를 명시한 [#89 도구 정적 판단](development/FORMATTING.md#현재-정적-재확인-2026-11-02-kst)을
  갱신하며 검사한 공식 Prettier 3.9.10의 선택한 경로에도 brace-expansion 5.0.6이 남아 있습니다.
  `needs_review` / 신뢰도 medium과 정확한 후보 판단 조건을 유지합니다. 의존성·런타임·패키지/스키마
  버전·릴리스 산출물·위험 수용은 변경하지 않습니다.
- 2026-11-02 KST에 기존 설치형 재현 안내·영한 한계와 별도 오프라인 실패/거절/사용자 편집/복구/
  no-change 근거에 대한 [관리자의 제한 범위 수용](guides/OWNER_FILE_ACCEPTANCE.md#제한-범위-관리자-수용-2026-11-02-kst)을
  기록합니다. README 네 언어·목차·로드맵·#82/#81/#35 기준을 맞추되 새 실제 실행이나 이슈 종료를
  주장하지 않습니다. 수용한 핵심은 등록 합성 쌍/사례 8개·Codex 템플릿 선택·POSIX 소스 CLI이며
  일반 FastAPI PoC 생성·모델 작성 수정 소스는 미구현입니다. 최종 상태 문서 검사·별도 승인한 리뷰·
  정상 병합 후 순차 이슈 완료를 진행합니다. 독립적인 #83/#84/#85/#89·공개 alpha.3·패키지/스키마
  버전·런타임 권한은 그대로입니다.
- macOS/Python 3.12.7의 소스 `c868152`에서 별도 승인한
  [설치형 소유 파일 CLI 정상 경로](guides/OWNER_FILE_ACCEPTANCE.md#설치형-정상-경로-관찰-2026-10-30-kst)
  한 건을 기록합니다. 현재 등록 추천·비공개 복사본 하나·캡처 before 검사(6/8)·정확한 diff/적용·
  실제 적용 after 검사(8/8) 후 before / generation 3 복구를 검증했습니다. 원본 JSON 전체·stderr·
  파일/기록 연결은 비공개로 확인했고 원본 checkout은 바뀌지 않았습니다. 이전 준비/수집 공백은
  과거 기록으로 유지합니다. 실제 고장 주입·일반 저장소 수정·native/업그레이드 수용이나
  #82/#81/#35 종료가 아니며 공개 alpha.3·패키지/스키마 버전·#83/#89 조건은 그대로입니다.
- 선택형 [`codex-owner-repair --file-workflow` 소스 CLI](guides/OWNER_FILE_WORKFLOW.md)를 추가해
  현재 검증한 추천과 기존 소유 복사본 세션을 연결합니다. 추천 전용 기본 동작, 공유/복사본/다섯 단계의
  별도 결정, 원래 300초 만료·1회 시도 경계를 유지하며 부분 효과·실패·사용자 편집·복구 상태를 보존합니다.
  읽기 쉬운 사례 8개 요약과 단일 stdout JSON 결과를 제공하며 전체 대화형 미리보기는 stderr로 보냅니다.
  임시 파일·가짜 adapter·scripted worker 검사는 오프라인이며 새 제공자/worker 관찰이나 운영 패치
  수용이 아닙니다. #82/#81/#35와 릴리스 조건은 열려 있고 공개 alpha.3는 그대로입니다.
- 2026-10-29 KST의 main `fb90c46`에서 각각 범위를 정해 승인받은
  [소유 파일 소스 API 인수 검증](reference/OWNER_POLICY_FILE_REPAIR.md#file-workflow-acceptance-2026-10-29-kst)을 기록합니다.
  복사본의 캡처 before 검사, 정확한 diff 수락, 적용, 캡처 after 검사와 복구를 수행했습니다.
  Before는 예상값 6/8개가 일치하고 `non-owner`·`exact-owner-no-normalization`의 의도한 과도 허용
  2개를 관찰했으며 after는 8/8개가 일치했습니다. 두 검사는 종료 `0`, 정리와 파일/증거 상태가
  확인됐고 보존한 최종 기록은 `restored-before`, generation `3`입니다. 새 AI 호출 없이 이전
  추천을 재검증했습니다. macOS/Python `3.12.7`의 POSIX non-frozen 소스 API 인수 검증이며
  HTTP 인가·설치 CLI·native 바이너리 검증이 아닙니다. README 네 언어와 다음 #82 설치 CLI 통합
  작업을 맞추며 더 넓은 #81/#35, #89와 릴리스 조건은 미완료로 유지합니다. 공개 alpha.3·패키지 버전·
  리포트 스키마는 그대로이며 새 릴리스나 과거 추천 전용·내장 대조군 관찰의 수정을 기록하지 않습니다.
- 승인된 설계에 따라 미출시 소스 전용 소유 파일 수정 Python API를 구현합니다. 명시적 비공개
  복사본 생성, 만료·1회 시도 제한의 단계별 결정, 캡처 소스 worker 프로토콜, 파일 상태에 연결된
  검사·복구, 기록 보존과 불확실성 차단을 제공합니다. 순수 데이터·AST·임시 파일·모의 프로세스로
  검증하며 실제 새 worker 관찰·운영 패치 수용·CLI 통합·AI 호출·릴리스를 추가하지 않습니다.
- #81 소유 파일 수정 세션의 영한 설계를 제안합니다. before 검사/diff 동의/적용/after 검사/복구를
  별도 결정으로 나누고 새 파일 하나의 복사본, 읽은 등록 바이트의 검사, 사용자 편집을 보존하는
  복구를 정의합니다. 목차·계획·기존 대조군 검사 참조에서 연결합니다. 검토할 설계이며 구현·worker
  실행·패치 수용·릴리스를 추가하지 않습니다.
- 프로젝트 README 네 언어에 구현된 미출시 소유 정책 수정 추천 명령과 별도 소스 전용 정책 검사 API를
  반영합니다. 영한 안내의 오래된 PR #110 전달 상태를 바로잡고 준비 계획에 대략적인 제출일과 기존
  native/pipx 근거를 반영합니다. 과거 관찰·공개 alpha.3·미완료 파일 연결 수정 흐름·#89의 별도 위험
  판단을 보존하며 이번 문서 정리는 버전을 변경하거나 alpha.4를 발행하지 않습니다.
- 실행기 이동이나 설치 도구 부작용 없이 오프라인 scan/preview 검사 13개를 수행하는 명시적 설치 CLI
  smoke 모드를 추가합니다. macOS 임시 pipx 소스 설치와 alpha.3 소스→main 같은 버전 교체를 별도 설치
  파일 출처 검사와 함께 영한 릴리스 가이드에 기록합니다. 버전 업그레이드·다른 플랫폼·native 설치·최종
  후보 수용·#89 판단은 미완료로 유지하며 패키지 버전이나 발행 상태는 바꾸지 않습니다.
- 자동 포맷/Prettier 기본값을 끄는 선택형 VS Code 검토 작업공간과 보호 포맷 명령을 설명하는
  영한 기여 안내를 추가합니다. 개인 편집기 설정을 보존하고 재정의와 미검토 PR의 한계를
  설명합니다. 데이터 계약 테스트는 실제 편집기 검증·내장 파서 교체·#89 해결·릴리스 위험 수용이
  아닙니다.
- 읽기 전용 저장소 권한, 선택/이동·checksum/다운로드 preview smoke, 실행 식별값에 묶인 단기 테스트
  산출물을 사용하는 Ubuntu/macOS/Windows 수동 전용·정확한 main SHA native 사전 검사를 추가합니다.
  런타임 실행과 발행은 기존 별도 릴리스 workflow에 그대로 둡니다. 구현/오프라인 테스트는 플랫폼
  실행 근거·#89 위험 수용·버전 변경·릴리스가 아니며 영한 릴리스 가이드에 별도 실행 승인과 남은 조건을
  설명합니다.
- 버전 관리되는 오프라인 릴리스 smoke에 기존 owner-review 미리보기와 함께 before/after 두 후보의
  등록형 owner-repair 텍스트/JSON 미리보기를 추가합니다. 전체 내장 데이터·프롬프트/스키마/제한·
  정확한 텍스트 요약을 checkout 기준과 대조하고 종류·후보·이동 복사본 사이에도 새 식별값을
  요구합니다. binary 모드는 26개, checksum 확인 artifact 모드는 13개입니다. Codex 호출·정책 실행·
  패치 승인·릴리스를 의미하지 않으며 native 플랫폼·새 설치·업데이트 근거는 별도 조건입니다.
- 문서 전용 `7f9c5ce`에서 `510377c`와 같은 런타임 소스로 2026-10-28 13:11:38 KST에 별도
  승인한 after 대조군 실행 1회를 기록합니다. 일치 8개·불일치 0개, 비교 `passed` / `cases-match`,
  실행 `completed`, 종료 `0`, 모든 정리 확인과 저장 기록 재검증 통과입니다.
  [제한된 기록](reference/OWNER_POLICY_REPAIR_CHECK.md)을 참고하세요. 보존 기록의 순수 데이터
  비교에서 공통 binding과 예상한 두 true→false 변경만 확인했으며 새 제품 비교 API나 인증된
  증명을 추가하지 않습니다. 두 후보 승인은 모두 소비됐습니다. Before 재실행·AI/네트워크 호출·
  패치·리뷰 활성화·병합·릴리스는 없으며 #80/과거 산출물은 그대로입니다. 최종 head 리뷰/전달의
  새 승인 후 파일 식별값 연결 적용/검사/복구 설계를 별도 검토해야 하며 #81/#35/#82는 미완료입니다.
- `510377c`에서 2026-10-28 11:49:55 KST에 별도 승인한 before 전용 수정 정책 소스 실행 1회를
  기록합니다. 일치 6개와 예상한 불일치 2개(`non-owner`, `exact-owner-no-normalization`),
  비교 `failed` / `case-mismatch`, 실행 `completed`, 종료 `0`, 모든 정리 확인과 출력 재검증
  통과입니다. 의도적으로 잘못된 before의 시연이지 worker 실패가 아닙니다.
  [제한된 기록](reference/OWNER_POLICY_REPAIR_CHECK.md)을 참고하세요. Before 1회 승인은 소비됐고
  당시 after는 미승인·미실행이었습니다. 이후 별도 after 관찰은 위에 기록합니다. Provider 0·인가 unknown·적용/복구
  not-run이고 과거 해시와 #80은 그대로입니다. Host 기록은 인증되지 않았으며 적용 파일 보증·병합·릴리스는 없습니다.
- 검토한 PR #110 설계에 따라 #81의 [등록 수정 정책 검사 Python API](reference/OWNER_POLICY_REPAIR_CHECK.md)를
  추가합니다. 명시적 before/after 후보, 전체 소스/사례/worker/recipe 계획, 별도의 만료 가능한 최종
  1회용 결정, 전용 제한 worker/transport를 제공합니다. 관찰과 예상값을 엄격히 구분하고 자식/작업공간
  정리를 별도로 기록하며 실패는 unknown을 유지합니다. `510377c`의 최초 구현 검증은 오프라인/정적/
  메모리 전용 프로세스 mock이며 worker/정책 실제 실행이 아니었습니다. 나중의 별도 before/after
  수용은 위에 기록합니다. POSIX 소스 전용이며 새 CLI/UI·제공자 호출·적용 파일 검증·패치·병합·
  릴리스는 없습니다. #80은 그대로이며 #81/#35/#82와 최종 head 전달은 미완료입니다.
- #81 첫 단계의 오프라인 [소유 정책 추천 계약](reference/OWNER_POLICY_RECOMMENDATION.md),
  스키마 `1.0`을 추가합니다. 등록된 정책 소스 하나·정책 전용 기준·고정된 신뢰 입력 가정만
  사용합니다. 호출자/고정 예시 작성의 `no-change` 또는 `unknown` 데이터를 정확한 근거 연결·
  닫힌 필드·전체 산출물 예산으로 검증하고 빈 수정 쌍 등록부와 변경/diff 없는 분리된 읽기 전용
  미리보기를 재구성합니다. 사례·정답·관찰·제공자/모델 주장·패치/승인 필드는 제외합니다.
  제공자·소스 평가·파일 접근·새 CLI·패치·릴리스는 없으며 형식 검증은 모델 출처나 보안 판정이
  아닙니다. 더 넓은 #81/#35는 미완료입니다.
- 2026-10-09 KST의 새 별도 승인 아래 정확한 #80 소스 검사 1회를 기록합니다. macOS arm64/
  Python `3.12.7`, 관찰 10개 일치(허용 2개·거절 8개), 전체 `passed`, 자식 종료 `0`, 정리
  완료입니다. 별도 [관찰 기록](../../../tests/fixtures/owner_case_review/observed_check.json)과
  [정확한 계획/worker 식별값](reference/OWNER_POLICY_CHECK.md#2026-10-09-kst의-실제-소스-인수-검증)을
  보존합니다. 고정 control-plane 답변이며 새 AI 호출 없이 제공자 0·인가 unknown·패치 not-run입니다.
  1회 실행 허가는 소비됐고 원래 초안/오프라인 계획은 not-run입니다. Windows/frozen 바이너리/
  HTTP 수용은 주장하지 않습니다. 당시에는 최종 head #80 CI·리뷰가 대기였으며 이후
  2026-10-15 KST [PR #97](https://github.com/casing1/authzest/pull/97)로 추가 정책 실행이나
  릴리스 없이 전달을 완료했습니다. 후속 수정 recipe `1.1` 관찰은
  [별도 기록](../../../tests/fixtures/owner_case_review/observed_check_recipe_1_1.json)으로 보존합니다.
- #80의 미출시 [고정 소유 정책 검사 API](reference/OWNER_POLICY_CHECK.md)를 추가합니다.
  정확한 계획에 연결한 별도 호출자 기록·만료·1회용 결정, 고정 순수 정책 worker 하나,
  예상/관찰/null 결과와 실패 시 unknown을 유지합니다. POSIX Python 소스 전용이며 새 CLI·
  모델/HTTP/DB 호출·패치·릴리스는 없습니다. 제한된 프로세스 제어이지 sandbox가 아닙니다.
  예상값 10개 검토로 실제 정책 실행을 승인하지 않습니다.
- 관리자의 명시적 2026-10-09 KST #77 예상값 10개 승인을 별도
  [검토 기록](../../../tests/fixtures/owner_case_review/maintainer_review.json)에 남깁니다.
  허용 2개·거절 8개이며 예상값만의 결정입니다. 원래 모델 작성 이력·SHA-256을 보존하며 인증된
  승인 증표·실행 동의·다른 정답 묶음 승인이나 런타임 결과가 아닙니다.
- #77의 순수 [소유 사례 검토/고정 계획 계약](reference/OWNER_CASE_PLAN.md), 스키마 `1.0`을
  추가합니다. 정확한 모델 입력·원래 예상값/근거·소스/작업 식별값을 보존하고 인증한 승인 주장
  없이 미검토/승인/변경/거절 호출자 선택을 기록합니다. 정확한 내장 정책 바이트·선택한 정답·
  고정 설계 recipe를 미리 보며 변경 후 전체 연결을 재검증합니다. CLI/executor·제공자 호출·
  사례 실행·릴리스는 없고 실제 예상값 10개는 위에 기록한 별도 검토 상태입니다. 모든 오프라인
  계획은 실행 불가·not-run/인가 unknown입니다.

- 새로 승인받은 2026-10-01 `9257bd7` 소스 CLI 소유 정책 검토 1회의 성공을 기록합니다.
  약 74초 뒤 `draft-ready`, 종료 `0`이며 답변 1개·방어적 사례 초안 10개가 host 검증을 통과했습니다.
  제공자 보고 사용량은 입력 7,994 / 출력 2,242 token, 경고 1개·재시도 알림 0개입니다.
  예상값은 모델 작성·미검토, 실행은 not-run, 인가는 unknown을 유지하며 재시도·모델 대체·패치·
  대상 실행은 없습니다. README 4개 언어와 영한 가이드를 맞춥니다. 제한된 제공자 인수 검증이며
  더 넓은 #35나 릴리스를 완료하지 않습니다. 공개 alpha.3는 그대로입니다.
- 소스 전용 소유 정책 검토 계약 정합성 개선을 추가합니다. 기존 세 필드 실패 진단에 고정
  `validation-*` 사유 코드, `owner-policy-review-v2` 프롬프트, 지원하는 스키마 제약과 오프라인
  스키마/host 정합성 사례를 추가합니다. 거절된 값이나 제공자 원문 대신 처음 실패한 규칙을
  나타냅니다. 엄격한 host 전용 근거·중복 금지·UTF-8·전체 크기 제한 검사와 `response-invalid`
  대체값은 유지합니다. 2026-10-01 전체 오프라인 2,451개와 이식성 묶음 531개가 통과했고
  단계에 동기화한 타임아웃 검사로 시작 속도 의존성을 제거했습니다. 이 오프라인 구현 자체가
  제공자 호출·실제 호환성 주장·병합·릴리스를 추가하지는 않습니다. 공유 내용 변경으로 과거 두 승인은
  새 내용에 적용되지 않으며 별도로 승인받은 이후 결과는 위에 기록합니다.
- 2026-09-30의 `324505d`에서 별도로 승인받은 두 번째 소스 CLI 소유 정책 검토 시도를 기록합니다.
  약 84.8초 뒤 `review-failed`, 종료 코드 `1`, `response-validation` / `response-invalid`와
  `turn_start=acknowledged`를 반환했습니다. 수용한 초안이 없고 반환 식별값·사용량·경고/재시도
  횟수는 unknown입니다. 응답 원문을 보관하지 않아 거절된 정확한 조건은 알 수 없습니다.
  같은 공개 소스 공유 내용과 turn 1개/120초 제한을 사용했으며 AuthZest 재시도·모델 fallback·
  소스 실행·패치 적용은 없었습니다. 소스 해시와 원래 checkout을 보존했습니다. 당시 두 시도는
  실패했고 이후 오프라인 계약 개선과 별도 승인한 2026-10-01 성공은 위에 기록합니다.
  이전 응답의 정확한 거절 원인은 여전히 unknown입니다.
- 2026-09-28 소스의 `codex-owner-review`에 민감정보를 제거한 실패 진단과 오프라인 회귀 검사를
  추가했습니다. `failure`는 `null` 또는 허용 목록의 `stage`·`code`·`turn_start` 문자열 객체입니다.
  로컬 전송 시도와 확인된 turn 시작 응답을 구분하되 제공자 오류 원문·로그·식별값·부분 출력을
  노출하거나 과금·완료·실패한 실행의 사용량을 추론하지 않습니다. 취소·버전/공유 제한·재시도 금지는
  그대로입니다. 이 오프라인 구현 자체가 2026-09-24 실패 원인을 복원하거나 실제 모델 결과를
  추가하지는 않으며 이후 근거는 별도로 기록합니다.
- #75의 [`codex-owner-review`](guides/CODEX_OWNER_REVIEW.md)를 추가했습니다. 모든 지원 OS에서
  전체 오프라인 JSON 미리보기를 제공하며 POSIX의 읽기 전용·버전 고정 Codex App Server 요청 전에
  정확한 전체 입력에 대한 공유 결정을 요구합니다. 패키지 내 소유 정책 소스 snapshot 두 개·명시적
  정책·정적 근거만 사용하며 독립 사례 label이나 임의 경로는 입력하지 않습니다. 근거에 연결된
  검토 답변과 실행 불가 방어적 사례 초안 1–16개를 검증하되 예상값은 모델 작성·미검토,
  실행은 not-run, 인가는 unknown을 유지합니다. 별도로 승인받은 첫 번째 2026-09-24의 `c5be74d` 실제
  시도 1회는 약 98.8초 뒤 수용한 초안·확인된 사용량 없이 `review-failed`를 반환했습니다.
  AuthZest 재시도·패치 적용·대상/생성 코드 실행은 없었습니다. 이후 시도는 위에 기록했으며
  다음 제공자 시도에는 새 승인이 필요합니다. 기존 fixture 흐름과 공개 alpha.3는 그대로이며
  제한된 결과와 남은 unknown은 가이드에 기록합니다.
- #73의 소스 checkout [소유 보고서 정책 예제](guides/OWNER_POLICY.md)를 추가했습니다.
  인증된 신원·정확한 reports:read scope·소유자 일치를 모두 요구하는 기본 거절 순수 정책,
  assistant가 독립적으로 작성한 회귀 행렬과 import 없는 별도 소스 목록화 검사를 제공합니다.
  FastAPI 참조의 인증은 의도적으로 미설정·기본 거절 상태이며 실행하지 않습니다. 개발용 정책
  단위 테스트는 제품 런타임 모드·제공자 사용·일반 인가 판정을 추가하지 않습니다.
  고정 AI corpus·fixture 허용 목록·패키지 버전·alpha.3는 그대로입니다.
- #71의 읽기 전용 [`review-demo`](guides/REVIEW_DEMO.md)를 추가했습니다. 패키지 mock 사례 하나의
  정확한 diff·근거·기대값·소스 선언 비교와 식별값에 연결된 설명문 테스트 초안을 함께 표시합니다.
  초안은 실행 불가 관리자 템플릿이며 모델 출력이나 관찰한 런타임 결과가 아닙니다. Windows를
  포함해 메모리에서만 통합하며 입력 파일·임시 디렉터리·제공자 호출·자식 프로세스·패치 적용·대상
  실행이 없습니다. 기존 fixture 흐름·산출물 스키마·패키지 버전·공개 alpha.3는 그대로이고
  더 넓은 #35는 미완료입니다.
- #69의 오프라인 [`proposal-check`](guides/PROPOSAL_CHECK.md) 소스 선언 비교를 추가했습니다.
  기존 preview bundle을 다시 검증하고 지원 범위 내 단일 소스의 변경 전후 snapshot을 호출자 작성
  의존성 개수·scope 선언 목표와 비교하며 텍스트/JSON 결과에 식별값과 이유를 유지합니다.
  미지원·모호한 근거는 unknown이며 정책 의도는 평가하지 않습니다. 처리 완료·종료 0은 일치나
  보안 통과가 아닙니다. 제공자·소스 실행·내부 경로 읽기·패치 적용·승인은 추가하지 않습니다.
  이 소스 구현은 공개 alpha.3에 포함되지 않으며 더 넓은 #35도 완료하지 않습니다.
- #65의 패키지 오프라인 [`fixture-demo` 시연](guides/FIXTURE_DEMO.md)을 추가했습니다. 고정 mock
  제안, 별도 적용·소스 검사·복구 결정과 보존되는 비공개 복사본 기록을 제공하며 저장소 fixture
  파일·Codex·계정·네트워크 호출·fixture 소스 실행은 사용하지 않습니다. 처음에는 지원하는
  POSIX 연산이 필요하며 대상·bundle·런타임·자동 승인 옵션은 추가하지 않습니다.
  이 소스 추가 기능은 공개 alpha.3에 포함되지 않으며 더 넓은 #35를 완료하지 않습니다.
- #63의 읽기 전용 [`proposal-preview` CLI](guides/PROPOSAL_PREVIEW.md)를 추가했습니다. 엄격한
  스키마 `1.0` bundle을 검증한 뒤 정확한 diff·연결된 근거·예상 결과·한계를 텍스트나 ASCII 이스케이프
  JSON으로 표시합니다. 호출자 작성 오프라인 내보내기, 제한된 POSIX 일반 파일 입력과 플랫폼 독립적인
  순수 bundle API를 추가했습니다. 상태는 draft/not-run이며 제공자 호출·승인·패치 적용·테스트 실행은
  하지 않습니다. 이 소스 추가 기능은 공개 alpha.3에 포함되지 않습니다.
- #61의 순수 [예상 결과 manifest](reference/EXPECTATION_CONTRACT.md), 스키마 `1.0`을 추가했습니다.
  호출자 작성 정책/선언 목표를 정확한 요청·검토·제안·기준 등록·변경 전후 소스 해시에 묶습니다.
  타입이 정해진 예상값과 같은 요청의 근거를 검증하며 미리보기는 초안·미실행·인가 unknown을
  유지합니다. 생성 테스트·제공자 호출·CLI 연동·새 실행/승인 권한은 추가하지 않았으며
  공개 alpha.3는 변경하지 않습니다.

### 변경

- #83의 버전 관리 릴리즈 smoke에 오프라인 소유 미리보기의 텍스트/JSON 공유 내용·내장 소스/요청·
  식별값·요약·호출별 새 nonce 검사를 추가합니다. 선택/이동한 바이너리와 checksum 확인 산출물에
  적용하며 자식 환경에서 계정 관련 변수와 Codex PATH를 제외합니다. 의존성 없는 artifact 검사를
  유지하고 Windows smoke 도구 회귀 검사를 추가합니다. binary 모드는 18개, artifact 모드는 9개입니다.
  모델 호출·예상값 승인·정책 실행·릴리스를 추가하지 않으며 새 기기 설치·모든 플랫폼의 native 수용이나
  OS 격리까지 입증하지 않습니다.

- #79의 `codex-owner-review`·`codex-fixture`·`fixture-demo`에 읽기 쉬운 기본 출력을 적용하고
  제안 미리보기·검사·검토 시연에도 안전한 영역/diff 표시를 재사용합니다. 스크립트는 `--json`을
  추가해야 하며 애플리케이션 오류를 포함한 최종 결과 하나만 stdout에, 완전한 대화형 미리보기·
  질문은 stderr에 출력합니다. 오프라인 소유 미리보기 JSON은 완전한 공유 내용 하나입니다.
  필드·미확인 값·mock/모델 출처·보존 기록·종료 코드·별도의 정확한 승인은 유지합니다. 미출시
  표시/스트림 전환이며 새 제공자 호출·GUI·실행 권한·릴리스가 아닙니다.

### 수정

- Dependabot 경고 #12의 [GHSA-g3hv-75wg-m249](https://github.com/advisories/GHSA-g3hv-75wg-m249) /
  CVE-2026-118764에 대응해 standalone frontend `minimatch`를 `10.2.6`에서 정확한 `11.0.1`로
  override합니다. ESLint·`@eslint/config-array`·`@typescript-eslint/typescript-estree`의 `^10.x`
  범위를 의도적으로 넘으며 범위를 정한 점검에서 이 소비자들이 v11의 삭제된 `makeRe`/`AST` API를
  사용하지 않음을 확인했습니다. 일반적인 major 버전 호환성 보장은 아닙니다. 필수 전이 의존성
  `@isaacs/nonrecursive-glob-match` `1.0.3`만 추가하고 직접 고정 버전·패키지 `0.1.0a4`·스키마 `1.2`는 유지합니다.
  집중 회귀 검사 10개가 통과했습니다. lock/설치 소비자 해석, CJS/ESM의 작은 명시적 전처리 상한,
  정상 glob/partial/Windows 경로 동작, ESLint 파일 탐색과 TypeScript project-service 허용/거절을
  확인합니다. 정비는 [#126](https://github.com/casing1/authzest/issues/126)에서 추적합니다. 제한된 입력과 즉시 비교를
  중단하는 sentinel을 사용하며 DoS 부하 검사가 아닙니다. 점검한 소비자는 기본 최적화 수준 `1`을
  사용하므로 AuthZest 악용 가능성은 `needs_review` / medium이며 런타임 결함을 확정하지 않습니다.
  npm audit 0건은 의존성 그래프에 한정하며 내장 복사본까지 포함하지 않습니다. 독립적인 Prettier
  #89 복사본은 그대로이고 최종 head CI/리뷰와 변경된 후보의 릴리스 조건은 미완료입니다.
  위험 수용·native workflow·태그·릴리스를 추가하지 않습니다.
- lint 도구의 전이 의존성 Zod lock 항목을 `4.5.4`에서 `4.6.7`로 갱신해(#106)
  [GHSA-mrhx-c7xc-m3w5](https://github.com/advisories/GHSA-mrhx-c7xc-m3w5)에 대응합니다. 직접
  의존성 고정 버전이나 ESLint 설정은 변경하지 않습니다. upstream의 선행 컬렉션 상한 검사
  ([#6652](https://github.com/colinhacks/zod/pull/6652))를 반영합니다. 일반 frontend lint와 별도인
  작은 입력의 회귀 검사는 상한이 있는 union 오류가 `too_big`에서 `invalid_union`으로 바뀌는
  동작을 기록합니다. 진단 후속 수정 ([#6662](https://github.com/colinhacks/zod/pull/6662))은
  `4.6.7`에 포함되지 않았습니다. lock 의존성 경고에 대한 조치이며 AuthZest 런타임 악용을
  입증한 것은 아닙니다. 자원 고갈 스트레스 검사는 수행하지 않았습니다. 상한이 없는 스키마는
  계속 제한되지 않고 자동으로 보호되지 않으며 인라인 ESLint 설정으로 전달될 수도 있는
  downstream React Hooks 옵션도 여기에 포함됩니다. 앞선 #104의 Zod 기록은 당시 갱신 범위를
  보존합니다. 이 변경으로 더 넓은 보안 안전성을 판정하거나 독립적인 Prettier #89 후속 작업을
  해결하지는 않습니다.
- frontend 개발용 Vite의 정확한 고정 버전을 `8.2.2`에서 `8.2.4`로 갱신해(#104) 내장
  `launch-editor` `2.14.2`의 upstream
  [GHSA-698v-4r3x-3vcv](https://github.com/advisories/GHSA-698v-4r3x-3vcv),
  [GHSA-587h-7wmj-h5pm](https://github.com/advisories/GHSA-587h-7wmj-h5pm),
  [GHSA-r825-w8mm-5pxw](https://github.com/advisories/GHSA-r825-w8mm-5pxw) 수정을 반영합니다.
  개발 도구 정비이며 AuthZest 런타임의 악용 가능성을 입증한 것은 아닙니다. 일반 Python UI는
  빌드한 자산을 제공합니다. Windows/WSL 악용 재현은 수행하지 않았으며 남은 Zod 발견 사항은
  별도로 유지합니다.
- [GHSA-68fv-2mgg-jv7q](https://github.com/advisories/GHSA-68fv-2mgg-jv7q)에 대해 frontend 개발용
  lock의 `source-map-js`를 `1.2.1`에서 패치 버전 `1.2.2`로 갱신합니다(#94). PostCSS `8.5.26`의
  기존 `^1.2.1` 범위와 직접 의존성 버전을 유지하고 override나 새 의존성을 추가하지 않습니다.
  lock/설치 복사본, Vite에서 PostCSS로 이어지는 의존성 선택과 정상 map/CSS 동작에 제한된 검사를
  추가합니다. AuthZest 제품의 악용 경로는 아직 입증되지 않았습니다(`needs_review`). Vite의 기본
  `devSourcemap: false`는 그 이전의 map 파싱까지 배제하지 않습니다.
- 저장소 Markdown과 frontend 포맷을 제한된 EditorConfig/대상 guard로 연결합니다
  ([#89](https://github.com/casing1/authzest/issues/89)). 검토한 루트 설정은 유지하고 명시적인 빈
  Prettier 옵션 파일을 사용합니다. 개발/CI 경로에 한정한 완화이며 Prettier 내장
  brace-expansion 5.0.6은 5.0.12 lock 항목과 별개로 남습니다. 실제 DoS나 AuthZest 런타임 결함은
  입증되지 않았고 남은 후속 작업은 #89/#83에서 추적합니다.
  [포맷 검사 범위](development/FORMATTING.md)를 참고하세요. 패키지 버전·태그·alpha.3는 그대로입니다.
- 공개 DoS 권고 3건에 대해 frontend 개발용 lock의 brace-expansion을 5.0.9에서 5.0.12로
  갱신합니다(#87). 직접 의존성과 minimatch 10.2.6은 유지합니다. 개발/CI 의존성 선택 변경이며
  endpoint 취약점을 확정하거나 기존 alpha.3 바이너리를 변경한 것은 아닙니다.
  이 lock 항목으로 Prettier 내부 번들은 교체되지 않으므로 제한된 #87 정비 병합 이후 별도
  EditorConfig 경로는 #89에서 계속 추적합니다. npm 의존성 그래프의 감사 경고가 없다는 사실은 번들 복사본이나 모든
  개발 도구 DoS 경로가 안전하다는 증거가 아닙니다.

- 소유 정책 검토 확인 문구를 실행별 새 로컬 nonce에 연결하고 내용 식별값은 별도로 유지합니다.
  같은 입력의 이전 실행 문구도 adapter 생성 전에 거절하며 현재 실행의 nonce로 재대조합니다.
  과거 문구 거절과 실제 소스 CLI/가짜 제공자 회귀 검사를 추가하며 전체 2,463개·이식성 묶음
  542개가 통과했습니다. CLI nonce 지정 옵션·
  새 제공자 호출·모델 작업 데이터 변경은 없습니다.
- Windows에서 제안의 기준 근거를 비교할 때 논리적 소스 경로 표기를 POSIX 형식으로 통일합니다.
  기존 scan 표시 경로와 등록 식별값은 바꾸지 않습니다. 중첩 경로 회귀 테스트와 제한된 Windows
  CI 작업을 추가하며 파일 읽기 CLI는 계속 POSIX 전용입니다.
- `fixture-demo`의 검증 준비 실패를 실행 시도 없는 not-run 상태로 세션에 기록합니다.
  journal 저장을 확인하지 못하면 명시적으로 경고하고 별도의 복구 선택을 유지하며 비정상 종료합니다.
  검증 밖으로 전달되는 예상하지 못한 예외에 대해 검사 결과를 만들어내지 않습니다.
- 공유 생성자의 실패·취소 시 확인된 workspace 생성 경로와 초기화 단계를 보존하고
  `fixture-demo`에서 보고합니다. 보존 파일을 삭제하거나 완전한 journal·재개 지원을 주장하지
  않습니다.
- #67에서 해당 실패 처리를 `codex-fixture`의 소스·런타임 모드와 개발용 런타임 스크립트로
  확장합니다. 준비 실패를 실행 시도 없는 not-run으로 기록하고 미확인 journal을 경고하며
  초기화 경로·단계를 보존하고 복구는 계속 별도로 승인합니다. 검증 밖으로 전달되는 예상하지
  못한 예외는 검사 결과나 자동 복구 보장을 만들지 않는 워크플로 실패로 처리합니다.
  Codex 라이브러리 취소는 계속 전파하고 질문 밖의 CLI 중단은 `130`으로 종료하며
  의도적인 질문 거절·취소 동작은 바꾸지 않습니다. 제공자나 실행 범위를 추가하지 않고
  공개 alpha.3 산출물도 변경하지 않습니다.

### 문서

- 관리자의 2026-09-24 소유 정책 기준 승인을 기록하며 assistant가 작성한 예상 label 28개의
  독립 검토 대기와 별도 실제 계정 사용 동의는 구분합니다.
- 공개 alpha.3 검증 후 #58에서 README 네 언어와 영한 가이드를 동기화했습니다. 불변 소스,
  main/태그 워크플로, 공개 산출물 해시와 관찰한 검사를 기록하고 과거 근거와 더 넓은 #35의
  미완료 범위를 보존합니다. 태그·산출물·패키지 버전은 변경하지 않습니다.

## [0.1.0-alpha.3] - 2026-09-12

[v0.1.0-alpha.3](https://github.com/casing1/authzest/releases/tag/v0.1.0-alpha.3)를 패키지 `0.1.0a3`,
커밋 `99be6f5614d283befa2a421b64f84958b680f92f`에서 발행했습니다.
[릴리스 기록](releases/RELEASING.md)에 세 플랫폼 검사와 공개 산출물 검증을 기록합니다.
scan report schema는 `1.2`를 유지하고 임의 저장소 실행을 활성화하지 않습니다.

### 추가

- #54의 별도 승인 [소유 fixture 런타임 검사](guides/RUNTIME_VERIFICATION.md)를 추가했습니다.
  `--runtime-check`는 정확한 계획 승인 단계를 선택하며 기본값은 소스 설정 검사입니다.
  바이트 단위로 일치하는 내장 상수만 실행해 `app.debug`와 프로세스 내부 ASGI health 응답을
  확인합니다. 실행 5초·별도 정리 1초 제한, 범위를 명시한 런타임 근거, 충돌을 고려한 복구와
  런타임 세션 journal schema `1.2`를 사용합니다. 명시적 선택 의존성 `fixture`와 native 및
  다운로드 artifact 런타임 smoke를 추가했습니다. 임의 소스/명령·악용 재현·자동 설치나
  보안 수정 완료 주장은 포함하지 않습니다.
  2026-09-12의 `ce2834c`에서 새로 승인받은 소스 CLI 실제 초안/적용/런타임/복구 1회가
  성공했습니다. assistant가 사용자의 제한적 승인 아래 정확한 확인 문구를 입력했습니다.
- #52의 선택적·별도 승인 소스 설정 검사를 fixture 복사본 적용과 복구 사이에 추가했습니다.
  정확한 계획 승인, 소스 해시를 고정한 AST 설정 검사 worker, timeout 5초와 출력 4 KiB 한도를 사용합니다.
  복구와 별개로 `passed`/`failed`/`not-run`을 보고하며 런타임 검증은 `not-run`을 유지합니다.
  이 검사는 대상 소스·모델 생성 명령·제공자를 실행하지 않습니다. 오프라인 추가 기능이며
  런타임·보안 수정 효과 검증이나 새로운 실제 모델 근거가 아닙니다.
- #50의 [Codex fixture 명령](guides/CODEX_FIXTURE.md)은 소스에서 처음 추가됐으며 이제 alpha.3의
  지원 POSIX 바이너리에도 포함됩니다. App Server 0.153.0
  고정, 프로세스 시작 전 정확한 요청 공유 승인, 애플리케이션 최대 한 턴과 엄격히 제한한 debug 설정 초안을
  새 POSIX 복사본의 별도 적용·복구 결정으로 연결합니다. 2026-09-12의 `42ff108`에서 한 소유 fixture의
  실제 초안·복사본 적용·복구 확인 1회가 성공했고 원본은 보존했습니다. 승인 문구는 사용자 허가 아래
  assistant가 입력했으며 독립적인 사람 검토는 아닙니다. 일반 저장소 AI는 미구현이며 해당 과거 확인에서는 검증을 실행하지 않았습니다.
  기본 스캔은 오프라인을 유지하고 상위 #35의 더 넓은 완료 조건은 계속 추적합니다.
- 새 턴을 요청하지 않고 엄격히 검증한 같은 턴의 Codex 스트림 복구 알림을 처리합니다.
  기존 시간·바이트·이벤트 제한 안에서 관찰 알림을 최대 세 개 수용하며 복구 이전 출력·사용량은
  폐기하고 새로 검증한 최종 응답을 요구합니다. 최종 오류는 계속 차단합니다.
  알림 개수는 제공자 시도나 과금의 상한이 아닙니다. 실제 확인에서 재시도 알림은 0개였으며
  스트림 복구 자체는 오프라인에서만 검사했습니다.
- 제공자 관리 nullable temperature를 위한 AI 스키마 `1.1`을 추가하며 숫자 temperature의 스키마 `1.0`,
  기존 요청 식별값과 숫자 기본값을 유지합니다. 토큰이나 금액 상한을 의미하지 않습니다.
- #48의 [소유 fixture 복사본 적용](guides/FIXTURE_APPLICATION.md)을 추가했습니다. 지원 POSIX에서
  명시적인 터미널 승인·현재 세션의 결정 소비·현재 파일 검사·원자적 단일 파일 교체·스냅샷/기록 보존·
  별도 확인과 충돌 검사를 거친 복구를 제공합니다. 원래 checkout·실제 제공자·검증 실행은 그대로이며 #35는 미완료입니다.
- #46의 오프라인 제안/결정 스키마 `1.0`을 추가했습니다. 정확한 변경 내용·원본 해시·근거·검토 식별값·
  이유·검증 의도를 연결하고 해당 텍스트로 diff를 만들며 명시적인 결정·만료·제공한 현재 소스를 검사합니다.
  쓰기/실행은 하지 않으며 호출자가 작성한 debug 설정 데모는 AI 생성이나 검증된 수정이 아닙니다.
  [제안 계약](reference/PROPOSAL_CONTRACT.md)을 참고하세요. #35 전체는 미완료입니다.
- #33의 오프라인 AI 스키마 `1.0`을 구현했습니다. 선택한 불변 소스/등록 근거, 정확한 입력 승인 검사,
  엄격한 응답/참조 검증, 설정 가능한 식별값/출처와 분리된 mock 검토 결과를 제공합니다.
  비활성·잘못된 응답·실패·timeout·취소에도 정적 스캔은 유지됩니다.
- 평가자 전용 정답, 반복 실행, 명시적인 지표 분모와 미측정 사용량/사람 검토의 null 값을 갖춘
  6개 사례·3개 모드 평가 기반을 고정했습니다. 정책 기준은 관리자가 승인했고 정답 초안은
  assistant 작성·코드 대조로 구분합니다. mock 점수는 모델 성능을 입증하지 않습니다.
  [오프라인 계약](reference/AI_CONTRACT.md)을 참고하세요.

### 변경

- #33에서 사용하지 않던 `CodexFinding` adapter 초안을 비신뢰 JSON 응답으로 교체했습니다. 해당 단계는
  실제 adapter를 추가하거나 CLI/API 동작을 바꾸지 않았습니다. 위의 별도 #50 명령도 스캔 리포트 스키마,
  대상 실행, 기존 checkout 패치 적용과 공개 alpha.2 산출물을 바꾸지 않습니다.

### 문서

- 기여 안내와 PR 체크리스트에 적절한 이슈·PR 라벨, 관리자 담당자, 마일스톤 대응 또는 명시적인
  공통 작업 예외, 생성 후 메타데이터 재확인을 필수로 기록했습니다.
- README 네 언어와 영·한 안내를 공개된 alpha.2 산출물, 릴리스 근거와 다음 #33/#35 작업에 맞췄습니다.
  배포 절차에 발행 후 문서 동기화를 기록했습니다. 이 문서 전용 변경은 alpha.2 태그나 실행 파일을 바꾸지 않습니다.

## [0.1.0-alpha.2] - 2026-09-10

[v0.1.0-alpha.2](https://github.com/casing1/authzest/releases/tag/v0.1.0-alpha.2)로 발행했습니다.
Python 패키지는 `0.1.0a2`, 리포트 스키마는 `1.2`, 릴리스 커밋은 `7cc359acbb864ef6d31e3b536787857da4f7e09c`입니다.
산출물 검증과 한계는 [릴리스 기록](releases/RELEASING.md)에 연결했습니다.
이 개선은 alpha.1이 아니라 alpha.2 실행 파일에 포함됩니다.

### 추가

- 소스 전용 예제, JSON/리포트 동등성, strict/잘못된 입력 종료와 격리된 실행 파일 복사본을 검사하는
  바이너리 릴리스 smoke 검사를 추가했습니다. 깨끗한 컴퓨터나 업그레이드 검증을 대체하지 않습니다.
- 태그/패키지 버전 검사에 영한 변경 이력의 날짜 제목 검증을 추가했습니다.
- 리포트를 스키마 `1.2`로 확장하고 `effective_dependencies`에 지원하는 FastAPI/APIRouter 생성자,
  `include_router` 선언과 라우트 직접 근거를 담습니다. 반복·다중 app mount에서도 원본 위치와 선언
  종류를 유지합니다. `dependencies`는 직접 선언만 유지하고 두 목록은 등록 ID에서 제외합니다.
  맥락 순서는 런타임 실행 순서 보장이 아닙니다.
- 소스 전용 상속 예제와 합성·미해석 목록·직접 필드 호환성·CLI/API 공통 출력의 회귀 검사를 추가했습니다.
  AI 연동은 추가하지 않았습니다.
- 리포트를 스키마 `1.1`로 확장하여 지원하는 매개변수 기본값, 인라인 `Annotated`와 decorator
  `dependencies`에서 라우트 직접 `Depends`·`Security` 근거를 수집합니다. 원본 소스 위치, 구문상 대상,
  확인한 scopes와 미해석 사유를 기록하지만 인증·인가를 분류하지 않습니다. 기존 등록 ID와 필드는
  유지했습니다. 당시 후속 작업이었던 상속 분석은 위에서 추가했으며 중첩 의존성 그래프는 아직 후속 작업입니다.
- 소스 전용 의존성 예제와 일반 DI·scopes 한계·strict 부분 리포트 동작의 CLI/API 회귀 검사를 추가했습니다.
  모델 호출이나 대상 실행은 추가하지 않았습니다.
- 리포트 스키마 `1.0`을 추가하여 구조화된 소스 진단과 명시적인 `bounded`/`partial` 분석 상태를
  제공하며 기존 라우트 필드와 파싱 오류를 유지합니다. 이 스키마 버전은 Python
  패키지 버전과 별개입니다. [리포트 계약](reference/REPORT_CONTRACT.md)을 참고하세요.
- 일정하게 계산되는 소스 등록 ID, 원본 데코레이터와 객체 위치, 애플리케이션 식별 근거,
  바깥에서 안쪽 순서의 include chain, 명시적인 지연 함수 본문 목록 표시를 추가했습니다.
  같은 줄의 반복 호출을 포함해 같은 경로의 등록도 각각 구별합니다.
- 선택적인 `scan --strict`를 추가했습니다. 부분 리포트를 계속 제공하되 종료 코드 1을 반환합니다.
  기본 스캔의 종료 동작과 생성된 리포트에 대한 로컬 API의 HTTP 200 응답은 호환성을 유지합니다.
- 프로젝트에서 직접 관리하는 파일 4개의 FastAPI 목록화 예제와 예상 라우트 3개의 리포트 fixture를
  추가했습니다. 회귀 테스트는 예제를 import하지 않고 소스를 분석하는지 검증합니다.
- 테스트를 갖춘 문서 검사기와 CI 검사를 추가해 로컬 링크, 언어별 문서 쌍, 예제·체크리스트의 일치,
  Markdown 형식을 확인합니다.
- 대상 소스를 실행하지 않고 저장소 내부의 절대·상대 router import, 별칭과 모듈 참조를 해석하며
  cross-file 등록 경로와 원본 소스 위치를 보존합니다.
- 같은 파일의 리터럴 router 및 등록 prefix를 합성하고 반복 등록과 라우트 소스 위치를 보존하며
  미해석 경로를 생략합니다. [파서 범위](reference/PARSER_SCOPE.md)를 참고하세요.

### 변경

- 영어 안내는 주제별로, 번역은 언어별·동일 주제 하위 폴더로 정리하고 문서 목차, 기여 안내와
  저장소 링크를 함께 수정했습니다.
- 최종 제품 목표를 Codex 보조·사용자 승인형 방어적 수정 흐름으로 명확히 했습니다. 소스 근거 검토,
  회귀 테스트 초안과 패치 제안, 정확한 diff 승인, 승인한 변경 적용, 검증 결과 보고를 연결합니다.
  이 흐름은 [#35](https://github.com/casing1/authzest/issues/35)의 계획이며 이번 소스 리포트 변경으로
  구현된 기능이 아닙니다. 실제 모델 호출, 대상 코드 실행, 패치 적용은 추가하지 않았습니다.
- 7주 개발 계획을 안정적인 소스 근거 계약과 AI 모델이 바뀌어도 반복할 수 있는 평가를 중심으로
  정리하고 나머지 4~5주는 시험·지연·제출 준비를 위한 여유로 남겼습니다.
- 초기 로드맵은 CLI 중심 근거/리포트 단계, 분리된 인증·인가 해석과 선택적 로컬 회귀 실행보다
  앞선 선택적 AI 설명 순서로 정리했습니다. 위의 최종 Codex 수정 흐름 목표는 이 초기 계획을
  확장합니다.
- 프로젝트 README의 네 언어를 최신화하고 나머지 프로젝트 안내 문서와 PR 템플릿의 한국어판,
  영·한 문서 목차와 번역 유지관리 규칙을 추가했습니다.
- 소스 checkout 기능과 공개 preview 바이너리를 구분하고 선택적 대시보드 설치와 안전한 릴리스
  태그 절차를 명확히 했습니다.

### 수정

- 제외 디렉터리 이름을 명시적으로 선택한 스캔 루트 아래에만 적용하여 루트나 상위 디렉터리의 이름이
  `dist`, `node_modules`, `.venv`라는 이유로 대상 프로젝트 전체가 제외되지 않게 했습니다.
- 단일 파일과 저장소 스캔 모두 UTF-8 BOM과 Python 소스 인코딩 선언을 해석하고 잘못된 바이트와
  지원하지 않는 인코딩은 계속 오류로 보고합니다.
- 텍스트 CLI에 저장소 상대 라우트 위치와 개별 파싱 오류를 출력하며 기존 JSON 필드와 기본 종료 코드를
  유지합니다. Codex 설치·로그인 진단이 AI 분석을 활성화하거나 로컬 스캔의 선행 조건이 되지 않음을
  명확히 했습니다.
- 대시보드에서 미실행·실행 중·실패·빈 결과·부분 결과를 구분하고 파싱 오류의 상세 내용을 표시합니다.
  새 시도 전에 이전 결과를 지우고 고유한 행 key로 반복 라우트 등록을 각각 유지합니다.
- 라우트 데코레이터 수집 전에 정적으로 인식한 FastAPI 또는 APIRouter 객체를 요구하여 무관한
  객체와 가려지거나 재할당된 이름을 제외합니다. [파서 범위](reference/PARSER_SCOPE.md)를 참고하세요.
- GitHub Release 게시 작업에 저장소 정보를 명시적으로 제공했습니다.
- 모든 빌드 플랫폼에서 checksum manifest를 이식 가능한 LF 줄바꿈으로 작성합니다.

## [0.1.0-alpha.1] - 2026-09-04

### 추가

- analyzer, parser, runner와 선택적 Codex adapter를 분리한 Python core 구조.
- 도움말·버전·진단·저장소 스캔·JSON 출력·로컬 대시보드용 Typer 명령.
- React/Vite/TypeScript 대시보드와 FastAPI health·scan endpoint.
- SHA-256 checksum을 포함한 cross-platform PyInstaller 빌드.
- CI, CodeQL, 기여 안내, 보안 정책과 다국어 프로젝트 안내.

### 보안

- HTTP scan endpoint의 대상을 로컬 프로세스 소유자가 선택한 workspace로 제한했습니다.
- HTTP API 계약에서 호출자가 지정하는 파일시스템 경로를 제거했습니다.

[Unreleased]: https://github.com/casing1/authzest/commits/main/
[0.1.1]: https://github.com/casing1/authzest/releases/tag/v0.1.1
[0.1.0]: https://github.com/casing1/authzest/issues/150
[0.1.0-alpha.4]: https://github.com/casing1/authzest/releases/tag/v0.1.0-alpha.4
[0.1.0-alpha.3]: https://github.com/casing1/authzest/releases/tag/v0.1.0-alpha.3
[0.1.0-alpha.2]: https://github.com/casing1/authzest/releases/tag/v0.1.0-alpha.2
[0.1.0-alpha.1]: https://github.com/casing1/authzest/releases/tag/v0.1.0-alpha.1
