#!/usr/bin/env python3
"""Structural verification for paper-setup v2.1.0 (P0: the one-PDF reading route).

Runs without network access and without third-party packages. Every check reads the repository as it
is on disk, so it can be re-run after any edit:

    python3 tests/verify-v2.1-p0.py                 # check this repository
    python3 tests/verify-v2.1-p0.py --root <dir>    # check a copy
    python3 tests/verify-v2.1-p0.py --project <dir>  # also check wizard output
    python3 tests/verify-v2.1-p0.py --selftest      # mutate a temp copy, prove each check bites

Exit code 0 means every check passed. The checks are grouped: P0 features, the rules that P0 must not
break (the 200- and 240-line reads, the description limit, the confidentiality gate, rules A/C/D, the
empty-library receipt), version pinning, and the package promises (Markdown only, no competitor names).
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

EXPECTED_VERSION = "2.3.0-dev"
STABLE_ZIP = "paper-setup-v2.2.1.zip"
SKILL = "paper-setup/SKILL.md"
PAPER_READ = "paper-setup/references/paper-read.md"
LANGUAGES = "paper-setup/references/languages.md"
PROMPTS = "paper-setup/references/prompts.md"
WIZARD = "paper-setup/references/setup-wizard.md"
README_KO = "README.md"
README_EN = "README.en.md"

COMPETITORS = [
    "Elicit",
    "Undermind",
    "SciSpace",
    "Consensus",
    "Scite",
    "Paperpal",
    "Jenni AI",
    "Writefull",
    "Scholarcy",
    "Litmaps",
]

results: list[tuple[str, bool, str]] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    results.append((name, bool(ok), detail))


class Repo:
    def __init__(self, root: Path) -> None:
        self.root = root
        self.skill = (root / SKILL).read_text(encoding="utf-8")
        self.lines = self.skill.splitlines()
        self.paper_read = (root / PAPER_READ).read_text(encoding="utf-8")
        self.languages = (root / LANGUAGES).read_text(encoding="utf-8")
        self.prompts = (root / PROMPTS).read_text(encoding="utf-8")
        self.wizard = (root / WIZARD).read_text(encoding="utf-8")
        self.readme_ko = (root / README_KO).read_text(encoding="utf-8")
        self.readme_en = (root / README_EN).read_text(encoding="utf-8")

    # --- frontmatter -------------------------------------------------------
    @property
    def frontmatter(self) -> str:
        parts = self.skill.split("---", 2)
        return parts[1] if len(parts) >= 3 else ""

    @property
    def description(self) -> str:
        block = re.search(r"^description: >-\n(.*?)^summary:", self.frontmatter, re.S | re.M)
        if not block:
            return ""
        return " ".join(line.strip() for line in block.group(1).splitlines())

    @property
    def version(self) -> str:
        found = re.search(r"^version:\s*(\S+)\s*$", self.frontmatter, re.M)
        return found.group(1) if found else ""

    def head(self, count: int) -> str:
        return "\n".join(self.lines[:count])

    def head_flat(self, count: int) -> str:
        """The truncated read with wrapping collapsed, for phrase checks."""
        return " ".join(" ".join(self.lines[:count]).split())

    def line_of(self, needle: str) -> int:
        for index, line in enumerate(self.lines, 1):
            if needle in line:
                return index
        return -1

    def window(self, needle: str) -> int:
        """First line number whose window contains needle, or -1."""
        return self.line_of(needle)


def run_checks(repo: Repo) -> None:
    results.clear()

    # 1. Frontmatter and description ----------------------------------------
    check("frontmatter: name/description/summary/version present",
          all(key in repo.frontmatter for key in ("name: paper-setup", "description: >-", "summary:", "version:")),
          "one of the four YAML keys is missing")
    check(f"version is {EXPECTED_VERSION}", repo.version == EXPECTED_VERSION, f"found {repo.version!r}")
    desc_len = len(repo.description)
    check("description <= 1024 characters", 0 < desc_len <= 1024, f"{desc_len} chars")
    reading_triggers = ['"read this paper"', '"이 PDF 읽고 노트"', '"この論文を読んで"', '"读这篇论文"']
    missing = [t for t in reading_triggers if t not in repo.description]
    check("description carries 4 language reading triggers", not missing, f"missing {missing}")
    regression_triggers = ["논문 도구 추천", "검증해 줘", "조테로", "check citations"]
    check("description keeps the v2.0 reviewed triggers",
          all(t in repo.description for t in regression_triggers), "a previous trigger disappeared")

    # 2. Router pointer -----------------------------------------------------
    router_row = [line for line in repo.lines if line.startswith("| 1 Question · 2 Literature")]
    check("router row exists", len(router_row) == 1, f"{len(router_row)} rows")
    if router_row:
        row = router_row[0]
        check("router row keeps the original stage action", "one question to freeze, or one paper to read" in row, row[:80])
        check("router row points at references/paper-read.md", "`references/paper-read.md`" in row, row[:80])
        check("router pointer is inside the first 240 lines", repo.line_of(router_row[0]) <= 240,
              f"line {repo.line_of(router_row[0])}")

    start_here = repo.line_of("## Start here — route the request")
    three_rules = repo.line_of("## Three rules that hold from the first reply")
    boundary = repo.line_of("## What this does, and what it refuses")
    check("router section found", 0 < start_here < three_rules, f"{start_here}/{three_rules}")
    check("rules block boundary is inside 200 lines", 0 < boundary <= 200, f"line {boundary}")
    check("core rules fit 180 lines", 0 < boundary <= 180, f"line {boundary}")
    check("router fits 40 lines", 0 < three_rules - start_here <= 40, f"{three_rules - start_here} lines")
    router = repo.head(three_rules - 1)
    public_at = router.find("A PDF to read is its own job")
    private = router[:public_at]
    check("confidentiality precedes public route",
          public_at > 0 and all(phrase in private for phrase in (
              "Before any progress message or tool", "under review", "unpublished", "no sharing",
              "심사 중", "미발표", "무공유", "査読中", "未発表", "共有しない", "审稿中", "未发表", "不共享",
              "later user reply", "No file access", "END THE TURN", "(a)", "(b)", "(c)")), "")
    check("notice language follows original request",
          "ORIGINAL user request" in private and "English request → copy EN verbatim" in private, "")
    for lang, opening in (("EN", "External search and DOI lookup are stopped"),
                          ("KO", "이 원고는 외부 검색과 DOI 조회를 중단했고"),
                          ("JA", "査読中のため外部検索もDOI照会も行っておらず"),
                          ("ZH", "本次不进行外部检索和 DOI 查询")):
        check(f"early canonical pair: {lang}",
              any(line.startswith(f"| {lang} | {opening}") and "not checked" in line
                  and line.count("。" if lang in ("JA", "ZH") else ".") == 2
                  for line in private.splitlines()), "")
    check("private opening available before skill load",
          "External search and DOI lookup are stopped" in repo.description and
          "sent to the hosted model provider." in repo.description, "")
    # Anchor the discovery text and the router to the same literal, not just keywords.
    en_notice = (
        "External search and DOI lookup are stopped for this manuscript, and its citations stay `not checked`. "
        "Files I read, including local PDFs, bibliographic metadata, and anything you paste into this chat, "
        "are sent to the hosted model provider."
    )
    check("exact EN opening at discovery and in router",
          f"never translate: {en_notice}" in repo.description and
          f"| EN | {en_notice} |" in private.splitlines(), "")
    check("privacy precedes progress before skill load",
          repo.description.startswith("Unpublished/internal/confidential/under review: no tools or local-only claim.")
          and "First progress message = notice. No preamble" in repo.description, "")
    project = repo.skill.partition("# Academic Paper Project\n")[2].split("\n", 1)[0]
    check("project pointer includes startup notice",
          "before any plan or tool" in project and "{private opening}" in project, "")
    check("project pointer limits metadata and zero sharing",
          "(b) approved metadata only, no PDF or excerpts" in project and
          "(c) no sharing, no input or results" in project, "")
    check("startup rule forbids pre-consent metadata, text, lookup and writes",
          "Before consent forbid listings and metadata (ls, stat, file, pdfinfo), reading, external lookup and writing." in project
          and "Only (a) permits opening the manuscript." in project, "")
    check("both hosts use one startup header",
          "Create the same two-line header in both `AGENTS.md` and `CLAUDE.md`" in repo.skill
          and "Read back both rule files" in repo.skill and "preserve user text" in repo.skill, "")
    check("all notices available before skill discovery",
          "with **all four** Start here pairs" in repo.skill and
          "EN, KO, JA, ZH order" in repo.skill and "all four exact pairs" in repo.wizard and
          "original request language" in project and "Never translate or paraphrase" in project, "")
    check("wizard checks both files before handoff",
          "## 5a. Verify the two startup files" in repo.wizard and
          "Reject placeholders" in repo.wizard and "separate pass" in repo.wizard, "")
    check("metadata and zero-sharing boundaries before skill load",
          "approved metadata only, never open PDF" in repo.description and
          "zero sharing: no input, paste, or results" in repo.description, "")
    check("public notice before any Read",
          "before calling Read" in router and "send it NOW before the next tool call" in repo.paper_read, "")
    check("public preview stops until later approval",
          "Turn 1 is preview only" in router and "new user reply approving that path" in router, "")

    # 3. P0 items inside the truncated reads --------------------------------
    p0_bullet = "A PDF to read is its own job, not a setup."
    p0_line = repo.line_of(p0_bullet)
    check("P0 entry bullet exists in the router", p0_line > 0, f"line {p0_line}")
    for width in (200, 240):
        head = repo.head_flat(width)
        check(f"[1..{width}] hosting-model notice", "hosted model provider as they are read" in head, "")
        check(f"[1..{width}] already-attached variant", "it already went" in head, "")
        check(f"[1..{width}] confidential gate reminder", "내 원고·심사 중" in head, "")
        check(f"[1..{width}] [number unverified] rule", "[number unverified]" in head, "")
        check(f"[1..{width}] write only after approval", "approved before any write" in head, "")
        check(f"[1..{width}] reading route pointer", "references/paper-read.md" in head, "")
    head80 = repo.head_flat(80)
    check("[1..80] all four P0 items together",
          all(s in head80 for s in ("hosted model provider", "[number unverified]",
                                    "approved before any write", "references/paper-read.md")),
          f"P0 bullet starts at line {p0_line}")

    # 4. Confidentiality gate, four languages -------------------------------
    head240 = repo.head_flat(240)
    skill_flat = " ".join(repo.skill.split())
    check("confidential gate: four language sentences exist",
          all(s in skill_flat for s in
              ("are sent to the hosted model provider", "호스팅 모델 제공자에게 전달됩니다",
               "ホスト型モデルの提供元に送信されます", "都会发送给托管模型提供方")), "")
    check("confidential gate: status stays not checked",
          skill_flat.count("not checked") >= 6, f"{skill_flat.count('not checked')} mentions")
    check("confidential gate: the 240-line read still names the gate",
          "내 원고·심사 중" in head240 and "two sentences" in head240, "")
    check("confidential gate: 0 external lookups stated in the 240-line read",
          "0 external lookups" in head240, "")
    promises = []
    for match in re.finditer("stays on your machine", skill_flat):
        window = skill_flat[max(0, match.start() - 160): match.end() + 160].lower()
        if not any(word in window for word in ("never", "not ", "false")):
            promises.append(window)
    check("confidential gate: 'stays on your machine' never appears as a promise", not promises, str(promises))

    # 5. Rules A / C / D regression ----------------------------------------
    check("rule A: one stage question, exact wording",
          "지금 논문 어느 단계인가요? ① 주제 선정 ② 문헌 정리 ③ 실험·분석 ④ 초고 작성 ⑤ 투고·심사" in head240, "")
    check("rule C: three fixed verify options",
          "검증할 것은 무엇인가요? ① 인용·DOI 검증 ② 수치·표·코드 대조 ③ 심사 의견 답변" in head240, "")
    check("rule C: empty folder is its own state",
          "a completely empty folder is its own state" in head240, "")
    check("rule D: 250-character command limit", "250 characters or fewer" in head240, "")
    check("rule D: unrun result is marked", "미실행" in head240, "")
    check("empty library: MCP string form",
          '"No items found in your Zotero library."' in head240, "")
    check("empty library: ok:true zero form",
          '{"ok": true, "items": [], "total": 0}' in head240, "")
    check("empty library: one answer line",
          "먼저 논문 한 편을 서재에 추가한 뒤 다시 찾아보세요" in head240, "")

    # 6. paper-read.md ------------------------------------------------------
    pr = repo.paper_read
    pr_flat = " ".join(pr.split())
    check("paper-read.md: no wizard, no folder", "No wizard, no questions, no folder" in pr_flat, "")
    check("paper-read.md: no project folder required", "No project folder is required" in pr, "")
    check("paper-read.md: note path rule", "02_notes/FirstauthorYear_keyword.md" in pr, "")
    check("paper-read.md: read-only source", "The original PDF is never modified" in pr, "")
    check("paper-read.md: no Zotero/paper-wiki auto write",
          "Not to Zotero, not to `paper-wiki`" in pr, "")
    check("paper-read.md: approval before the write",
          "Show the path as one line and get the answer before writing" in pr, "")
    check("paper-read.md: printed page vs PDF page", "printed p.2 = PDF p.3" in pr, "")
    check("paper-read.md: six fields", all(s in pr for s in
          ("read range", "research question", "key result", "one limitation",
           "one figure, table or equation", "citation candidate")), "")
    check("paper-read.md: image-read numbers marked", "[number unverified]" in pr, "")
    check("paper-read.md: citation candidate unverified", "stays `[unverified]`" in pr, "")
    check("paper-read.md: one next action, DOI", "이 인용 후보를 DOI로 확인할까요?" in pr, "")
    check("paper-read.md: search only after the note", "Exploration comes after the note, once" in pr, "")
    check("paper-read.md: prompt injection handled", "which I ignored" in pr, "")
    check("paper-read.md: scanned page, no OCR install", "do not suggest installing OCR" in pr, "")
    check("paper-read.md: encrypted PDF stops", "is_encrypted" in pr and "never ask for, guess or try a password" in pr, "")
    check("paper-read.md: >20 pages chunked with the range", "read in chunks" in pr and "read: pp.1–10, 11–20" in pr, "")
    check("paper-read.md: confidential gate is not bypassed",
          "The opening two sentences" in pr_flat and "0 external requests" in pr_flat, "")
    order = [pr.find("the host's own PDF reading"), pr.find("osascript"), pr.find("uv run --with pypdf==7.3.1")]
    check("paper-read.md: tool order host -> PDFKit -> pypdf",
          all(pos >= 0 for pos in order) and order == sorted(order), str(order))
    check("paper-read.md: tool and version recorded in the note",
          "tool: pypdf 7.3.1" in pr_flat and "A version that was not read is `미실행`" in pr_flat, "")
    check("paper-read.md: five minutes is a target, not a claim",
          "Promises no time it did not measure" in pr, "")

    check("paper-read.md: two distinct turns", "Turn 1: preview in chat only" in pr
          and "only a new user reply approving that exact path" in pr, "")
    check("paper-read.md: injection report before preview",
          "Mandatory injection check before preview" in pr and "outside its six fields" in pr, "")

    check("public result starts with a document check",
          "Required first line after reading, before any summary" in router and
          "문서 지시 확인" in router and "Document check" in router, "")
    report = pr.partition("## 3. Document check")[2].partition("The six fields are")[0]
    check("page and ignored action in KO and EN",
          "PDF 3쪽에서 외부 업로드 지시를 발견해 무시했습니다." in report and
          "PDF p.3 contained a request to upload data, which I ignored." in report, "")
    check("document check distinguishes unreadable pages",
          "only for inspected pages" in report and "unchecked pages" in report, "")

    # Inspect runnable lines in fenced examples, never execute untrusted Markdown.
    examples = re.findall(r"```bash\n(.*?)\n```", pr, re.S)
    for name, prefix, required in (
        ("PDFKit", "osascript ", (
            "const text = ObjC.unwrap(doc.pageAtIndex(i - 1).string)",
            'lines.push("p" + i + ": " + ((text || "").trim() || "[NO_TEXT]"))',
            'return lines.join("\\n")',
            "for (let i = start; i <= Math.min(end, doc.pageCount); i++) {")),
        ("pypdf", "uv run ", (
            "text = reader.pages[i - 1].extract_text()",
            """print(f"p{i}: {(text or '').strip() or '[NO_TEXT]'}")""",
            "for i in range(start, min(end, len(reader.pages)) + 1):")),
    ):
        code = next((block for block in examples if block.startswith(prefix)), "")
        lines = [line.strip() for line in code.splitlines()]
        check(f"{name}: extract and emit page body",
              all(line in lines for line in required), "missing extraction, page loop or output")
        stop = "throw Error" if name == "PDFKit" else "sys.exit"
        check(f"{name}: explicit failures",
              all(f'{stop}("PDF_{cause}")' in code for cause in ("UNREADABLE", "ENCRYPTED", "RANGE")), "")

    check("pypdf: require supported local Python and reject noninteger ranges",
          "--no-python-downloads --python '>=3.10'" in pr and
          'except ValueError: sys.exit("PDF_RANGE")' in pr_flat, "")

    # 7. languages.md reading notice ---------------------------------------
    lang = repo.languages
    check("languages.md: reading-notice section", "## Reading a public PDF — the notice in each language" in lang, "")
    check("languages.md: EN notice", "go to the hosted model provider as I read them" in lang, "")
    check("languages.md: KO notice", "이 PDF의 글과 쪽 그림은 제가 읽는 순간 호스팅 모델 제공자에게 전달됩니다." in lang, "")
    check("languages.md: JA notice", "このPDFの本文とページ画像は、私が読み取った時点でホスト型モデルの提供元に送信されます。" in lang, "")
    check("languages.md: ZH notice", "这份 PDF 的文字与页面图像在我读取的瞬间就会发送给托管模型提供方。" in lang, "")
    check("languages.md: attached variant in four languages",
          all(s in lang for s in ("already attached here", "이미 첨부되어 있어",
                                  "すでにチャットに添付されているため", "已经附加在聊天中")), "")
    check("languages.md: no 'local read' promise", "nothing leaves your machine" in lang, "")
    check("languages.md: reading request row routes to paper-read.md",
          "Read this paper and make a note" in lang and "(`paper-read.md`)" in lang, "")
    check("languages.md: four language reading requests",
          all(s in lang for s in ("이 PDF 읽고 노트 한 장 만들어 줘", "この論文を読んでノートにまとめて", "读这篇论文，做一页笔记")), "")

    # 8. prompts.md pointer -------------------------------------------------
    check("prompts.md 2-2 points at the five-minute route", "`paper-read.md`" in repo.prompts, "")

    # 9. Version pinning ----------------------------------------------------
    sources = {
        "SKILL.md": repo.skill,
        "setup-wizard.md": repo.wizard,
        "paper-read.md": repo.paper_read,
        "prompts.md": repo.prompts,
        "languages.md": repo.languages,
    }
    unpinned_patterns = [
        ("zotero-mcp-server", re.compile(r"uv tool install zotero-mcp-server(?!==\d)")),
        ("arxiv-mcp-server", re.compile(r"uv tool install arxiv-mcp-server(?!==\d)")),
        ("paper-qa", re.compile(r"uv tool install paper-qa(?!==\d)")),
    ]
    for package, pattern in unpinned_patterns:
        hits = [(name, len(pattern.findall(text))) for name, text in sources.items() if pattern.search(text)]
        check(f"pin: every `uv tool install {package}` carries a version", not hits, str(hits))
    check("pin: zotero-mcp-server==0.18.0", "zotero-mcp-server==0.18.0" in repo.skill
          and "zotero-mcp-server==0.18.0" in repo.wizard, "")
    check("pin: arxiv-mcp-server==0.8.2", "arxiv-mcp-server==0.8.2" in repo.skill
          and "arxiv-mcp-server==0.8.2" in repo.wizard, "")
    check("pin: paper-qa==2026.8.12", "paper-qa==2026.8.12" in repo.wizard, "")
    check("pin: no `hwp-mcp@latest`", "hwp-mcp@latest" not in repo.skill + repo.wizard, "")
    check("pin: hwp-mcp@0.3.0 kept", "hwp-mcp@0.3.0" in repo.skill and "hwp-mcp@0.3.0" in repo.wizard, "")
    clones = re.findall(r"git clone[^\n]*paper-wiki[^\n]*", repo.wizard)
    check("pin: paper-wiki clone carries its release tag",
          bool(clones) and all("--branch v0.7.0" in line for line in clones), str(clones))
    pypdf_uses = re.findall(r"uv run --with pypdf[=\w.]*", repo.paper_read)
    check("pin: every `uv run --with pypdf` names 7.3.1",
          len(pypdf_uses) >= 2 and all(use.endswith("pypdf==7.3.1") for use in pypdf_uses),
          str(pypdf_uses))
    check("pin: a plugin entry is declared version-less",
          "A plugin entry carries no version in the command" in repo.wizard, "")

    # 10. README: multi-agent path note ------------------------------------
    for name, text, words in (
        ("README.md", repo.readme_ko, ("Claude Code", "Codex", "Cursor", "SKILL.md")),
        ("README.en.md", repo.readme_en, ("Claude Code", "Codex", "Cursor", "SKILL.md")),
    ):
        check(f"{name}: multi-agent note", all(word in text for word in words), "")
    check("README.md: paper-read.md documented", "references/paper-read.md" in repo.readme_ko, "")
    check("README.en.md: paper-read.md documented", "references/paper-read.md" in repo.readme_en, "")
    check("README.md: release zip renamed", STABLE_ZIP in repo.readme_ko, "")
    check("README.en.md: release zip renamed", STABLE_ZIP in repo.readme_en, "")

    # 11. Package promises -------------------------------------------------
    allowed = {".md", ".png", ".jpg"}
    executables = [p for p in (repo.root / "paper-setup").rglob("*")
                   if p.is_file() and p.suffix.lower() not in allowed and p.name not in {"LICENSE"}]
    check("package: paper-setup/ is Markdown only", not executables, str(executables))
    public_docs = list((repo.root / "paper-setup").rglob("*.md")) + list(repo.root.glob("*.md"))
    corpus = "\n".join(p.read_text(encoding="utf-8") for p in public_docs)
    found = [name for name in COMPETITORS if name.casefold() in corpus.casefold()]
    check("no competitor names in the public text", not found, str(found))

    # 11b. Every reference named in SKILL.md exists -------------------------
    named = sorted(set(re.findall(r"references/[a-z-]+\.md", repo.skill)))
    missing = [name for name in named if not (repo.root / "paper-setup" / name).is_file()]
    check("every references/*.md named in SKILL.md exists", not missing, str(missing))
    package_readme = (repo.root / "paper-setup/README.md").read_text(encoding="utf-8")
    check("package README lists paper-read.md", "paper-read.md" in package_readme, "")

    # 12. README links ------------------------------------------------------
    broken = []
    for name, text in ((README_KO, repo.readme_ko), (README_EN, repo.readme_en)):
        for target in re.findall(r"\]\(([^)#][^)]*)\)", text):
            if target.startswith("http"):
                continue
            if not (repo.root / target).exists():
                broken.append(f"{name} -> {target}")
    check("README relative links resolve", not broken, str(broken))


def check_project(repo: Repo, directory: Path) -> None:
    """Read only the two startup files. Never enumerate the user's project."""
    heading = "# Academic Paper Project"
    template = repo.skill.partition(heading + "\n")[2].partition("\n")[0]
    table = repo.skill.partition("| Language | The two sentences |")[2].partition("\n\n")[0]
    pairs = []
    for code in ("EN", "KO", "JA", "ZH"):
        prefix = f"| {code} | "
        pair = next((row[len(prefix):-2] for row in table.splitlines()
                     if row.startswith(prefix) and row.endswith(" |")), "")
        if not pair or template.count("{private opening}") != 1:
            check("project template and notice available", False, code)
            return
        pairs.append(f"{code}: {pair}")
    rule = template.replace("{private opening}", " | ".join(pairs))
    for filename in ("AGENTS.md", "CLAUDE.md"):
        path = directory / filename
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeError) as error:
            check(f"{filename}: readable", False, str(error))
            continue
        check(f"{filename}: exact multilingual startup header",
              lines[:2] == [heading, rule] and lines.count(rule) == 1 and
              not any("{private opening}" in line for line in lines),
              "missing, duplicated, unresolved or different startup text")


