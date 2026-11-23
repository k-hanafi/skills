---
name: |-
  sota-research
description: |-
  Research online how frontier engineers actually do a practice, then explain that state of the art and map it onto the current project. Use when the user asks how frontier engineers, frontier startups, frontier labs, FDEs, or world-class AI engineers do something; asks for the state of the art or the status quo workflow; says "research online", "look this up", "from the lens of", or "how do they actually build"; or wants a clear explanation of industry practice before deciding how to build. On deep AI or software-architecture questions, search arXiv. On startup-team, AI-services, FDE, or client-scoping questions, research how seed/Series A teams actually break down and ship the work, not only how labs publish methods. Not for implementing a pattern they already named, and not for a vendor bake-off unless they asked for the market map. Former name: frontier-state-of-the-art-research.
notion_page_id: 42189182-6e3e-8163-a6bf-e8c1b211f304
---

# SOTA research

Repeatable loop: \\\*\\\*search online, find how strong teams actually do X, explain it in concrete terms, then map it onto this project.\\\*\\\*

Research and explanation only. Do not implement unless they asked.

## What "frontier" means here

Named practitioners and primary writeups, not a vibe. Pick a \\\*\\\*lane\\\*\\\* in step 1. Many asks need both.

\\\*\\\*Technical lane\\\*\\\* (methods, architecture, evals, systems):

\\- arXiv papers (the method), then the shipped subset in blogs and repos\<br />- Lab writeups and production code of a named system

\\\*\\\*Startup lane\\\*\\\* (how a small team actually operates):

\\- Seed and Series A product/eng teams (Linear, Vercel-era, well-run applied-AI shops)\<br />- AI services / FDE firms: how they scope a vague client destination into a first paid slice, sell an outcome before a platform, staff one weekly decision\<br />- Founder and FDE writeups that name the motion (pilot, time-to-value, forward-deployed), not generic consulting pyramids

It does \\\*\\\*not\\\*\\\* mean generic "10 best practices" posts, vendor landing pages, McKinsey-template dumps, or restating an abstraction the user already said.

## Hard rules

1\\. \\\*\\\*Search online.\\\*\\\* Do not answer from training data alone. If tools fail, say so and mark remaining claims as unverified.\<br />2. \\\*\\\*Extract what they already believe first.\\\*\\\* The next pass must add information they did not already have. Restating their own frame is a failed run (see \\\[examples.md\\\](examples.md)).\<br />3. \\\*\\\*Primary sources over market maps.\\\*\\\* How it is built beats who sells it. A vendor landscape is only in scope when they asked for the market.\<br />4. \\\*\\\*arXiv on deep technical asks.\\\*\\\* AI methods, model systems, evals, retrieval, agents, cascades, confidence, compilers, distributed systems, or any architecture with a research literature: search arXiv before synthesizing.\<br />5. \\\*\\\*Startup lane is first-class.\\\*\\\* If they asked how a frontier startup, AI services firm, or FDE team would do it (break down a client problem, ship a pilot, consume a design system, organize repos), search that practice. Do not answer a scoping ask with papers, and do not answer a method ask with "just ship a pilot."\<br />6. \\\*\\\*Map onto this project.\\\*\\\* A state-of-the-art account with no "so on Monday, in this repo…" is unfinished. On a client-scoping ask, Monday is the first slice and the decision it serves, not a file to install.\<br />7. \\\*\\\*Correct the mental model.\\\*\\\* If their picture is half-right, say which half. Push back when the instinct is bad.\<br />8. \\\*\\\*Stages, not one true way.\\\*\\\* Seed, multi-surface, lab. What changes and why.\<br />9. \\\*\\\*Mark provenance.\\\*\\\* Vault / local repo, sourced URL, or inference. Never blend them into one confident paragraph.\<br />10. \\\*\\\*Do not implement\\\*\\\* unless they asked to build it.

11\\. \\\*\\\*No teaching gimmicks in the answer.\\\*\\\* No analogies (kitchen, factory, library desk, etc.) unless the user explicitly asked for an analogy. No "worth reading up on" or similar endorsement closers. Follow User Rule \\\*\\\*AI writing surfaces\\\*\\\* and \\\*\\\*unslop\\\*\\\* for prose.

## Workflow

### 1. Pin the question

Write this internally before searching:

