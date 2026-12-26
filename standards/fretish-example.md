# Example — Keep a stale result out of the viewport

An engineer starts a measurement on revision A and opens revision B before the result arrives. The proposed rule forbids displaying the result from A as a current measurement.

## Signals

Observe the workbench after each committed UI update. One tick represents one update. Model one pending result at a time.

- `staleResult` is true while the inspected result belongs to a different document or revision from the active one.
- `resultVisible` is true when the workbench shows that same result as current. Other valid measurements have their own identity.
- `Workbench` owns the display decision.

## Draft property

```text
Whenever staleResult, the Workbench shall immediately satisfy !resultVisible
```

| Tick | Event | staleResult | resultVisible | Expected judgment |
| --- | --- | --- | --- | --- |
| 0 | Start measurement on A | false | false | Condition inactive |
| 1 | Open B | false | false | Condition inactive |
| 2 | Receive result from A | true | false | Pass at this tick |
| 3 | A redraw exposes the old result | true | true | Violation |

Replacing **whenever** with **when** would check the transition at tick 2 and could miss tick 3. A positive control keeps A active and shows the corresponding result. That trace exercises a separate availability requirement. Hiding every result would satisfy the stale-result rule alone.

These are hand-evaluated traces. Before formal analysis, define how to treat document reloads, duplicate identifiers and simultaneous results. Check the signal definitions and generated interpretation in FRET.

[Writing guide](fretish.md)
