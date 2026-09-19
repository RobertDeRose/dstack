# Pi execution without a new orchestrator

Use an existing worker tool when its real schema and isolation are known. Otherwise Pi's native print mode can run a
prepared assignment in a separate process. This is an optional execution arrangement, not a dStack script, package
dependency, or requirement to delegate a small task. The direct approach remains valid.

## Verify the available host

Check `pi --help` once for the chosen arrangement, including `--print`, `--session-dir`, `--no-extensions`,
`--no-skills`, `--no-prompt-templates`, `--no-context-files`, `--system-prompt`, `--append-system-prompt`, and
`--tools`. If the installed version does not support the arrangement, use direct work or a fresh session; do not install
or update Pi during a product task. Use the configured provider/model/effort rather than inventing a model. No
credentials belong in assignment text or command arguments.

Repository instructions are normally auto-loaded by Pi. In an isolated worker the lead supplies the applicable
instructions and constraints explicitly; disabling discovery is context control, not permission to bypass them. Use only
a prepared brief containing those instructions. The example disables extension/skill/template/context discovery and
supplies explicit system prompts: in the inspected Pi loader, `--no-context-files` alone does not suppress `SYSTEM.md`
or `APPEND_SYSTEM.md`. Provider authentication and model configuration remain host-owned; startup or provider requests
can still have side effects. The native session records below are diagnostic evidence, not task state.

## One research or review assignment

Create a temporary directory outside the checkout only when this scratch write is allowed. Write `assignment.md` there
from the relevant [prepared assignment](assignments.md). Resolve any guide/evidence locations so the fresh worker can
read them; the lead's previously loaded references are not inherited.

Set `workspace`, `scratch`, `provider`, `model`, and `thinking` from the actual selected workspace, temporary directory,
and verified model configuration. Run from the workspace, without `--continue`, `--resume`, or `--fork`:

```bash
(
  set -eu
  cd "$workspace"
  pi --print --session-dir "$scratch/sessions" \
    --no-extensions --no-skills --no-prompt-templates --no-context-files \
    --system-prompt "Complete this prepared assignment. Do not delegate. Return conclusions and supporting evidence." \
    --append-system-prompt "Respect the repository instructions and permitted actions supplied in the assignment." \
    --tools read,grep,find,ls \
    --provider "$provider" --model "$model" --thinking "$thinking" \
    -- "@$scratch/assignment.md" >"$scratch/report.md" 2>"$scratch/worker.stderr"
)
```

Read the report only after the process succeeds; inspect stderr and report gaps on failure instead of treating partial
output as completed work. Pi's session JSONL retains worker tool activity and usage for evaluation. Tool restrictions
exclude shell/edit tools in this arrangement, but are not a filesystem or network sandbox: read access and provider
requests still follow the host's permissions. Do not use this to assert production isolation or absence of all writes.
The parent can run a specifically authorized check if a worker needs runtime evidence it cannot gather read-only.

## A prepared implementation assignment

Use the implementation assignment and its ownership boundaries. Change the tool allowlist to
`read,bash,edit,write,grep,find,ls`; ordinary shell permissions are not a sandbox. The worker reads the assigned testing
guidance before writing tests. Use a fresh invocation and brief for the next task/review, not the old session. Preserve
useful results through the shared continuation method before discarding scratch. For long work use the host's existing
execution controls, not a generated polling service. Retain scratch only as long as useful and authorized; do not remove
another session's artifacts.
