# FRETish for timing and state properties

Use FRETish when the same actions in a different order could produce a different verdict. Start with a short trace that a human can evaluate. Define the sampling clock before translating the rule to the Formal Requirements Elicitation Tool (FRET).

## Define the observation model

Identify the component, its inputs and outputs, and who owns each signal. Define the initial state, what makes a sample happen, and whether a sample captures the state before or after processing an event. For concurrent jobs, state how a request and its result are matched. A single Boolean can hide two overlapping requests.

## Choose the fields

| Field | Decision |
| --- | --- |
| Scope | Which interval matters? An omitted scope covers the trace. A mode can restrict evaluation. Check entry and exit when using an interval. |
| Condition | **when** starts an obligation on a rising condition, including a true condition at the start of a scope. **whenever** applies at each sample where the condition holds. |
| Component and shall | Name one responsible component and distinguish its output from environmental assumptions. |
| Timing | **immediately** evaluates the current sample. **at the next timepoint** advances one sample. **within** bounds the delay. **for** expresses duration. |
| Response | Use **satisfy** with a Boolean expression over named signals. Define units on numeric signals and specify any time conversion. |

Prefer an explicit timing field. A tick is one model step. Establish the mapping before interpreting ticks as elapsed time. For deadlines, try an immediate response, the last allowed sample and one sample later. Check how the chosen semantics handles a trace that ends before the deadline.

## Validate meaning

Compare the paraphrase and diagram in FRET with your example traces. Include a trace where the condition never holds. A property can pass without exercising its trigger. Check that assumptions allow a meaningful failure. Record a tool result only after running the selected analysis, with the model version and trace assumptions.

[Worked example](fretish-example.md) · [All guides](README.md)

Sources — NASA FRET revision cf0f913c, Writing Requirements, condition and timing help, and Requirement grammar. Local files under `source-documents/fretish/` include `writing-requirements.md`, `examples/condition.md`, `examples/timing.md`, `Requirement.g4` and `grammar.pdf`. The October 2019 `semantics.pdf` explains interval reasoning. Check the pinned version for supported combinations. Some entries in `patterns.md` are unfinished.
