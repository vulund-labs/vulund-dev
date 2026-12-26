# Example — Review a diameter measurement

Initial wording — “The app should measure holes accurately.”

An engineer checking clearance needs a diameter from the source geometry. Two users may select the same circular edge at different zoom levels. One implementation might use the edge's analytic circle and another might estimate from visible mesh vertices.

## Decisions needed

- Is this a design goal or a release condition?
- Does the case cover a circular boundary edge, the diameter of a cylindrical face or the minimum clearance through the entire hole?
- Does the limit apply to the numeric result or to the rounded UI label?
- Which absolute or relative error is acceptable, and why?

## Worked revision

Assume the owner chooses a circular edge, a numeric result in millimetres and an inclusive absolute error limit of 0.01 mm. These values illustrate the review.

**MEAS-01** — WHEN the engineer requests the diameter of a supported circular STEP edge, the measurement service SHALL return a diameter within 0.01 mm of its analytic diameter.

For a qualification case, construct a circle of radius 5 mm. Its reference diameter is 10 mm. Compare the unrounded result with that independent reference.

| Hypothetical result | Decision | Reason |
| --- | --- | --- |
| 9.990 mm | Pass | Lower boundary included |
| 10.010 mm | Pass | Upper boundary included |
| 10.011 mm | Fail | Error exceeds 0.01 mm |
| No numeric result | Fail | A supported edge requires a result |

Use a second size, a converted inch input and two display tessellations before generalizing. Treat an unsupported ellipse separately. A rounded label may conceal a failing value. Product review must still determine whether this accuracy meets the clearance decision.

[Review guide](nasa-appendix-c.md)
