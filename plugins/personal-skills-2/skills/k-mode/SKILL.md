---
name: |-
  k-mode
description: |-
  Khaled's order for a code change. Understand the code with a read-only investigation, then how, why, teach, and recall, before any edit. Design with architect and his interrogate. Build with the feature, bug-fix, or refactoring playbook, then tdd, unslop, and no-comments. Use when he says k-mode or asks for a change in that order.
notion_page_id: 42189182-6e3e-813c-8ff8-ea6824e6519f
---

# k-mode

Use this for a code change. Do the three phases in order. Do not edit the code in phase 1.

Load a named skill from Notion before you follow it. Call the Notion skills list, then download that skill, and follow its SKILL.md. If Notion skills are unavailable, name the skill you could not load and stop that phase.

The playbooks in this skill are \\\`playbooks/investigation.md\\\`, \\\`playbooks/feature.md\\\`, \\\`playbooks/bug-fix.md\\\`, \\\`playbooks/refactoring.md\\\`, and \\\`playbooks/opening-a-pr.md\\\`.

## Understand the code

A read-only investigation, then how, why, teach, and recall before you edit anything.

1\\. Follow \\\`playbooks/investigation.md\\\`.\<br />2. Then follow how, why, teach, and recall, in that order.\<br />3. Stop before any edit. Show what you found.

\\\`teach\\\` in this phase is the pstack skill that explains the code. \\\`matt-teach\\\` is Matt Pocock's session teaching skill, listed below.

## Design the change

architect, then interrogate. This interrogate is Khaled's version.

1\\. Follow architect.\<br />2. Follow interrogate. The verdict is not the end. Implement every Act on finding. Leave Consider, Noted, and Dismissed unfixed. One commit on the pull request branch, never on main or master. The message is one line, \\\`interrogate fix: short description of the fixes\\\`. Push that branch. If nothing is Act on, do not make an empty commit.

## Build and clean the change

The build playbooks, then tdd, unslop, and no-comments.

Pick one build playbook.

\\- New or changed behavior. Follow \\\`playbooks/feature.md\\\`.\<br />- A reported defect. Follow \\\`playbooks/bug-fix.md\\\`.\<br />- A behavior-preserving change. Follow \\\`playbooks/refactoring.md\\\`.

When the playbook says to run Opening a PR, follow \\\`playbooks/opening-a-pr.md\\\`.

A build playbook also names skills that are outside this set, including principle skills and arena. Do the step the playbook describes. If that step cannot be done without the missing skill, say which skill is missing and stop that step.

Then follow tdd, unslop, and no-comments. unslop covers prose, including the reply. no-comments covers the code.

Phases 1 and 2 already ran how, architect, and interrogate. Run those again only when the build changed the design.

## Other skills in this set

These are for the matching task. They are not a step in every code change.

\\- matt-teach. Teach a concept across sessions. This is Matt Pocock's teach skill.\<br />- wayfinder. The work is too big for one session. It calls grilling and domain-modeling. A research ticket calls research, and a prototype ticket calls prototype. Those two skills are outside this set. Say so when a ticket needs one.\<br />- grilling. Stress-test a plan or idea. This is the grill skill. grill-me only points at grilling, so this set stores grilling.\<br />- grill-with-docs. The same interview, and it writes the glossary and ADRs. It calls grilling and domain-modeling.\<br />- domain-modeling. Sharpen terms, the glossary, and ADRs. grill-with-docs and wayfinder call it.

## Done

Phase 1 produced a written account and no code change. Phase 2 produced a design and, when interrogate found Act on items, one fix commit on the pull request branch. Phase 3 produced the change, cleaned prose, and cleaned comments, and the build playbook's checks were run.

The playbooks in \\\`playbooks/\\\` are from pstack, copyright Lauren Tan, MIT. The license is \\\`LICENSE\\\`.
