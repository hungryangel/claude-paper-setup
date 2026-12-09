# 변경 기록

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
