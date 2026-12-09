# 🪄 Set Up Your AI Paper-Writing Assistant in 20 Minutes

**English** · [한국어](README.md)

Writing your first paper?
If the endless software installs and English menus made you want to give up before you even started, you're in the right place!

This **skill** is not a tool that asks AI to *write your paper for you*.
It's a guide that turns your own computer into a **personal research assistant that works from the papers you've actually read and steps in only where you get stuck.** 🤖✨

> 🆕 **v2.0.0** — Now speaks Korean, English, Japanese, and Chinese, and bundles journal submission formatting, reviewer responses, and citation verification into one package.

![paper-setup install and usage flow](assets/paper-setup-flow.en.png)

---

## 🎯 Just 2 things to check before you start

1. **A paid Claude Code subscription (Pro or higher)** — it won't work on a free account.
2. **An internet connection and 2GB of free disk space** — enough room for a few hundred photos.

> 💡 You don't need to install anything like Zotero beforehand. The skill checks your computer first, tells you exactly what it plans to change before installing, and only proceeds once you agree.

---

## 🚀 Two easiest ways to get started

### Method A. Copy the link and go ⭐ *(recommended)*

Copy both lines below, paste them into the **Claude Code** chat, and hit Enter!

```text
https://github.com/hungryangel/claude-paper-setup
Copy the paper-setup folder from this repository to ~/.claude/skills/paper-setup, read SKILL.md, and set up my paper writing environment
```

> 💡 If it asks whether it may create files or run commands along the way, click **Allow**. Logins, passwords, and admin passwords are yours to type in.
>
> 💡 On Windows, change the path in the second line to `%USERPROFILE%\.claude\skills\paper-setup`.

### Method B. Drop the folder in yourself *(if the link won't open)*

1. Click **`Code` → `Download ZIP`** at the top right of this page and unzip it.
2. Move the **`paper-setup` folder** inside it to the location below.
   - macOS: `~/.claude/skills/paper-setup`
   - Windows: `C:\Users\<your-name>\.claude\skills\paper-setup`
3. Open **Claude Code** again and say:

```text
Set up my paper writing environment
```

---

Once you start, the skill **figures out your operating system (macOS or Windows) on its own**, asks only **a few short questions** (your field, the language of your paper, where to save things), and quietly sets up everything else. ⏱️ *(About 25–40 minutes for a first setup, or 5 minutes if you already have a manuscript)*

---

## 🧰 What's new in v2

- 🌏 **Four languages** — give instructions in Korean, English, Japanese, or Chinese. The instruction language and the paper language are separate choices, so you can work in Korean while writing an English SCI manuscript.
- 📐 **Journal-ready formatting** — reference style, declarations, anonymization, and cover letters, all sorted out in one pass.
- ✉️ **Reviewer responses** — it walks through each comment and drafts a reply plus a point-by-point response table.
- 🔍 **Three-step citation check** — does the citation exist? → do the DOI and metadata match? → do the quote and page number match the original? Retracted papers are flagged too.
- 📚 **Automatic reference manager (Zotero) setup** — guided from installation to library connection. *(You handle the login!)*
- 📁 **A tidy paper folder** — `01_papers`, `02_notes`, `03_draft`, `04_figures`, `05_refs`, plus the rules the AI should follow, all in one go.
- 📋 **An install report you can read** — if something didn't work, it doesn't hide it; it writes it in `paper-setup-log.md`.

---

## 💡 Your research helper, ready right after setup

- 📖 **The 20-minute paper-reading routine** — drop in one PDF and pull out just the core idea and the reviewer-relevant points
- ❓ **Research question (RQ) and hypothesis check** — is your question still too vague, or have you mixed it up with a hypothesis?
- 🗺️ **Prior-work map** — not a plain summary, but a hunt for the Research Gap in existing work
- ✉️ **Reviewer comment responses** — polite, logical drafts for even the toughest revision requests

---

## 🛡️ Rest easy (safety and limits)

- 🔐 **It never asks for passwords or personal details** — logins, terms of service, and computer admin passwords are always typed in by you.
- 💳 **Nothing is charged or signed up behind your back** — when a paid tool is needed, it shows you a comparison table only, and you make the call.
- ✍️ **The AI won't write the paper for you** — it doesn't invent citations, page numbers, sample sizes, or p-values; unconfirmed citations stay as `[unverified]`, unsupported sentences as `[needs evidence]`. Files the AI reads are sent to the model provider, and for a manuscript under review it tells you this at the start and lets you decide whether to share the original.
- 🧾 **Declarations are left blank** — all nine fields (conflict of interest, author approval, originality, duplicate submission, concurrent submission elsewhere, ethics approval, funding, data availability, and AI use) stay as `[USER TO CONFIRM]` so you can confirm each one yourself.
- ⚠️ **Commercial use caution** — among the optional tools, `paper-wiki` is free for non-commercial research and study only.
- 🏷️ **This is a personal project, unaffiliated with Anthropic.** It is not an official product of the same name.

---

## 📦 What's in this repository

- **`paper-setup/`** — the skill itself: `SKILL.md` + 6 files under `references/` + license documents. No executables, only Markdown.
  - More detail: [`paper-setup/README.md`](./paper-setup/README.md)
- **`legacy/`** — the v1 setup wizard (a single `.md` file). If you prefer the old way, it still works.
- **`CHANGELOG.md`** — what changed in each version.

---

*MIT licensed · free · change it however you like.*
