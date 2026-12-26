# Example — Hide one bracket

Two occurrences share one design. A test with different designs would miss an implementation that hides the whole definition.

```gherkin
Feature: Control assembly visibility
  Rule: Hiding one occurrence preserves the visibility of its siblings
    Scenario Outline: Hide either of two identical brackets
      Given the following occurrences are visible in the assembly
        | occurrence    | definition |
        | Left bracket  | Bracket A  |
        | Right bracket | Bracket A  |
      When the engineer hides the occurrence "<target>"
      Then the viewport shows only "<remaining>" among the two brackets
      And the parts list marks "<target>" as hidden

      Examples:
        | target        | remaining     |
        | Left bracket  | Right bracket |
        | Right bracket | Left bracket  |
```

The table under Given describes one assembly. The table under Examples runs the scenario twice, each time from the same starting state. The second row catches a command that always hides the first occurrence.

The viewport and parts list are independent observations. If a camera angle conceals the remaining bracket, choose a starting view that separates both brackets. Decide persistence across reopening in a separate scenario.

[Writing guide](gherkin.md) · [General rule](ears-example.md)
