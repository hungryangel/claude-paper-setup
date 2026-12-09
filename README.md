# paper-setup — 논문 작성 환경 + 인용 검증 스킬 (AI 에이전트용)

AI 에이전트(Claude Code, Codex, Cursor, VS Code) 안에 **근거 중심의 논문 작성 환경**을 세우고, 연구 질문부터 문헌 검토·초안·투고 규격·심사위원 답변·인용 검증까지 끝까지 끌고 가는 무료 스킬입니다. MIT 라이선스, 무료.

> **In short (English)** — `paper-setup` is a free, MIT-licensed skill for AI agents. It sets up an evidence-first paper-writing workspace (Zotero-connected, paper folder and project rules), runs the writing stages in English · 한국어 · 日本語 · 中文, and handles the last mile: journal submission formatting, point-by-point reviewer responses and a three-pass citation check. Plain Markdown, no scripts. Requires an agent on a paid plan (Claude Code Pro or above, or an equivalent).

---

## 무엇을 하는가

1. **환경을 세운다** — 컴퓨터 상태를 읽고 Zotero를 설치·연결하고, 논문 폴더(`01_papers` … `05_refs`)와 "라이브러리에 있는 문헌만 인용하라"는 프로젝트 규칙 파일을 만듭니다. 설치는 동의를 받은 뒤에만 진행하고, 무엇을 어디에 쓸지 먼저 한 줄로 알려 줍니다.
2. **글쓰기 단계를 굴린다** — 질문 → 문헌 → 데이터 → 초안 → 검증. 각 단계마다 사용자 자료 밖으로 나가지 않게 묶는 복사·붙여넣기 프롬프트가 있고, 지시 언어와 원고 언어를 따로 고를 수 있습니다.
3. **마지막 구간을 맡는다** — 투고 규격(저널 프로필·참고문헌 스타일·선언문·익명화·커버레터), 심사위원 코멘트에 대한 항목별 답변과 수정 대응표, DOI 레지스트리와 디스크의 PDF를 대조하는 인용 3단 검증(존재 → DOI·메타데이터 → 인용문·페이지)과 철회 논문 확인.

AI가 논문을 대신 써 주지는 않습니다. 인용·페이지·표본 수·p값을 지어내지 않고, 확인 못 한 인용은 `[unverified]`, 근거 없는 문장은 `[needs evidence]`로 남깁니다.

## 설치

이 저장소의 `paper-setup/` 폴더가 스킬 폴더 그 자체입니다(`SKILL.md`가 폴더 맨 위에 있음). 실행 파일은 없고 Markdown과 라이선스 문서뿐이므로, 폴더를 에이전트가 스킬을 읽는 위치에 복사하면 끝입니다.

**Claude Code — 개인 스킬(`~/.claude/skills/`, 모든 프로젝트에서 사용)**

```bash
git clone https://github.com/hungryangel/claude-paper-setup.git
mkdir -p ~/.claude/skills
cp -R claude-paper-setup/paper-setup ~/.claude/skills/paper-setup
```

Windows(PowerShell):

```powershell
git clone https://github.com/hungryangel/claude-paper-setup.git
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills" | Out-Null
Copy-Item -Recurse "claude-paper-setup\paper-setup" "$env:USERPROFILE\.claude\skills\paper-setup"
```

`~/.claude/skills/paper-setup/SKILL.md`가 생겼는지 확인하고 Claude Code를 새로 켜면 준비 끝입니다. 그 저장소에서만 쓰려면 `.claude/skills/paper-setup/`에 두면 됩니다.

**다른 에이전트(Codex, Cursor, VS Code)** — 같은 Markdown 묶음이라, 그 에이전트가 스킬을 읽는 위치에 같은 폴더를 두거나 `paper-setup/SKILL.md`를 읽히면 됩니다.

