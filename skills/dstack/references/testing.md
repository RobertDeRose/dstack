# Tests that detect broken behavior

Use this when choosing, writing, or reviewing tests. Ask what realistic defect the test detects, then exercise the
responsible behavior through its usable interface.

## Behavior, not text

Do not add source-text or prose-presence tests. Grepping a script, skill, configuration, or document for a line, value,
heading, symbol, or ordering does not establish that it works. Parsing the same source into an AST or extracting its
prose is not a behavioral substitute. Calling these checks "contract tests" does not make them useful.

Test what the program does with the value or configuration: run the command, make the request, trigger the state
transition, or load the configuration through its real consumer. Assert observable output, errors, side effects, and
preservation of unrelated state. Prefer an existing test boundary over a new validator or test-only production API.

An assertion that merely freezes a constant, private helper, wording, or layout is a change detector, not proof of
correctness. Test the result that matters, or remove the assertion when no meaningful behavior is at risk. A
behavior-preserving refactor should not require rewriting behavioral tests.

For example, do not search a script for a retry limit or assert the constant's value. Cause its dependency to keep
failing and observe the allowed attempts and final error. Do not assert that a hook config mentions a formatter; run the
configured check on a malformed fixture and observe its failure without unintended edits.

## Compare existing behavior

Choose a real input whose meaning could change. Exercise it before editing and preserve its observable result in the
regression test. For a format change, use a sample written by the old version. A new writer and reader can agree while
both reject older data. For an interface addition, try existing inputs that could now resolve differently. Check the
affected output, exit status or state alongside the new behavior.

For the state counterexample, establish a working case with the real producer and change one fact in place. Recreating
the fixture or changing every identifier can hide a stale result. When a value is shared, change just one consumer's
inputs and check both consumers. For read-only operations, trace the observation to the receiving component. Even an
empty request can trigger work. Check for prohibited effects there and report what you could not observe.

Isolate resources per test. A local cleanup call can return before others observe its effect. Wait for the relevant
condition with a timeout. Avoid fixed delays and retries that hide failures. Compare structured values when order is
incidental.

## Exercise the consumer

When a request crosses components, include a regression test through the production code that connects them. Start where
the request enters, vary it against the default and check the effect at the consumer. If the consumer is expensive,
capture what the real caller sends and exercise the consumer with that output. Building the expected input by hand in a
separate consumer test can leave a broken connection undetected.

For example, a parser and a worker can both pass their tests while the dispatcher drops a requested option. Run the
dispatcher with the option present and absent. Verify the worker receives and acts on the right request in each case.
The test should fail if the dispatcher always forwards the default.

File assertions are meaningful when the file is an actual result or input at a supported boundary, not a proxy for
execution. An installer test can install known fixture content and verify its bytes, permissions, and safe replacement.
A configuration test should show its effect in the consumer. Test a generated schema through serialization/validation or
its client, not by searching the generator's source. A genuine wire-format or public-output requirement can need exact
values; incidental diagnostic wording does not.

Human prose changes do not need automated wording tests. Use the documentation build and link checks for mechanical
validity; execute a safe example when its usability matters. Evaluate agent instructions by observing the consuming
agent on representative work, not by asserting that the skill contains the instruction. Record an unrun agent exercise
as unverified. Do not add a parser, phrase guard, or shell wrapper solely to give prose a unit test.

## Demonstrate test sensitivity

For routine work exercise the real feature and behavior to preserve. Stop there. For substantial or high-risk changes,
use a reproducing regression where possible. Otherwise introduce a realistic defect in a separate disposable copy when
practical. Prefer disconnecting a caller from its consumer. Run the unchanged test, check that it fails for the intended
reason, then verify the intact version passes. Strengthen a test that stays green and repeat. Never inject faults into
the working checkout. Record the evidence or the specific limitation.

## Make the assertion earn its place

Derive expected results independently from the requirement or a hand-checked fixture, not the production helper being
tested. Arrange controlled inputs, invoke the real operation, and check the resulting behavior. Mock only the external
or expensive boundary; preserve the real behavior under test. A fake returning what it was told is not evidence of
correctness. Argument/count assertions are useful only where those interactions are the behavior being verified.

For a regression, demonstrate that the test fails for the relevant broken behavior and passes with the correction when
practical. Missing dependencies or syntax errors are not that demonstration. Harmless refactoring or rewording should
not break a behavior test. Do not add tests merely to raise coverage, preserve removed symbol names, or freeze the
current dependency list. Review existing assertions using the same standard instead of adding another guard beside them.
