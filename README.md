# 🪄 paper-setup

**한국어** · [English](README.en.md)

**AI 논문 작성 환경을 20분 만에 세팅하는 설치 마법사 — Claude Code용**

링크 하나를 복사해 Claude Code에 붙여넣으면, 논문 폴더와 작업 규칙, Zotero 연결까지 알아서 세팅합니다. 문헌 정리에서 초안, 투고 규격, 심사위원 답변, 인용 검증까지 한 흐름으로 이어지고, 확인하지 못한 인용은 `[unverified]`로 남깁니다.

`Claude Code Pro 이상` · `한국어 / English / 日本語 / 中文` · [설치](#설치-20분) · [변경 기록](CHANGELOG.md)

[![release](https://img.shields.io/github/v/release/hungryangel/claude-paper-setup?label=release)](https://github.com/hungryangel/claude-paper-setup/releases) [![license](https://img.shields.io/github/license/hungryangel/claude-paper-setup)](LICENSE)

> [!NOTE]
> 개인이 만든 무료 도구입니다. Anthropic과 무관하고, AI가 읽은 파일은 모델 제공사로 전송됩니다. 심사 중인 원고는 시작할 때 먼저 알리고, 원문을 공유할지는 직접 고르시게 합니다.

![paper-setup 설치·사용 흐름](assets/paper-setup-flow.png)

## 왜 paper-setup인가

일반 AI 채팅은 어제 읽은 논문을 잊고, 숫자를 확인하지 않고, 탭을 닫으면 거기서 끝납니다. paper-setup은 논문 한 편이 끝날 때까지 이어지도록 만들었어요.

| | 일반 AI 채팅 | paper-setup |
| --- | --- | --- |
| **기억** | 세션마다 백지에서 시작 | 논문 폴더·작업 규칙·서지가 남아 다음 세션이 이어받음 |
| **숫자와 인용** | 그럴듯한 문장 | 존재 → 메타데이터 → 쪽수 3단 대조, 확인 못 하면 `[unverified]` |
| **투고** | 저널마다 손으로 규격 맞춤 | 투고 규격과 심사 답변 대응표를 같은 흐름에서 |
| **기밀** | 일단 붙여넣고 봄 | 심사 중 원고는 첫 두 문장으로 먼저 알리고 외부 조회 중단 |
| **언어** | 영어 안내 위주 | 한국어·영어·일본어·중국어가 같은 규칙으로 |

## 무엇이 들어 있나

- **SKILL.md** — 마법사의 본체. 질문 몇 개로 시작해 폴더 구조와 작업 규칙을 만듭니다.
- **references/setup-wizard.md** — 설치 대화의 순서와 되묻는 말.
- **references/languages.md** — 네 개 국어의 표기와 문장 톤.
- **references/journal-formatting.md** — 저널별 투고 규격 체크리스트.
- **references/citation-verification.md** — 인용 3단 검증 절차.
- **references/response-to-reviewers.md** — 심사위원 답변과 수정 대응표.
- **references/prompts.md** — 단계마다 붙여넣는 프롬프트 모음.

## 설치 (20분)

### 방법 A — 링크로 한 번에

Claude Code를 열고 아래 한 줄을 붙여넣으세요.

```
이 저장소의 paper-setup 폴더를 ~/.claude/skills/paper-setup 으로 복사하고, SKILL.md를 읽고 내 논문 작성 환경을 세팅해 줘
https://github.com/hungryangel/claude-paper-setup
```

### 방법 B — 직접 내려받기

1. [최신 릴리스](https://github.com/hungryangel/claude-paper-setup/releases/latest)에서 `paper-setup-v2.0.2.zip`을 받습니다.
2. 압축을 풀어 `paper-setup` 폴더를 아래 위치에 넣습니다.
   - macOS · Linux: `~/.claude/skills/paper-setup`
   - Windows: `%USERPROFILE%\.claude\skills\paper-setup`
3. Claude Code를 다시 열고 "내 논문 작성 환경 세팅해 줘"라고 말합니다.

처음 세팅은 25~40분, 이미 쓴 원고가 있으면 5분쯤 걸립니다.

설치가 끝나면 마법사가 **무엇이 실제로 설치됐는지** 표로 보여 줍니다 — 항목·버전·상태(설치됨 / 연결됨 / 건너뜀 / 실패)를 한 표로 확인하고, 같은 표가 작업 폴더의 `paper-setup-log.md`에 그대로 남습니다. 빠졌거나 연결되지 않은 항목은 바로 다음 한 수도 함께 알려 줍니다.

## v2에서 달라진 것

- **네 개 국어** — 영어 논문을 쓰는데 안내가 한국어뿐이던 문제를 없앴습니다.
- **투고 규격** — 저널마다 다른 양식을 손으로 맞추지 않아도 됩니다.
- **심사위원 답변** — 코멘트를 항목별 대응표로 정리합니다.
- **인용 검증** — 존재·메타데이터·쪽수를 대조하고, 확인 못 한 것은 `[unverified]`로 남깁니다.
- **기밀 게이트** — 심사 중 원고는 첫 두 문장으로 먼저 알리고 외부 조회를 멈춥니다.
- **설치 확인** — 설치하는 동안 항목마다 진행 상황을 한 줄씩 알리고, 끝나면 설치 목록·버전·상태 표를 보여 주고 로그에 남깁니다. 첫 세팅에서 빠진 것을 나중에야 알게 되는 일을 줄입니다.

## 안심하세요 — 그리고 한계

> [!NOTE]
> 이 도구는 논문을 대신 써 주지 않습니다. 근거를 대지 못하는 문장은 만들지 않고, 확인하지 못한 인용은 숨기지 않고 표시합니다. 그게 이 도구의 규칙입니다.

- **내 컴퓨터에서 돕니다** — 설치 파일은 `~/.claude/skills/paper-setup`에 있고, 실행 파일은 없습니다.
- **원고는 내 폴더에** — 작업 폴더와 서지는 내 컴퓨터나 내 구글 드라이브에 남습니다.
- **다만 AI가 읽은 파일은** — 모델 제공사로 전송됩니다. 심사 중인 원고는 이 점을 먼저 알리고 원문 공유 여부를 직접 고르시게 합니다.
- **비영리** — `paper-wiki`는 비상업적 연구·학습 용도로만 무료입니다.

## 저장소 파일

```
paper-setup/          스킬 본체 (SKILL.md + references 6개)
assets/               흐름도 이미지
legacy/               v1 마법사 (참고용)
CHANGELOG.md          버전별 변경 기록
```

## 라이선스

MIT. 개인적으로 고쳐 쓰셔도 되고, 회사에서 쓰셔도 됩니다. 다만 이 도구가 만들어 준 결과의 책임은 사용자에게 있습니다.
