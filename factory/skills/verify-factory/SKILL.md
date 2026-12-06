---
name: verify-factory
description: "Prove that the current change meets the agreed Factory acceptance criteria through real end-to-end runs and PR evidence. Use for verify-factory or the Verify phase of Factory."
---
Verify the real behavior against the agreed criteria and tie each result to the head you tested.

Read the spec from its Notion page. Use the Notion MCP.

1. Read the spec or waived scope and the PR. Confirm the exact commit, working environment, and expected outcomes. Find repo verification skills and feature maps before choosing how to drive the change. Use the relevant repo checks alongside the behavior run.
2. Exercise the normal entry point. Use the repository's verification skill when it covers the path. Otherwise drive the path directly. [Create verification skill](https://github.com/cursor/plugins/blob/ab87fbc2134ca71833bfb23e44ac4cb398960053/pstack/skills/create-verification-skill/SKILL.md) creates repo-specific drivers. The existing repository cron can run [Maintain verification skill](https://github.com/cursor/plugins/blob/ab87fbc2134ca71833bfb23e44ac4cb398960053/pstack/skills/maintain-verification-skill/SKILL.md).
3. Collect the smallest real evidence that shows the result:
   - CLI: run the actual command. Capture the input, exit status, and relevant output.
   - UI: drive the changed flow in the running app and record or screenshot the action and result. Use the host's browser or computer tools. If they are unavailable, hand off the same commit and scenario to a host that has them.
   - Pixel-exact UI: use the agreed frozen baseline and matching render conditions. Compare images with a diff. Link the baseline, candidate, and diff. Pixel-exact parity requires zero differing pixels. [Visual parity](https://github.com/cursor/plugins/blob/ab87fbc2134ca71833bfb23e44ac4cb398960053/pstack/skills/poteto-mode/playbooks/visual-parity.md)
   - Parser or migration: replay a saved input. For a migration, use the prior schema and inspect the resulting values and constraints.
   - Performance or hillclimb: run the agreed workload against baseline and candidate under comparable conditions. Link the profiles or eval outputs and compare them with the agreed thresholds.
   - Storage: write through the real entry point and read back through the supported read path.
   - Agent loop: run a representative task and any agreed failure or stop case. Capture the relevant actions and final state.
4. Mark each criterion passed, failed, or blocked. Save the observation that explains each failure. In a Factory build or an explicitly authorized fix-and-verify run, send product failures to `build-factory` for a follow-up commit on the same PR. Repeat the affected checks on the new head until the agreed bar is met or a concrete blocker prevents progress. In a verification-only request, return the finding for Build. Keep unavailable prerequisites and disputed criteria open with their cause.
5. Update `## Verification` on the PR when the request permits PR edits. Use one short line per outcome with the action, observed result, and accessible artifact link. Name the tested commit once and keep the PR briefing under 40 lines. Use artifacts that survive the runtime and that the intended reviewer can open. Redact private data where needed.

Return the verified or blocked head, criterion results, evidence links, and any next action. A passing result applies to the commit tested.
