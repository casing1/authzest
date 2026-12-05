<p align="center">
  <img src="docs/assets/authzest-banner.png" alt="AuthZest, source-aware authorization testing" width="100%">
</p>

<p align="center">
  <strong>AI repairs for FastAPI authorization bugs, proven in isolated containers before they touch your code.</strong>
</p>

<p align="center">
  <a href="https://github.com/casing1/authzest/actions/workflows/ci.yml"><img src="https://github.com/casing1/authzest/actions/workflows/ci.yml/badge.svg?branch=main" alt="CI"></a>
  <a href="https://github.com/casing1/authzest/releases/latest"><img src="https://img.shields.io/github/v/release/casing1/authzest?label=release&color=2ea44f" alt="Release"></a>
  <img src="https://img.shields.io/badge/python-3.12-3776AB?logo=python&logoColor=white" alt="Python 3.12">
  <img src="https://img.shields.io/badge/target-FastAPI-009688?logo=fastapi&logoColor=white" alt="Target: FastAPI">
  <img src="https://img.shields.io/badge/OWASP-API1%3A2023%20BOLA-E34F26" alt="OWASP API1:2023, broken object level authorization">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license"></a>
</p>

<p align="center">
  <a href="#how-it-works">How it works</a> ·
  <a href="#demo">Demo</a> ·
  <a href="#tech-stack">Tech stack</a> ·
  <a href="#project-structure">Structure</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#technical-design">Technical design</a> ·
  <a href="#original-goal-and-roadmap">Roadmap</a> ·
  <a href="docs/README.md">Docs</a>
</p>

<p align="center">
  <strong>English</strong> ·
  <a href="docs/i18n/ko/README.md">한국어</a>
</p>

AuthZest finds and fixes a common FastAPI authorization bug: a GET endpoint that returns another
user's object because it never checks who owns it (OWASP API1, broken object level authorization).
Codex writes a proof-of-concept request and a repair. AuthZest then proves, in isolated containers,
that the bug was real and that the repair fixes it without breaking legitimate access, all against
expected answers you reviewed yourself. Only after that does it offer to change your file, and it
keeps a backup you can restore.

![Dashboard before and after checks: 5 of 5 reviewed cases match before the repair and 5 of 5 after](docs/assets/readme/dashboard-cases.png)

<p align="center"><sub>A real run on 2026-12-01: the defect reproduces before the repair, and every reviewed case matches after it.</sub></p>