Zotero·`zotero-mcp`·`paper-wiki` 같은 도구는 사용자가 직접 미리 깔 필요가 없습니다. 스킬이 컴퓨터 상태를 확인하고, 설치 전에 원본·버전·바뀌는 내용을 알린 뒤 동의를 받아 설치합니다. 로그인과 관리자 암호는 사용자가 직접 합니다.

## 사용

설치 뒤 에이전트에게 이렇게 말하면 됩니다.

```text
Use the paper-setup skill. Set up my paper writing environment. My field is <전공>.
```

```text
Use the paper-setup skill. My manuscript is already written — format it for <journal> and check every citation.
```

원고가 이미 있으면 세팅 질문을 건너뛰고 요청한 작업(투고 규격, 심사위원 답변, 인용 검증)으로 바로 갑니다.

## 지원 언어

**English · 한국어 · 日本語 · 中文** — 지시 언어와 논문 언어는 따로 고릅니다. 한국어로 진행하면서 영어 SCI/SSCI 원고를 쓰는 조합도 됩니다.

## 걸리는 시간

- 처음 세팅(Zotero 연결·폴더·규칙 파일·검증 5단계까지): **25~40분**
- 이미 원고가 있어 투고 규격·심사 답변·인용 검증만 할 때: **5분**

## 정직 고지

- **AI가 읽은 파일은 로컬 PDF를 포함해 호스팅 모델 제공사로 전송됩니다.** 내 컴퓨터에서만 처리되는 것이 아닙니다. 스킬은 파일을 요청하기 전에 어디로 가는지 한 줄로 먼저 알리고, 기밀·심사 중 원고에는 외부 검색·DOI 조회를 멈춘 상태로 `not checked`를 보고합니다.
- **Anthropic과 무관한 개인 제작물입니다.** Claude Code는 이 스킬이 함께 동작하는 도구 중 하나일 뿐이고, 공식 제품·보증이 아닙니다. 에이전트 부분은 **Claude Code Pro 이상(또는 동등한 유료 플랜)** 이 필요합니다. Zotero는 무료입니다.

## 더 보기

- [`paper-setup/README.md`](./paper-setup/README.md) — 스킬 본문 소개, 단계별 제공 내용, 지키는 규칙과 거부하는 것
- [`paper-setup/SKILL.md`](./paper-setup/SKILL.md) — 워크플로 본문 (여기서 시작)
- [`paper-setup/THIRD_PARTY.md`](./paper-setup/THIRD_PARTY.md) — 함께 설치되는 외부 도구와 라이선스
- [`CHANGELOG.md`](./CHANGELOG.md) — 변경 기록
- [`legacy/claude-paper-setup-wizard-v1.md`](./legacy/claude-paper-setup-wizard-v1.md) — v1.0.0 마법사 원문 (v2에서 `paper-setup/`으로 대체됨, 기존 사용자용으로 보존)

## 파일 구조

```text
claude-paper-setup/
├── paper-setup/                 v2.0.0 스킬 (SKILL.md, README.md, THIRD_PARTY.md, LICENSE, references/ 6개)
├── legacy/
│   └── claude-paper-setup-wizard-v1.md
├── README.md                    이 문서
├── CHANGELOG.md
├── THIRD_PARTY.md               v1 기준 문서 (v2는 paper-setup/THIRD_PARTY.md)
└── LICENSE                      MIT
```

## 라이선스

MIT — [`LICENSE`](./LICENSE), 스킬 폴더 안에도 [`paper-setup/LICENSE`](./paper-setup/LICENSE)가 있습니다. 함께 설치되는 외부 도구는 각자의 라이선스를 따릅니다. 그중 `paper-wiki`는 **PolyForm Noncommercial 1.0.0**이라 비영리 연구(학위논문·학술논문·개인 학습)에만 설치되고, 회사 보고서·컨설팅 납품·유료 강의에는 설치되지 않습니다. 스킬이 묻고, 짐작하지 않습니다.