\\- \\\*\\\*Practice:\\\*\\\* the job (consume a design system, screen cheap-then-escalate, break down a client destination)\<br />- \\\*\\\*Lane:\\\*\\\* \\\`technical\\\`, \\\`startup\\\`, or \\\`both\\\`. Startup if they said frontier startups, AI services, FDE, client problem, pilot vs platform, how a small team ships. Technical if they asked how a method or system works. Both when a startup would have to staff a technical primitive (research agents for a client).\<br />- \\\*\\\*Lens:\\\*\\\* their scoping constraint ("from the lens of market intelligence", "for a client PDF", "cloud agents need the data")\<br />- \\\*\\\*Thesis:\\\*\\\* what they already think is true\<br />- \\\*\\\*Local setup:\\\*\\\* current repo + vault notes if the question is about their work or projects

Read the repo (and vault, when it is about their life or work) so the map is specific. Follow the vault read rules when those apply.

If the ask is a vendor comparison, say so and switch to a market-map pass. If they asked how it is built, do not produce a vendor recap.

### 2. Search for how it is built

Prefer Tavily search, then extract the best URLs. Use WebSearch / WebFetch as a fallback. Use Tavily research only for an explicit market or literature brief.

Write short queries (under 400 characters), split by angle:

\\- \\\`\\\{practice\\\} architecture\\\` + a named team or system + current year\<br />- \\\`how \\\{named system\\\} works\\\` (Open Deep Research, design tokens package, eval harness)\<br />- site-scoped: lab blogs, official docs, GitHub of the reference system\<br />- If lane is \\\`technical\\\` or \\\`both\\\`: \\\`site:arxiv.org \\\{method\\\}\\\` and \\\`\\\{method\\\} arxiv\\\` (also Semantic Scholar or Papers with Code as discovery, then open the abs/pdf). Pull the canonical older paper people cite \\\*\\\*and\\\*\\\* one or two recent ones (last \\\~2 years).\<br />- If lane is \\\`startup\\\` or \\\`both\\\`: \\\`\\\{practice\\\} forward deployed engineer\\\`, \\\`AI services firm pilot scoping\\\`, \\\`applied AI time to value\\\`, plus named-firm writeups (Palantir FDE, OpenAI/Anthropic services, seed/A eng blogs). Search how they slice a destination into a first paid outcome, not "how to write a SOW."

Skip listicles, "best tools for X", generic consulting frameworks, and product homepages unless you need a fact you will verify elsewhere.

If the \\\`tavily-search\\\` skill is available, follow it. Then extract 3–6 primary pages.

\\- Technical ask: at least two arXiv abs pages you actually opened, not titles from memory.\<br />- Startup ask: at least two named-team writeups (FDE, AI services, or a seed/A eng blog) you actually opened.\<br />- Both: one paper set and one startup-team set.

Stop when the stack and the workflow are stable, not when every vendor is listed.

Papers are the method. Startup writeups are how a small team staffs and sells the method. Blogs and repos are the shipped, simplified subset. Explain the ones the lane requires, and say when production teams dropped a piece of the paper or skipped the platform.

### 3. Source bar

Keep a source if it is one of:

\\- arXiv paper (abs page or pdf) on a technical ask: title, year, arXiv id\<br />- Startup / FDE / AI-services writeup on a startup ask: named firm, named motion (pilot, weekly decision, outcome before platform)\<br />- Engineering blog from a named lab, company, or system\<br />- Official docs or the actual repo of a reference implementation\<br />- A practitioner writeup that names the system and the tradeoff

Drop a source if it is a ranking, a landing page, or a restatement of a framework the user already used. Do not cite a paper you did not open. Two to four papers that change the design beat a bibliography.

If you cannot find a primary source, say "the public record is thin" and separate that from local inference. Do not invent a consensus.

### 4. Answer

Follow User Rule \\\*\\\*AI writing surfaces\\\*\\\*. No em dashes. Plain terms, not metaphors.

\`\`\`txt<br />\*\*Short answer:\*\* one or two sentences. What the state of the art is, and why it matters here.

\*\*Mechanism:\*\* the load-bearing primitive in concrete terms (package, harness, cascade, ignore rule, weekly decision). No analogy.

\*\*State of the art:\*\* how strong teams do it, usually by stage. Table is fine. Name systems.

- Technical: name the papers (title, year, \`arXiv:xxxx.xxxxx\`) and the one primitive each contributes.
- Startup: name the firms and the motion (destination vs first slice, outcome vs platform, who uses it weekly). Cite.

\*\*On this project:\*\* the Monday move in \*this\* repo, or on a client-scoping ask the first slice and the weekly decision it serves.

\*\*What not to do:\*\* the failure mode their thesis would walk into.

\*\*Sources:\*\* linked. Separate vault/repo facts from sourced facts.<br />\`\`\`

Explain the load-bearing idea directly (why a package, why a harness, why a threshold on labeled data, why outcome-before-platform). Skip trivia. If a CLI flag or command is load-bearing, name it and give a one-line meaning the first time.

Do not open with "It's not X." Lead with what is true. Then contrast if it helps.

End when \\\*\\\*Sources\\\*\\\* is done. No extra footer, reading list, or "if you want me to…"

Canvas only if they asked for an interactive comparison or the deliverable is a market map. Default is chat prose.

## Failure (any of these = not done)

\\- Answered from memory with no search\<br />- Restated a split or framework they already named\<br />- Delivered a vendor bake-off when they asked how engineers build\<br />- Deep AI or architecture question with no arXiv search (or papers cited from memory only)\<br />- Startup, AI-services, FDE, or client-scoping question answered as a lab-paper survey, or as a generic "break it into workstreams" list with no named-team sources\<br />- Gave one true way with no stages or scale\<br />- Never instantiated onto this repo\<br />- Implemented the thing when they asked to understand it\<br />- Blended vault facts, URLs, and guesses into one unmarked paragraph\<br />- Dumped paper abstracts without the transferable primitive and the Monday move\<br />- Used an analogy or a "worth reading up on" style closer

## When not to use

\\- They already named the approach and want code\<br />- A single-URL lookup ("open this doc")\<br />- A vault-only question about their own facts (read the vault, do not research the industry)

## Calibration

Past chats that define this skill live in \\\[examples.md\\\](examples.md). Read that file before answering if the ask resembles a prior miss.
