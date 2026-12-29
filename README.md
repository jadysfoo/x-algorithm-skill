# X Algorithm Skill

**Write smarter. Understand the algorithm. Grow organically.**

[![Validate](https://github.com/jadysfoo/x-algorithm-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/jadysfoo/x-algorithm-skill/actions/workflows/validate.yml) [![Algorithm monitor](https://github.com/jadysfoo/x-algorithm-skill/actions/workflows/algorithm-monitor.yml/badge.svg)](https://github.com/jadysfoo/x-algorithm-skill/actions/workflows/algorithm-monitor.yml)

[简体中文](README.zh-CN.md) · [Install](docs/installation.md) · [Download ZIP](https://github.com/jadysfoo/x-algorithm-skill/archive/refs/heads/main.zip)

An open-source, algorithm-aware Agent Skill that analyzes, optimizes, and improves X posts using continuously maintained knowledge of X's public recommendation system.

## Install in your AI assistant

[＋ Add to Muse](https://jadysfoo.github.io/x-algorithm-skill/?lang=en#muse) · [＋ Add to ChatGPT](https://jadysfoo.github.io/x-algorithm-skill/?lang=en#chatgpt) · [＋ Install in Codex](https://jadysfoo.github.io/x-algorithm-skill/?lang=en#codex) · [＋ Install in Claude Code](https://jadysfoo.github.io/x-algorithm-skill/?lang=en#claude) · [↓ Download Skill](https://jadysfoo.github.io/x-algorithm-skill/?lang=en#other)

**Muse Space** · Paste this into a new Muse chat. If Muse cannot load GitHub, paste the [full 28-section prompt](muse/SPACE.md). Each user creates their own Space. Capabilities depend on the account.

```text
Create a private Muse Space called X Algorithm Studio. Read the full setup instructions below and build the interactive Space. If it already exists, preserve my drafts and settings.
https://raw.githubusercontent.com/jadysfoo/x-algorithm-skill/main/muse/SPACE.md

Load X Algorithm Skill for reviews, rewrites, comparisons, an X composer link and daily knowledge checks. Only open X when I click the button. I will confirm publication on X. If the file is unavailable, ask me to paste the full prompt. Report what actually works and any limitations.
```

## Start with one draft

[Download the repository](https://github.com/jadysfoo/x-algorithm-skill/archive/refs/heads/main.zip), extract it and rename the folder containing `SKILL.md` to `x-algorithm`. For Codex, put it under the project’s `.agents/skills/`. For other hosts, see the [installation guide](docs/installation.md).

Ask **“Optimize this post for X. Keep my voice.”** Paste your draft and any context that should survive the edit. Use **“audit only”** for feedback or **“final post only”** for copy-ready text.

> **Before** — It’s here! You can now export your notes, on desktop for now. CSV!
>
> **After** — You can now export your notes to CSV on desktop.

The first line now names the feature and keeps its platform limit. A strong original can stay unchanged.

## How the review works

The skill checks the opening, what a stranger can understand, originality, usefulness and visible risks. The default review shows the version, original and revised scores, the main issues, any relevant algorithm evidence, the edited post and the reasons for the changes.

The [Content Quality Score](references/scoring.md) is an independent editorial rubric. Hook, clarity, stranger readability, originality and shareability each contribute up to 15 points. Save and discussion value contribute 10 each, and readability 5. Risks are reported separately. A draft cannot establish account restrictions or predict impressions.

Use ordinary language to select audit, optimize, rewrite, compare, quick, reply, quote, thread, repurpose, strategy, account-audit or algorithm-update. For account analysis supply anonymized data with the time window.

## What the algorithm evidence means

The [ten growth claims](references/claims.md) link to scoped findings from the [public X repository](https://github.com/xai-org/x-algorithm). A coefficient on a predicted action cannot tell you how many impressions an actual interaction will generate. A denotes implementation, B official guidance or comments, C reproducible third-party research, and D an unverified hypothesis or experience. See the [reviewed revision](data/algorithm-version.json) and [rule records](data/algorithm-rules.json).

[GitHub Actions](https://github.com/jadysfoo/x-algorithm-skill/actions/workflows/algorithm-monitor.yml) checks daily at 05:19 UTC and on demand. Only isolated, validated changes to favorite, reply, quote, copy-link, mutual reply boost and out-of-network defaults can advance automatically. Mixed or structural changes go to review with the prior evidence still active. Each validated main revision publishes an install ZIP, portable Markdown, knowledge.json and checksums.

Install [v1.1 or later](https://github.com/jadysfoo/x-algorithm-skill/releases/latest) once. Every writing mode checks relevant rules and rechecks the revision, even for final-copy-only requests. Where allowed, the installed Python helper fetches public evidence on use and caches it for 24 hours in ~/.cache/x-algorithm. Text-only hosts with web access can load evidence for the session. No draft is sent to GitHub. Offline hosts keep the last valid copy. Skill code changes and legacy installations require reinstallation. Host support varies.

## Privacy and development

The core skill runs with the host model and local files. It requires no X login, external API or project telemetry. It never publishes posts. Your AI host’s privacy policy applies to the drafts you submit.

With Python 3.11+ run `python scripts/validate.py` and `python -m unittest discover -s tests`. Run `python scripts/build_release.py` to build a minimal skill ZIP and a portable Markdown file in `dist/`.

[MIT License](LICENSE) · [Third-party notices](NOTICE.md) · Jadys Foo

This is an independent, unofficial open-source project. It is not affiliated with, endorsed by, or sponsored by X or xAI.
