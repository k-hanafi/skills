# Visual spec

The visual spec shows the change being used, before the page describes it. The user judges a design faster from a screen than from a paragraph, so the screens come first and the prose explains what a screen cannot show.

"User" means whoever meets the change: a customer, an engineer, an operator, or a coding agent that runs a command.

## Pages

Use these pages in this order. Leave out a page that has nothing to show.

1. **The idea.** One board. A one-line promise, each surface the user meets with who uses it, and a table of the steps with what happens in each. Add a second board for where the system runs, when that matters to the user.
2. **Workflows and scenarios.** One board for each workflow step or scenario, in the order the user meets them. This page is the core of the spec.
3. **Screens.** Each new or changed UI screen at a real size. Title it with the step it belongs to, such as "Ship: approve going live".
4. **Boundaries.** Every command, endpoint, or message the change adds, one sample reply in full, and what data crosses each line.

## A scenario board

- Read it from top to bottom, one action in each row, starting with what the user does or says.
- Give each surface its own column, such as the chat, the CLI, and the browser. Put each action in the column where it happens, next to its result. The reader then sees who sees what.
- Write the real content: the exact words, the command and its output, the error text, the button label. Use one realistic example, with the same names and numbers, on every board.
- End with one line that says the rule the scenario shows, such as "Two sessions can't overwrite each other: the second is told to catch up first."

Draw these scenarios when they apply:

- the first use, including setup and sign-in
- the main workflow, from start to finish
- a failure, and how the user recovers
- a stop, and a return later or on another machine
- a second person or a second session at the same time
- a step that waits for a person's approval

## Changes with no user workflow

A refactor, a performance change, or a backend fix still opens with a picture. Draw one board with the system before and after the change, and mark what moves. For a bug, draw what the user sees today beside what they should see. Do not invent screens.

## Where to draw it

Use the best surface the harness has:

1. A design canvas that the user can open, zoom, and comment on. In Claude, make a Design artifact, with one canvas page for each page above.
2. One self-contained HTML page with the same boards.
3. Images, Mermaid, or text screens in the Notion page.

Keep one visual spec for each spec, and update it in place. Link it at the top of the Notion page. A canvas can be private to the user, so also put an image or a text copy of each scenario board in the Notion page. The builder and the verifier may run in another harness that cannot open the canvas.

## Rules

- Draw first, then ask. Show the boards before the first decision card.
- Mark anything the user has not decided as open, on the board. A drawing must not settle a decision without the user.
- When the options of a decision look different to the user, draw each option side by side and link the boards from the card.
- After each answer, update every board the answer touches, before the next card. A board that contradicts the Decision log blocks approval.
- Every scenario supports at least one claim. Every claim about what a user sees or does has a scenario. Name the claim IDs under the scenario in the Notion page.
- Look at each rendered board before you send it. Fix cut-off or overlapping text.
- Use synthetic or redacted data.
