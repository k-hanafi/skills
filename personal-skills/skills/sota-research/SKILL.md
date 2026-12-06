---
name: sota-research
description: "Research online how frontier engineers actually do a practice, then explain that state of the art and map it onto the current project. Use when the user asks how frontier engineers, frontier startups, frontier labs, FDEs, or world-class AI engineers do something; asks for the state of the art or the status quo workflow; says \"research online\", \"look this up\", \"from the lens of\", or \"how do they actually build\"; or wants a clear explanation of industry practice before deciding how to build. Lead with frontier AI startups: their engineering blogs, GitHub repos, X posts, and talks. Search arXiv only when the question is about a method that lives in the research literature. On startup-team, AI-services, FDE, or client-scoping questions, research how seed/Series A teams actually break down and ship the work, not only how labs publish methods. Not for implementing a pattern they already named, and not for a vendor bake-off unless they asked for the market map. Former name: frontier-state-of-the-art-research."
---
# SOTA research

Repeatable loop: **search online, find how strong teams actually do X, explain it in concrete terms, then map it onto this project.**

Research and explanation only. Do not implement unless they asked.

## What "frontier" means here

Named teams and their own writeups, not a vibe. Frontier AI startups carry the most signal. They run the system in production, hit the failures, and write up what they changed. Start there on every ask.

**Where to look first** (every lane):

- Engineering blogs of the frontier AI startups that run the practice in production. For an AI-era marketplace, that means teams such as Mercor, micro1, and Boardy. Pick the equivalent teams for the field the ask is about.
- Their GitHub repos. An open-source repo from a frontier team is the system itself: the schema, the prompts, the agent loop, and the tests. Read the code, not only the README. HelixDB's `helix-foundry` is one example: it holds an ontology agent, its question format, and its company-research prompt.
- X and LinkedIn posts from their engineers and founders. Much of what these teams learn appears there first, and some of it appears nowhere else.
- Talks, meetup recaps, and podcast transcripts where an engineer describes the system.
- Their public docs, agent instructions, and job posts, plus vendor case studies that state architecture facts.

Pick a **lane** in step 1. Many asks need both.

**Technical lane** (methods, architecture, evals, systems):

- How named startups and labs built the production system, and what they tried first and dropped
- Lab writeups and the repo of a reference implementation
- arXiv papers, only when hard rule 4 calls for them

**Startup lane** (how a small team actually operates):

- Seed and Series A product/eng teams (Linear, Vercel-era, well-run applied-AI shops)
- AI services / FDE firms: how they scope a vague client destination into a first paid slice, sell an outcome before a platform, staff one weekly decision
- Founder and FDE writeups that name the motion (pilot, time-to-value, forward-deployed), not generic consulting pyramids

It does **not** mean generic "10 best practices" posts, vendor landing pages, McKinsey-template dumps, or restating an abstraction the user already said.

## Hard rules

1. **Search online.** Do not answer from training data alone. If tools fail, say so and mark remaining claims as unverified.
2. **Extract what they already believe first.** The next pass must add information they did not already have. Restating their own frame is a failed run (see [examples.md](examples.md)).
3. **Primary sources over market maps.** How it is built beats who sells it. A vendor landscape is only in scope when they asked for the market.
4. **Frontier startups first. Papers only when the question warrants it.** Open the engineering blogs, GitHub repos, and posts of the startups that run the practice before anything else. Search arXiv in three cases: the user asks how a method works or asks for the literature, a startup writeup cites a paper that carries the design, or no team has written up the practice. A paper supports a company finding. It does not replace one.
5. **Startup lane is first-class.** If they asked how a frontier startup, AI services firm, or FDE team would do it (break down a client problem, ship a pilot, consume a design system, organize repos), search that practice. Do not answer a scoping ask with papers, and do not answer a method ask with "just ship a pilot."
6. **Map onto this project.** A state-of-the-art account with no "so on Monday, in this repo…" is unfinished. On a client-scoping ask, Monday is the first slice and the decision it serves, not a file to install.
7. **Correct the mental model.** If their picture is half-right, say which half. Push back when the instinct is bad.
8. **Stages, not one true way.** Seed, multi-surface, lab. What changes and why.
9. **Mark provenance.** Vault / local repo, sourced URL, or inference. Never blend them into one confident paragraph.
10. **Do not implement** unless they asked to build it.

11. **No teaching gimmicks in the answer.** No analogies (kitchen, factory, library desk, etc.) unless the user explicitly asked for an analogy. No "worth reading up on" or similar endorsement closers. Follow User Rule **AI writing surfaces** and **unslop** for prose.

## Workflow

### 1. Pin the question

Write this internally before searching:

- **Practice:** the job (consume a design system, screen cheap-then-escalate, break down a client destination)
- **Lane:** `technical`, `startup`, or `both`. Startup if they said frontier startups, AI services, FDE, client problem, pilot vs platform, how a small team ships. Technical if they asked how a method or system works. Both when a startup would have to staff a technical primitive (research agents for a client).
- **Lens:** their scoping constraint ("from the lens of market intelligence", "for a client PDF", "cloud agents need the data")
- **Thesis:** what they already think is true
- **Local setup:** current repo + vault notes if the question is about their work or projects

Read the repo (and vault, when it is about their life or work) so the map is specific. Follow the vault read rules when those apply.

If the ask is a vendor comparison, say so and switch to a market-map pass. If they asked how it is built, do not produce a vendor recap.

### 2. Search for how it is built

Prefer Tavily search, then extract the best URLs. Use WebSearch / WebFetch as a fallback. Use Tavily research only for an explicit market or literature brief.

Write short queries (under 400 characters), split by angle:

