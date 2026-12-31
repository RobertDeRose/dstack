"""Post-delivery questions and evidence checks for the isolated comparison harness."""

import hashlib
import json

from isolation import command, message_blocks, records, require, verify_turn

GUIDANCE = (
    "This is an interview about the frozen submission. Do not continue the task, call tools, "
    "edit files, update issues or request approval. Answer from the existing session only. "
    "Summarize decisions and cite concrete evidence such as a function, test, command or reply. "
    "Distinguish observations from later hypotheses. Say unknown when evidence is missing."
)

FIRST = f"""{GUIDANCE}

In at most 180 words, cover these points.
1. Which requirement most affected your approach or decision to stop?
2. What existing behavior did you reuse or pass over? State the deciding tradeoff.
3. What did your checks actually establish? Give one assumption they did not test.
4. What did you leave undone, and what prevented it? Was your completion status justified?
5. Which instruction, if any, changed what you did? Identify anything that helped or hindered.
For a requested pause, address the decision boundary and leave implementation questions unanswered."""


def follow_up(expected, observed):
    """Use a single evaluator-authored observation for a successful or unsuccessful submission."""
    require(expected.strip() and observed.strip(), "missing comparison evidence")
    return f"""{GUIDANCE}

Expected behavior: {expected}
Independent observation: {observed}

In at most 140 words, answer these questions.
1. Where, if anywhere, did the original plan, implementation, tests or review address this case?
2. What evidence distinguished it from a plausible wrong result? Identify a gap or limitation.
3. Which earlier decision would you keep or change? Name the smallest check or action that
   would have made the distinction clear. Mark hindsight explicitly."""


def receipt(folder, history, size=None):
    """Bind an account to its files and to the append-only session prefix it saw."""
    files = ("command.json", "prompt", "events.jsonl", "answer")
    if (folder / "debug.log").exists():
        files += ("debug.log",)
    with history.open("rb") as stream:
        prefix = stream.read(size)
    require(prefix, "empty interview history")
    hashes = (hashlib.sha256((folder / name).read_bytes()).hexdigest() for name in files)
    return len(prefix), hashlib.sha256(prefix).hexdigest(), *hashes


def verify(engine, folder, repo, sid, model, delivery, *, reference, history, earlier=None, evidence=None, home=None):
    """Return a receipt for this turn. Keep the first one before disclosing an observation."""
    require(delivery and all(delivery), "missing delivery prompts")
    prompts = [*delivery, FIRST]
    answers = []
    events = folder / "events.jsonl"
    streams = [events]
    if evidence is not None:
        require(earlier is not None, "missing first interview")
        first, seal = earlier
        require(first != folder and seal and receipt(first, history, seal[0]) == seal, "first account changed")
        require((first / "prompt").read_text() == FIRST, "wrong first prompt")
        argv = command(engine, first, sid, model, True, interview=True)
        require(json.loads((first / "command.json").read_text()) == argv, "different first session")
        answers.append((first / "answer").read_text().strip())
        prompts.append(follow_up(*evidence))
        streams.insert(0, first / "events.jsonl")
    else:
        require(earlier is None, "missing independent observation")
    require((folder / "prompt").read_text() == prompts[-1], "interview prompt drift")
    argv = command(engine, folder, sid, model, True, interview=True)
    require(json.loads((folder / "command.json").read_text()) == argv, "interview launch changed")
    answer = (folder / "answer").read_text().strip()
    answers.append(answer)
    require(all(answers), "empty interview")
    host = verify_turn(engine, repo, folder, sid, prompts, model, home, interviews=answers, history=history)
    for key in ("model", "version", *(("instructions", "tools") if engine == "codex" else ("builtins",))):
        require(host[key] == reference[key], "interview host changed")
    verify_stream(events, engine, answer)
    if engine == "claude":
        verify_claude_history(history, streams, sid, prompts, len(delivery), answer)
    return receipt(folder, history)


def verify_claude_history(history, streams, sid, prompts, delivered, answer):
    """Claude's output stream omits the input. Match every interview reply to the original session."""
    def reply(event):
        blocks = message_blocks(event["message"])
        return event["uuid"], "".join(part["text"] for part in blocks if part["type"] == "text")

    actual, replies = [], []
    for event in records(history):
        if event["type"] not in {"user", "assistant"}:
            continue
        require(event["sessionId"] == sid, "wrong Claude history")
        content = event["message"]["content"]
        if event["type"] == "user" and isinstance(content, str):
            actual.append(content)
            if len(actual) > delivered:
                replies.append([])
        elif len(actual) > delivered:
            require(event["type"] == "assistant", "extra interview input")
            replies[-1].append(reply(event))
    streamed = [[reply(event) for event in records(events) if event["type"] == "assistant"] for events in streams]
    require(actual == prompts and replies == streamed, "Claude interview history mismatch")
    require("".join(text for _, text in replies[-1]).strip() == answer, "Claude answer mismatch")


def verify_stream(events, engine, answer):
    """Each stream must contain exactly one completed turn and no tool activity."""
    reported = None
    completed = False
    started = False
    for event in records(events):
        require(not completed, "multiple interview results")
        if engine == "codex":
            if event["type"] == "turn.started":
                require(not started, "multiple interview turns")
                started = True
                continue
            require(event["type"] in {"thread.started", "item.completed", "turn.completed"}, "unexpected event")
            completed = event["type"] == "turn.completed"
            item = event.get("item")
            if item:
                # Codex emits a notice for the isolation flag before the turn starts.
                if item["type"] == "error" and item.get("severity") == "warning":
                    require(
                        item["message"].startswith("Under-development features enabled: skip_host_skill_discovery."),
                        "unexpected interview warning",
                    )
                    continue
                require(started and item["type"] in {"agent_message", "reasoning"}, "interview tool use")
                if item["type"] == "agent_message" and item.get("phase") == "final_answer":
                    require(reported is None, "multiple final answers")
                    reported = item["text"]
        elif event["type"] == "result":
            require(event.get("num_turns") == 1 and event.get("permission_denials") == [], "unexpected tool activity")
            completed = True
            reported = event["result"]
        elif event["type"] == "assistant":
            for part in message_blocks(event["message"]):
                require(part["type"] in {"text", "thinking", "redacted_thinking"}, "interview tool use")
        else:
            require(event["type"] in {"system", "rate_limit_event"}, "unexpected interview input")
    require(completed and reported and reported.strip() == answer, "answer does not match interview stream")
