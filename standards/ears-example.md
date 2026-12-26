# Example — Visibility belongs to an occurrence

Assume two bracket occurrences share one definition. The engineer wants to hide only the selected bracket. The assembly is in its normal view with isolation off.

| ID | Illustrative obligation |
| --- | --- |
| VIS-01 | WHILE isolation is off, WHEN the engineer hides a visible occurrence, the viewport SHALL hide the selected occurrence. |
| VIS-02 | WHILE isolation is off, WHEN the engineer hides a visible occurrence, the viewport SHALL preserve the visibility of each other occurrence. |
| VIS-03 | WHILE an occurrence is hidden, the parts list SHALL mark that occurrence as hidden. |
| VIS-04 | IF the target occurrence no longer exists when the hide command runs, THEN the workbench SHALL report that the target is unavailable. |

VIS-01 and VIS-02 share the same trigger. An implementation that hides both brackets passes VIS-01 and fails VIS-02. Include a third occurrence that was already hidden to catch an implementation that shows every sibling.

VIS-03 describes a sustained condition. VIS-04 illustrates a separate fault policy that needs agreement. It specifies a message only. If the owner also requires the scene to stay unchanged on failure, capture that outcome independently.

**Open decision for this example** — How should Hide behave during isolation? The first two rules cover only the normal view.

## Two other patterns

- **Ubiquitous** — The visibility report SHALL identify each occurrence by its assembly path.
- **Optional feature** — WHERE the product includes named views, the view editor SHALL provide a control for saving occurrence visibility.

The optional feature rule addresses a product configuration. Opening a named view would be an event. Keeping a view active would be a state.

[Writing guide](ears.md) · [Behavior example](gherkin-example.md)
