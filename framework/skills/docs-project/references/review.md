# Project document review checks

Report each finding with the file, the heading, and the fix.

- The architecture document matches the code: the components, the paths, the services, and the storage.
- Shared contract definitions have one home. Each shared outcome has a producing requirement and a receiving requirement.
- Each structure change in the pull request is in the architecture document.
- Each new dependency between components is on the allowed list, or has an accepted decision record.
- Each hard-to-change choice in the pull request has a decision record.
- No code depends on a Proposed decision.
- The `**Stated in:**` section of each Accepted record states its result. The section and the record mean the same thing.
- No Accepted record was changed. A changed decision has a new record, and the old record is Replaced.
- Each decision record has at least two options, its effects, and the way to go back.
- Each Agreed result in design notes links to a decision record or a requirement change.
- Diagrams are text, such as Mermaid, not images only.
- The interface agrees with each row of **Design choices** in `docs/project/patterns.md`. No change adds a second control type for the same type of input.
- Each new interface behavior that repeats has a pattern entry, and the code uses the call of the entry. See [patterns.md](patterns.md).
- No agent set a pattern entry to Accepted. Each Provisional and Conflict entry has its test steps.
- The writing follows the `asd-ste100` skill.