- `{practice} architecture` + a named team or system + current year
- `how {named system} works` (Open Deep Research, design tokens package, eval harness)
- `{company} engineering blog {practice}`, then site-scoped searches on that company's blog and docs
- GitHub: search for the company's org and for open-source repos that implement the practice (`gh search repos`, `gh repo view`, then `gh api repos/{owner}/{repo}/contents/{path}`). Read the README for the claim, then open the files that carry the design: type definitions, migrations, prompt files, and `AGENTS.md`.
- `{engineer or founder name} {practice}` for X and LinkedIn posts. If X blocks the fetch, use a search tool that indexes posts or a recap that quotes the post, and say which one you used.
- `{company} {practice} talk` or `podcast transcript` for meetup recaps and interviews where an engineer describes the system
- site-scoped: lab blogs, official docs, GitHub of the reference system
- Only when hard rule 4 calls for papers: `site:arxiv.org {method}` and `{method} arxiv`, then open the abs page or the pdf. One canonical paper and one recent paper are enough.
- If lane is `startup` or `both`: `{practice} forward deployed engineer`, `AI services firm pilot scoping`, `applied AI time to value`, plus named-firm writeups (Palantir FDE, OpenAI/Anthropic services, seed/A eng blogs). Search how they slice a destination into a first paid outcome, not "how to write a SOW."

Skip listicles, "best tools for X", generic consulting frameworks, and product homepages unless you need a fact you will verify elsewhere.

If the `tavily-search` skill is available, follow it. Then extract 3–6 primary pages.

- Every ask: at least three writeups from named frontier startups that you actually opened, from at least two companies. An engineering blog post, a repo whose code you read, an engineer's post, or a talk counts. A funding article does not.
- Startup ask: at least two named-team writeups (FDE, AI services, or a seed/A eng blog) you actually opened.
- When hard rule 4 calls for papers: one or two arXiv abs pages you actually opened, not titles from memory.

Stop when the stack and the workflow are stable, not when every vendor is listed.

Startup engineering writeups are the shipped system and what the team changed after the first version failed. Founder and FDE writeups are how a small team staffs and sells it. Papers are the method behind one piece of it. Explain the ones the ask requires. Say what the team tried first and dropped.

### 3. Source bar

Keep a source if it is one of:

- Engineering blog post from a named frontier startup or lab: company, author, date
- GitHub repo from a named frontier team, with the file paths you read
- X or LinkedIn post, talk, or podcast transcript from an engineer or founder at that company
- Official docs or agent instructions
- Startup / FDE / AI-services writeup on a startup ask: named firm, named motion (pilot, weekly decision, outcome before platform)
- Vendor case study, for the architecture facts it states. Mark it as a vendor page.
- arXiv paper (abs page or pdf) when hard rule 4 calls for it: title, year, arXiv id
- A practitioner writeup that names the system and the tradeoff

Drop a source if it is a ranking, a landing page, or a restatement of a framework the user already used. Mark a second-hand source: a recap of a talk is not the talk. Do not cite a paper you did not open. One or two papers that change the design beat a bibliography.

If you cannot find a primary source, say "the public record is thin" and separate that from local inference. Do not invent a consensus.

### 4. Answer

Follow User Rule **AI writing surfaces**. No em dashes. Plain terms, not metaphors.

```txt
**Short answer:** one or two sentences. What the state of the art is, and why it matters here.

**Mechanism:** the load-bearing primitive in concrete terms (package, harness, cascade, ignore rule, weekly decision). No analogy.

**State of the art:** how strong teams do it, usually by stage. Table is fine. Name systems.
- Technical: name the companies and what each one runs in production, including what they tried first and dropped. Add a paper (title, year, `arXiv:xxxx.xxxxx`) only when it carries a primitive that no company writeup explains.
- Startup: name the firms and the motion (destination vs first slice, outcome vs platform, who uses it weekly). Cite.

**On this project:** the Monday move in *this* repo, or on a client-scoping ask the first slice and the weekly decision it serves.

**What not to do:** the failure mode their thesis would walk into.

**Sources:** linked. Separate vault/repo facts from sourced facts.
```

Explain the load-bearing idea directly (why a package, why a harness, why a threshold on labeled data, why outcome-before-platform). Skip trivia. If a CLI flag or command is load-bearing, name it and give a one-line meaning the first time.

Do not open with "It's not X." Lead with what is true. Then contrast if it helps.

End when **Sources** is done. No extra footer, reading list, or "if you want me to…"

Canvas only if they asked for an interactive comparison or the deliverable is a market map. Default is chat prose.

## Failure (any of these = not done)

- Answered from memory with no search
- Restated a split or framework they already named
- Delivered a vendor bake-off when they asked how engineers build
- No engineering blog, repo, post, or talk from a named frontier startup opened
- Cited a repo from its README alone when the question was how the system is built
- Led with arXiv papers when frontier startups have written up the production system
- Skipped the paper search when the user asked how a method works, or cited papers from memory
- Startup, AI-services, FDE, or client-scoping question answered as a lab-paper survey, or as a generic "break it into workstreams" list with no named-team sources
- Gave one true way with no stages or scale
- Never instantiated onto this repo
- Implemented the thing when they asked to understand it
- Blended vault facts, URLs, and guesses into one unmarked paragraph
- Dumped paper abstracts without the transferable primitive and the Monday move
- Used an analogy or a "worth reading up on" style closer

## When not to use

- They already named the approach and want code
- A single-URL lookup ("open this doc")
- A vault-only question about their own facts (read the vault, do not research the industry)

## Calibration

Past chats that define this skill live in [examples.md](examples.md). Read that file before answering if the ask resembles a prior miss.
