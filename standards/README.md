# Vulund Technical English

Start with what the engineer wants to do. Pick the smallest form that makes the decision clear. An example can be enough. Add a requirement when several cases depend on the same rule. Write a procedure when someone needs to perform the task.

| Question | Use | Worked example |
| --- | --- | --- |
| What will the engineer see? | [Gherkin](gherkin.md) for behavior and acceptance examples | [Hide one bracket](gherkin-example.md) |
| What must the application do in every matching case? | [EARS](ears.md) for precise requirements | [Visibility and shared definitions](ears-example.md) |
| Can we verify the requirement and does it meet the need? | [NASA Appendix C](nasa-appendix-c.md) for review | [Check a measured diameter](nasa-appendix-c-example.md) |
| How does an operator perform the task? | [ASD-STE100](asd-ste100.md) for instructions and help | [Inspect the demo gearbox](asd-ste100-example.md) |
| Which sequences of events satisfy the rule? | [FRETish](fretish.md) for selected timing and state properties | [Reject a stale measurement](fretish-example.md) |

## From an idea to a decision

“Hide the part” is ambiguous when two brackets use the same definition. Ask whether both should disappear. If the answer is “only the left bracket”, write the Gherkin example first. If every visibility command must respect that distinction, express the general rule in EARS. Use the NASA questions to check what an observer must see. Write instructions after the controls are known. A timing model helps only if the ordering of events affects the outcome.

## Shared meanings

Use the [Vulund vocabulary](vocabulary.json) for domain terms. An occurrence is a placement of a definition. A display mesh approximates geometry. Identify the document revision, representation, units, frame and tolerance when they can change the answer. Preserve literal control labels and identifiers.

Keep an open decision in plain language. Examples here illustrate possible contracts. A specification describes the expected outcome. A test result requires an actual run with identified inputs. Report a missing measurement as unavailable and preserve the reason.

## When an agent drafts a specification

1. Restate the requested outcome in the engineer's terms. Identify the actor, object, starting state and observation.
2. If two readings give different results, present the smallest case that distinguishes them. Ask which result the owner wants.
3. Write the chosen form. Preserve the same object, scope and units across all related examples. Keep hypothetical values marked as assumptions.
4. Read the draft against a failure case. Check the relevant guide if the wording could change the result.

## Using the sources

Each guide names its source and section so it works from a clean checkout. On a prepared workstation, paths beginning with `source-documents/` are relative to this folder. These local copies stay outside Git. The guides describe Vulund practice and the examples are original. Check the cited edition for formal conformance or disputed wording.
