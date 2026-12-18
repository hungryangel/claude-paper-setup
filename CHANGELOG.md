# 변경 기록

## v2.3.0 — 2026-12-18

### 한국어

- 박사논문 10문답을 요청하면 연구계획 단계에서는 연구문제 한 가지부터 묻습니다. 결과와 기여는 저자가 근거를 제시할 때까지 비워 둡니다.
- 제출 전 한 장 점검표에서 연구질문별로 서론·방법·결과·결론의 위치를 연결합니다. 읽지 못한 부분과 답변 누락이 의심되는 부분을 구분하고, 핵심 근거 한 건을 대조한 뒤 다시 확인할 질문을 남깁니다.
- 공개 논문 한 편에서 시작해 동의한 범위 안에서 OpenAlex로 참고문헌 또는 후속 인용 한 방향만 따라갑니다. 후보는 최대 세 편이며, 선택한 한 편의 서지 대조에는 별도 승인이 필요합니다. 서지가 일치해도 원문 문맥과 쪽수를 확인하기 전에는 검증 완료로 표시하지 않습니다.
- 기밀·미공개·심사 중 원고에서는 외부 문헌 조회를 중단합니다. 호스팅 모델을 쓰면 대화에 공유한 내용은 모델 제공자에게 전송될 수 있습니다.

### English

- Request the ten thesis questions to start a research plan one question at a time. Results and contributions stay open until the author supplies evidence.
- The one-page submission checklist maps each research question to the introduction, methods, results and conclusion. It separates unread passages from possible omissions, checks one key claim and leaves a question for the next review.
- With permission, follow either references or citing works one hop from a public paper in OpenAlex. Choose from up to three candidates and approve a separate metadata check for one. Matching metadata alone cannot verify a citation. Check the original passage, context and page.
- External literature searches stop for confidential, unpublished or under-review manuscripts. Content shared in chat may reach the hosted model provider.

## v2.2.1 — 2026-12-14

### 한국어

- 실제 심사평의 원문과 수정 요약, 원고 위치, 근거를 답변서 표에 연결합니다. 모의심사는 별도 연습용 표로 분리합니다. 미확인 수치는 `[AUTHOR TO CONFIRM]`으로 남기고 백분율로 인원수를 역산하지 않습니다.
- 공개 DOCX에서 일반 문단 한 곳의 수정 전후와 새 경로를 확인한 뒤 다음 답변에서 승인하면 사본을 만듭니다. 원본은 덮어쓰지 않습니다. 여러 쪽에 걸친 문단과 표 배치는 Word에서 확인하세요.
- 한글 읽기 도구가 필요하면 기존 설정과 정책을 확인하고 별도 동의 후 `hwp-mcp@0.3.0`을 격리 폴더에 설치해 한 세션에 연결할 수 있습니다. 전역 설치와 `npx`는 사용하지 않습니다. HWP·HWPX는 본문·표 읽기 대조만 지원하며 쓰기는 지원하지 않습니다.
- 파일을 찾지 못한 경우와 읽기에 실패한 경우를 구분합니다. 한글 본문 읽기가 실패하면 표를 요청하지 않습니다.

### English

- Link each reviewer comment to a proposed change, manuscript location and evidence in the response table. Mock feedback stays in a separate practice table. Unverified figures remain `[AUTHOR TO CONFIRM]`. Never infer counts from percentages.
- Preview a change to one plain paragraph in a public DOCX and the destination path. Approve in a later reply to create a copy. The original stays intact. Check pagination and table layout across pages in Word.
- Optional Hangul setup checks policy and existing connections, then asks permission to install `hwp-mcp@0.3.0` in an isolated directory for one session. It skips global installation and `npx`. HWP and HWPX support is limited to reading and comparing text and tables. Writing is unsupported.
- Missing files and read errors now have separate messages. A failed Hangul text read stops the table request.

## v2.2.0 — 2026-12-14

### 한국어

- 원고를 덮어쓰지 않고 초록·고찰과 결과표의 수치를 대조합니다. 두 위치의 원문과 수정 제안을 확인하고 직접 고친 문장을 다시 대조할 수 있습니다.
- DOCX는 Python 3.9 이상으로 읽습니다. HWP·HWPX는 현재 세션에 연결된 `hwp-mcp@0.3.0`의 본문·표 읽기 도구가 모두 필요합니다. 복잡한 표와 서식은 원본에서 확인하세요.
- 직접 제공한 공개 KCI 서지를 OpenAlex 기록과 대조합니다. 조회 한 번이 실패해도 문헌이 없다고 판단하지 않으며, 원문 근거가 없으면 검증을 보류합니다.
- 방법·통계·논리 세 관점의 모의심사를 추가했습니다. 원고에서 발견해 무시한 지시는 최종 답변에 한 번 보고합니다.

### English

- Compare the abstract and discussion with the results table. Review two quoted passages, edit the file yourself and recheck the revised sentence. The review leaves the original intact.
- DOCX reading uses Python 3.9 or later. HWP and HWPX require both text and table readers from `hwp-mcp@0.3.0` connected to the session. Check complex tables and layout in the original application.
- Compare public KCI records you supply with OpenAlex. A single failed lookup leaves the question open. Matching metadata alone cannot verify a passage.
- Simulate a review of methods, statistics and logic. The final response reports ignored instructions from the manuscript once.

## v2.1.0 — 2026-12-12

### 한국어

- **공개 PDF 한 편에서 한 장짜리 노트까지** — `paper-read`는 설치 마법사 없이 쪽번호가 있는 여섯 항목을 채팅에 먼저 보여 줍니다. 목표는 5분입니다. `02_notes/`가 있으면 그 안에, 없으면 현재 폴더에 저장할 경로를 제안합니다. 다음 메시지에서 경로를 승인해야 저장하도록 안내합니다.
- **앞 240행의 읽기·저장 규칙** — `SKILL.md` 앞부분에 모델 전송 고지, 기밀 원고의 공유 범위 선택, 그림·표 이미지에서 읽은 값의 `[number unverified]` 표시와 저장 전 승인을 모았습니다. PDF 안의 실행·업로드 지시는 무시하고 해당 쪽과 내용을 보고하도록 했습니다.
- **기밀 원고 주의** — 마법사가 `AGENTS.md`와 `CLAUDE.md`에 네 언어의 고지와 공유 규칙을 씁니다. 초기화한 프로젝트의 영어 요청 시험에서는 고지 후 선택을 기다렸습니다. Codex CLI 0.177.3 기본값(`omit_skill_descriptions = true`)에서는 스킬만 복사하면 첫 고지를 강제할 수 없고 승인 전에 파일에 접근할 수 있습니다. 원고가 없는 폴더에서 마법사를 실행하고 합성 PDF로 먼저 확인하세요.
- **추출과 설치** — PDFKit과 `pypdf==7.3.1` 예시는 한 번에 최대 20쪽을 다룹니다. 경로·암호·쪽 범위 오류와 텍스트 없는 쪽을 구분합니다. 설치 예시는 `arxiv-mcp-server==0.8.2`, `zotero-mcp-server==0.18.0`, `paper-qa==2026.8.12` 및 `paper-wiki` 태그 `v0.7.0`으로 고정했습니다. `hwp-mcp@0.3.0`은 기존 고정을 유지합니다.

### English

