# AI Content Studio

Your own AI video editor, running inside Claude. It **learns your editing style** from videos you've already made, then cuts your raw footage to match — hard cuts, B-roll, animated word-by-word captions, punch-in zooms, and your own sound effects.

There is no app to download and nothing to code. **You use it by talking to Claude** in a session on this repo.

Two tools live in this repo:
- **Video editor** (below) — short-form vertical videos in your learned style.
- **Podcast / documentary editor** — a skill for finishing long-form video podcasts: cinematic teasers, scene-integrated typography, music direction and verified exports. See [`.claude/skills/podcast-documentary-edit/`](.claude/skills/podcast-documentary-edit/SKILL.md). In a session on this repo, say *"use the podcast-documentary-edit skill to edit this episode."* Bring your own channel's brand (logo, fonts, colours) — none is baked in.

---

## Setup (once, ~5 minutes)

**1. Fork this repo to your own GitHub.**
Click **Fork** (top-right). Fork it — don't just clone it. Your learned style gets saved back into the repo, so it has to be *your* copy.

**2. Open your fork in Claude Code.**
- Easiest, no terminal: go to **[claude.ai/code](https://claude.ai/code)**, pick your fork, start a session.
- Terminal: `git clone https://github.com/<your-username>/ai-content-studio && cd ai-content-studio && claude`

**3. Add a transcription key** (needed for captions).
Get a free key at **[console.groq.com](https://console.groq.com)** and set `GROQ_API_KEY` in the session's environment settings. (`OPENAI_API_KEY` works too.)

**4. Say to Claude:** *"set up the video editor."*
It runs `npm run setup` — installs everything, including ffmpeg.

---

## How to use it

**Teach it your style (once):**
Upload 2–5 of your already-edited videos — the ones in the style you want — and say **"learn my style."** Claude studies the pacing, cuts, captions and sound, and saves your style so every future edit matches it.

**Edit a video (any time):**
Upload your raw footage, any B-roll, and your transition clips, then say **"edit this."** Claude builds a draft and sends it to you. Give feedback in plain English — *"hold that B-roll longer," "captions higher," "cut the pause at the start"* — and it re-renders until it's right.

---

## What you need to know

- **Your style is yours.** This repo ships blank — no one else's style is baked in. The first "learn my style" fills it with *your* edit.
- **Videos are never stored in the repo.** Uploads live in the session only. Download your finished videos from the chat and keep them yourself.
- **Keep your style saved.** After "learn my style," your profile is committed to your fork, so it survives. Sessions are temporary — grab your renders before you close one.
- **Costs:** the Groq key has a free tier. Claude Code usage is on your own plan.

---

## Help

Stuck on setup, or the edit isn't matching your style? Tell Claude exactly what's wrong in the session — it can read its own tools and fix most things live. For the technical details of how it works, see `CLAUDE.md`.
