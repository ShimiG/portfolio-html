Selected projects, 2026

# Shimi Goldshlak

I build AI agents, automation pipelines and desktop apps. Each one does the repetitive part of a job and hands the decision back to a person.

Israel [GitHub](https://github.com/ShimiG) [LinkedIn](https://www.linkedin.com/in/shimi-goldshlak/) [Email](mailto:shimig998@gmail.com)

[Is It Real?AI and scam detection](#is-it-real) [Music ManagerDesktop app](#music-manager) [Job AgentsMulti-agent pipeline](#job-agents) [LinkedIn post pipelineContent automation](#linkedin-pipeline) [readme-autoupdateRepo maintenance](#readme-autoupdate) [Portfolio RAG chatbotAI answers with sources](#portfolio-rag)

Projects

Each line shows how the project moves work from input to result. yellow a person decides here

Open source · Apache-2.0

## Is It Real?

An on-device tool that checks the page in front of you for scam warning signs and for AI-generated text, pictures and video. It is built for people who can be fooled by AI-driven scams, especially older adults, so it shows the scam risk first, in plain language and large text. It ships as a Claude Code plugin and as a standalone Chromium browser extension that share one detection core.

In active development: milestone M6 is built, and a try-out with three to five older users comes next. There is no downloadable release yet; both forms are installed from the repository.

[Repository](https://github.com/ShimiG/is-it-real) [Evaluation report](https://shimig.github.io/portfolio-html/projects/is-it-real/evaluation.html) [Design system](https://shimig.github.io/portfolio-html/projects/is-it-real/index.html)

1. page, message, picture or video
2. scam warning signs
3. Content Credentials (C2PA)
4. metadata, site AI labels and statistics
5. picture model, photos only
6. one of four outcomes

Outcomes: Made with AI, Likely made with AI, No clear signs, Not checked. It never says "real" or "human".

- **Algorithms decide.** Content Credentials, file metadata, site AI labels, writing statistics, fixed scam rules and two small image models produce the verdict. A language model is used only to explain it.
- **Analysis stays on the device.** No accounts, no telemetry, no cloud detection APIs and no remote code. It only fetches the page's own pictures and videos again, without cookies, plus two optional downloads: two checksum-verified model files and, for the plugin, a few npm packages on first use.
- **It refuses to guess.** A second model first decides whether a picture is a plain photo, and only plain photos go to the picture model. Drawings, screenshots and pictures with added text are not judged by it.
- **Built with Claude Code, under my direction.** AI helped research the approaches, with the main report from Gemini Deep Research; I chose the path and approved a phased plan before any code was written. Claude Code wrote it in small, reviewable steps and explained the reasoning for each one, and I read every explanation and tested every change by hand. I never paste keys or other secrets into AI tools.

Measured

| Scam test messages flagged | 40 of 40 |
| --- | --- |
| Everyday text messages wrongly flagged | 0 of 4,827 |
| Texts by non-native English writers wrongly flagged | 0 of 266 |
| Non-AI images wrongly flagged | 6 of 1,065 |
| Texts from a 2026 model caught | 13 of 100 |
| Face-swap videos caught | 0 of 49 |

From the project's evaluation report, engine 0.8.9-m6. The scam test messages were written for the project, not taken from real reports, and the video check is still experimental. The misses are published next to the catches, and every number can be reproduced: one command downloads the public datasets, another prints the report.

TypeScript · Node.js 22 · pnpm monorepo · ONNX Runtime · C2PA · MCP SDK · sharp · ffmpeg · Chromium extension (MV3) · Vitest · Playwright

Open source · MIT

## Music Manager

A desktop music player that puts YouTube, SoundCloud, Audius, Deezer and the music files on your computer in one library. A React interface runs in a Tauri window and talks to a local API that finds the audio, converts it and streams it to the player.

[Repository](https://github.com/ShimiG/music-manager) [Design system](https://shimig.github.io/portfolio-html/projects/music-manager/index.html)

1. React UI in Tauri
2. Express API
3. one provider per service
4. yt-dlp
5. ffmpeg to MP3
6. stream and disk cache

Playlists and play history live in a local SQLite file.

- **One shape for every service.** Each source sits behind the same interface and returns the same playlist and track records. Adding a service takes one provider file, one database row and one client entry.
- **A strict matching engine.** Services that offer a catalog but no audio are matched to a YouTube upload first. Only official uploads count, the title and artist must match exactly, and the length must agree within 5 seconds.
- **Real account handling.** The one account lives in a Cloudflare Worker with a D1 database on the user's own Cloudflare account, and signing in gets a JWT for that computer's server. Google OAuth, SoundCloud OAuth 2.1 with PKCE, and service credentials stored encrypted.
- **Ships as one app.** The server is built as a Node single executable and bundled with ffmpeg and yt-dlp. Each computer keeps a synced copy of playlists and history, so reads stay local and the app works offline.

React · Vite · Tauri (Rust) · Node.js 22 · Express 5 · SQLite · Cloudflare Workers · D1 · yt-dlp · ffmpeg · Jest · Supertest

Public repository · TypeScript

## Job Agents

A job search pipeline built from four AI agents that share one SQLite database, with a local web page that coordinates each run. Scout finds and scores postings, Tailor writes the CV and cover letter, Submitter fills in the forms, and Archiver files the replies. A demo mode runs the review page on fictional data, with each Claude answer written in advance.

[Repository](https://github.com/ShimiG/job-search-agent-wf) [Design system](https://shimig.github.io/portfolio-html/projects/job-agents/index.html)

1. job boards and alert emails
2. Scout
3. shortlist
4. you pick
5. Tailor
6. you approve
7. Submitter
8. sent

1. replies in your inbox
2. Archiver
3. filed under each application

- **Tailored, then fact-checked.** Every highlight in the master CV has an id. The Tailor cites those ids, so each reworded claim is traced back to something the CV already says. It never adds a figure.
- **Mail stays on the machine.** The Archiver reads email with a local model through Ollama. Scoring can run locally too, at no cost.
- **Tested against look-alike forms.** The Submitter runs in headless Chrome against local pages modeled on Greenhouse and Lever, including CAPTCHA, sign-in and emailed security codes. It has completed real Greenhouse applications; other systems were tested only against the look-alikes.
- **Runs with or without LangGraph.** The same agents run as LangGraph graphs when its server is up, so every run is visible in LangGraph Studio.

Measured

| Plain invented CV claims caught by the rule checks alone | 5 of 12 |
| --- | --- |
| Subtle invented CV claims caught by the rule checks alone | 0 of 12 |
| Honest rewordings wrongly taken back | 0 of 24 |

From the project's README: fixed, fictional eval cases run through the Tailor's rule checks, with no model. The samples are small, and the README gives no figure for the fact-checker that runs after the rules.

TypeScript · Node.js 22 · LangGraph · Claude API · Ollama · SQLite · headless Chrome · node:test

Public repository · Python

## LinkedIn post pipeline

Three times a week, GitHub Actions drafts a LinkedIn post from free sources, checks it against those sources, translates it to Hebrew and opens a GitHub issue for approval. There is no server, no database and no paid service.

[Repository](https://github.com/ShimiG/linkedin-post-pipeline)

1. Sun, Tue, Thu
2. Hacker News or Wikipedia
3. draft
4. guardrail
5. Hebrew translation
6. image
7. GitHub issue
8. /approve
9. LinkedIn

Review happens in issue comments: /approve, /schedule, /rewrite, /image, /reject, /block.

- **A guardrail before review.** Every number and every outlet named in a draft must appear in its sources. No links, at most three hashtags, and no wording copied from the writing examples.
- **The issues are the record.** What was drafted, which sources were used and what was published all live in GitHub issues. Approval works from the GitHub app on a phone.
- **Built for Hebrew.** Hebrew and English go out as separate posts in their own time slots. Hebrew lines that open with an English word get a right-to-left mark so LinkedIn shows them correctly.
- **Fallbacks throughout.** Groq writes and Gemini takes over when it fails. An AI illustration is only made for safe topics, and a branded card is drawn otherwise.

Python · GitHub Actions · Groq · Gemini · Cloudflare Workers AI · pytest

Public repository · Python

## readme-autoupdate

A weekly workflow that goes over every repository I own, has Claude Code compare each README with the code, and opens a pull request wherever the README no longer describes the project. A second workflow keeps a public portfolio page in step with the same repositories and proposes its changes as a pull request too.

[Repository](https://github.com/ShimiG/readme-autoupdate)

1. Mondays
2. repos pushed in the last 8 days
3. Claude Code reads the code
4. README edit
5. pull request
6. you merge

1. Mondays, after the README check
2. READMEs changed since last check
3. Claude Code edits the page
4. check script
5. pull request
6. you merge

- **Narrow permissions.** Claude can read and search files and edit the one README file. It has no shell, no network tools and no MCP servers, and the step that runs it never holds the repository token.
- **No repeated proposals.** A repository is skipped while its last proposal is still based on the current default branch. Unchanged projects cost nothing.
- **Only what changed is read.** After a code change, Claude reads the diff since the last reviewed commit and the README. A diff over 60,000 characters is replaced by the list of changed files, and a change to only the README or dependency lock files does not start Claude.
- **The page edit is checked.** A script rejects it if it touches the design, adds scripts, images or links to other sites, drops a project, changes an entry whose README did not change, or links to a private repository. When no README changed, Claude is not started.

GitHub Actions · Claude Code · Python

Open source · MIT

## Portfolio RAG chatbot

A chatbot that answers questions about me and my projects. The browser finds the most relevant passages in my profile and the project documentation, and an AI model writes a short answer from them, with links to the sources. When there is no usable AI answer, the chat shows the closest passages instead.

It is live as the "Ask about me and my projects" button on the portfolio page.

[Live demo](https://shimig.github.io/portfolio-rag/) [Repository](https://github.com/ShimiG/portfolio-rag)

1. docs fetched from public repos
2. cleaned, scanned for credentials
3. chunks of up to 400 tokens
4. embedded with bge-small-en-v1.5
5. static vectors.json
6. question embedded in the browser
7. top 8 passages to an AI model
8. short answer, sources checked

The index has a little over 400 chunks and is about 1.3 MB. Without an AI answer, the chat shows the top 3 passages.

- **Only documentation is indexed.** Each project's include list names the files, and source code is never indexed. Every fetched document is scanned for known credential formats, and the build stops if one is found.
- **One model on both sides.** The same library, transformers.js, embeds documents at build time and questions in the browser. The model is pinned to a commit, and the index records how it was built so the browser can refuse a mismatch.
- **Settings chosen with an eval.** 40 answerable questions and 6 that nothing answers compared bge-small-en-v1.5 and all-MiniLM-L6-v2 at several chunk sizes. I kept bge-small, a chunk size of 400 and 20% overlap. The "not found" threshold is recalibrated as documents are added and is now 0.67.
- **No answer without a source.** A factual answer that cites none of the passages it was given is thrown away, and the model is asked again. The model is Gemma 4 26B on Cloudflare Workers AI, chosen by comparing three free models on the same 83 questions. The free plan sets a daily limit, and after that the chat shows passages.
- **Little is stored.** The search runs on the visitor's device. The question then goes to a small service on Cloudflare, and its text is kept only if the documents do not cover it, for 30 days. IP addresses are never stored. GoatCounter counts visits and chat use without cookies, and its event names are fixed, so a question cannot reach the statistics.

Measured

| Right passage in the top 5 | 89% |
| --- | --- |
| Right passage in the top 3 | 81% |
| Right passage ranked first | 60% |
| Questions with no right passage in the top 5 | 6 of 57 |
| Answerable questions wrongly answered "not found" | 0 of 57 |
| Unanswerable questions wrongly matched | 0 of 6 |

These numbers measure the search, not the AI answers. From the project's README, latest snapshot of 2026-12-25, with 57 answerable questions. The sample is small, and the threshold rests on 6 unanswerable questions.

JavaScript · Node.js 22 · transformers.js · bge-small-en-v1.5 · GitHub Actions · GitHub Pages · Cloudflare Workers AI · Gemma 4 26B · GoatCounter · ESLint · node:test

## What the projects have in common

### A review step in the middle

Posts wait in a GitHub issue, applications wait on a review page, README changes arrive as pull requests. The automation prepares the work and a person signs it off.

### Limits written down

Is It Real? publishes what it misses next to what it catches. Job Agents and Music Manager each keep a list of known limitations in the README.

### Local and free first

SQLite files, on-device models and free tiers. Most of these projects run on one computer or inside GitHub Actions, with no server to keep alive.

Shimi Goldshlak · [github.com/ShimiG](https://github.com/ShimiG) Written from the repositories' READMEs and project notes, December 2026
