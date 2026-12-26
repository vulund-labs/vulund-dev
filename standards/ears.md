# EARS for engineering requirements

Easy Approach to Requirements Syntax (EARS) gives a sentence a predictable order. Identify the responsible system and the response first. Add only the clauses needed to decide when the obligation applies.

| Pattern | Choose it when | Sentence structure |
| --- | --- | --- |
| Ubiquitous | The rule applies throughout the relevant operation. | The system SHALL respond. |
| State driven | A condition must hold for an interval. | WHILE state, the system SHALL maintain the condition. |
| Event driven | A discrete event starts the response. | WHEN event, the system SHALL respond. |
| Optional feature | The obligation depends on a product capability being present. | WHERE feature is included, the system SHALL respond. |
| Unwanted behavior | A fault or unwanted event needs a specified recovery. | IF fault, THEN the system SHALL respond. |

## Resolve ambiguity before writing

- Decide whether the condition is a transition or an interval. Opening a document is an event. Having a document open is a state.
- Use WHERE for feature applicability. A mode the user enters and leaves normally belongs in WHILE.
- For a combined pattern, put feature applicability first, then the state, then the triggering event. A fault can use IF and THEN within an applicable state. Remove clauses that have no effect on the response.
- Identify which object changes, which revision is current and what can be measured. Name the response deadline only when its start, end and allowable delay are known.

## Vulund conventions

Give a binding obligation a stable ID. Use one SHALL and one independently verifiable response per ID. Repeat the full condition when splitting a sentence so the scope survives. Uppercase keywords and IDs are local editorial choices.

Keep rationale, implementation approach and unresolved questions beside the requirement. A test should include a case just outside the condition. The absence of a trigger leaves behavior unspecified unless another rule covers it.

[Worked example](ears-example.md) · [Review questions](nasa-appendix-c.md) · [All guides](README.md)

Source — Alistair Mavin, Easy Approach to Requirements Syntax, “The EARS Patterns” and “Complex requirements”. Local copy — `source-documents/ears.txt`.
