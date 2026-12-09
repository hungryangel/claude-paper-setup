# 변경 기록

## v2.0.4 — 2026-12-09

- **README(한국어·English) — "Python 없이도 문헌연구·인용 검증 바로 가능" 안내**: 설치 안내에 `준비물` 표를 넣고, `Python 3.10+`는 선택 도구(`paper-wiki` 인용 위키·통계/차트·`hwpx-plugin`)에만 필요하며 문헌 정리·폴더 생성·Zotero 연결·인용 3단 검증만 쓸 때는 Python 없이도 핵심 기능이 그대로 동작한다고 명시했습니다. Zotero 연결 도구(`zotero-mcp-server`)는 `uv`로 설치하고 `uv`가 필요한 Python을 스스로 받아 온다는 점도 한 줄 적었습니다. FAQ에도 같은 답을 넣었습니다.
- **README — 상황별 타겟 3종**: ① 선행연구 정리가 막막한 신입 대학원생·연구자 ② AI가 가짜 인용을 지어낼까 걱정되는 분 ③ 코딩 없이 폴더·참고문헌부터 깔끔하게 세팅하려는 분을 상단(`이런 분께 딱 맞습니다`)에 배치했습니다.
- **README — 설치 후 첫 마디 3종**: "이 PDF 3편 읽고 연구 공백과 RQ 후보", "내가 쓴 문단의 인용 5개 3단 검증", "Zotero 최근 읽은 논문 표로 비교"를 한국어·영문으로 넣고, 셋째 줄은 Zotero가 연결된 경우에만 쓴다고 적었습니다.
- **SKILL.md Step 3b 뒤 — 첫 질문 블록**: 설치 확인 표를 보여 준 직후, Step 1에서 받은 전공·문서 형식에 맞춰 첫 질문 2~3개를 제안합니다. 영수증이 `skipped`·`failed`로 적은 도구를 쓰는 질문은 내지 않고 그 항목의 다음 한 수를 한 절로 안내합니다.
- **Claude Science 연계 안내**: README 두 개에 `Claude Science와 함께 쓰는 법 (짝꿍 워크플로)` 섹션을 넣어 분석·그림은 `claude.ai/science`에서, 문헌·인용 3단 검증·`03_draft/` 집필은 paper-setup에서 하도록 역할을 나누고, 그림 파일은 `04_figures/`(그림 + 생성 스크립트)에 모은다고 적었습니다. SKILL.md Step 3b에는 데이터가 있는 프로젝트에서 마법사가 먼저 제안하는 Claude Science 안내 블록(설정 경로 · 랩 머신 폴더 지정 · 데이터 전송 고지 · `제안일 뿐 요구 아님`)을 넣었습니다.
- 영향 범위: `paper-setup/SKILL.md`의 Step 3b 뒤 블록과 frontmatter 버전, 루트 `README.md`·`README.en.md`·`CHANGELOG.md`. 기밀 게이트 두 문장, `[unverified]`, §0-1 사전 승인, `paper-wiki` 라이선스 게이트, §8 선언문, 네 국어 규칙, Zotero 5상태 영수증은 그대로입니다.

## v2.0.3 — 2026-12-09

- **Zotero 등록에 환경변수 추가**: `claude mcp add zotero -- zotero-mcp` → `claude mcp add zotero -e ZOTERO_LOCAL=true -- zotero-mcp` (SKILL.md Step 2, `references/setup-wizard.md` §2). 업스트림 기본값이 `false`라 `-e` 없이는 웹 자격증명을 찾고, 로컬 전용 서재는 아무것도 답하지 않습니다.
- **연결 확인을 명령으로**: 셸이 있으면 `zotero-cli --json get recent --limit 1`의 `"ok": true`를 1차 확인으로, MCP만 가능하면 `zotero_get_collections`·`zotero_list_libraries`로 확인합니다. `zotero-cli config`는 설정 표시일 뿐 연결 확인이 아니고, SQLite 기반 읽기는 Zotero가 꺼져 있어도 성공할 수 있다는 점도 적었습니다.
- **빈 서재 상태 신설**: 상태가 4종에서 5종으로 — `connected (empty library)`(`ok: true`이나 0건)가 실패가 아니라 통과임을 표·상태 정의·다음 단계에 반영했습니다. 빈 서재를 `failed`로 기록하지 않습니다.
- `references/setup-wizard.md` §5b: 확인 명령에 `zotero-cli` 추가, 다섯 상태의 네 국어 표기, 문제 해결 표에 env 누락·빈 서재 행 추가.
- 영향 범위: Zotero 연결 절차와 설치 확인(Step 2·Step 3b·§2·§5b·§7)에 한정. 기밀 게이트, `[unverified]`, §0-1 사전 승인, `paper-wiki` 게이트, §8 선언문, 네 국어 규칙은 그대로입니다.
- 남은 한계: 업스트림 `zotero-mcp` 문서 기준으로 고쳤고, 실제 Zotero 라이브 서재로는 아직 실측하지 않았습니다. 그래서 확인 표는 명령이 실제 출력한 `ok: true`만 `connected`로 적습니다.