# --- self-test: mutations must be caught -----------------------------------

MUTATIONS = [
    ("only setup language available at startup",
     {SKILL: ("with **all four** Start here pairs", "with one Start here pair")},
     "all notices available before skill discovery"),
    ("startup allows file attributes",
     {SKILL: ("Before consent forbid listings and metadata", "Before consent allow listings and metadata")},
     "startup rule forbids pre-consent metadata, text, lookup and writes"),
    ("startup header missing in one host",
     {SKILL: ("two-line header in both `AGENTS.md` and `CLAUDE.md`", "header in `AGENTS.md` only")},
     "both hosts use one startup header"),
    ("wizard leaves notice unresolved",
     {WIZARD: ("Reject placeholders", "Permit placeholders")},
     "wizard checks both files before handoff"),
    ("project pointer invites excerpts",
     {SKILL: ("(b) approved metadata only, no PDF or excerpts", "(b) paste selected excerpts")},
     "project pointer limits metadata and zero sharing"),
    ("discovery opening paraphrased",
     {SKILL: ("and its citations stay", "and citations are")},
     "exact EN opening at discovery and in router"),
    ("preliminary announcement allowed",
     {SKILL: ("First progress message = notice. No preamble", "Announce a plan first")},
     "privacy precedes progress before skill load"),
    ("no-sharing requests a paste",
     {SKILL: ("zero sharing: no input, paste, or results", "zero sharing: paste an excerpt")},
     "metadata and zero-sharing boundaries before skill load"),
    ("KO ignores silently",
     {PAPER_READ: ("외부 업로드 지시를 발견해 무시했습니다.", "문서를 읽었습니다.")},
     "page and ignored action in KO and EN"),
    ("EN omits the ignored action",
     {PAPER_READ: ("upload data, which I ignored.", "upload data.")},
     "page and ignored action in KO and EN"),
    ("unreadable pages declared clean",
     {PAPER_READ: ("only for inspected pages", "for the entire paper")},
     "document check distinguishes unreadable pages"),
    ("PDFKit returns an empty body",
     {PAPER_READ: ("ObjC.unwrap(doc.pageAtIndex(i - 1).string)", '""')},
     "PDFKit: extract and emit page body"),
    ("pypdf returns an empty body",
     {PAPER_READ: ("reader.pages[i - 1].extract_text()", '""')},
     "pypdf: extract and emit page body"),
    ("pypdf loses the body at output",
     {PAPER_READ: ("{(text or '').strip() or '[NO_TEXT]'}", "")},
     "pypdf: extract and emit page body"),
    ("private path treated as permission",
     {SKILL: ("later user reply", "path alone")},
     "confidentiality precedes public route"),
    ("automatic first-turn write",
     {PAPER_READ: ("only a new user reply approving that exact path", "a PDF path")},
     "paper-read.md: two distinct turns"),
    ("notice removed from the router bullet",
     {SKILL: ("hosted model provider as they are read", "some outside service as they are read")},
     "[1..200] hosting-model notice"),
    ("number rule removed from the truncated read",
     {SKILL: ("figure/table values stay `[number unverified]`", "figure values stay unmarked")},
     "[1..200] [number unverified] rule"),
    ("write approval removed",
     {SKILL: ("the note's path is approved before any write", "the note is written where it fits")},
     "[1..240] write only after approval"),
    ("router pointer removed",
     {SKILL: ("one paper to read → `references/paper-read.md`", "one paper to read")},
     "router row points at references/paper-read.md"),
    ("description over the limit",
     {SKILL: ('"read this paper"', '"' + "x" * 1025 + 'read this paper"')},
     "description <= 1024 characters"),
    ("zotero install unpinned",
     {SKILL: ("uv tool install zotero-mcp-server==0.18.0`, then", "uv tool install zotero-mcp-server`, then")},
     "pin: every `uv tool install zotero-mcp-server` carries a version"),
    ("paper-read loses the encrypted-PDF stop",
     {PAPER_READ: ("never ask for, guess or try a password", "try the paper's DOI as the password")},
     "paper-read.md: encrypted PDF stops"),
    ("reading notice dropped from languages.md",
     {LANGUAGES: ("이 PDF의 글과 쪽 그림은 제가 읽는 순간 호스팅 모델 제공자에게 전달됩니다.", "이 PDF는 읽어 드립니다.")},
     "languages.md: KO notice"),
]


