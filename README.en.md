# 🪄 paper-setup

**English** · [한국어](README.md)

**A setup wizard that gets your AI paper-writing environment running in 20 minutes — for Claude Code**

Copy one link into Claude Code and it sets up your paper folder, your working rules, and the Zotero connection for you. From the literature review through drafting, journal formatting, reviewer responses, and citation checks, it runs as one flow — and anything it couldn't confirm stays marked `[unverified]`.

`Claude Code Pro or higher` · `한국어 / English / 日本語 / 中文` · [Install](#install-20-minutes) · [Changelog](CHANGELOG.md)

[![release](https://img.shields.io/github/v/release/hungryangel/claude-paper-setup?label=release)](https://github.com/hungryangel/claude-paper-setup/releases) [![license](https://img.shields.io/github/license/hungryangel/claude-paper-setup)](LICENSE)

> [!NOTE]
> This is a free tool built by one person. It is not affiliated with Anthropic, and the files the AI reads are sent to the model provider. If your manuscript is under review, it tells you that up front and lets you decide whether to share the original.

![paper-setup install and usage flow](assets/paper-setup-flow.en.png)

## Who this is for

- **A new graduate student or researcher whose desk is already buried in papers** — the PDFs have piled up and there is no obvious place to start. It builds the paper folder and the literature-note structure first, so you can open with "read these three PDFs and pull out the research gap."
- **Anyone who worries an AI will invent a citation** — every citation you attach to a draft is checked in three passes (exists → metadata → page), and anything it cannot confirm stays `[unverified]`. Not inventing is the rule it works by.
- **Someone who wants the folders and the reference list tidy without writing any code** — paste one link; it creates the Zotero library connection, the paper folder and the project rules for you.

## Why paper-setup

A normal AI chat forgets the paper you read yesterday, doesn't check its numbers, and ends the moment you close the tab. paper-setup is built to stay with one paper until it's done.

| | A normal AI chat | paper-setup |
| --- | --- | --- |
| **Memory** | Starts from a blank page every session | Your paper folder, working rules, and bibliography carry over to the next session |
| **Numbers and citations** | Plausible-sounding sentences | Three-step check — existence → metadata → page number — with `[unverified]` when it can't confirm |
| **Submission** | Formatting each journal by hand | Journal formatting and a reviewer response table in the same flow |
| **Confidentiality** | Paste first, think later | A manuscript under review is flagged in its first two sentences, and outside lookups stop |
| **Language** | Mostly English instructions | Korean, English, Japanese, and Chinese under the same rules |

## What's inside

- **SKILL.md** — the wizard itself. A few questions, then it builds your folder structure and working rules.
- **references/setup-wizard.md** — the order of the setup conversation and what to ask back.
- **references/languages.md** — conventions and tone for each of the four languages.
- **references/journal-formatting.md** — a per-journal submission checklist.
- **references/citation-verification.md** — the three-step citation check.
- **references/response-to-reviewers.md** — reviewer replies and a point-by-point change table.
- **references/prompts.md** — ready-to-paste prompts for each stage.

## Install (20 minutes)

### What you need — Python is optional

| What | If it is missing |
| --- | --- |
| Claude Code Pro or higher | This is what the tool runs on |
| Zotero (free) | The library connection is skipped and everything else carries on |
| Python 3.10+ — **optional** | Only `paper-wiki` (the citation wiki), statistics and charts, and `hwpx-plugin` (an optional Hangul tool) are lost. **Literature work, folder creation, the Zotero connection and the three-pass citation check all run without Python** |

The Zotero bridge (`zotero-mcp-server`) is installed with `uv`, and `uv` downloads a Python of its own when the system has none. Python 3.10+ is only for the optional tools above; when it is missing, the wizard marks those rows `skipped` and continues with the rest.

### Method A — one link

Open Claude Code and paste this in.

```
Copy the paper-setup folder from this repository to ~/.claude/skills/paper-setup, then read SKILL.md and set up my paper environment.
https://github.com/hungryangel/claude-paper-setup
```

### Method B — download it yourself

1. Grab `paper-setup-v2.0.4.zip` from the [latest release](https://github.com/hungryangel/claude-paper-setup/releases/latest).
2. Unzip it and put the `paper-setup` folder here.
   - macOS · Linux: `~/.claude/skills/paper-setup`
   - Windows: `%USERPROFILE%\.claude\skills\paper-setup`
3. Reopen Claude Code and say "Set up my paper writing environment."

A first setup takes 25–40 minutes; if you already have a manuscript, about 5.

When the installs finish, the wizard shows you **what is actually there** as one table — item, version, state (installed / connected / skipped / failed) — and the same table is written to `paper-setup-log.md` in your project folder. Anything missing or not connected comes with its one next step.

## Your first three questions

When the setup ends, paste one of these three lines. Change only the file name or the folder.

```text
Read the three PDFs in 01_papers and pull out the research gap and three candidate RQs
Take the five citations in this paragraph I wrote and run the three-pass check against the original sources
Pull the papers I read most recently from my Zotero library and put them in a comparison table
```

- The first opens on papers you have not read yet; the second checks the citations in something you already wrote.
- The third needs a connected Zotero library. If the install receipt says `skipped` or `failed` for Zotero, take that row's one next step first.
- All three run under the same rule: no invented evidence, and a citation that could not be confirmed stays `[unverified]`.

## Using it with Claude Science (a paired workflow)

Send the analysis and the figures to Anthropic's [Claude Science](https://claude.ai/science) and keep this tool for the literature, the citations and the writing. Split that way, the same number is never produced twice.

| Work | Where | What stays in the folder |
| --- | --- | --- |
| Data analysis, statistics, figures | Claude Science (`claude.ai/science`, Pro or higher) | The figure file and the code that produced it |
| Literature, the Zotero library | paper-setup | `01_papers/`, `02_notes/`, `05_refs/refs.bib` |
| Three-pass citation check, drafting, journal formatting | paper-setup | `03_draft/`, `04_figures/` |

1. Turn on Claude Science at `claude.ai/science`, attach the data file, and make the analysis and the figures there.
2. Put the figure files (and the code that made them) into `04_figures/` in the paper folder — that folder is where a figure and its generating script live side by side.
3. In paper-setup, write `03_draft/` against those figures and check every citation in three passes against the Zotero library and the PDFs on disk.

To run the code on your own machine, open the Claude desktop app → Settings → Capabilities → "Let Claude Science run code on this computer". Code then runs in a virtual machine separate from your other files, and it can use the files you attach to the chat. Connect a Mac as a lab machine (Add compute) when you want Claude to read and write a folder by name, such as `04_figures/`. Data and files attached to a Claude Science chat are processed by the provider — the same notice this tool gives for any file it reads.

## What's new in v2

- **Four languages** — no more Korean-only guidance while you write in English.
- **Journal formatting** — you no longer have to match each journal's style by hand.
- **Reviewer responses** — comments become a point-by-point response table.
- **Citation checks** — existence, metadata, and page numbers are cross-checked, and anything unconfirmed stays `[unverified]`.
- **Confidentiality gate** — a manuscript under review is flagged in the first two sentences and outside lookups stop.
- **Install receipt** — each install is reported as it runs, and when they finish you get the list, the versions and the state in one table, saved to the log. A first setup is less likely to hide a gap until later.

## Rest easy — and the limits

> [!NOTE]
> This tool won't write your paper for you. It doesn't produce sentences it can't support, and it doesn't hide a citation it couldn't verify — it marks it. That's the rule it works by.

- **It runs on your computer** — the files live in `~/.claude/skills/paper-setup`, and there are no executables.
- **Your manuscript stays in your folder** — your working folder and bibliography stay on your machine or in your own Google Drive.
- **The files the AI reads, though** — are sent to the model provider. A manuscript under review is told this first, and you decide whether to share the original.
- **Non-commercial** — `paper-wiki` is free for non-commercial research and study only.

## FAQ

**Do I need Python?**
No. Literature work, the paper folder, the Zotero connection and the three-pass citation check run without it. Python 3.10+ is only for the optional tools — `paper-wiki`, statistics and charts, `hwpx-plugin` — and when it is missing those rows say `skipped` while everything else continues.

**Do I need to know how to code?**
No. The wizard shows one command at a time and reads the result back to you; you copy and paste.

**Can I skip Zotero?**
Yes. Skip that item and start with the paper folder, the rules file and the literature notes; you can connect it later.

**Can I use it together with Claude Science?**
Yes, if you split the roles. Do the analysis and the figures in Claude Science (`claude.ai/science`), put the figure files into `04_figures/`, and use paper-setup for the literature, the three-pass citation check and the writing in `03_draft/`.

**Does it cost anything?**
The skill is MIT and free. You need a Claude Code Pro subscription or higher, and Zotero is free; `paper-wiki` is free for non-commercial research and study only.

## Repository layout

```
paper-setup/          the skill itself (SKILL.md + 6 references)
assets/               flow diagram images
legacy/               the v1 wizard (for reference)
CHANGELOG.md          what changed in each version
```

## License

MIT. Change it for yourself, use it at work — just remember that you're responsible for what this tool helps you produce.
