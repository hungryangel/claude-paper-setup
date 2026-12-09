# 🪄 paper-setup

**한국어** · [English](README.en.md)

**AI 논문 작성 환경을 20분 만에 세팅하는 설치 마법사 — Claude Code용**

링크 하나를 복사해 Claude Code에 붙여넣으면, 논문 폴더와 작업 규칙, Zotero 연결까지 알아서 세팅합니다. 문헌 정리에서 초안, 투고 규격, 심사위원 답변, 인용 검증까지 한 흐름으로 이어지고, 확인하지 못한 인용은 `[unverified]`로 남깁니다.

`Claude Code Pro 이상` · `한국어 / English / 日本語 / 中文` · [설치](#설치-20분) · [변경 기록](CHANGELOG.md)

[![release](https://img.shields.io/github/v/release/hungryangel/claude-paper-setup?label=release)](https://github.com/hungryangel/claude-paper-setup/releases) [![license](https://img.shields.io/github/license/hungryangel/claude-paper-setup)](LICENSE)

> [!NOTE]
> 개인이 만든 무료 도구입니다. Anthropic과 무관하고, AI가 읽은 파일은 모델 제공사로 전송됩니다. 심사 중인 원고는 시작할 때 먼저 알리고, 원문을 공유할지는 직접 고르시게 합니다.

![paper-setup 설치·사용 흐름](assets/paper-setup-flow.png)

## 이런 분께 딱 맞습니다

- **연구실에 막 들어갔거나, 선행연구 정리가 막막한 신입 대학원생·연구자** — 읽어야 할 PDF는 쌓였는데 어디서부터 정리할지 모르겠다면, 논문 폴더와 문헌 노트 구조를 먼저 만들어 두고 "이 PDF 3편에서 연구 공백부터 뽑아 줘"로 시작하면 됩니다.
- **AI가 없는 인용을 지어낼까 봐 검증이 필요한 분** — 초안에 붙인 인용을 존재 → 메타데이터 → 쪽수 3단으로 대조하고, 확인하지 못한 것은 `[unverified]`로 남깁니다. 지어내지 않는 것이 이 도구의 규칙입니다.
- **코딩 없이 폴더와 참고문헌부터 깔끔하게 세팅하고 싶은 분** — 명령어를 외울 필요 없이 링크 한 줄을 붙여넣으면, Zotero 서재 연결과 논문 폴더·작업 규칙 파일까지 만들어 줍니다.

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

### 준비물 — Python은 없어도 됩니다

| 필요한 것 | 없으면 |
| --- | --- |
| Claude Code Pro 이상 | 이 도구의 전제입니다 |
| Zotero (무료) | 서재 연결만 건너뛰고 나머지는 그대로 진행합니다 |
| Python 3.10+ — **선택** | `paper-wiki`(인용 위키), 통계·차트, `hwpx-plugin`(한글 문서 선택 도구)만 못 씁니다. **문헌 정리·폴더 생성·Zotero 연결·인용 3단 검증만 쓸 때는 Python 없이도 핵심 기능이 그대로 동작합니다** |

Zotero 연결 도구(`zotero-mcp-server`)는 `uv`로 설치하고, `uv`는 시스템에 Python이 없으면 필요한 버전을 스스로 받아 옵니다. Python 3.10+가 필요한 것은 위에 적은 선택 도구들이고, 없으면 마법사가 그 항목만 `건너뜀`으로 적고 나머지를 계속합니다.

### 방법 A — 링크로 한 번에

Claude Code를 열고 아래 한 줄을 붙여넣으세요.

```
이 저장소의 paper-setup 폴더를 ~/.claude/skills/paper-setup 으로 복사하고, SKILL.md를 읽고 내 논문 작성 환경을 세팅해 줘
https://github.com/hungryangel/claude-paper-setup
```

### 방법 B — 직접 내려받기

1. [최신 릴리스](https://github.com/hungryangel/claude-paper-setup/releases/latest)에서 `paper-setup-v2.0.4.zip`을 받습니다.
2. 압축을 풀어 `paper-setup` 폴더를 아래 위치에 넣습니다.
   - macOS · Linux: `~/.claude/skills/paper-setup`
   - Windows: `%USERPROFILE%\.claude\skills\paper-setup`
3. Claude Code를 다시 열고 "내 논문 작성 환경 세팅해 줘"라고 말합니다.

처음 세팅은 25~40분, 이미 쓴 원고가 있으면 5분쯤 걸립니다.

설치가 끝나면 마법사가 **무엇이 실제로 설치됐는지** 표로 보여 줍니다 — 항목·버전·상태(설치됨 / 연결됨 / 건너뜀 / 실패)를 한 표로 확인하고, 같은 표가 작업 폴더의 `paper-setup-log.md`에 그대로 남습니다. 빠졌거나 연결되지 않은 항목은 바로 다음 한 수도 함께 알려 줍니다.

## 설치 후 첫 마디 — 복붙해서 쓰세요

세팅이 끝나면 이 세 줄 중 하나를 그대로 붙여넣어 보세요. 파일 이름이나 폴더만 본인 것으로 바꾸면 됩니다.

```text
01_papers 폴더의 PDF 3편 읽고 연구 공백(Gap)이랑 RQ 후보 정리해 줘
내가 쓴 문단에 붙인 인용 5개, 원문 기준으로 3단 검증해 줘
Zotero에서 최근 읽은 논문 목록 가져와서 표로 비교해 줘
```

- 첫 줄은 아직 읽지 않은 논문에서 시작할 때, 둘째 줄은 이미 쓴 글의 인용을 확인할 때 씁니다.
- 셋째 줄은 Zotero 서재가 연결된 경우에만 씁니다. 설치 확인 표에서 Zotero가 `건너뜀`이나 `실패`라면 그 항목의 다음 한 수를 먼저 처리하면 됩니다.
- 세 줄 모두 결과를 지어내지 말고 근거를 대라는 규칙 위에서 움직입니다. 확인하지 못한 인용은 `[unverified]`로 남습니다.

## Claude Science와 함께 쓰는 법 (짝꿍 워크플로)

분석과 그림은 Anthropic의 [Claude Science](https://claude.ai/science)에 맡기고, 이 도구는 문헌·인용·집필을 맡습니다. 경계를 나눠 두면 같은 숫자를 두 번 만들 일이 없습니다.

| 하는 일 | 어디서 | 폴더에 남는 것 |
| --- | --- | --- |
| 데이터 분석·통계·그래프 | Claude Science (`claude.ai/science`, Pro 이상) | 그림 파일과 그 그림을 만든 코드 |
| 문헌 정리·Zotero 서재 연결 | paper-setup | `01_papers/`, `02_notes/`, `05_refs/refs.bib` |
| 인용 3단 검증·집필·투고 규격 | paper-setup | `03_draft/`, `04_figures/` |

1. `claude.ai/science`에서 Claude Science를 켜고 데이터 파일을 붙여 분석과 그림을 만듭니다.
2. 나온 그림 파일(과 그 코드)을 논문 폴더의 `04_figures/`에 넣습니다. `04_figures/`는 "그림 + 그림을 만든 스크립트"를 같이 두는 자리라 그대로 맞습니다.
3. paper-setup 쪽에서는 `04_figures/`의 그림을 근거로 `03_draft/`를 쓰고, 인용은 Zotero 서재와 원문으로 3단 검증합니다.

내 컴퓨터에서 돌리고 싶으면 Claude 데스크톱 앱의 **Settings → Capabilities → "Let Claude Science run code on this computer"**를 켜면 됩니다(코드는 내 파일과 분리된 가상 머신에서 돌고, 파일은 채팅에 붙인 것만 씁니다). 맥을 랩 머신으로 연결(Add compute)하면 이름을 붙인 폴더를 Claude가 직접 읽고 쓸 수 있어 `04_figures/`를 바로 지정할 수 있습니다. 채팅에 붙인 데이터와 파일은 모델 제공사에서 처리된다는 점은 이 도구가 다른 파일에도 드리는 것과 같은 고지입니다.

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

## 자주 묻는 질문

**Python이 꼭 필요한가요?**
아니요. 문헌 정리·폴더 생성·Zotero 연결·인용 3단 검증은 Python 없이 동작합니다. Python 3.10+는 `paper-wiki`(인용 위키), 통계·차트, `hwpx-plugin` 같은 선택 도구에만 필요하고, 없으면 그 항목만 `건너뜀`으로 남고 나머지는 그대로 진행합니다.

**코딩을 몰라도 되나요?**
네. 마법사가 명령을 하나씩 보여 주고 결과를 읽어서 알려 줍니다. 복사해 붙여넣기만 하시면 됩니다.

**Zotero를 안 써도 되나요?**
네. Zotero 항목을 건너뛰고 논문 폴더·작업 규칙·문헌 노트만으로 시작할 수 있고, 나중에 연결해도 됩니다.

**Claude Science와 같이 쓰면 되나요?**
네, 역할을 나누면 잘 맞습니다. 분석·그래프는 Claude Science(`claude.ai/science`)에서 하고, 결과 그림을 `04_figures/`에 넣은 뒤 paper-setup으로 문헌·인용 3단 검증·`03_draft/` 집필을 하면 됩니다.

**돈이 드나요?**
스킬은 MIT로 무료입니다. Claude Code Pro 이상 구독과 Zotero(무료)가 필요하고, `paper-wiki`는 비상업 연구·학습에만 무료입니다.

## 저장소 파일

```
paper-setup/          스킬 본체 (SKILL.md + references 6개)
assets/               흐름도 이미지
legacy/               v1 마법사 (참고용)
CHANGELOG.md          버전별 변경 기록
```

## 라이선스

MIT. 개인적으로 고쳐 쓰셔도 되고, 회사에서 쓰셔도 됩니다. 다만 이 도구가 만들어 준 결과의 책임은 사용자에게 있습니다.