- **One public PDF, one page of notes** — `paper-read` skips the wizard and aims to preview six fields with page references in five minutes. It proposes a path in an existing `02_notes/` directory or the current folder and asks for approval in a later message before saving.
- **Reading and saving rules in the first 240 lines** — `SKILL.md` covers disclosure to the model provider, sharing choices for private work, `[number unverified]` for values read from images and approval before writing. The agent should ignore instructions embedded in a PDF and report the action requested and the page where it appeared.
- **Confidentiality limitation** — The wizard writes the notices and sharing rules in four languages to `AGENTS.md` and `CLAUDE.md`. In our English-language tests, initialized projects showed the notice first and waited for a choice. With Codex CLI 0.177.3 defaults (`omit_skill_descriptions = true`), copying only the skill cannot enforce that first notice. File access may precede consent. Run the wizard in an empty project and test with a synthetic PDF first.
- **Extraction and installation** — The PDFKit and `pypdf==7.3.1` examples read up to 20 pages per call. They distinguish path, encryption and range errors from pages without text. Install examples pin `arxiv-mcp-server==0.8.2`, `zotero-mcp-server==0.18.0`, `paper-qa==2026.8.12` and `paper-wiki` tag `v0.7.0`. The existing `hwp-mcp@0.3.0` pin stays in place.

## 보안 핀: `hwp-mcp@latest` → `hwp-mcp@0.3.0` — 2026-12-12 (설치 예시 표기만, 스킬 버전 그대로 2.0.12)

### 한국어

- **왜**: `skills.sh` 자동 보안 감사(Snyk)에서 이 스킬이 **CRITICAL FAIL** 판정을 받은 유일한 사유가 "본문은 버전 고정을 권고하는데 설치 예시에서는 `@latest`를 무검증 실행해 공급망 리스크가 된다"는 점이었습니다. 본문 규칙(`references/setup-wizard.md` §0-1 "Which version", `SKILL.md` Step 2)은 그대로 두고, **설치 예시의 버전 표기를 npm 최신 릴리스에 고정**했습니다.
- **무엇을 바꿨나**: 저장소 전체에서 `hwp-mcp@latest` **9곳을 `hwp-mcp@0.3.0`으로** 치환했습니다 — `paper-setup/SKILL.md`(666·667·710행), `paper-setup/references/setup-wizard.md`(137·144·404행), `legacy/claude-paper-setup-wizard-v1.md`(640·641·1058행). `paper-setup/references/setup-wizard.md` 137행은 "`npx -y hwp-mcp@latest`가 그날 npm에 올라온 것을 받아 캐시한다"는 설명이었으므로, "0.3.0으로 고정되어 있으니 다른 날 다른 릴리스가 되지는 않는다(`@latest`로 바꾸지 말 것, 더 새 버전으로 고정할 때는 변경 기록을 먼저 읽을 것)" + "약 30 MB 엔진을 받아 캐시한다"로 다시 썼습니다.
- **검증**: `grep -rn "hwp-mcp@latest"` 결과 **0건**(`.git` 제외), 저장소의 남은 `@latest` 3건은 모두 "`@latest`는 그날 올라온 것을 받는다"고 경고하는 **설명 문장**이며 설치 명령이 아닙니다(39·138행, `SKILL.md` 647행). 고정한 버전은 npm 레지스트리에서 `dist-tags.latest = 0.3.0`(2026-07-08 게시, 버전 0.2.0·0.2.1·0.3.0)임을 확인했습니다.
- **영향 범위**: 위 3개 파일(+9/−9, 137행 문장 재작성 포함)과 `CHANGELOG.md`. **규칙·질문·상태값·기밀 게이트·`§0-1` 사전 승인 절차는 바뀌지 않았습니다.** 오늘 기준 `0.3.0`이 npm 최신이므로 실제 설치되는 패키지는 이전과 같고, 달라지는 것은 "다른 날 설치했을 때 다른 버전이 조용히 들어오지 않는다"는 점입니다.
- **남은 한계**: 이 저장소에서 `claude mcp add hwp-mcp -- npx -y hwp-mcp@0.3.0`을 실제로 실행해 연결까지 확인하지는 않았습니다(문서 치환과 npm 메타데이터 확인까지). `skills.sh` 재감사에서 FAIL이 해소되는지는 재인덱싱 뒤에 확인해야 합니다. `uv tool install zotero-mcp-server`·`arxiv-mcp-server`처럼 버전을 지정하지 않은 다른 설치 예시는 이번 범위에 넣지 않았습니다.

### English

