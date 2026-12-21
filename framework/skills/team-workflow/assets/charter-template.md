# Project charter

This file holds the rules of this project that differ from a skill or an agent file. Each agent reads it before it starts work.
Only the coordinator writes this file, and only when the owner asks. A role agent reads it. A role agent that thinks a rule is wrong hands back a **Charter request**.
Save the file as `docs/project/charter.md`. The two rows in the table are examples. Delete them, and delete the lines above and this line.

A charter entry wins over the default in a skill. It never removes a security rule, a review, or a required test. Those need the owner's written decision, and the coordinator writes the risk next to the entry.
For an interface design choice, use `docs/project/patterns.md`, not this file.

## Entries

| ID | Skill or agent | Rule for this project | Why | Owner request |
| --- | --- | --- | --- | --- |
| C01 | `ui-motion` | No animation. Use no transition and no motion. | The client does not want animation. | 2026-12-20: "No animation in this app." |
| C02 | `logging` | Write each log line in JSON. | The company log tool reads JSON. | 2026-12-20: "Use JSON logs." |
