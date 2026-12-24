# Skills and dependencies

The repository exposes six sibling Agent Skills under `skills/`.

| Skill | Responsibility |
| --- | --- |
| `dstack` | Shared engineering method and progressive-disclosure references. |
| `setup-project` | Recommend and scaffold a small maintainable project setup after approval. |
| `plan` | Confirm intent and record an approved plan. Continue to delivery when explicitly authorized. |
| `implement` | Deliver or resume selected work, verify the user's outcome and show how to try it. |
| `review-plan` | Review an existing plan and recommend the smallest useful revision. |
| `audit-project` | Assess documentation/behavior and recommend bounded corrections. |

`setup-project`, `plan`, `implement`, `review-plan`, and `audit-project` declare:

```yaml
---
depends:
  - dstack
---
```

Dependency metadata describes the relationship, but a consumer must not assume every Agent Skills installer resolves it.
Each dependent skill therefore checks for its sibling `dstack/SKILL.md` before acting. Installers without dependency
resolution should install `dstack` and the selected task skill together.

The Agent Skills CLI installs into each harness's own skills location. Without `--agent` it installs for the harnesses
it detects; `--agent <name>` selects one, and `--global` installs at user level. A user-level installation of all dStack
skills for one harness is:

```bash
npx skills@latest add RobertDeRose/dstack --agent <name> --global --skill '*' --yes
```

A selected installation is:

```bash
npx skills@latest add RobertDeRose/dstack --agent <name> --global --skill dstack --skill audit-project --yes
```

Each harness invokes installed skills in its own way. dStack ships no prompt-template aliases or launcher; the skills
refer to each other by name and leave invocation syntax to the harness.

Supporting files remain under the owning skill. Shared references belong to `skills/dstack/references/`; deterministic
helpers, if later justified, belong in the `scripts/` directory of the skill whose operation they implement.
