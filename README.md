<p align="center">
  <img src="docs/assets/authzest-banner.png" alt="AuthZest, source-aware authorization testing" width="100%">
</p>

<p align="center">
  <strong>AI repairs for FastAPI authorization bugs, proven in isolated containers before they touch your code.</strong>
</p>

<p align="center">
  <a href="https://github.com/casing1/authzest/actions/workflows/ci.yml"><img src="https://github.com/casing1/authzest/actions/workflows/ci.yml/badge.svg?branch=main" alt="CI"></a>
  <a href="https://github.com/casing1/authzest/releases/tag/v0.1.0"><img src="https://img.shields.io/github/v/release/casing1/authzest?label=release&color=2ea44f" alt="Release"></a>
  <img src="https://img.shields.io/badge/python-3.12-3776AB?logo=python&logoColor=white" alt="Python 3.12">
  <img src="https://img.shields.io/badge/target-FastAPI-009688?logo=fastapi&logoColor=white" alt="Target: FastAPI">
  <img src="https://img.shields.io/badge/OWASP-API1%3A2023%20BOLA-E34F26" alt="OWASP API1:2023, broken object level authorization">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license"></a>
</p>

<p align="center">
  <a href="#how-it-works">How it works</a> ·
  <a href="#demo">Demo</a> ·
  <a href="#platform-support">Platform support</a> ·
  <a href="#quick-start">Quick start</a> ·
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

**AuthZest 0.1.0 was released on 2026-11-26.**
[Release and downloads](https://github.com/casing1/authzest/releases/tag/v0.1.0) ·
[Release notes](docs/releases/0.1.0.md) · [Changelog](CHANGELOG.md)

## Highlights

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🧪 Your cases decide</h3>
      The bug must reproduce before the repair, and every case must match its expected answer after
      it. Only the cases you reviewed count; the model's explanation plays no part in the verdict.
    </td>
    <td width="50%" valign="top">
      <h3>📦 Isolated runs</h3>
      Before and after checks run the target in pinned containers with the network off and files
      read-only. Your expected answers never leave your machine.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>✋ You approve each step</h3>
      Sharing, copying, each container run and each write wait for a one-time code you type. Enter
      declines, and every code expires after 300 seconds.
    </td>
    <td width="50%" valign="top">
      <h3>↩️ Safe to undo</h3>
      The original is replaced atomically after an edit-conflict check, with a backup and a
      recovery record, and <code>authzest repo-restore</code> puts it back.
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

## Platform support

`repo-fix` needs two things from the host: a POSIX operating system, because it reads and writes
files only through no-follow file handles, and a Docker engine that runs `linux/arm64`, because the
pinned runtime images are built for that platform only.

| Host                                   | `repo-fix` and `repo-restore` | Notes                                                                             |
| -------------------------------------- | ----------------------------- | --------------------------------------------------------------------------------- |
| macOS on Apple silicon, Docker Desktop | ✅ Verified                   | Four real runs on the two examples                                                |
| Linux on arm64, Docker Engine          | ⚠️ Untested                   | Meets both requirements above; not run yet                                        |
| Intel or AMD (x86_64) Linux and macOS  | ❌ Not in 0.1.0               | The engine reports x86_64, and only `linux/arm64` images are pinned               |
| Windows                                | ❌ Not in 0.1.0               | Native Windows is refused by the file checks; WSL2 on x86_64 hits the image limit |

The static scan runs anywhere Python 3.12 does: it is pure Python, and the release executables for
Linux, macOS and Windows are built and smoke-tested in CI with `scan`. x86_64 support for `repo-fix`
is on the [roadmap](#original-goal-and-roadmap).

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

## Scope and limits

- One flat `.py` application file (≤16 KiB) with a module-level `app`, plus a policy file (≤8 KiB).
- Only packages in the pinned image (FastAPI, Starlette, Pydantic, Uvicorn and their dependencies);
  in-memory data, no database, external service, environment configuration or startup lifespan.
- GET object ownership only, with relative paths without query strings and synthetic `x-user`,
  `x-user-id` or `x-role` headers. `Authorization`/JWT, cookies and real logins are not exercised.
- JSON or empty responses up to 4 KiB. You write the expected answers, and the model's PoC must
  equal your designated regression request.
- Matching cases are finite observations. Multi-file projects, routers in other modules,
  database-backed dependencies and other HTTP methods are not supported in 0.1.0.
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
turned out to need most of the effort, so 0.1.0 covers one class of defect and verifies every step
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

## Security, references and license

- [Security policy](SECURITY.md), including the `repo-fix` boundaries.
- [References and third-party software](docs/reference/THIRD_PARTY.md): no copied code; dependencies
  and bundled runtime components keep their own licenses.
- [MIT license](LICENSE).
