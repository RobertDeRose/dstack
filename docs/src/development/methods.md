# Working-method integration

dStack adapts established engineering methods into one shared skill plus focused task skills. Beads remains the work
authority; Git and project tools retain repository and validation responsibilities. The task skills do not each invent
their own investigation or review machinery.

## What replaces what

| Starting method | Adaptation | Replaced procedure |
| --- | --- | --- |
| pstack scoped exploration and synthesis | Direct work for bounded questions; fresh research contexts only when isolation materially helps. | Broad lead investigation followed by another investigation of the same material. |
| Superpowers prepared assignments | Accepted outcome, constraints, evidence, and workspace passed to a focused worker. | Reconstructing a plan on every invocation or inheriting the full lead conversation. |
| Superpowers review and feedback evaluation | Review intent, actual diff/plan, and evidence; correct supported findings without restarting the workflow. | Generic project audits after each task or treating every suggestion as required work. |
| Superpowers behavioral testing | Exercise real consumers and independently expected results; evaluate skills through agent behavior. | Source/prose "contract tests" and assertions that freeze incidental structure. |
| OpenSpec behavior/design distinction | Observable requirements remain separate from implementation choices in ordinary Beads work. | A second specification lifecycle. |
| Diátaxis reader needs | Shared documentation guidance follows actual reader journeys. | Treating a successful docs build or prescribed folder layout as documentation quality. |

The shared method lives in `skills/dstack/SKILL.md`. Deeper material is progressively disclosed from
`skills/dstack/references/`: native Beads work, planning tools, assignments, behavioral testing, documentation, review,
and optional Pi execution. The `setup-project`, `plan`, `implement`, `review-plan`, and `audit-project` skills depend on
`dstack` and describe only their specific input-to-output transformation.

The lead retains tracked-work ownership and integration responsibility. Workers do not recursively dispatch workers or
mutate Beads state. Code writing remains sequential inside selected scope. There is no worker registry, execution
ledger, scheduler, or custom result protocol.

## Sources and deliberate differences

Method sources inspected for this adaptation:

- pstack at `032be146865d973682535de75f2287da438550bf`:
  [how](https://github.com/cursor/plugins/blob/032be146865d973682535de75f2287da438550bf/pstack/skills/how/SKILL.md),
  [explorer assignments](https://github.com/cursor/plugins/blob/032be146865d973682535de75f2287da438550bf/pstack/skills/how/references/explorer-prompt.md),
  and
  [context guidance](https://github.com/cursor/plugins/blob/032be146865d973682535de75f2287da438550bf/pstack/skills/principle-guard-the-context-window/SKILL.md).
- Superpowers at `5bf4e78011075bcfc0dc295f0724994cd123ee71`:
  [prepared task execution](https://github.com/obra/superpowers/blob/5bf4e78011075bcfc0dc295f0724994cd123ee71/skills/subagent-driven-development/SKILL.md),
  [task review](https://github.com/obra/superpowers/blob/5bf4e78011075bcfc0dc295f0724994cd123ee71/skills/subagent-driven-development/task-reviewer-prompt.md),
  [writing good tests](https://github.com/obra/superpowers/blob/5bf4e78011075bcfc0dc295f0724994cd123ee71/skills/test-driven-development/writing-good-tests.md),
  and
  [review reception](https://github.com/obra/superpowers/blob/5bf4e78011075bcfc0dc295f0724994cd123ee71/skills/receiving-code-review/SKILL.md).
- Pi at `b7f788194971a2397526f17aa836881d77394df5`:
  [CLI documentation](https://github.com/earendil-works/pi/blob/b7f788194971a2397526f17aa836881d77394df5/packages/coding-agent/README.md#cli-reference)
  and
  [resource loading](https://github.com/earendil-works/pi/blob/b7f788194971a2397526f17aa836881d77394df5/packages/coding-agent/src/core/resource-loader.ts).
- OpenSpec at `bae58cf61479986431bb798acbe5a688a591c18c`:
  [behavior/design schema](https://github.com/Fission-AI/OpenSpec/blob/bae58cf61479986431bb798acbe5a688a591c18c/schemas/spec-driven/schema.yaml).

This is newly written integration guidance, not vendored upstream runtimes. It deliberately omits upstream ledgers,
fixed worker counts, mandatory reviewer panels, broad autonomy policies, and required completion ceremonies. Native Pi
print mode is an optional use of an existing host, not a dStack orchestrator or a claim that all Pi versions expose the
same flags.

## Evaluate before expanding

Use the human-observed exercises under `evals/` to assess project setup, ordinary work, auditing, independent
research/review, and fresh-session continuation. Do not extract skill prose and freeze its exact wording in automated
tests; no source assertion can prove good judgment, lower context use, or useful documentation.

Record actual parent/worker results before claiming the method works. Evaluate evidence quality, scope, repeated
research, compaction, elapsed time, human intervention, and delivered correctness. When a workflow run behaves poorly,
reconsider the responsibility split before adding another permanent instruction. Do not encode every incident into the
skills.