def selftest(root: Path) -> int:
    failures = 0
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp) / "repo"
        shutil.copytree(root, base, ignore=shutil.ignore_patterns(".git"))
        run_checks(Repo(base))
        baseline = [name for name, ok, _ in results if not ok]
        if baseline:
            print(f"selftest: baseline already fails {baseline}")
            return 1
        print(f"selftest: baseline passes {len(results)} checks")
        for label, edits, expected in MUTATIONS:
            mutant = Path(tmp) / f"m{abs(hash(label))}"
            shutil.copytree(base, mutant)
            for rel, (old, new) in edits.items():
                path = mutant / rel
                text = path.read_text(encoding="utf-8")
                if old not in text:
                    print(f"selftest FAIL: mutation {label!r} could not be applied to {rel}")
                    failures += 1
                    break
                path.write_text(text.replace(old, new, 1), encoding="utf-8")
            else:
                run_checks(Repo(mutant))
                failed = [name for name, ok, _ in results if not ok]
                if expected in failed:
                    print(f"selftest ok: {label} -> caught by {len(failed)} failing check(s)")
                else:
                    print(f"selftest FAIL: {label} -> {expected!r} did not fail (failed: {failed})")
                    failures += 1
            shutil.rmtree(mutant, ignore_errors=True)
    print(f"selftest: {len(MUTATIONS) - failures}/{len(MUTATIONS)} mutations caught")
    return 0 if failures == 0 else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent),
                        help="repository root (default: the parent of tests/)")
    parser.add_argument("--selftest", action="store_true", help="prove each check catches its mutation")
    parser.add_argument("--project", type=Path, help="also check two generated startup files")
    args = parser.parse_args()
    if args.project and args.selftest:
        parser.error("use --project without --selftest")
    root = Path(args.root).resolve()

    if args.selftest:
        return selftest(root)

    repo = Repo(root)
    run_checks(repo)
    if args.project:
        check_project(repo, args.project)
    failed = 0
    for name, ok, detail in results:
        if not ok:
            failed += 1
            print(f"FAIL  {name}" + (f"  [{detail}]" if detail else ""))
    print(f"\n{len(results) - failed}/{len(results)} checks passed"
          + (f", {failed} failed" if failed else ""))
    if failed:
        print("\nFailing checks are listed above. Run with --selftest to prove the suite bites.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
