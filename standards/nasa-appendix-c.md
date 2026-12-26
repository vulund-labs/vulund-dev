# NASA Appendix C for reviewing requirements

Use this checklist when two reasonable readers could implement or accept different behavior. It also helps when a precise sentence commits the product to the wrong outcome. Apply the questions that can change the decision.

## Review one requirement

| Source section | Ask | Action when unclear |
| --- | --- | --- |
| C.1, intent | Is the sentence a binding obligation, a fact or a goal? | Reserve SHALL for a commitment. Describe expected context separately. Mark targets as goals until agreed. |
| C.2, editorial checks | Who responds, under which conditions, and what can an observer measure? | Name the actor, use a consistent term, add units and specify the acceptance boundary. |
| C.3, quality | Does each sentence express one coherent idea? Which assumptions justify it? | Split outcomes that can fail independently. Record why the value matters and who can resolve uncertainty. |
| C.4, validation | Does the requirement solve the original problem? Can it coexist with other requirements and be verified at reasonable cost? | Trace the need to a case, a rule and an observation. Walk the chain in reverse to expose unnecessary restrictions. |

## Review related requirements together

Check startup, normal use, cancellation, recovery and missing inputs when relevant. Look for gaps between states and competing responses to one event. Consider the identity and revision of the object crossing an interface. Confirm units and coordinate frames on each side.

Choose a verification method. Inspection can check the fields of a report. Demonstration can show an interaction. A test can compare a measured value with an independent reference. Analysis can establish a bound under stated assumptions. Name the observation that would disprove the requirement.

## Leave a useful review comment

Quote the few words that cause ambiguity. Give two plausible outcomes, show the consequence and ask for the smallest decision that separates them. Record an unresolved value as an open question. If a provisional value is needed, give its basis, owner and resolution point. Never use an arbitrary tolerance to make a failing test pass.

[Worked example](nasa-appendix-c-example.md) · [All guides](README.md)

Source — NASA Systems Engineering Handbook, Rev 2, Appendix C, sections C.1–C.4. See also Appendix D for verification matrices. Local copies include `source-documents/nasa/appendix-c.txt` and `source-documents/nasa/systems-engineering-handbook.pdf`.
