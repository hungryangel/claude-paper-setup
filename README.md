# Claude Paper Setup Wizard

논문을 처음 쓰는 사람을 위한 **Claude Code 설치 마법사**입니다.

AI에게 논문을 대신 써 달라고 하는 것이 아니라, **읽은 논문을 근거로 내가 쓰는 것을 AI가 거들게** 만드는 환경을 20~40분에 세팅합니다.

```
이 파일 읽고 내 컴퓨터에 논문 작성 환경 설치 마법사 시작해줘
```

## 무엇을 해 주나

- **OS 자동 판별** — macOS·Windows·Linux를 묻지 않고 확인합니다.
- **Zotero·구글 드라이브 자동 설치** — `brew`/`winget`으로 설치하고 앱을 띄웁니다. 로그인·약관·관리자 암호는 사용자가 직접 합니다.
- **논문 작업 폴더 생성** — `01_papers/`, `02_notes/`, `03_draft/`, `04_figures/`, `05_refs/`와 `CLAUDE.md` 규칙 파일.
- **선택 도구 설치** — paper-wiki, zotero-mcp, arxiv-mcp-server, superpower-writing, hwp-mcp(한글) 중 필요한 것만.
- **동작 확인** — 실패한 항목을 숨기지 않고 `paper-setup-log.md`에 남깁니다.

## 요구사항

- **Claude Code (Pro 이상)** — 무료 플랜에서는 동작하지 않습니다.
- Python 3.10+, Git, Node.js LTS (일부 선택 도구)
- 인터넷 연결, 여유 디스크 2GB 이상

## 사용법

1. 이 저장소에서 [`claude-paper-setup-wizard.md`](./claude-paper-setup-wizard.md)를 내려받습니다.
2. Claude Code를 열고 파일을 끌어다 놓습니다.
3. 아래 문장을 그대로 입력합니다.

```
이 파일 읽고 내 컴퓨터에 논문 작성 환경 설치 마법사 시작해줘
```

4. 환경 진단 → 질문 6개(전공 / 문서 형식 / 저장 위치 / Zotero / 상업적 목적 / 추가 도구) → 자동 설치 순서로 진행됩니다.

## 안전과 한계

- **비밀번호를 받지 않습니다.** Zotero·구글 드라이브 로그인과 약관 동의·관리자 암호는 사용자가 직접 합니다.
- **결제·유료 가입을 하지 않습니다.** 유료 서비스는 비교표로만 안내합니다.
- **PDF·원고를 밖으로 보내지 않습니다.** 모든 파일은 내 컴퓨터 또는 내 구글 드라이브에 남습니다.
- **논문을 대신 써 주지 않습니다.** 초안은 사용자가 쓰고, AI는 구조·근거·검증을 돕습니다.
- **paper-wiki는 비영리만** — PolyForm Noncommercial 1.0.0. 상업적 결과물에는 zotero-mcp만 쓰세요.
- 이 문서는 설치 안내이며, 논문의 내용·인용·윤리 판단을 보증하지 않습니다.

## 구성

| 파일 | 설명 |
| --- | --- |
| `claude-paper-setup-wizard.md` | Claude Code가 읽고 실행하는 설치 마법사 본문 (1,300줄+) |
| `THIRD_PARTY.md` | 설치를 안내하는 제3자 도구의 라이선스와 링크 |
| `CHANGELOG.md` | 변경 기록 |

## 라이선스

이 문서는 **MIT License**입니다. 설치를 안내하는 제3자 도구는 각자의 라이선스를 따릅니다. [`THIRD_PARTY.md`](./THIRD_PARTY.md)를 확인하세요.