## v2.0.2 — 2026-12-09

- **Per-item progress lines** (Step 2): each install announces `[i/N] <item> — <state>` when it starts and when it ends, and a skipped or failed item carries its reason on the same line.
- **Install receipt** (new Step 3b): immediately after the workspace is created, read-only checks (`python3 --version`, `git --version`, the Zotero app version, `claude mcp list`, `paperwiki doctor`) are printed as one table — item, what it should be, what is here, state (`installed` · `connected` · `skipped (reason)` · `failed (cause)`) — and the same table goes into `paper-setup-log.md` under a dated heading. Anything not installed or connected gets its one next step beside it.
- `references/setup-wizard.md` §5b: per-OS receipt commands, the four states in four languages, the log template, and two troubleshooting rows.
- Deliberately unchanged: the confidentiality gate and its two fixed sentences, `[unverified]` and `not checked`, the pre-install gate, the four languages, the `paper-wiki` licence gate, and the §8 declarations block.

## v2.0.1 — 2026-12-09

- Reviewer-response stage now opens with the confidentiality gate and the two fixed sentences, in four languages.
- Rule order fixed: for a confidential manuscript the two sentences come before a block-only reply.
- Citation and journal checklists mark DOI items `not checked` with a reason when no lookup ran.
- `results/` added to the project folder tree and to the package README.

## v2.0.0 — 2026-12-09

- 단일 무료 스킬 `paper-setup/`으로 재구성(이름 `paper-setup`, 버전 2.0.0). 설치 마법사 한 파일에서 SKILL.md + references 6개 구조로 바뀌었습니다.
- **4개 국어 지원**: English · 한국어 · 日本語 · 中文. 지시 언어와 논문 언어를 분리해 고를 수 있습니다.
- **투고 규격**(`references/journal-formatting.md`): 저널 프로필, 참고문헌 스타일 매핑, 선언문, 익명화, 커버레터, 투고 전 점검표.
- **심사위원 답변**(`references/response-to-reviewers.md`): 결정 레터 해석, 항목별 표, R-A-C 답변, 수정 대응표, 에디터 레터.
- **인용 3단 검증**(`references/citation-verification.md`): 존재 → DOI·메타데이터 → 인용문·페이지, 철회 논문 확인 포함.
- **기밀·무공유 절차**: 기밀·심사 중 원고에는 외부 검색·DOI 조회를 멈추고 `not checked`로 보고. 전문 읽기·메타데이터만·무공유 3경로와 각 경로가 보내는 것을 먼저 밝힙니다.
- MIT 라이선스 유지. `paper-wiki`(PolyForm Noncommercial 1.0.0)는 비영리 확인 게이트를 통과할 때만 설치합니다.
- v1 마법사 원문은 삭제하지 않고 [`legacy/claude-paper-setup-wizard-v1.md`](./legacy/claude-paper-setup-wizard-v1.md)로 옮겼습니다(기존 사용자 보존).

## v1.0.0 — 2026-12-07

- 공개용 첫 버전.
- OS 자동 판별(macOS/Windows/Linux), Zotero·구글 드라이브 자동 설치·실행.
- paper-wiki·zotero-mcp·arxiv-mcp-server·superpower-writing·hwp-mcp/hwpx-plugin 선택 설치.
- 논문 폴더 5개와 `CLAUDE.md` 규칙 파일 생성.
- 부록 F: 논문 읽기·RQ/가설·선행연구·리뷰 답변 프롬프트 추가.
- 공개용 정리: 오전 미팅·현장 안내 문구 제거, `내일 당장` → `설치 직후`, 맥북 권유 표현을 OS 선택 안내로 중립화.

## v0.9 — 2026-12-04 (내부판)

- 첫 작성: 논문 작성 5단계, 서비스·오픈소스 비교, Windows 현장 설치, 한글 MCP 추가.
