# Skills and dependencies

The repository exposes six sibling Agent Skills under `skills/`.

| Skill | Responsibility |
| --- | --- |
| `dstack` | Shared engineering method and progressive-disclosure references. |
| `setup-project` | Recommend and scaffold a small maintainable project setup after approval. |
| `plan` | Confirm intent, build the smallest complete plan, and record it in Beads after approval. |
| `implement` | Deliver selected work through verification, documentation, and review. |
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

For Pi, the Agent Skills CLI knows the project location `.pi/skills/` and global location `~/.pi/agent/skills/`. A
global installation of all dStack skills is:

```bash
npx skills@latest add RobertDeRose/dstack --agent pi --global --skill '*' --yes
```

A selected installation is:

```bash
npx skills@latest add RobertDeRose/dstack --agent pi --global --skill dstack --skill audit-project --yes
```

Pi invokes installed skills natively as `/skill:<name>`. dStack does not ship prompt-template aliases because native
skill expansion already supplies the selected skill's body and location to the model.

Supporting files remain under the owning skill. Shared references belong to `skills/dstack/references/`; deterministic
helpers, if later justified, belong in the `scripts/` directory of the skill whose operation they implement.
