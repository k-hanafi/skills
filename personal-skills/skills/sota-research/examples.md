# Calibration from past chats

These are real asks. Use them to judge whether a draft would have failed.

## Fail: vendor recap when they asked how it is built

**Ask (burdifilek, 2026-09-03):** research how frontier AI engineers build research agents from the lens of business market intelligence. Provider choice so far was Perplexity "based on vibes."

**Bad first pass:** eyes / brain / loop, plus a provider landscape (OpenAI vs Anthropic vs Perplexity vs Tavily). They already knew the split.

**Their correction:** "not that valuable. you basically just reiterated what I already knew… What I wanted to know is how do frontier ai engineers build enterprise research agents… what does their stack look like?"

**Good second pass:** primary writeups (Anthropic multi-agent research, LangChain Open Deep Research, Temporal + Braintrust) **plus** the arXiv / lab papers those systems cite, not just the product blogs. Frontier teams build a **research harness** and treat the search vendor as one swappable activity. Then instantiate: unsupervised weekly intel on 10 hospitality accounts in Canada.

**Lesson:** if they already have a frame, the research must name components they could not have written themselves. On an agent-architecture ask, product blogs alone are a thin pass. Open the engineering writeups of the teams that run the system, and add the papers those writeups cite when a paper carries the design.

## Pass: AI services firm breaks down a vague client destination

**Ask (burdifilek, 2026-09-02):** they have a full AI BD motion as the end goal and three workstreams from the studio (data, CRM, prospecting). The problem feels massive and ambiguous. How would a frontier AI services company break this down?

**Bad pass:** restating the three workstreams as a waterfall, or jumping to Convex/app scaffolding because "they will need a database." That is building the kitchen before cooking on their ingredients.

**Good pass:**
- Search how FDEs and applied-AI firms scope: destination vs one weekly decision, sell the outcome before the platform, time-to-value
- Named motion: Palantir-style FDE, OpenAI/Anthropic services, the "most AI pilots die between demo and weekly use" pattern
- Instantiation: April's Monday question is "which companies do we pursue this week, why, and what next?" First paid slice is a ranking pilot on one sector CSV, not the CRM

**Lesson:** this is the startup lane. Papers on multi-agent research do not answer it. Neither does a consulting workstream rewrite. The state of the art is: keep the destination, staff the first weekly decision, prove judgment on real data, defer the platform.

## Pass: state of the art by stage, then the Monday move

**Ask (kolas-design-system, 2026-09-06):** how do I use this design system from the burdifilek repo? What is the status quo workflow frontier startups adopt?

**Good shape:**
- Short answer: the product repo imports a kit, it does not rewrite hex
- Mechanism: tokens live in a package; the app repo imports components and theme
- Stages: tokens-in-app (one product) → package (two+ surfaces) → versioned publish
- Instantiation: proposal stays in this repo; pilot is still CSV; install `@kolas/ui` only when a real dashboard exists
- Pushback: do not stand up Next.js "to use the design system"

**Lesson:** startup lane. Correct the picture ("designer lives in another repo, engineers never leave the platform repo") instead of endorsing it. Do not reach for arXiv. Do not use a kitchen/restaurant analogy.

## Pass: look up the practice, then design against this system

**Ask (deep-research-AI-agent, 2026-08-08):** how should scout agents judge? binned confidence and a threshold? "Do online research on how the frontier engineers do it. Remember I want to become a world class ai engineer through my projects."

**Good shape:**
- Search arXiv for cascades (FrugalGPT, conformal / debate cascades), then open the abs pages
- Then *differentiate*: their scouts are a smoke alarm for "does this channel exist?", not a cheap attempt at the same research question
- Threshold is an operating point on labeled data, not `0.5` in YAML

**Lesson:** map the literature onto their primitive. Do not paste a cascade paper onto a detector. Citing FrugalGPT from memory without opening the paper is not "looked it up."

## Pass: git practice vs agent-era constraint

**Ask (2026-08-15):** do frontier SWEs gitignore large JSON dumps? Cloud agents need the traces.

**Good shape:** git is the recipe book, not the fridge. Ignore regenerable traces. Keep runners, panel IDs, tiny scoreboards. Then answer the cloud-agent constraint as a data-access problem (LFS, object store, sparse checkout), not by committing the fridge.

**Lesson:** honor the constraint. Do not stop at "yes, gitignore it." Prefer naming the mechanism (ignore rules, LFS) over metaphor alone.

## Trigger phrases that should invoke this skill

- "how do frontier engineers / startups / labs / SWEs do this"
- "how would an AI services company / FDE team break this down"
- "what is the state of the art"
- "what is the status quo workflow"
- "research online how the frontier engineers do it"
- "from the lens of {domain}"
- "what would a world-class research engineer do"
- "look this up… how do world-class researchers actually use X"
- "I imagine they always… is that right?"
- "pilot vs platform" / "this seems like a massive and ambiguous client problem"

## Fail: papers when they wanted frontier companies

**Ask (campaign17, 2026-12-05):** how do agent-brokered marketplaces build an agent-native data foundation, so that an interview agent asks the right person the right question? They named Boardy.

**First pass:** half company sources (Boardy, Mercor) and half arXiv (a temporal knowledge graph paper and two interviewer-agent papers). The table gave the papers equal weight.

**Their correction:** "Look more into companies that really perfected this marketplace model in the ai era. this includes boardy, and from the data side mercor and micro1. Engineering blogs are really effective for this… Ai frontier startups have the most signal. They typically post alot of engineering gold in twitter and on their blogs."

**Good second pass:** the engineering blogs, public docs, founder interviews, and engineer posts of Boardy, Mercor, micro1, and their peers. A paper appears only where a company writeup points at one.

**Their follow-up:** "also github is a major source of signal. for example look at this. https://github.com/HelixDB/helix-foundry". That repo held the ontology types, the agent's question format, and the company-research prompt, which no blog post showed.

**Lesson:** when companies run the practice in production, their engineering writeups and their open-source code are the answer. A paper earns a place when it explains a piece that no company has written up, or when the user asks how the method works.
