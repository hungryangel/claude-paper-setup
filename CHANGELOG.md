# 변경 기록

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
