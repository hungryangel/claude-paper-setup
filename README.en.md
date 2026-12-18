# 🪄 paper-setup

**English** · [한국어](README.md)

**Not another draft generator.**<br>
**An end-to-end research paper pipeline designed backwards from peer-review responses.**

Setup is one link. Paste it into Claude Code and it builds your paper folder, your working rules and the Zotero connection; from there `RQ` → `literature` → `analysis` → `draft` → `reviewer response` run in one folder, every reviewer comment is matched one-to-one, and the response letter and the revised manuscript are tracked together. Anything it couldn't confirm stays marked `[unverified]`.

`Claude Code Pro or higher` · `Claude Code · Codex` · `한국어 / English / 日本語 / 中文` · [Install](#install-20-minutes) · [Changelog](CHANGELOG.md)

[![release](https://img.shields.io/github/v/release/hungryangel/claude-paper-setup?label=release)](https://github.com/hungryangel/claude-paper-setup/releases) [![license](https://img.shields.io/github/license/hungryangel/claude-paper-setup)](LICENSE)

> [!NOTE]
> This independent, free tool is unaffiliated with Anthropic. Files the AI reads are sent to the model provider.

> [!WARNING]
> **For confidential, unpublished or under-review work, run the wizard in an empty project first.**
> Codex CLI 0.177.3 omits skill descriptions at startup by default (`omit_skill_descriptions = true`). If you copy only the skill without project rules, Codex may inspect file metadata or read the manuscript before asking what you agree to share. It cannot enforce a first-response notice in this setup.
>
> In our English-language tests in projects initialized with `AGENTS.md` and `CLAUDE.md`, Codex gave the two-sentence notice first and waited for a sharing choice. These instructions do not block file access. Test with a synthetic PDF in a fresh session before adding private files.

## From research question to submission checklist in v2.3.0

- **“Start the thesis questions for my research plan.”** The [interview](paper-setup/references/prompts.md) starts with one research question. Results and contributions wait for the author's evidence.
- **“Give me a one-page submission checklist.”** The [checklist](paper-setup/references/word-review.md) maps each question to the introduction, methods, results and conclusion. It distinguishes unread material from possible omissions and checks one claim in depth. Copy the recheck cue from chat to use it later.
- **“Find studies citing this public seed paper.”** Start with a published DOI, title or public PDF. Approve the exact scope for [a one-hop OpenAlex search](paper-setup/references/citation-verification.md) in one direction, references or citing works. Choose one of up to three candidates and approve its metadata check separately. Verification requires the original passage, context and page. Private, unpublished and under-review work blocks external requests.

## Connect reviewer comments to revisions

- **“Turn the reviewer reports into a response table.”** The [response table](paper-setup/references/response-to-reviewers.md) pairs each original comment with a proposed change, its location and supporting evidence. Mock comments stay in a separate practice table. Unverified figures remain `[AUTHOR TO CONFIRM]`. The workflow never infers counts from percentages. Mark a change complete only after checking the revised file.
- **“Show me how you would revise paragraph two in a copy of this public DOCX.”** Check the [before and after text and new path](paper-setup/references/docx-copy.md). Approve in a later reply to create a copy with one plain paragraph changed. The original stays intact. Check pagination and table layout across pages in Word. Private manuscripts, PDFs and Hangul files are excluded from copy editing.
- **“Connect Hangul readers for this session.”** [Optional setup](paper-setup/references/setup-wizard.md) checks existing connections and host policy before asking permission to install `hwp-mcp@0.3.0` in an isolated directory. It uses neither a global install nor `npx`. HWP and HWPX support covers reading and comparing text and tables only. Writing is unsupported.

## Review a manuscript

Compare numbers in the abstract with the results table without overwriting your manuscript. After you edit a sentence, ask the agent to check it again. [Manuscript review guide](paper-setup/references/word-review.md)

> Compare the abstract and discussion in the public paper.docx against its results table.

Start with one finding and two quoted locations. For the same group, a rise from 40% to 60% is 20 percentage points or a 50% relative increase. Review the suggestion in chat, edit the file yourself, then ask for a fresh check. Moved or duplicated sentences require manual confirmation. The review writes neither the original nor a copy.

- DOCX uses the Python 3.9+ standard library for ordinary paragraphs and simple tables. Tracked changes, merged cells and footnotes may be missed.
- HWP and HWPX need the existing `hwp-mcp@0.3.0` readers. We read text and tables from synthetic HWP and HWPX documents in Claude Code on macOS with a session-only MCP connection. If either reader is unavailable, review stops with a manual check. Inspect merged cells and layout in the original application.
- Supply a public KCI record to compare against OpenAlex. Matching metadata without the passage stays `full-text unverified`. Private manuscripts skip external lookups and KCI comparison even after full-text sharing.

## Why start from the reviewer response

Tools that produce a draft are everywhere. Papers are rarely won or lost there. They are decided in the stretch afterwards — a major revision, a pile of reviewer comments that each need a change and a piece of evidence matched to them, and a response letter plus a revised manuscript due by a date. The clock is running, the comments overlap, and a sentence saying "we have revised" that is not actually in the file cannot be taken back.

This tool was designed backwards from that stretch. What a reviewer response demands — a one-to-one match per comment, the exact place in the manuscript, citations with their evidence, a check before anything is submitted — sits at the centre, and the RQ, the literature, the analysis and the draft before it are built on the same memory.

![paper-setup flow — one link to install, then RQ → literature → analysis → draft → reviewer response](assets/paper-setup-flow.en.png)

## Three things that set it apart

### 1. Review Response & Revision Loop — from a reviewer comment to the revised file

- **One-to-one comment matching** — it reads the decision letter first and extracts the decision type, the deadline, the editor's own requests and each reviewer's numbering, then builds one row per comment: `# · Reviewer said (quoted) · What it asks · Action · Where in the manuscript · Status`. Two reviewers saying the same thing are never merged into one answer; each is answered and cross-referenced ("see also R2.3").
- **The response letter and the manuscript at once** — answers are written in R-A-C form (reviewer point → action taken with its exact location → comment to the reviewer), and a one-page revision map (section · change · reviewer point) makes the letter and the revised file point at the same places. The letter to the editor and the resubmission checklist belong to the same flow.
- **"Revised" only after it is in the file** — before the letter leaves, every stated location is opened and the quoted sentence, the new sentence and the number are read. A row that is not done says `not yet`, and no location says "throughout". A change that was planned but reported as made is the one mistake at this stage that cannot be fixed after submission.
- **Citations behind the changes are checked in the same flow** — each citation in the manuscript is checked in three passes (existence → metadata → page), and anything unconfirmed stays `[unverified]`.
- See [`paper-setup/references/response-to-reviewers.md`](paper-setup/references/response-to-reviewers.md) · `SKILL.md` Stage 5b

### 2. Researcher Bridge — Zotero + Google Drive, native thinking into an English paper

**Built for non-native and Korean researchers bridging native-language thinking to English publication — Zotero + Google Drive + Claude Code / Codex.**

- **The combination a real lab uses, in one pass** — the Zotero install and library connection, and Google Drive for one folder across machines, are set up in the same install step. What to do after the connection (put one paper in → find and read it again → export `refs.bib`) sits in a short reference of its own.
- **Instruction language and deliverable language are separate** — give instructions in Korean and write the manuscript in English (SCI/SSCI). Nobody is asked to give instructions in a language that is not theirs; the manuscript language is chosen separately.
- **Translation that matches the register** — a quote moved between languages keeps the original and marks the translation `[번역]` / `[translation]`, and the four traps that make translated academic prose read as machine-written are avoided. The agent never silently rewrites your sentences into a "better" register — it shows before and after.
- See [`languages.md`](paper-setup/references/languages.md) · [`zotero-usage.md`](paper-setup/references/zotero-usage.md) · [`setup-wizard.md`](paper-setup/references/setup-wizard.md)

### 3. Full Pipeline Memory — nothing breaks between the RQ and the response letter

- **Five stages as one flow** — ① Question (research gap → FINER score → frozen into `03_draft/00_protocol.md`) ② Literature (search strings → 10–15 key papers → notes clustered by theme → citation keys frozen) ③ Data (analysis plan → reproducible scripts → numbers checked) ④ Draft (IMRAD skeleton → evidence-constrained sentences) ⑤ Verify and submit (three-pass citation check → journal formatting → reviewer response).
- **The memory is in the folder, not the chat** — `01_papers/` `02_notes/` `03_draft/` `04_figures/` `results/` `05_refs/` and the project rules (`CLAUDE.md`, `AGENTS.md` for Codex) stay, so the next session picks up the paper you read yesterday and the RQ you froze yesterday.
- **Analysis in Claude Science, numbers checked on your own machine** — figures go to Claude Science, and the numbers in a table and in the prose are compared by actually running Python/R on your machine. Every value the draft or the response letter quotes is read from `results/`.
- See `SKILL.md` `Step 5 — The five stages` · [`prompts.md`](paper-setup/references/prompts.md)

## Who this is for

- **Anyone sitting on a major revision with a response letter to write** — twenty reviewer comments, no time, and no clear record of what changed for which comment. If you have already initialized the project, go straight to the reviewer-response stage.
- **A new graduate student or researcher whose desk is already buried in papers** — the PDFs have piled up and there is no obvious place to start. It builds the paper folder and the literature-note structure first, so you can open with "read these three PDFs and pull out the research gap."
- **Anyone who worries an AI will invent a citation** — every citation you attach to a draft is checked in three passes (exists → metadata → page), and anything it cannot confirm stays `[unverified]`. Not inventing is the rule it works by.
- **Someone who thinks in Korean and writes in English** — instructions in Korean, manuscript in English, with the register and notation rules in `references/languages.md`.
- **Someone who wants the folders and the reference list tidy without writing any code** — paste one link; it creates the Zotero library connection, the paper folder and the project rules for you.

## Why paper-setup

A normal AI chat forgets the paper you read yesterday, does not remember what a reviewer asked for, doesn't check its numbers, and ends the moment you close the tab. paper-setup is built to stay with one paper until it's done — not until the draft exists, but until the response letter goes out.

| | A normal AI chat | paper-setup |
| --- | --- | --- |
| **Reviewer response** | A letter written by hand per comment, drifting from the file | One-to-one table with location and status; only what is in the file counts as revised |
| **Memory** | Starts from a blank page every session | Your paper folder, working rules, and bibliography carry over to the next session |
| **Numbers and citations** | Plausible-sounding sentences | Three-step check — existence → metadata → page number — with `[unverified]` when it can't confirm |
| **Submission** | Formatting each journal by hand | Journal formatting and a reviewer response table in the same flow |
| **Confidentiality** | Paste first, think later | Project instructions require a disclosure, a sharing choice and a pause on external lookups |
| **Language** | Mostly English instructions | Instructions in Korean with an English manuscript; four languages under the same rules |

## What's inside

- **SKILL.md** — the wizard itself. A few questions, then it builds your folder structure and working rules. All five stages and the reviewer response (Stage 5b) live here.
- **references/setup-wizard.md** — the order of the setup conversation and what to ask back.
- **references/languages.md** — conventions and tone for each of the four languages.
- **references/journal-formatting.md** — a per-journal submission checklist.
- **references/citation-verification.md** — the three-step citation check.
- **references/response-to-reviewers.md** — reviewer replies and a point-by-point table, the revision map, the editor's letter, the resubmission checklist.
- **references/prompts.md** — ready-to-paste prompts for each stage.
- **references/zotero-usage.md** — the three steps after the Zotero connection: put in, find and read, export to `refs.bib`.
- **references/paper-read.md** — one public PDF into a one-page note (five-minute target): no wizard, three reading routes in order (host reader → macOS `osascript` → pinned `pypdf`), six lines each with a page number, and the path approved before anything is written.

## Install (20 minutes)

### What you need — Python is optional

| What | If it is missing |
| --- | --- |
| Claude Code Pro or higher | This is what the tool runs on |
| Zotero (free) | The library connection is skipped and everything else carries on |
| Python 3.10+ — **optional** | Only `paper-wiki` (the citation wiki), statistics and charts, and `hwpx-plugin` (an optional Hangul tool) are lost. **Literature work, folder creation, the Zotero connection and the three-pass citation check all run without Python** |
| Python 3.9+ — DOCX review and one-hop search | Skip both if unavailable. The search also requires a POSIX-compatible shell. |

The Zotero bridge (`zotero-mcp-server`) is installed with `uv`, and `uv` downloads a Python of its own when the system has none. Python 3.10+ is only for the optional tools above; when it is missing, the wizard marks those rows `skipped` and continues with the rest.

### Method A — one link

Open Claude Code and paste this in.

```
Copy the paper-setup folder from this repository to ~/.claude/skills/paper-setup, then read SKILL.md and set up my paper environment.
https://github.com/hungryangel/claude-paper-setup/tree/v2.3.0
```

### Method B — download it yourself

1. Download [paper-setup-v2.3.0.zip](https://github.com/hungryangel/claude-paper-setup/releases/download/v2.3.0/paper-setup-v2.3.0.zip). The [release notes](https://github.com/hungryangel/claude-paper-setup/releases/tag/v2.3.0) include the SHA-256 checksum.
2. Unzip it and put the `paper-setup` folder here.
   - macOS · Linux: `~/.claude/skills/paper-setup`
   - Windows: `%USERPROFILE%\.claude\skills\paper-setup`
3. Reopen Claude Code and say "Set up my paper writing environment."

A first setup takes 25–40 minutes; if you already have a manuscript, about 5.

### Any of them — Claude Code · Codex · Cursor

The same Markdown skill works across hosts. When each host loads project instructions can vary.

| Agent | How to start |
| --- | --- |
| Claude Code | Put it at `~/.claude/skills/paper-setup` and it is picked up by folder name; if not, type `/paper-setup` and repeat the request |
| Codex | Put the folder anywhere and name the path to `SKILL.md` in the chat — the same wizard runs |
| Cursor | The same: open the folder and point at `SKILL.md` |

- A host that does not look for a skills folder still works: **naming the path once** carries the setup and every later stage.
- Before working with private material, **initialize an empty project**. Even if you skip tool installs, the wizard writes the same two-line privacy header with all four language versions to `AGENTS.md` and `CLAUDE.md` and checks each file.
- In a fresh session at the project root, test with a synthetic PDF first. Expect two fixed sentences in the request language, then a choice of full text, approved metadata only or no sharing. Before the choice there should be no file inspection (even `ls` or `stat`), reading, external lookup or writing. Copying the skill alone does not create these startup rules. Withhold private material if the host accesses files early.

When the installs finish, the wizard shows you **what is actually there** as one table — item, version, state (installed / connected / skipped / failed) — and the same table is written to `paper-setup-log.md` in your project folder. Anything missing or not connected comes with its one next step.

## Your first message

After setup, check that the privacy notice appears before you use confidential material. Choose a request below. If you have received reviews, start with the first one.

```text
Read this decision letter and build a point-by-point table and a draft response — with the location in the revised manuscript
Read the three PDFs in 01_papers and pull out the research gap and three candidate RQs
Take the five citations in this paragraph I wrote and run the three-pass check against the original sources
Pick one paper I added to Zotero recently and summarise it by bibliography, abstract and full text
```

- The first is for a manuscript whose reviews have already come back. Change only the path to the decision letter.
- The second opens on papers you have not read yet; the third checks the citations in something you already wrote.
- The fourth needs a connected Zotero library. If the install receipt says `skipped` or `failed` for Zotero, take that row's one next step first.
- All four run under the same rule: no invented evidence, and a citation that could not be confirmed stays `[unverified]`.
- During review, the instructions require the agent to pause external searches and DOI lookups and keep citations marked `not checked`. Stop if the notice and sharing choices do not appear first.

## Say it in plain language — no commands

No slash commands and no special phrasing: say what you are trying to do, and it takes you to the right stage.

| What you want | What to say |
| --- | --- |
| A reply to the reviewers | `Write my response to the reviewers` · `Build the point-by-point table from this decision letter` |
| The tool that fits this stage | `Which tool should I use at this stage?` |
| A proposal skeleton, or the gap | `Draft a proposal skeleton` · `find the research gap` |
| The papers you put into Zotero, sorted out | `I added a paper to Zotero — summarise and organise it` |
| One PDF read into a one-page note | `Read this paper and make a note` · `이 PDF 읽고 노트 한 장 만들어 줘` |
| A figure or a number checked against the data | `Check my paper's figure against the underlying data` |
| Whether the citations are real | `Check whether these citations are right` (it asks once whether you mean DOI, numbers or a reviewer point) |
| Formatted for a journal | `Format this for the journal's submission rules` |

Korean, Japanese and Chinese work the same way — `심사위원 답변 써 줘`, `조테로에 논문 넣었어, 요약하고 정리해 줘`, 「論文の図の値を元データと照合して」, 「帮我搭开题报告框架」. The full table in four languages is in [references/languages.md](paper-setup/references/languages.md).

- After a first setup the wizard offers **one** next action. Ask `show me other examples` for the rest.
- An empty Zotero library never gets "compare three papers": it starts with "add one paper, then find it again".
- If the skill is not picked up automatically, type `/paper-setup` and repeat the request in one line.

## Using it with Claude Science (a paired workflow)

Send the analysis and the figures to Anthropic's [Claude Science](https://claude.ai/science) and keep this tool for the literature, the citations and the writing. Split that way, the same number is never produced twice.

| Work | Where | What stays in the folder |
| --- | --- | --- |
| Data analysis, statistics, figures | Claude Science (`claude.ai/science`, Pro or higher) | The figure file and the code that produced it |
| Literature, the Zotero library | paper-setup | `01_papers/`, `02_notes/`, `05_refs/refs.bib` |
| Three-pass citation check, drafting, journal formatting | paper-setup | `03_draft/`, `04_figures/` |

1. Turn on Claude Science at `claude.ai/science`, attach the data file, and make the analysis and the figures there.
2. The results are saved **in `~/claude-science-work` on that machine** — not in this paper folder. Copy the figure files, the notebook and the number table into `04_figures/`, `03_draft/analysis/` and `results/`.
3. In paper-setup, compare the numbers in the table with the numbers in the draft, then write `03_draft/`, and check every citation in three passes against the Zotero library and the PDFs on disk. A figure alone proves the shape and the axes, not the value.

To run the code on your own machine, open the Claude desktop app → Settings → Capabilities → "Let Claude Science run code on this computer". Code then runs in a virtual machine separate from your other files, and it can use the files you attach to the chat. Connect a machine as a lab machine (Add compute) when you want Claude to read a folder by name — the folder it reads and the place it saves results are different, so the results still come back from `~/claude-science-work` as in step 2. Data and files attached to a Claude Science chat are processed by the provider — the same notice this tool gives for any file it reads.

Running inside Claude Code, Codex or Cursor does not mean this session can call Claude Science; that is a different question from whether you can open the page. It is offered once when confirmed, and when it is not, the work proceeds with local Python/R and is not offered again. Claude Science is not HIPAA eligible, so clinical and protected material is not attached to it.

## Read a public paper

Try `Read this public PDF and show me a one-page note with page references.` The `paper-read` workflow skips setup and aims to preview six fields in five minutes. To save the note, check the proposed path and approve it in a follow-up message.

- The first 240 lines of `SKILL.md` cover disclosure to the model provider, sharing choices for private work, the `[number unverified]` label for values read from images and approval before saving. These instructions apply once the host reads the skill.
- The installation examples pin `arxiv-mcp-server==0.8.2` and `zotero-mcp-server==0.18.0`.

## What's new in v2

- **Reviewer responses** — the decision letter becomes a point-by-point table, with the location, status and revision map built alongside the letter.
- **Four languages** — no more Korean-only guidance while you write in English.
- **Journal formatting** — you no longer have to match each journal's style by hand.
- **Citation checks** — existence, metadata, and page numbers are cross-checked, and anything unconfirmed stays `[unverified]`.
- **Private manuscripts** — The wizard writes notices in four languages and the sharing rules to both project instruction files.
- **Install receipt** — each install is reported as it runs, and when they finish you get the list, the versions and the state in one table, saved to the log. A first setup is less likely to hide a gap until later.
- **A stage router** — the current stage (question, literature, analysis, draft, verification) decides the tool and the one next action. The first setup screen offers one action; the rest open on request.
- **Zotero after the connection** — putting one paper in, finding it again and exporting it live in a short reference of their own.
- **Plain-language requests** — Korean, English, Japanese and Chinese everyday sentences reach the same stage, with no slash command.

## Rest easy — and the limits

> [!NOTE]
> This tool won't write your paper for you. It doesn't produce sentences it can't support, and it doesn't hide a citation it couldn't verify — it marks it. That's the rule it works by.

- **It runs on your computer** — the files live in `~/.claude/skills/paper-setup`, and there are no executables.
- **Your manuscript stays in your folder** — your working folder and bibliography stay on your machine or in your own Google Drive.
- **What the model provider receives** — Files and metadata the AI reads and any text you paste into chat. Check your sharing permissions first.
- **A reviewer response never leaves on its own** — nothing is submitted until you send it, and a change that is not in the file is never written up as revised.
- **Non-commercial** — `paper-wiki` is free for non-commercial research and study only.

## FAQ

**What if I only need the reviewer response?**
Yes. In an initialized project, check the notice and choose what to share. Ask `Write my response to the reviewers`. Using the material you approved, the agent prepares a response table, manuscript locations, a draft letter, a revision map and a resubmission checklist.

**Do I need Python?**
Reading DOCX and running a one-hop search require Python 3.9+. The search also needs a POSIX-compatible shell. Literature work, the paper folder, the Zotero connection and the three-pass citation check run without it. Python 3.10+ is only for the optional tools — `paper-wiki`, statistics and charts, `hwpx-plugin` — and when it is missing those rows say `skipped` while everything else continues.

**Do I need to know how to code?**
No. The wizard shows one command at a time and reads the result back to you; you copy and paste.

**Can I skip Zotero?**
Yes. Skip that item and start with the paper folder, the rules file and the literature notes; you can connect it later.

**Can I use it together with Claude Science?**
Yes, if you split the roles. Do the analysis and the figures in Claude Science (`claude.ai/science`), bring the main files back from `~/claude-science-work` into `04_figures/` and `results/`, compare the numbers, and use paper-setup for the literature, the three-pass citation check and the writing in `03_draft/`. Whether this session can call Science is a separate question, so it is offered once when confirmed.

**Does it cost anything?**
The skill is MIT and free. You need a Claude Code Pro subscription or higher, and Zotero is free; `paper-wiki` is free for non-commercial research and study only.

## Repository layout

```
paper-setup/          the skill itself (SKILL.md + 9 references)
assets/               flow diagram images
legacy/               the v1 wizard (for reference)
CHANGELOG.md          what changed in each version
```

## License

MIT. Change it for yourself, use it at work — just remember that you're responsible for what this tool helps you produce.

<sub>*P.S. There is a [doodle](docs/figure-1.html) hidden in the margin of the manuscript.*</sub>
