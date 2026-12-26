# Gherkin for observable behavior

Use a concrete example to settle a question about a capability. Someone reading the example should be able to predict what they would observe and recognize an incorrect outcome.

## Choose the example

1. Name the capability with **Feature**. Describe the engineer's purpose in a short paragraph if the title alone leaves it unclear.
2. Use **Rule** to group scenarios that illustrate one policy. Give each **Scenario** a title that identifies the distinction under test.
3. Put only relevant facts in **Given**. Name the fixture, revision or view state when the result depends on it. Use **When** for the event under discussion. Use **Then** for evidence visible through the UI, exported file or public API.
4. Extend the preceding step with **And** or **But**. A second independent action usually deserves another scenario. Ensure each scenario can start on its own.
5. Choose a counterexample. A second occurrence of the same definition reveals a scope error that a one-part model cannot expose.

## Choose the data form

| Form | Meaning |
| --- | --- |
| Background | Shared setup that runs before each scenario in its scope. Keep facts that explain a particular outcome in that scenario. |
| Scenario Outline and Examples | Each row substitutes values into the placeholders and produces a separate case. Give columns domain names and units. |
| Data table | One step receives a structured set of values, such as all rows of a bill of materials. |
| Doc string | One step receives a block of text, such as a diagnostic payload. |

## Keep the scenario executable

Use a colon after a section keyword and omit it after a step keyword. The runner matches the step text to a definition without using Given, When or Then to distinguish otherwise identical phrases. Use distinct verbs for initial state and observed outcome. Avoid sleeps, CSS selectors and private state. If the control itself is the subject, name it exactly.

A parser checks structure. To exercise the behavior, bind every step to the application and run each case. Keep the result of that run separate from the feature text.

[Worked example](gherkin-example.md) · [All guides](README.md)

Sources — Cucumber Gherkin Reference, sections Rule, Steps, Background, Scenario Outline and Step Arguments. Local copies are `source-documents/gherkin/reference.txt`, `step-definitions.txt`, `gherkin.berp` and `gherkin-languages.json` in the same folder. Grammar revision eaa96fa8.
