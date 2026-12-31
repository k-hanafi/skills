# Decision card

Use one card for each real decision. The goal is that the user learns the options well enough to choose. Explain, do not just pick.

## Card

```
Decision <number>: <the question, in plain words>
Why it matters: <one or two sentences on what this choice changes>

Options, simplest first

A. <name>
   How it works: <the mechanism in plain words, with a small example using the user's own data>
   Tradeoffs: <what it gives, what it costs>
   Complexity and cost: <rough build effort, run cost, new moving parts>
   Locks in: <what becomes hard to change later>
   How you would prove it: <the cheapest evidence that it works>

B. <name>
   ...

Recommendation: <option>, because <reasoning tied to this project>.
What would change my mind: <the fact that would flip it>.

Your call: choose one, ask for a mix, ask a question, or tell me what to research.
```

## Rules

- Offer at least two options. If only one is reasonable, it is not a decision. Put it in the design.
- Order options from simplest to most complex. Include "keep today's behavior" or "do nothing yet" when it is a real option.
- Explain the mechanism before the tradeoff. Define any term the user may not know the first time it appears. Use a concrete example, not an abstract description.
- When the options look different to the user, draw each one, as [visual-spec](visual-spec.md) describes, and link the boards from the card.
- Say what each option cannot do, not only what it can.
- Give every option the same fields at the same depth, so the longest card does not look best.
- The recommendation need not be the simplest option. Give its reasoning and what would change it.
- Cost means rough size: hours or days of build, extra services, run cost, and migrations. Do not invent precise numbers.
- Keep the card short enough to read on a phone. Move long background to a linked note.

## When the user asks for research

Say what you will look at, such as the code, the docs, or a small experiment. Do it. Present the same card again with the new facts, the sources, and any changed recommendation. Do not make the choice for the user.

## Record the answer

Add a row to the spec's Decision log as soon as the user chooses.

| Field | Content |
|---|---|
| Decision | The question |
| Options considered | The options on the card, one line each |
| Chosen | The option the user picked, or the mix |
| Reason | The user's reason, or the reason behind the recommendation they accepted |
| Locks in | What the choice makes hard to change |
| Decided by | The user, or "the agent on the user's instruction", and the date |
