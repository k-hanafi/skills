# Factory evals

Each `check_*.py` script here checks the Factory skills and exits with a non-zero code when it fails. CI runs every one of them on each pull request. Run one locally with `python3 factory/evals/<script>`.

| Script | Fails when |
|---|---|
| `check_independence.py` | a Factory skill names a skill outside `factory/skills` that isn't an optional companion, or links to a companion without pinning it to a commit. It still works after Factory moves to its own repo. |
| `check_ship_rules.py` | `ship-factory` drops the "ship it" release rule, the remote-branch cleanup rule, or the merge-commit rule. |

To add an eval, add a `check_<what>.py` script here that uses only the Python standard library and reads paths relative to `factory/`. Then add a row to this table.
