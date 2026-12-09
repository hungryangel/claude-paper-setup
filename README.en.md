# 🪄 paper-setup

**English** · [한국어](README.md)

**A setup wizard that gets your AI paper-writing environment running in 20 minutes — for Claude Code**

Copy one link into Claude Code and it sets up your paper folder, your working rules, and the Zotero connection for you. From the literature review through drafting, journal formatting, reviewer responses, and citation checks, it runs as one flow — and anything it couldn't confirm stays marked `[unverified]`.

`Claude Code Pro or higher` · `한국어 / English / 日本語 / 中文` · [Install](#install-20-minutes) · [Changelog](CHANGELOG.md)

[![release](https://img.shields.io/github/v/release/hungryangel/claude-paper-setup?label=release)](https://github.com/hungryangel/claude-paper-setup/releases) [![license](https://img.shields.io/github/license/hungryangel/claude-paper-setup)](LICENSE)

> [!NOTE]
> This is a free tool built by one person. It is not affiliated with Anthropic, and the files the AI reads are sent to the model provider. If your manuscript is under review, it tells you that up front and lets you decide whether to share the original.

![paper-setup install and usage flow](assets/paper-setup-flow.en.png)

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

### Method A — one link

Open Claude Code and paste this in.

```
Copy the paper-setup folder from this repository to ~/.claude/skills/paper-setup, then read SKILL.md and set up my paper environment.
https://github.com/hungryangel/claude-paper-setup
```

### Method B — download it yourself

1. Grab `paper-setup-v2.0.2.zip` from the [latest release](https://github.com/hungryangel/claude-paper-setup/releases/latest).
2. Unzip it and put the `paper-setup` folder here.
   - macOS · Linux: `~/.claude/skills/paper-setup`
   - Windows: `%USERPROFILE%\.claude\skills\paper-setup`
3. Reopen Claude Code and say "Set up my paper writing environment."

A first setup takes 25–40 minutes; if you already have a manuscript, about 5.

When the installs finish, the wizard shows you **what is actually there** as one table — item, version, state (installed / connected / skipped / failed) — and the same table is written to `paper-setup-log.md` in your project folder. Anything missing or not connected comes with its one next step.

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

## Repository layout

```
paper-setup/          the skill itself (SKILL.md + 6 references)
assets/               flow diagram images
legacy/               the v1 wizard (for reference)
CHANGELOG.md          what changed in each version
```

## License

MIT. Change it for yourself, use it at work — just remember that you're responsible for what this tool helps you produce.
