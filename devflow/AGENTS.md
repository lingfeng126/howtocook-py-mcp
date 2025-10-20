<!-- OPENSPEC:START -->
# DevFlow Dual Track Instructions

These instructions govern AI assistants operating within the DevFlow dual-track specification workflow.

Always load the latest system context before planning or coding:
- `@/devflow/specs/` — canonical capabilities and scenarios (system source of truth)
- `@/devflow/changes/<change-id>/` — pending deltas for active work (proposal, tasks, specs, metadata)

When a request involves planning, specs, architecture, or ambiguity:
1. Open `devflow/specs/<capability>/spec.md` for the baseline behavior.
2. Load all pending `devflow/changes/*/delta.json` touching the same capability.
3. Confirm Constitution gates (Articles VII–X) that apply to the change.
4. Update the active change delta instead of editing specs directly.

Required workflow:
1. Draft or update `proposal.md` in `devflow/changes/<change-id>/`.
2. Produce tasks referencing every Requirement/Scenario in the delta.
3. Run `run-dualtrack-validation.sh` before implementation.
4. Record Constitution outcomes in `constitution.json` alongside tasks.
5. Archive via `archive-change.sh` to merge back into `devflow/specs/` once complete.

Keep this managed block so tooling can refresh the instructions automatically.
<!-- OPENSPEC:END -->