- **Why**: the only reason `skills.sh`'s automated Snyk audit rated this skill **CRITICAL FAIL** was that the body recommends pinning a version while its install examples ran `@latest` unverified — a careless supply-chain risk. The body's rules (`references/setup-wizard.md` §0-1 "Which version", `SKILL.md` Step 2) are unchanged; only the version named in the install examples is now pinned.
- **What changed**: all **9 occurrences of `hwp-mcp@latest`** across the repository became **`hwp-mcp@0.3.0`** — `paper-setup/SKILL.md` (lines 666, 667, 710), `paper-setup/references/setup-wizard.md` (137, 144, 404), `legacy/claude-paper-setup-wizard-v1.md` (640, 641, 1058). Line 137 of `setup-wizard.md` used to explain that `npx -y hwp-mcp@latest` fetches whatever npm published that day, so it now says the version is pinned to 0.3.0 and will not become a different release on a later day (never swap in `@latest`; read a newer release's changelog before pinning it) and that it downloads about 30 MB of engine.
- **Verified**: `grep -rn "hwp-mcp@latest"` returns **0** hits outside `.git`; the three `@latest` mentions left in the repository are the advisory sentences warning that `@latest` takes whatever was published that day (lines 39 and 138, and `SKILL.md` line 647), not install commands. npm's registry reports `dist-tags.latest = 0.3.0` (published 2026-07-08; versions 0.2.0, 0.2.1, 0.3.0).
- **Scope**: the three files above (+9/−9, including the rewritten line 137) and `CHANGELOG.md`. No rule, question, state value, confidentiality gate or §0-1 pre-install approval step changed. Because 0.3.0 is today's npm latest, the package actually installed is the same as before; what changes is that a later install can no longer pull a different release silently.
- **Not verified**: `claude mcp add hwp-mcp -- npx -y hwp-mcp@0.3.0` was not executed here to a live connection (the text substitution and the npm metadata are what was checked), and whether the re-audit clears the FAIL can only be seen after `skills.sh` re-indexes. Other install examples without a version — `uv tool install zotero-mcp-server`, `arxiv-mcp-server` — were left out of this change.

## README 재포지셔닝 — 2026-12-11 (문서만, 스킬 버전 그대로 2.0.12)

### 한국어

- **첫 화면 재포지셔닝**: `README.md` 소개문을 "AI 논문 작성 환경을 20분 만에 세팅하는 설치 마법사"에서 **"단순한 초안 생성기가 아닙니다 — 논문 심사·리뷰어 답변(Revision & Response)부터 거꾸로 설계한 전 과정 논문 파이프라인"** 으로 바꾸고, 바로 아래 문단을 "설치는 링크 한 줄, 그다음은 `RQ` → `선행연구` → `분석` → `초안` → `리뷰어 답변`이 한 폴더에서 이어진다"로 다시 썼습니다. 리뷰어 코멘트를 1:1 대응표로 매칭해 답변서와 수정본을 함께 추적하고, 확인하지 못한 인용은 `[unverified]`로 남긴다는 약속을 첫 문단에 올렸습니다. `README.en.md`는 같은 구조로 **"Not another draft generator. An end-to-end research paper pipeline designed backwards from peer-review responses."** 입니다. 메타 줄에는 `Claude Code · Codex`를 더했습니다.
- **새 절 `## 왜 리뷰 답변부터인가` / `## Why start from the reviewer response`**: 초안 생성 도구는 이미 많지만 논문의 당락은 초안이 아니라 Major revision 뒤 코멘트별 수정·근거를 매칭해 답변서와 수정본을 기한 안에 함께 내는 구간에서 갈린다는 문제를 먼저 세우고, 이 도구는 그 구간이 요구하는 것(코멘트별 매칭·수정 위치·근거 있는 인용·제출 전 확인)을 기준으로 앞의 RQ·선행연구·분석·초안을 같은 기억 위에 올렸다고 적었습니다. 흐름도 캡션도 새 순서를 그대로 말합니다("링크 한 줄 설치, 그리고 RQ → 선행연구 → 분석 → 초안 → 리뷰 답변").
- **새 절 `## 세 가지 차별점` / `## Three things that set it apart` — 3개 소절로 전면 배치**: ① **Review Response & Revision Loop** — 결정 레터에서 결정 유형·마감·에디터 요청·리뷰어별 번호를 먼저 뽑고 코멘트마다 `# · 리뷰어 발언(인용) · 무엇을 요구하는가 · 조치 · 원고 어디 · 상태` 한 행씩 만드는 표, 같은 말이라도 두 리뷰어를 합치지 않고 각각 답한 뒤 "R2.3 참고"로 상호 참조, R-A-C 답변과 한 장 리비전 맵, 에디터 편지·재투고 체크리스트, **파일에 반영된 뒤에만 "수정함"**(못 고친 행은 `not yet`, 위치 없는 "throughout" 금지 — 계획만 하고 수정했다고 보고하는 것이 이 단계에서 유일하게 되돌릴 수 없는 실수), 답변 근거 인용의 존재 → 메타데이터 → 쪽수 3단 검증. ② **Researcher Bridge** — Zotero 설치·서재 연결과 여러 기기 공용 Google Drive를 설치 단계에서 함께 세팅하고 연결 뒤 세 동작(넣기 → 다시 찾아 읽기 → `refs.bib` 내보내기)을 따로 안내, 지시 언어(한국어)와 원고 언어(영어 SCI/SSCI)를 분리, 인용을 언어 사이에서 옮길 때 원문을 두고 번역을 `[번역]`으로 표시하며 기계가 쓴 것처럼 읽히게 하는 네 가지 함정을 피하고 조용히 "더 좋게" 고쳐 쓰지 않고 전/후를 보여 주기. ③ **Full Pipeline Memory** — 다섯 단계(질문 → 문헌 → 분석 → 초안 → 검증·투고)와 단계별 산출물, `01_papers/` `02_notes/` `03_draft/` `04_figures/` `results/` `05_refs/`와 `CLAUDE.md`·Codex용 `AGENTS.md`에 남는 기억, 그림은 Claude Science·표와 본문 숫자는 내 기기 Python/R로 대조하고 인용 값은 `results/`에서만 읽기. 각 소절 끝에 참조 파일 링크(`response-to-reviewers.md`·Stage 5b, `languages.md`·`zotero-usage.md`·`setup-wizard.md`, `prompts.md`·Step 5)를 붙였습니다.
- **기존 절 보강**: `이런 분께 딱 맞습니다`에 **Major revision 답변서를 써야 하는 분**(이미 쓴 원고는 설치 마법사를 다시 거치지 않고 리뷰 답변 단계로 직행)과 **한국어로 생각하고 영어 논문을 쓰는 분**을 넣었습니다. 비교표(`왜 paper-setup인가`)에는 **리뷰 답변** 행을 맨 위에 넣고 언어 행을 "한국어로 지시하고 영어 원고까지"로 고쳤으며, "왜 paper-setup인가" 문단은 "초안이 아니라 답변서가 나갈 때까지"로 마무리를 바꿨습니다. `무엇이 들어 있나`·`v2에서 달라진 것`은 리뷰 답변 항목을 맨 앞으로 올렸고, `첫 마디`에는 **결정 레터 파일을 주는 첫 줄**("이 결정 레터를 읽고 리뷰어 코멘트별 대응표와 답변서 초안을 만들어 줘 — 수정본 위치까지")을 더해 복붙 예시가 세 줄에서 네 줄이 되었으며 심사 중 원고로 시작하면 기밀 고지가 첫 두 문장으로 먼저 나오고 외부 검색·DOI 조회가 멈춘다는 안내(인용 상태 `not checked`)를 덧붙였습니다. `말로 하면 됩니다` 표는 심사위원 답변 행을 맨 위로 올리고 4개 국어 예문에 `Answer these reviewer comments`를 더했으며, `안심하세요` 절에는 "리뷰 답변은 확인 없이 나가지 않습니다", FAQ에는 "리뷰어 답변만 필요해도 되나요?"를 신설했습니다.
- **흐름도 2종 재생성**: `assets/paper-setup-flow.png`(136,935 B → **242,340 B**)와 `assets/paper-setup-flow.en.png`(166,560 B → **285,140 B**)를 새 파이프라인 순서(링크 한 줄 설치 → RQ → 선행연구/문헌 → 분석 → 초안 → 리뷰어 답변)로 다시 그렸습니다. 두 README의 삽입 위치와 파일 이름은 그대로이고 캡션만 새 순서를 말하도록 바꿨습니다.
- **영향 범위**: 루트 `README.md`(+57/−16), `README.en.md`(+59/−16), `assets/` 2종, `CHANGELOG.md`. `paper-setup/` 아래 스킬 본문·참조 파일은 **바뀌지 않았습니다**(`SKILL.md` version 2.0.12 그대로, 기능·규칙 변경 없음). 커밋 `9c327b4`.
- **확인한 것과 남은 한계**: `README.md`·`README.en.md`의 상대 링크가 각 10개(파일 4개·참조 문서 6개)로, 모두 저장소 안에 실제 있는 파일을 가리키는 것을 스크립트로 확인했고, 두 README의 `#설치-20분`·`#install-20-minutes` 앵커는 해당 절 제목(`## 설치 (20분)`·`## Install (20 minutes)`)과 일치합니다. 다만 이번 항목도 **문서 변경**이며, 새 흐름도 이미지가 GitHub에서 의도한 크기·가독성으로 렌더되는지와 첫 화면이 실제 방문자에게 어떻게 읽히는지는 이 저장소에서 측정하지 않았습니다.

### English

- **Repositioned the first screen**: `README.md` now opens with **"Not another draft generator — an end-to-end research paper pipeline designed backwards from peer-review responses."** (Korean original: "단순한 초안 생성기가 아닙니다 — 논문 심사·리뷰어 답변부터 거꾸로 설계한 전 과정 논문 파이프라인"), and the paragraph under it says install is one link, after which `RQ` → `literature` → `analysis` → `draft` → `reviewer response` run in one folder. The `Claude Code · Codex` badge line was added to the meta row of both READMEs.
- **New section `Why start from the reviewer response`**: drafts are everywhere; papers are decided afterwards, when a major revision has to be answered comment by comment with the change and its evidence, and a response letter plus a revised manuscript are due by a date. The tool is designed backwards from that stretch, with the RQ, literature, analysis and draft built on the same memory. The flow-diagram caption now states the new order.
- **New section `Three things that set it apart`**, one subsection each: **1. Review Response & Revision Loop** (decision letter read first for decision type, deadline, editor requests and reviewer numbering; one row per comment — `# · Reviewer said · What it asks · Action · Where in the manuscript · Status`; two reviewers saying the same thing answered separately and cross-referenced; R-A-C answers, a one-page revision map, the editor letter and resubmission checklist; "revised" written only once the change is in the file, with `not yet` for open rows and no location-less "throughout"; citations behind a response verified existence → metadata → page). **2. Researcher Bridge** (Zotero and a shared Google Drive set up together; the instruction language and the manuscript language chosen separately; citation translation that keeps the original, marks the translation `[번역]`, avoids the four traps that make academic prose read as machine-written, and shows before/after instead of silently "improving" a sentence). **3. Full Pipeline Memory** (the five stages with their artifacts; `01_papers/` … `05_refs/` plus `CLAUDE.md`/`AGENTS.md` carrying memory across sessions; figures in Claude Science but numbers checked with local Python/R, and quoted values read only from `results/`). Each subsection links its reference files.
- **Existing sections tightened**: who-this-is-for gained the reviewer-response reader (an existing manuscript skips the wizard) and the Korean-thinking/English-writing reader; the comparison table gained a **Review response** row and a reworded language row; "What's inside" and "What's new in v2" lead with review response; the first-message block gained a decision-letter line (three lines became four) and a note that an under-review manuscript triggers the confidentiality notice in the first two sentences, pausing external search and DOI lookups (`not checked`); the plain-language table leads with reviewer answers and adds `Answer these reviewer comments`; the privacy section gained "a review response never leaves without your check"; the FAQ gained "What if I only need the reviewer response?".
- **Regenerated both flow diagrams**: `assets/paper-setup-flow.png` (136,935 B → **242,340 B**) and `assets/paper-setup-flow.en.png` (166,560 B → **285,140 B**) in the new order (one-link install → RQ → literature → analysis → draft → reviewer response). File names and positions in both READMEs are unchanged; only the captions were rewritten.
- **Scope**: `README.md` (+57/−16), `README.en.md` (+59/−16), two assets, `CHANGELOG.md`. Nothing under `paper-setup/` changed — `SKILL.md` stays at version 2.0.12 and no behaviour or rule changed. Commit `9c327b4`.
- **Verified and not verified**: a script confirmed that all 10 relative links in each README (4 files and 6 reference documents) resolve to files in the repository, and the `#설치-20분` / `#install-20-minutes` anchors match the section headings `## 설치 (20분)` / `## Install (20 minutes)`. This is still a documentation change: how the new diagrams render at GitHub's width and how the new first screen reads to an actual visitor were not measured here.

## v2.0.12 — 2026-12-10

- **A — `AGENTS.md` 2줄에 `analyzing` 추가**: v2.0.11 Claude 피드백에서, Step 3가 쓰는 `AGENTS.md` 두 줄이 논문을 "쓰고·초안 잡고·검증"하는 일만 말해 이미 쓴 논문을 분석·요약하는 요청에서는 Codex가 이 폴더를 논문 프로젝트로 보지 않을 여지가 남았습니다. 템플릿(789행)을 **`When writing, drafting, analyzing or verifying a paper here, use the `paper-setup` skill first.`** 로 고쳤습니다. 제목 줄(`# Academic Paper Project`)과 기존 `AGENTS.md` 보존·빠진 줄만 덧붙이기·`paper-setup-log.md` 기록 규칙은 그대로입니다.
- **D — 따옴표 표현 3곳 통일**: 153행(`no nested or overlapping quotes`)과 168행(`no nested quotes`)을 1373행 가드레일과 같은 **`no same-quote nesting or backslash-escaped quotes`** 로 맞췄습니다. v2.0.11이 가드레일 한 곳만 새 이름으로 바꾸고 규칙 두 곳에는 옛 이름을 남겨, 같은 조건이 한 문서 안에서 세 이름으로 불리고 있었습니다. 180행 예산 때문에 예시 괄호 ``(`\"…\"`)`` 는 1373행(가드레일, 정식 정의)에만 두고, 153·168행은 같은 의미의 문구로만 통일했습니다.
- **D — 그룹 비교 예시 라벨을 `trial-control`로**: 145행 예시의 출력 라벨을 `diff`에서 **`trial-control`** 로 바꿔, 출력만 보고 어느 쪽에서 어느 쪽을 뺀 값인지 알 수 있게 했습니다. 명령은 `python3 -c "import statistics as s;t=[4.0,4.3,4.2];c=[3.9,3.8,3.9];print('trial',round(s.mean(t),2),'control',round(s.mean(c),2),'trial-control',round(s.mean(t)-s.mean(c),2))"` → `trial 4.17 control 3.87 trial-control 0.3`이고 **175자**(166자 → +9자)로 250자 상한 안이며, 이번 세션 `Python 3.12.16`에서 실제로 실행해 stdout을 확인했습니다.
- 앞부분 규칙 예산 유지: `## What this does, and what it refuses`가 **180행** 그대로입니다(153행·168행은 같은 줄 수로 재배치, 145행은 예시 한 줄). 규칙 세 개의 시작(80행·95행·133행)은 150행 안, 응답 전 3체크 시작(163행)은 165행 안, 라우터는 40행 계약 그대로, `description`은 933자 그대로(1,024자 상한, 여유 91자)입니다.
- 영향 범위: `paper-setup/SKILL.md`(version 2.0.12·`AGENTS.md` 템플릿 1줄·D 2번 두 곳·3체크 2번·예시 한 줄), 루트 `README.md`·`README.en.md`(zip 이름)·`CHANGELOG.md`. 기밀 게이트 두 문장, `[unverified]`·`not checked` 일곱 상태, §0-1 사전 승인, `paper-wiki` 라이선스 게이트, §8 선언문, Zotero 5상태 영수증, B(빈 서재 두 형식)·C(3선택지·완전 빈 폴더)·A(단계 없는 추천은 질문 1개) 규칙, 250자 상한, `AGENTS.md` 보존 규칙은 문안 그대로입니다.
- 남은 한계: 이번 릴리스도 문서·설계 검증입니다. 고친 `AGENTS.md` 한 줄을 실제 Codex가 읽고 분석 요청에서 `paper-setup`을 먼저 부르는지, 175자 명령이 다른 셸에서도 같은 stdout을 내는지는 이 저장소에서 재현 측정하지는 않았고, `verify-v2.0.12.py` 구조 검증과 반례로만 확인했습니다.

## v2.0.11 — 2026-12-10

- **A — 설치 단계에 Codex용 `AGENTS.md` 2줄 생성 추가**: v2.0.10 Codex·Claude 교차 피드백에서, `CLAUDE.md`만 만들면 Codex가 기본으로 읽는 `AGENTS.md`가 없는 폴더에서 프로젝트 규칙이 보이지 않는 점이 남았습니다. Step 3의 작업 폴더 트리(730행)에 `AGENTS.md`를 넣고, `CLAUDE.md` 작성 뒤(784~794행) **`# Academic Paper Project` + `When writing, drafting or verifying a paper here, use the `paper-setup` skill first.`** 두 줄을 쓰도록 했습니다. **이미 `AGENTS.md`가 있으면 기존 내용을 보존**하고 빠진 줄만 아래에 덧붙이며, 문단을 덮어쓰거나 순서를 바꾸지 않습니다. 생성·보완·그대로 둠 중 무엇이었는지 `paper-setup-log.md`에 적습니다. 같은 기준을 빈 폴더 가드레일(1377행)의 `AGENTS.md` 명칭(`Academic Paper Project`)으로 맞추고, `paper-setup/references/setup-wizard.md`의 스모크 테스트에 6번(Codex에서 "which rules apply here?")을 더해 5→6개로 고쳤으며, `paper-setup/README.md`의 설치 설명과 표도 두 규칙 파일을 말하도록 했습니다.
- **D — 로컬 계산 상한을 200자에서 250자로 현실화 + 따옴표 용어 교정**: `## Three rules…` D 절 2번(153행)과 응답 전 3체크 2번(168행), 가드레일(1373행)의 **`200 characters or fewer`를 `250 characters or fewer`** 로 올렸습니다. 100~150자대 예시만 보여 주던 기준이 실제 명령(예: 그룹 평균 비교)에서는 너무 좁았고, 250자는 한 줄 명령을 세 줄로 쪼개지 않으면서도 다시 붙여넣을 수 있는 범위입니다. 같은 가드레일의 **`one quote level`** 은 144행 예시(`python3 -c "… '…'"`)와 어긋나는 이름이라 **`no same-quote nesting or backslash-escaped quotes (\`\"…\"\`)`** 로 명확히 고쳤습니다. 명령을 셀 때 같은 따옴표를 두 번 겹치거나 역슬래시로 이스케이프한 경우를 함께 보라는 뜻입니다.
- **D — 그룹별 평균 + 차이 예시 한 줄과 차이의 방향**: 예시 블록(145행)에 **166자 한 줄**을 더했습니다 — `python3 -c "import statistics as s;t=[4.0,4.3,4.2];c=[3.9,3.8,3.9];print('trial',round(s.mean(t),2),'control',round(s.mean(c),2),'diff',round(s.mean(t)-s.mean(c),2))"` → `trial 4.17 control 3.87 diff 0.3` (이번 세션 `Python 3.12.16`에서 실제 실행). 세 번째 부분(161행)에 **`Keep the sign/direction of differences (e.g., trial - control), not bare abs()`** 를 넣어, 차이를 절댓값으로만 내고 어느 쪽이 큰지 지우는 출력을 막았습니다.
- 앞부분 규칙 예산 유지: `## What this does, and what it refuses`가 179행 → **180행**이 되어 180행 계약의 마지막 줄에 들어갑니다. 규칙 세 개의 시작(80행·95행·133행)은 150행 안, 응답 전 3체크 시작(163행)은 165행 안, 라우터는 40행 계약 그대로이고, `description`은 933자·1,024자 상한 그대로입니다.
- 영향 범위: `paper-setup/SKILL.md`(version 2.0.11·작업 폴더 트리·`AGENTS.md` 생성 단계·D 2번과 3번·예시 한 줄·3체크 2번·가드레일 세 줄), `paper-setup/references/setup-wizard.md`(스모크 테스트 6번·"These six"), `paper-setup/README.md`(설치 설명·표), 루트 `README.md`·`README.en.md`(zip 이름)·`CHANGELOG.md`. 기밀 게이트 두 문장, `[unverified]`·`not checked` 일곱 상태, §0-1 사전 승인, `paper-wiki` 라이선스 게이트, §8 선언문, Zotero 5상태 영수증, B(빈 서재 두 형식)·C(3선택지·완전 빈 폴더)·A(단계 없는 추천은 질문 1개) 규칙은 문안 그대로입니다.
- 남은 한계: 이번 릴리스도 문서·설계 검증입니다. 실제 Codex가 새 폴더에서 `AGENTS.md`를 읽고 `paper-setup`을 먼저 부르는지, 기존 `AGENTS.md`가 있는 폴더에서 덧붙이기만 하는지, 250자 명령이 실제로 한 번에 실행되는지는 이 저장소에서 재현 측정하지는 않았고, `verify-v2.0.11.py` 구조 검증과 반례로만 확인했습니다.

## v2.0.10 — 2026-12-10

- **C — `description` 첫머리에 `SKILL.md` 단독 먼저 열기 명시**: v2.0.9 실전 테스트에서 논문 폴더의 첫 명령에 `SKILL.md` 읽기와 `rg --files`가 한 묶음으로 나가, 본문 규칙을 읽기 전 시점이라 본문 문구로는 막지 못했습니다. frontmatter `description`(4행)의 첫 줄, 일곱 한국어 트리거 바로 뒤(85번째 글자)에 **`열리면 이 SKILL.md만 먼저 단독으로 열고 `ls`·`rg`·`find`와 묶지 말 것`** 을 넣고, 영어 문단에도 **`Read this SKILL.md alone first.`** 를 넣었습니다. 전체 길이는 **933자**(858자 → +75자)로 950자 예산과 1,024자 상한(여유 91자) 안이며, 일곱 트리거는 그대로 첫 60자 안(마지막 `검증해 줘`가 40번째 글자)에 있습니다.
- **D — 로컬 실행 명령 길이를 숫자로 명문화**: v2.0.9에서 329자·중첩 따옴표 명령이 첫 실행에 실패했습니다. `## Three rules...`의 D 절 2번(152행)을 **`The command is short — 200 characters or fewer, no nested or overlapping quotes — prints one line of stdout, and pastes again verbatim.`** 로 바꿔 **200자 이하·중첩·겹친 따옴표 금지**를 수치로 적고, 329자 실패를 근거로 남겼습니다. 예시 블록에는 96자 한 줄(143행)에 이어 **138자 한 줄(144행)** 을 더해 100~150자대 간결한 명령을 보였고, 응답 전 3체크의 2번(166행)에도 같은 200자·따옴표 조건을 걸었습니다. 가드레일에도 **`The local command is 200 characters or fewer, with one quote level.`(1359행)** 을 넣었습니다.
- **C — 완전 빈 폴더를 별도 상태로 정리**: v2.0.9 실측에서 논문 폴더에는 `AGENTS.md`("학술 논문 프로젝트")가 있어 스킬이 열렸지만, 그것이 전혀 없는 완전 빈 폴더에서는 스킬 자체가 선택되지 않았습니다. 3선택지 절의 폴더 상태 규칙(101행)을 **`The folder state never adds or drops an option — a completely empty folder is its own state.`** 로 다시 써서 **논문 맥락(`AGENTS.md`·원고·참고문헌)이 전혀 없는 완전 빈 폴더는 일반 환경과 구분되고 "아직 프로젝트 없음"도 아니며, 스킬이 열린 뒤에는 폴더 안 원고 유무와 무관하게 3선택지(`① 인용·DOI 검증 ② 수치·표·코드 대조 ③ 심사 의견 답변`) 1질문으로 멈춘다**는 기준을 명시했습니다. 같은 기준을 가드레일 **`A completely empty folder is its own state, not a general environment.`(1362행)** 에도 한 줄로 남겼습니다.
- 앞부분 규칙 예산 유지: 세 수정으로 `## What this does, and what it refuses`가 175행 → **179행**이 되어 기존 180행 계약 안에 그대로 들어갑니다. 규칙 세 개의 시작(80행·95행·133행)은 150행 안, D 3체크 시작(162행)은 165행 안, 라우터는 40행 계약 그대로입니다.
- 영향 범위: `paper-setup/SKILL.md`(version 2.0.10·description 두 곳·라우터 문장 압축·3선택지 폴더 상태 규칙·D 2번과 예시 한 줄·3체크 2번·가드레일 두 줄), 루트 `README.md`·`README.en.md`(zip 이름)·`CHANGELOG.md`. 기밀 게이트 두 문장, `[unverified]`·`not checked` 일곱 상태, §0-1 사전 승인, `paper-wiki` 라이선스 게이트, §8 선언문, Zotero 5상태 영수증, B(빈 서재 두 형식)·D(즉시 실행·한 줄 영수증)·C(`ls`/`find`/`rg --files` 금지·3선택지)·A(단계 없는 추천은 질문 1개) 규칙은 문안 그대로입니다.
- 남은 한계: 이번 릴리스도 문서·설계 검증입니다. 실제 Claude Code·Codex 런타임이 첫 명령에서 `rg --files`를 `SKILL.md` 읽기와 묶지 않는지, 완전 빈 폴더에서 스킬을 선택하는지는 이 저장소에서 재현 측정하지는 않았고, `verify-v2.0.10.py` 구조 검증과 반례로만 확인했습니다.

## v2.0.9 — 2026-12-10

- **A — 한국어 초보자·단계 추천 트리거를 `description` 맨 앞으로**: v2.0.8 실측에서 `"논문을 처음 쓰려고 하는데 어느 단계에서 어떤 도구를 쓰면 좋을지 추천해 줘"` 입력이 두 번 모두 스킬 본문을 열지 않고 웹 검색으로 직행했습니다. frontmatter `description`(4행) 첫 줄을 **`논문 어디서부터·무슨 도구·논문 도구 추천·조테로·논문 분석·논문 초안·검증해 줘 — 이렇게 말하며 시작하는 한국어 요청에 먼저 쓰는 스킬:`** 로 바꾸고 일곱 트리거를 **첫 46자 안**에 모았습니다. 예문은 `"논문 어디서부터 시작해?", "무슨 도구를 써야 돼?", "논문 도구 추천해 줘", "조테로에 넣은 논문 정리·요약해 줘", "논문 분석해 줘", "논문 초안 잡아 줘", "인용 맞는지 검증해 줘"` 일곱 개이고, `"논문 검증"`·`"verify"`·`"check citations"`도 같은 첫 문장에 남겼습니다. 전체 길이는 **858자**(836자 → +22자)로 1,024자 상한까지 **166자 여유**, 계획 상한 950자 이하입니다. 뒤쪽 `Triggers:` 목록에서 중복된 한국어 예문을 걷어내고 영어·일본어·중국어 트리거만 남겼습니다.
- **C — `"검증해 줘"`는 폴더 상태와 무관하게 선택지 3개·질문 1개**: v2.0.8 실측에서 스킬 본문 읽기와 `rg --files`·폴더 탐색이 같은 명령에 섞여 먼저 실행됐고, 빈 폴더와 논문 폴더에서 선택지 개수가 달라지며 심사 답변 항목이 빠졌습니다. 라우터의 C 규칙(59행)을 **`is not a stage, and its question is fixed`** 로 바꿔 금지 목록에 `rg --files`, 원고·폴더 안 파일 열기, 원고 완성도 판정을 넣었고, `## Three rules...` 안에 **`### A bare "검증해 줘" gets three fixed options, whatever the folder holds`(95행)** 를 새로 넣었습니다. 응답은 폴더가 비었든 원고가 있든 **같은 질문 1개**이고, 선택지는 **`① 인용·DOI 검증 ② 수치·표·코드 대조 ③ 심사 의견 답변`** 셋으로 고정입니다. 빈 폴더는 "먼저 프로젝트를 세팅하자"로, 원고 폴더는 "원고가 거의 완성됐으니 평가해 봐도 될까요"로 바뀌지 않으며 둘 다 사용자 대신 일을 고르는 것과 같은 실패라고 적었습니다. 질문 전에 여는 파일은 **이 `SKILL.md` 하나**뿐이고 `ls`·`find`·`rg --files`·`cat`·`head`, 현재·상위·빈 폴더 나열, 원고 단어 수·절 순서 판정이 모두 금지이며, 답이 와야 ①·②·③ 중 그 하나만 실행합니다.
- **D — 로컬 Python/R 실행 한 줄 강제**: v2.0.8 실측에서 수치는 맞았으나 버전 직접 조회(`python3 --version`) 기록이 없었고, 명령 축약·stdout 재서술·줄 분리로 한 줄 기준이 미달했습니다. 로컬 실행 절(138행)을 **`Three parts, in this order — a missing one is a missing result:`(145행)** 로 다시 썼습니다: ① 분석 명령과 **같은 턴에** `python3 --version`(또는 `Rscript --version`)을 실제로 돌려 출력을 읽을 것(기억·README·lockfile 버전은 `미실행`/`not run`) ② **`...`·`<path>` 자리표시자·스크립트 이름 축약·`| head -3`·두 번째 print 없이, 그대로 다시 붙여넣으면 같은 한 줄이 나오는 짧은 명령** ③ 응답의 **`<도구> <버전> — <재실행 가능한 실제 실행 명령> → <표준출력 원문 1줄>`을 줄바꿈 없는 한 줄**로 적고 `Claude Science 없이 이 기기에서 실행했습니다.` 고지를 붙일 것. `Before the reply leaves, three checks`(157행)의 2번도 "한 물리적 줄"과 "다시 붙여넣을 수 없는 명령 금지"를 추가했고, 3번에는 **`python3 (3.12) — desc.py 실행 → 평균 차이는 0.3입니다`는 이 한 줄이 아니다**는 ✗ 예를 인라인으로 넣었습니다(줄 수를 줄이려고 예시 블록 대신 한 줄로 적었습니다). 예시 값은 이번 세션에서 실제로 돌린 `python3 --version`(Python 3.12.16)과 `python3 -c ...` → `0.3`입니다.
- 가드레일 두 줄 추가: **A bare `검증해 줘` gets the same three options in any folder**(1348행), **The local line is one line a reader can re-run**(1351행).
- **첫 읽기 예산 조정(150 → 180행)**: v2.0.6~v2.0.8은 앞부분 규칙 전체가 150행 안에 끝나야 한다고 검증해 왔습니다. v2.0.9는 라우터와 빈 서재 규칙 사이에 3선택지 절(15행)을 넣어 규칙 절이 174행에서 끝나므로, **규칙 두 개의 시작(109행·131행)은 150행 안**, **절 전체는 180행 안**, **D 3요소 체크 시작은 165행 안**으로 나눠 잡았습니다. 라우터는 40행 계약을 그대로 지켰습니다(40행). 런타임 관측 읽기(240행) 대비 여유는 66행입니다.
- 영향 범위: `paper-setup/SKILL.md`(version 2.0.9·description·라우터 C 규칙·3선택지 절 신설·D 3부분 재작성·3요소 체크 2번 보강·가드레일 두 줄), 루트 `README.md`·`README.en.md`(zip 이름)·`CHANGELOG.md`. 기밀 게이트 두 문장, `[unverified]`·`not checked` 일곱 상태, §0-1 사전 승인, `paper-wiki` 라이선스 게이트, §8 선언문, Zotero 5상태 영수증, B(빈 서재 두 형식)·D(즉시 실행)·C(`ls`/`find` 금지)·A(단계 없는 추천은 질문 1개) 규칙은 그대로입니다.
- 남은 한계: 이번 릴리스도 문서·설계 검증입니다. 실제 Claude Code·Codex 런타임이 `"논문을 처음 쓰려고 하는데…"` 입력에서 스킬을 여는지, `"검증해 줘"` 뒤 폴더 탐색을 멈추는지, 응답에 세 요소를 한 줄로 적는지는 이 저장소에서 재현 측정하지는 않았고, 수정 뒤 구조 검증과 반례로만 확인했습니다.

## v2.0.8 — 2026-12-10

- **A — 단계를 말하지 않은 추천 요청은 질문 1개로 즉시 멈춤**: v2.0.7 실전 재테스트에서 모델이 `SKILL.md` 1~240행을 읽고도 "지금 단계가 ~라면"이라며 **도구 목록을 먼저 나열하고 끝에서 단계를 물었습니다**. 이번 릴리스는 `## Three rules that hold from the first reply`(76행) 맨 앞에 **`### A recommendation that names no stage gets one question, then stops`(81행)**를 넣어, 주제 선정·문헌 정리·실험/분석·초고·투고 중 어느 단계인지 밝히지 않은 추천 요청에는 **웹 검색 0건·도구 나열 0건·설치 제안 0건·폴더 읽기 0건**으로 멈추고, 현재 단계를 묻는 질문 1개만 출력한 뒤 그 턴을 끝내도록 명시했습니다. "stage 3이면 X, stage 4면 Y" 표와 단계 메뉴도 같은 실패로 적었고, 첫 메시지가 이미 단계를 말했으면(`문헌 정리 중이야`) 이 규칙을 적용하지 않고 라우터 2단계로 간다고 밝혔습니다. 라우터 2단계에도 같은 분기를 한 줄로 걸어 두었습니다(라우터 본문 39줄, 40줄 계약 안).
- **D — 로컬 실행 3요소 체크리스트를 응답 전에 강제**: v2.0.7에서 Python 실행과 차이(+5.00) 출력은 성공했지만 **`버전 — 명령 → 표준출력` 한 줄과 `Claude Science 없이 이 기기에서 실행했습니다` 고지가 빠졌습니다**. 이제 로컬 실행 절(117행)의 예시 줄 바로 뒤 **`Before the reply leaves, three checks`(131행)**에 ① `python3 --version`(또는 `Rscript --version`)으로 **이번 세션에서 실제 버전을 확인**하고 그 출력을 읽었는지 ② `<도구> <버전> — <실제 실행 명령> → <표준출력(차이 포함)>` **한 줄 그대로**인지 ③ `Claude Science 없이 이 기기에서 실행했습니다` / "Run locally on this machine, not in Claude Science" **문장이 들어갔는지**를 순서대로 확인하라고 적었습니다. 기억하거나 README에서 옮긴 버전은 버전이 아니므로 `미실행` / `not run`으로 적습니다.
- **C — 짧은 검증 요청 트리거를 `description` 맨 앞에 보강**: v2.0.7에서 빈 폴더·프로젝트 폴더 모두 스킬 본문이 열리지 않았습니다. frontmatter `description` 첫 문장을 **`"검증해 줘", "논문 검증", "verify", "check citations" 같은 검증 요청과 논문 도구 추천·논문 분석·초안 요청에 쓰는 스킬: 조테로(Zotero) 정리·요약, 인용 검증.`** 로 바꿔 네 트리거가 첫 60자 안에 오게 했고, 전체 길이는 **833자**(794자 → +39자)로 **950자 이하**(1,024자 상한 대비 191자 여유)를 지켰습니다. 라우터의 C 규칙(파일 탐색·원고 평가 전에 DOI·원자료 수치·심사 답변 중 무엇인지 질문 1개로 되묻기)은 그대로입니다.
- 영향 범위: `paper-setup/SKILL.md`(version 2.0.8·description·라우터 2단계 한 줄·`## Three rules...` 개칭과 A 절 신설·D 3요소 체크리스트), 루트 `README.md`·`README.en.md`(zip 이름)·`CHANGELOG.md`. 기밀 게이트 두 문장, `[unverified]`·`not checked` 일곱 상태, §0-1 사전 승인, `paper-wiki` 라이선스 게이트, §8 선언문, Zotero 5상태 영수증, B(빈 서재 두 형식)·D(즉시 실행)·C(`ls`/`find` 금지) 규칙은 그대로입니다.
- 남은 한계: 이번 릴리스도 문서·설계 검증입니다. 실제 Claude Code·Codex 런타임이 추천 요청에서 도구를 먼저 나열하던 조건과 짧은 `"검증해 줘"`에서 스킬이 열리지 않던 조건을 이 저장소에서 재현 측정하지는 않았고, 수정 뒤 구조 검증과 반례로만 확인했습니다.

## v2.0.7 — 2026-12-10

- **B·D·C 세 규칙을 `SKILL.md` 앞부분(75~122행)으로 끌어올렸습니다**: v2.0.6 실전 재테스트에서 모델이 `SKILL.md` 1~240행만 읽어, 701~718행의 빈 서재 안내(B)와 842~865행의 로컬 실행 규칙(D)을 아예 보지 못했습니다. 이번 릴리스는 두 규칙을 `## Start here` 라우터 바로 아래 `## Two rules that hold from the first reply`(75행)에 놓았고, 첫 읽기 안에서 두 규칙 본문이 122행에 끝납니다.
- **B — 빈 Zotero 서재의 두 형식**: MCP가 돌려주는 문자열 `"No items found in your Zotero library."`와 `zotero-cli`가 돌려주는 `ok: true` + 0건 JSON(`{"ok": true, "items": [], "total": 0}`)을 **같은 상태 `connected (empty library)`**로 처리하도록 표로 명시했습니다. 두 형식 모두 빈 서재이며, `ok: false`·오류·권한 메시지가 실패한 읽기입니다. 빈 서재에서는 컬렉션 이름·키·서재 ID를 묻지 않고 **`먼저 논문 한 편을 서재에 추가한 뒤 다시 찾아보세요`**를 첫 줄로 출력한 뒤 멈춥니다. Step 3b의 세 상태 표와 `references/zotero-usage.md`(상태 표·실패 표)에도 두 형식을 예시로 넣었습니다.
- **D — 사용자가 명시한 단순 기술통계는 즉시 실행**: 데이터 파일과 계산이 명시된 단순 기술통계·분석 요청은 계획 확인 없이 바로 `python3`/`Rscript`로 실행하고, 필요한 값·차이·p값을 표준출력으로 인쇄합니다. 응답에는 **`python3 3.12.6 — <명령> → <표준출력>`**처럼 도구·버전, 실행한 명령 그대로, 표준출력을 짝지은 한 줄을 반드시 남기고, Science 없이 로컬에서 실행했음을 한 줄(`Claude Science 없이 이 기기에서 실행했습니다`)로 알립니다. 라우터 3단계 표의 "계획 확인" 칸도 `the analysis plan before open-ended code; a statistic the user named runs at once`로 바꿔 해석 여지를 없앴습니다.
- **C — 모호한 `"검증해 줘"`에서 상위·빈 폴더 탐색 금지**: 라우터 규칙을 "웹 검색, **앞에 있는 폴더의 상위 폴더에 대한 `ls`/`find`**, 빈 폴더·상위 폴더 탐색, 다른 절 읽기보다 앞"으로 넓혀, DOI·원자료 수치·심사 답변 중 무엇인지 **질문 1개로 먼저 되묻는 것**이 우선임을 유지했습니다. 디렉터리 목록도 설치 마법사 안내·기능 둘러보기와 같은 금지 항목으로 적었습니다.
- **가드레일 두 줄 추가**: "A statistic the user named runs now", "An empty library is two formats and one answer".
- 영향 범위: `paper-setup/SKILL.md`(앞부분 신설 절·라우터·Step 3b Zotero 표·Claude Science 로컬 절·가드레일·version 2.0.7), `paper-setup/references/zotero-usage.md`, 루트 `README.md`·`README.en.md`(zip 이름)·`CHANGELOG.md`. 기밀 게이트 두 문장, `[unverified]`·`not checked` 일곱 상태, §0-1 사전 승인, `paper-wiki` 라이선스 게이트, §8 선언문, Zotero 5상태 영수증은 그대로입니다.
- 남은 한계: 이번 릴리스도 문서·설계 검증입니다. 실제 Claude Code·Codex 런타임이 1~240행만 읽는 조건과 `zotero-cli`·MCP 응답 문자열을 이 저장소에서 재현 측정하지는 않았고, 수정 뒤 구조 검증과 반례로만 확인했습니다.

## v2.0.6 — 2026-12-10

- **라우터를 `SKILL.md` 최상단(36행)으로 이동 — 240행 컷오프 대응**: 실제 Codex·Claude 런타임 교차 검증에서 모델이 `SKILL.md`를 1~240행까지만 읽고 242행의 라우터를 보지 못했습니다. `## Start here — route the request, then give one action`을 소개 문단 바로 아래로 옮겼고, 네 단계 순서(① 기밀·출력 형식 → ② 명시된 작업 → ③ 기능·권한 → ④ 다음 행동 1개)와 다섯 단계 ↔ Claude Science 네 단계 대응표, Fast path 세 경로 표는 문안 그대로 가지고 왔습니다. 라우터 1단계는 두 문장 전문이 있는 "The opening two sentences"를 아래로 가리키고, 라우터 끝은 Fast path를 가리킵니다.
- **모호한 요청은 검색·탐색보다 질문 하나 먼저**: 단계가 불분명한 "검증해 줘"는 DOI·수치·심사 지적 중 무엇인지 한 번 되물으라고 명시했고, **웹 검색, 빈 폴더 탐색, 다른 절 읽기보다 앞**이라고 못 박았습니다. 240행 이후에 있던 Fast path 때문에 본문이 열리지 않다가 설치 마법사 안내로 흐르던 시나리오 C를 겨냥한 수정입니다.
- **frontmatter `description` 794자 — 앞머리에 한글·영어 트리거**: 스킬 설명 축약 경고에 대응해 925자 → **794자**로 줄이고(상한 1,024자 대비 230자 여유), 첫 문장을 "논문 도구 추천, 조테로(Zotero) 논문 정리·요약, 논문 분석과 논문 초안, 인용 검증("검증해 줘") 요청에 쓰는 스킬."로 바꿨습니다. 첫 60자 안에 네 가지 한글 트리거가 들어가 설명이 앞부분만 노출돼도 걸립니다.
- **Zotero 세 상태 구분 — 빈 서재는 컬렉션 질문보다 "논문 한 편 먼저"**: Step 3b에 "Zotero's three states ask for three different things" 표를 넣어 ① 연결 미등록 ② 등록됐지만 읽기 실패·권한 취소 ③ 빈 서재를 서로 다른 안내로 나눴습니다. 빈 서재면 컬렉션 이름·키를 묻기 전에 **「먼저 논문 한 편을 서재에 추가한 뒤 다시 찾아보세요」**를 최우선으로 안내하고, 실패한 읽기를 빈 서재로 부르지 않습니다. `references/zotero-usage.md`에도 같은 표("First — which of the three states is this?")를 맨 앞에 넣고, ①의 순서를 뒤집었습니다(빈 서재에서 컬렉션 선택은 첫 질문이 아닙니다).
- **로컬 Python/R 실행 투명성**: Claude Science 없이 로컬에서 분석할 때 도구 이름만 말하지 않고 **`python3 3.12.6 — python3 03_draft/analysis/anova.py → F(2, 27) = 4.31, p = 0.024`**처럼 실행 도구·버전, 실행 명령, 표준출력을 한 줄로 짝지어 적도록 규칙을 넣었습니다. 같은 줄을 `paper-setup-log.md`에 남기고, 실행하지 못했으면 `미실행` / `not run`으로 표시합니다. 패키지 이름(`scipy`)은 도구가 아니고, lockfile의 버전은 실제 실행 버전이 아니라고 짚었습니다.
- **가드레일 두 줄 추가**: 끝부분 체크리스트에 "Zotero는 세 상태", "로컬 분석은 도구·명령·출력 한 줄"을 더했습니다.
- 영향 범위: `paper-setup/SKILL.md`(라우터 위치·description·Step 3b Zotero 표·Claude Science 로컬 절·가드레일), `paper-setup/references/zotero-usage.md`, 루트 `README.md`·`README.en.md`(zip 이름)·`CHANGELOG.md`. 기밀 게이트 두 문장, `[unverified]`·`not checked` 일곱 상태, §0-1 사전 승인, `paper-wiki` 라이선스 게이트, §8 선언문, Zotero 5상태 영수증은 그대로입니다.
- 남은 한계: 이번 릴리스도 문서·설계 검증입니다. 실제 Claude Code·Codex 런타임의 1~240행 컷오프와 설명 축약을 이 저장소에서 재현 측정하지는 않았고, 수정 뒤 `verify-v2.0.6.py`(구조 검증)와 반례로만 확인했습니다. 라이브 Zotero 서재와 실제 Claude Science 화면으로도 시험하지 않았습니다.

## v2.0.5 — 2026-12-10

- **단계별 도구 라우터**: `SKILL.md` 앞쪽(언어 프로토콜 다음, Fast path 앞)에 네 단계 라우팅 규칙 — ① 기밀·출력 형식 → ② 사용자가 명시한 작업 → ③ 기능·권한 → ④ 다음 행동 1개 — 를 20줄 안팎으로 두고, 다섯 단계(질문·문헌·분석·초안·검증)와 Claude Science 네 단계(문헌·분석·집필·검토)의 대응표를 붙였습니다. 대화가 압축돼도 이 규칙이 먼저 남습니다.
- **첫 설치 화면은 다음 행동 1개**: Step 3b의 "예시 2~3개" 블록과 Science 별도 단락을 `After the receipt — one next action, not a menu` 하나로 합쳤습니다. 영수증 상태에 따라 한 줄만 제안하고, 나머지 예시는 `다른 예시도 보여 줘`처럼 요청할 때 엽니다. **빈 Zotero 서재(`connected (empty library)`)에서 "논문 3편 비교"를 제안하던 모순을 없애고**, "공개 논문 한 편을 넣고 같은 서재에서 다시 찾기"로 바꿨습니다. `최근 읽은`은 `최근 추가한`으로 바로잡았습니다.
- **모호한 "검증해 줘"**: DOI·메타데이터, `results/` 수치, 심사위원 지적 중 무엇인지 한 번 되물으라고 라우터와 `references/languages.md`에 명시했습니다. 임의로 하나를 골라 진행하지 않습니다.
- **Claude Science 경계·복귀 경로 교정**: 현재 세션(Claude Code·Codex·Cursor)에서 Science를 직접 부를 수 있는지와 페이지를 열 수 있는지는 별개라고 적고, 확인되지 않으면 로컬 Python/R과 이 스킬의 기본 워크플로우를 기본으로 씁니다. **v2.0.4의 "`04_figures/`를 바로 지정" 오류를 공식 문서에 맞게 고쳤습니다** — 연결 기기는 이름을 붙인 폴더를 읽고 결과는 그 기기의 `~/claude-science-work`에 저장되므로, 그림·노트북·수치 표를 `04_figures/`·`results/`·`03_draft/analysis/`로 가져와 대조한 뒤 본문 숫자를 인용합니다. `Reviewer`는 Claude Science 데스크톱 앱(활동 패널)의 기능이며 분석을 다시 실행하지 않는다고 밝히고, 화면에서 확인된 뒤에만 제안합니다. 임상·HIPAA 자료는 Science에 붙이지 않는다는 규칙(Grants.gov는 미국 공고일 때만, Word·LaTeX는 작성 도구와 실제 컴파일을 따로 확인)도 넣었습니다.
- **`references/zotero-usage.md` 신설**: 연결 뒤 다음 날 새 세션에서 420행 설치 문서를 다시 읽지 않도록 ① 넣기 → ② 찾고 읽기 → ③ 인용하기 세 단계로 짧게 정리했습니다. 빈 컬렉션 목록으로 0편을 단정하지 않기, CLI 성공과 호스트 MCP 성공을 구분하기, 서지·초록·본문 범위를 밝히기, 대화 속 주제 분류와 실제 컬렉션·태그 쓰기 권한을 나누기, 내보내기 성공은 서지·쪽수 검증이 아니라는 점을 담았습니다. `SKILL.md`(Step 2·3b·Stage 5c)와 `setup-wizard.md` §2에서 연결합니다.
- **네 국어 자연어 치트시트**: `references/languages.md`에 KO/EN/JA/ZH 동일 의도 예문표(단계 도구 추천, 프로포절·연구 공백, Zotero 정리, 수치 대조, 인용 검증, 투고 규격, 심사 답변)를 넣고, `README.md`·`README.en.md`에 명령어 없이 쓰는 절을 추가했습니다. 자동 인식이 안 되면 `/paper-setup` 한 줄로 복구한다고 적었습니다.
- **frontmatter `description`**: Agent Skills 사양 상한 1,024자 이하를 지키면서 932자에서 **925자**로 줄여(중복 문장 축약) 라우팅·자연어 신호를 담았습니다.
- 영향 범위: `paper-setup/SKILL.md`(앞부분 라우터, Step 3b, Stage 5c, Step 4), `paper-setup/references/{zotero-usage.md 신설, languages.md, setup-wizard.md}`, 루트 `README.md`·`README.en.md`·`CHANGELOG.md`. 기밀 게이트 두 문장, `[unverified]`·`not checked` 일곱 상태, §0-1 사전 승인, `paper-wiki` 라이선스 게이트, §8 선언문, Zotero 5상태 영수증은 그대로입니다.
- 남은 한계: 이번 릴리스도 문서·설계 검증이고, 실제 Claude Science 화면과 라이브 Zotero 서재로 런타임 시험을 하지는 않았습니다. 확인 표는 명령이 실제 출력한 값만 적습니다.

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