**AuthZest 0.1.1 was released on 2026-12-05.**
[Release and downloads](https://github.com/casing1/authzest/releases/tag/v0.1.1) ·
[Release notes](docs/releases/0.1.1.md) · [Changelog](CHANGELOG.md)

> [!IMPORTANT]
> **Where it runs.** `repo-fix` needs Docker on a Mac with Apple silicon or on arm64 Linux. On
> Windows or an Intel or AMD PC it refuses to run, by design. There you can still run the static
> scan with the Windows executable from the [release page](https://github.com/casing1/authzest/releases/latest) and see a recorded real run in
> the [Demo](#demo). [Platform support](#platform-support) explains why.

## Contents

1. [Why AuthZest](#why-authzest)
2. [Highlights](#highlights)
3. [How it works](#how-it-works)
4. [Demo](#demo)
5. [Tech stack](#tech-stack)
6. [Project structure](#project-structure)
7. [Platform support](#platform-support)
8. [Try it without Codex or Docker](#try-it-without-codex-or-docker)
9. [Quick start](#quick-start)
10. [Reading the result](#reading-the-result)
11. [Use it on your own file](#use-it-on-your-own-file)
12. [Technical design](#technical-design)
13. [Scope and limits](#scope-and-limits)
14. [Other features](#other-features)
15. [Original goal and roadmap](#original-goal-and-roadmap)
16. [Development and verification](#development-and-verification)
17. [Open source used](#open-source-used)
18. [References](#references)
19. [License](#license)
20. [Security](#security)

## Why AuthZest

Broken object level authorization is the first risk in the OWASP API Security Top 10 (2023). The
bug is easy to write and hard to spot: each handler has to compare the object's owner with the
caller itself, and a missing check still answers with an ordinary 200.

AI coding tools can propose a fix in seconds, but nobody has checked yet whether it works. It may
miss the bug, block legitimate users or change other behaviour, and the model's own explanation
cannot tell you which.

AuthZest treats the model as an untrusted author. In isolated containers and against answers you
reviewed, the repair has to prove two things: the bug was really there, and the repair removes it
while legitimate access keeps working. Only then may it touch your file, and you can undo the
change.

## Highlights

<table>
  <tr>
    <td width="50%" align="center" valign="top">
      <strong>🧪 Your cases decide</strong><br>
      The bug must reproduce before the repair and every case must match after it. The model's explanation never counts.
    </td>
    <td width="50%" align="center" valign="top">
      <strong>📦 Isolated runs</strong><br>
      The target runs in pinned containers with no network and read-only files. Expected answers stay on your machine.
    </td>
  </tr>
  <tr>
    <td width="50%" align="center" valign="top">
      <strong>✋ You approve each step</strong><br>
      Sharing, copying, each run and each write wait for a one-time code you type. Codes expire after 300 seconds.
    </td>
    <td width="50%" align="center" valign="top">
      <strong>↩️ Safe to undo</strong><br>
      The original is swapped atomically after a conflict check, with a backup. <code>authzest repo-restore</code> puts it back.
    </td>
  </tr>
</table>

## How it works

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

`authzest repo-fix` takes one self-contained FastAPI file in another folder, a policy you wrote and
4–8 GET cases with the answers you expect before and after the repair. Each arrow above waits for
its one-time code:

1. Share: Codex receives exactly the selected file and policy and returns an HTTP PoC request and a
   one-file repair. AuthZest treats that output as untrusted data, and your expected answers never
   leave your machine.
2. Prove the bug: the original source runs in an isolated container (no network, read-only files)
   and every case is compared with your before answers. The designated regression must reproduce.
3. Prove the fix: the repaired source runs the same way and must match every after answer, including
   the cases where access must stay allowed.
4. Write: the original file is replaced atomically with its permissions kept, after checking that
   nobody edited it in the meantime. A backup and recovery record are kept.
5. Undo: `authzest repo-restore` puts the original back as long as the file still holds the repair.

## Demo

These captures come from a run on 2026-12-01 with the main branch: the notes example, model
`gpt-5.6-sol`, Docker Desktop on a Mac with Apple silicon.

The terminal asks for a code before each step, then writes the file and restores it on request. The
excerpt below is the recorded output with long JSON shortened to `…` lines and the home folder shown
as `~`. A helper script typed each displayed code for the recording.

![Terminal excerpt of repo-fix: six typed codes, original-applied, then repo-restore reports restored](docs/assets/readme/repo-fix-terminal.png)

The dashboard opens the saved result read-only. Before the repair, case `other` (`test-bob` reading
note 1) gets 200, which reproduces the defect. After it, `other` gets 403 and the other four cases
behave as before. The rebuilt diff adds the owner check. The model also reworded the module
docstring, which does not change behaviour.

![Dashboard diff of app.py adding a 403 response when the note owner differs from x-user](docs/assets/readme/dashboard-diff.png)

Verified runs with a real model (`gpt-5.6-sol`) and Docker Desktop on a Mac with Apple silicon:

| Example                                    | Defect                            | Before (reproduced) | After | Original write and restore | Runs                                       |
| ------------------------------------------ | --------------------------------- | ------------------- | ----- | -------------------------- | ------------------------------------------ |
| [Notes app](examples/external_notes_app)   | Any signed-in user reads any note | 5/5                 | 5/5   | Written, then restored     | 2026-11-25 (source, installed), 2026-12-01 |
| [Orders app](examples/external_orders_app) | Any customer reads any order      | 6/6                 | 6/6   | Written, then restored     | 2026-11-27                                 |

The orders app differs on purpose: the user comes from a `Depends` helper, support staff may read
every order, and an unknown order must stay 404. The repair has to keep those behaviours.

## Tech stack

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

| Area             | Technology                                                                             |
| ---------------- | -------------------------------------------------------------------------------------- |
| Language and CLI | Python 3.12, Typer                                                                     |
| Static analysis  | Python standard library `ast`                                                          |
| AI model         | OpenAI Codex CLI `0.153.0` through its App Server (JSON-RPC over stdio)                |
| Isolation        | Docker with pinned `linux/arm64` images; FastAPI and Uvicorn run the target app inside |
| Dashboard        | FastAPI and Uvicorn backend; React 19, TypeScript and Vite frontend                    |
| Packaging        | setuptools wheel; PyInstaller executables with SHA-256 checksums                       |
| Quality and CI   | pytest, Ruff, ESLint, Prettier, Node test runner; GitHub Actions and CodeQL            |

## Project structure

```text
authzest/
├── src/authzest/
│   ├── cli.py            # Typer commands and interactive decisions
│   ├── parser/           # AST route and dependency discovery
│   ├── analyzer/         # No-follow input capture and declarations
│   ├── codex/            # Model contracts and the App Server client
│   ├── runner/           # repo-fix steps, A/B checks, original write and restore
│   └── api/              # FastAPI backend for the dashboard
├── runtime/              # Guest scripts and pinned image recipes for the containers
├── frontend/             # React + TypeScript (Vite) dashboard
├── examples/             # Demo apps for repo-fix and fixtures for scan
├── tests/                # pytest suite and fixtures
├── scripts/              # Runtime setup, release smoke checks, doc and format guards
├── docs/                 # Guides, references, release notes and Korean translations
└── .github/workflows/    # CI, native preview builds and the release pipeline
```

The Python package has about 40,000 lines in `src/`. Its only required runtime dependency is Typer,
and the parser uses nothing outside the standard library.

## Platform support

`repo-fix` needs two things from the host: a POSIX operating system, because it reads and writes
files only through no-follow file handles, and a Docker engine that runs `linux/arm64`, because the
pinned runtime images are built for that platform only.

| Host                                   | `repo-fix` and `repo-restore` | Notes                                                                             |
| -------------------------------------- | ----------------------------- | --------------------------------------------------------------------------------- |
| macOS on Apple silicon, Docker Desktop | ✅ Verified                   | Four real runs on the two examples                                                |
| Linux on arm64, Docker Engine          | ⚠️ Untested                   | Meets both requirements above; not run yet                                        |
| Intel or AMD (x86_64) Linux and macOS  | ❌ Not in 0.1.1               | The engine reports x86_64, and only `linux/arm64` images are pinned               |
| Windows                                | ❌ Not in 0.1.1               | Native Windows is refused by the file checks; WSL2 on x86_64 hits the image limit |

The static scan runs anywhere Python 3.12 does: it is pure Python, and the release executables for
Linux, macOS and Windows are built and smoke-tested in CI with `scan`. x86_64 support for `repo-fix`
is on the [roadmap](#original-goal-and-roadmap).

## Try it without Codex or Docker

These commands show that AuthZest works in a few minutes, with no model call, container or login.
The scan runs on any OS; the preview and the tests need macOS or Linux.

```bash
git clone https://github.com/casing1/authzest.git
cd authzest
python3.12 -m venv .venv
.venv/bin/python -m pip install -e '.[dev]'
.venv/bin/authzest scan examples/fastapi_inventory
.venv/bin/authzest repo-fix examples/external_notes_app --source app.py --policy policy.txt --model EXPLICIT_MODEL --preview-only
.venv/bin/python -m pytest tests/test_repository_http_*.py
```

- `scan` lists the example's three GET routes with their files, lines and registration IDs.
- `--preview-only` prints exactly what would be sent to Codex and the hashes your case file must
  carry. Nothing is sent or written.
- The tests cover the whole `repo-fix` path: 1,583 tests in under a minute.

On Windows, download the executable from the [release page](https://github.com/casing1/authzest/releases/latest) and run it with `scan PATH`.

## Quick start

Requirements: a host from the first two rows above, Python 3.12, Docker, Node.js 22.13+ (22.x) or 24
for the dashboard, and Codex CLI `0.153.0` signed in with your ChatGPT account. The commands below
use a POSIX shell (macOS Terminal or a Linux shell).

Install from the source checkout:

```bash
git clone https://github.com/casing1/authzest.git
cd authzest
python3.12 -m venv .venv
.venv/bin/python -m pip install -e '.[ui]'
npm --prefix frontend ci
npm --prefix frontend run build
```

Prepare the isolated runtime once. This downloads 14 pinned wheels and checks every byte, builds the
two container images without running any target code, and writes a private profile:

```bash
mkdir -p -m 700 ~/.authzest ~/.authzest/runtime
.venv/bin/python -m scripts.repository_http_runtime_setup wheels --output ~/.authzest/runtime/wheels
.venv/bin/python -m scripts.repository_http_runtime_setup build --wheelhouse ~/.authzest/runtime/wheels
.venv/bin/python -m scripts.repository_http_runtime_setup profile
```

Copy an example outside the repository and run the repair. Use a model ID your Codex account lists:

```bash
cp -R examples/external_notes_app ~/authzest-demo-notes
umask 077
.venv/bin/authzest repo-fix ~/authzest-demo-notes --source app.py --policy policy.txt --model EXPLICIT_MODEL --cases examples/external_notes_app/cases.json --runtime-profile ~/.authzest/runtime/runtime.json --json > ~/authzest-demo-result.json
```

The terminal asks for six codes: share, copy, run-before, apply-private, run-after and
apply-original. Type the whole quoted phrase; Enter declines, and each code expires after 300
seconds. To undo the write later:

```bash
.venv/bin/authzest repo-restore "$(.venv/bin/python -c "import json, pathlib; print(json.loads(pathlib.Path('~/authzest-demo-result.json').expanduser().read_text())['original']['record_path'])")"
```

To see the saved result, start the dashboard, open [http://127.0.0.1:8000](http://127.0.0.1:8000),
choose Workflow results and select `~/authzest-demo-result.json`:

```bash
.venv/bin/authzest ui --workspace examples/fastapi_inventory
```

The [course walkthrough](docs/guides/COURSE_DEMO.md) explains what to show at each step.

## Reading the result

| Status                  | Meaning                                                               |
| ----------------------- | --------------------------------------------------------------------- |
| `original-applied`      | Both checks matched your cases and the original now holds the repair. |
| `original-declined`     | Both checks matched; you chose to keep the original unchanged.        |
| `before-not-reproduced` | The original did not show the defect your regression case describes.  |
| `after-not-verified`    | The repair broke or failed at least one reviewed case.                |
| `poc-not-covered`       | The model's PoC differs from your designated regression request.      |
| `original-conflict`     | The file or policy changed after capture, so nothing was written.     |

Every status that stops before the write leaves the original untouched; a failure during the write
reports `original-recovery-required` with the restore command. `verified_fix: true` means the after
check matched your reviewed cases; it says nothing about requests you did not write down.

## Use it on your own file

Run `repo-fix` with `--preview-only` first. It reads the two files, shows exactly what would be
shared and prints the `case_basis` your case file must copy. Then write 4–8 cases covering the
owner, a non-owner (the regression), an anonymous caller and normal use. The
[external fix guide](docs/guides/REPOSITORY_HTTP_FIX.md) has the case format.

## Technical design

This section describes how 0.1.1 is built. The [reference documents](docs/README.md) give the full
contracts.

### The parser

The parser reads source with Python's standard `ast` module. It never imports or runs the scanned
code. The [parser reference](docs/reference/PARSER_SCOPE.md) lists every supported form; in short:

- **Owners.** Only objects built from a recognized `fastapi` import count as applications or routers,
  including import aliases such as `APIRouter as Router`. A method named `get` on another object is
  ignored.
- **Routes.** Decorators `get`, `post`, `put`, `patch`, `delete`, `options` and `head` with one literal
  path string. Each route keeps its method, function, file and line.
- **Prefixes.** Literal `APIRouter(prefix=...)` and `include_router(..., prefix=...)` values are joined
  exactly, across nested and repeated mounts. Imports between files are resolved from a module index of
  the scanned tree, never from `sys.path` or installed packages.
- **Dependencies.** `Depends` and `Security` calls in parameter defaults, `Annotated` metadata and
  decorator `dependencies` lists, plus those inherited from the application, router and include site.
- **No guessing.** A dynamic path, conditional registration, import cycle or unknown argument produces a
  diagnostic code and marks the report `partial` instead of an invented route.
- **Identity.** Each registration gets `route-` + SHA-256 of its canonical JSON evidence, so moving or
  changing a declaration changes its ID.

`repo-fix` runs the same parser on the selected file, and the routes it finds are part of the evidence
sent to the model.

### Input capture and identities

- The source (≤16 KiB) and policy (≤8 KiB) are read through no-follow file handles relative to an
  opened directory, so a symlink or swapped path cannot redirect the read.
- Every request, response, case set, plan and phase result is identified by SHA-256 over canonical
  JSON: sorted keys, compact separators, no `NaN`, and duplicate keys rejected while parsing.
- The case file's `basis` repeats the hashes of the exact source and policy bytes. Editing either file
  changes the hashes, and the old case file is then refused.

### The model contract

AuthZest talks to Codex through the App Server protocol, JSON-RPC over stdio
(`codex app-server --listen stdio://`), with Codex CLI pinned to `0.153.0`.

- **Session settings.** Each request uses a new ephemeral thread with a read-only sandbox and no
  network. Web search, tools, memories, history and model fallback are turned off. AuthZest checks that
  the thread reports these settings back before it sends the prompt.
- **What is sent.** The selected file, the policy, the parser's route evidence, the HTTP interface and
  fixed instructions. The reviewed cases and their expected answers are never sent.
- **Output schema.** The model must return one JSON object (≤256 KiB) that matches a strict schema:
  - `status` is one of `proposed-change`, `no-change`, `unknown` or `refused`.
  - `before_sha256` must equal the hash of the current file, so a repair written for another version is
    refused.
  - `after_text` (≤16 KiB) must parse with `ast.parse`, stay within 4,096 AST nodes and depth 64, and
    differ from the original.
  - The PoC is data: one `GET`, a literal relative path, and at most three headers chosen from
    `x-user`, `x-user-id` and `x-role`, each value starting with `test-`.

### Isolated A/B checks

Each check runs on a fresh private copy, never on your original file. Two containers take part:

| Role | What it runs                                                                                                                         | Limits                         |
| ---- | ------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------ |
| A    | Your app under Uvicorn on `127.0.0.1:8765`, lifespan off, no authentication overrides; read-only source mount; network `none`        | 512 MiB, 1 CPU, 64 processes   |
| B    | The request relay; no file mounts; joins only A's network namespace; receives the case requests on stdin, never the expected answers | 128 MiB, 0.5 CPU, 32 processes |

Both containers run as UID 65532 with a read-only root file system, all Linux capabilities dropped,
`no-new-privileges`, no published ports, no logs and a `noexec` temporary directory. The two images are
built once from a Python base pinned by digest and 14 wheels installed offline with
`pip --require-hashes`, and containers are created with `--pull=never`. Before each phase, AuthZest
checks the Docker engine and both image IDs against the saved runtime profile.

A phase has 40 seconds, of which setup may use at most 10; cleanup then gets 10 more seconds. B opens
one new connection per case, follows no redirects and makes no retries. Both containers must be removed
and the removal confirmed.

### Decision rules

1. **PoC coverage.** The model's PoC, with its headers turned into a map, must equal the designated
   regression request exactly. Otherwise the run stops with `poc-not-covered`.
2. **Case outcome.** A response must have a 2xx or 4xx status. Its status and body, as canonical JSON,
   must equal the expected answer for that phase byte for byte, so `true`, `1` and `1.0` stay distinct.
3. **Before passes** when every case matches its before answer, cleanup is confirmed, and the regression
   case's response differs from its after answer. That last part proves the defect was really there.
4. **After passes** when every case matches its after answer and cleanup is confirmed.
5. `verified_fix` is `true` only when both phases pass.

### Consent gates

Each of the six steps prints a code made of the action name and six random hex digits from Python's
`secrets` module, such as `run-before 11a9a5`. Only that exact phrase continues. Enter declines, and the
code expires after 300 seconds.

### Writing the original and recovery

1. Save a private recovery folder under `~/.authzest/recovery/` with the original bytes, the repaired
   bytes and a record of intent, and sync it to disk.
2. Write the repair to a temporary file in the same directory through the opened directory handle,
   then copy the original's mode, group and extended attributes onto it.
3. Re-read the original. If its bytes or file identity (device, inode, mode, owner, links, size and
   timestamps) changed since capture, stop with `original-conflict`.
4. Rename the temporary file over the original in one atomic step, sync the directory, then read the
   file back and compare bytes and metadata.
5. `authzest repo-restore` puts the backup back only while the file still holds exactly the repaired
   bytes. Any later edit makes it refuse, so your own changes are never overwritten.

### Testing

- 10,980 pytest tests in 201 files cover the parser, contracts, App Server protocol handling, phases,
  file safety and the CLI.
- Node tests cover the dashboard, the documentation checker and the formatter guard.
- CI runs on every pull request: the Python suite and frontend checks on Linux, portable checks on
  Windows, and CodeQL.
- The real-model runs in the [demo table](#demo) cover the full flow end to end.

## Scope and limits

- One flat `.py` application file (≤16 KiB) with a module-level `app`, plus a policy file (≤8 KiB).
- Only packages in the pinned image (FastAPI, Starlette, Pydantic, Uvicorn and their dependencies);
  in-memory data, no database, external service, environment configuration or startup lifespan.
- GET object ownership only, with relative paths without query strings and synthetic `x-user`,
  `x-user-id` or `x-role` headers. `Authorization`/JWT, cookies and real logins are not exercised.
- JSON or empty responses up to 4 KiB. You write the expected answers, and the model's PoC must
  equal your designated regression request.
- Matching cases are finite observations. Multi-file projects, routers in other modules,
  database-backed dependencies and other HTTP methods are not supported in 0.1.1.
- External repair runs from the source checkout or a wheel built from it. The standalone executables
  on the release page cover static scanning and offline previews only.

## Other features

- Static scan: `authzest scan PATH` lists FastAPI and router routes, prefixes and dependencies
  without importing or running the code, as readable text or JSON. It works on Linux, macOS and
  Windows.
- Dashboard: browse a static inventory and open saved results read-only.
- Owner-read example: an earlier, fully guided repair of a bundled archived-note scenario, available
  in the CLI and an opt-in GUI workspace. See the [result viewer guide](docs/guides/RESULT_VIEWER.md).

## Original goal and roadmap

AuthZest set out to analyze general FastAPI projects for authorization flaws and patch them
automatically. Running AI-written code safely and judging its fix against independent answers
turned out to need most of the effort, so 0.1 covers one class of defect and verifies every step
of it.

1. A route → dependency → handler → data-access graph across files, building on the existing scan.
2. Multi-file proposals that choose their context from that graph.
3. Automatic runtime setup for real projects: dependencies, databases and data seeding.
4. Authentication adapters, such as JWT test identities, and other HTTP methods.
5. `linux/amd64` runtime images, so `repo-fix` also runs on Intel and AMD machines, including
   Windows through WSL2.

## Development and verification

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

CI runs the Python suite, the frontend checks and CodeQL on every pull request, plus a Windows job
for the portable checks. See [Contributing](CONTRIBUTING.md) and the
[documentation index](docs/README.md).

## Open source used

AuthZest copies no code from other projects. It depends on these open-source packages, each under
its own license:

| Component                             | License                               | Role                                             |
| ------------------------------------- | ------------------------------------- | ------------------------------------------------ |
| Typer, Click, Rich                    | MIT, BSD-3-Clause                     | CLI                                              |
| FastAPI, Starlette, Pydantic, Uvicorn | MIT, BSD-3-Clause                     | Dashboard API and the target-app container       |
| React                                 | MIT                                   | Dashboard, compiled into the built assets        |
| Vite, TypeScript, ESLint, Prettier    | MIT, Apache-2.0                       | Frontend build and quality tools, not shipped    |
| PyInstaller                           | GPL-2.0 with the bootloader exception | Standalone executables                           |
| pytest, Ruff                          | MIT                                   | Tests and linting                                |
| OpenAI Codex CLI                      | Apache-2.0                            | External tool, not bundled; runs with your login |
| Docker                                | Its own terms                         | External tool, not bundled                       |

The [third-party list](docs/reference/THIRD_PARTY.md) has every package, its license and where it is
used.

## References

- OWASP API Security Top 10 2023, [API1: Broken Object Level Authorization](https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/): the class of
  defect that `repo-fix` targets.
- MITRE [CWE-639: Authorization Bypass Through User-Controlled Key](https://cwe.mitre.org/data/definitions/639.html).
- [FastAPI documentation](https://fastapi.tiangolo.com/) for routes, dependencies and headers.
- Python [`ast` module documentation](https://docs.python.org/3.12/library/ast.html) for the parser.
- [Docker documentation](https://docs.docker.com/) for container isolation, networking and image
  building.
- [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
  [Semantic Versioning](https://semver.org/spec/v2.0.0.html) for release records.

All code in this repository was written for AuthZest; no code was copied from other projects. The
open-source packages it depends on are listed in [Open source used](#open-source-used) and, in full,
in the [third-party list](docs/reference/THIRD_PARTY.md).

AI coding assistants helped in developing this project.

## License

AuthZest is released under the [MIT License](LICENSE), Copyright (c) 2026 AuthZest contributors.
Its dependencies and bundled runtime components keep their own licenses, listed in
[Open source used](#open-source-used).

## Security

The [security policy](SECURITY.md) explains how to report a problem and the `repo-fix` boundaries.
