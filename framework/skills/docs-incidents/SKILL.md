---
name: docs-incidents
description: Intake, triage, and closing of production incidents - user-reported failures, outages, and suspected security or data problems in a live system. Use when a user or a monitor reports that something is wrong in production, when you write or update an incident record, when you hand an incident to a developer, QA, or security, or when you write a notice to a client about an incident.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Incidents

**Goal:** collect the facts of a production problem once, keep users and data safe, and hand a clear record to the people who fix it.

An incident is a problem in a live system. A defect is an error in the code. One incident can lead to zero, one, or more defects.

## Always apply

Write each incident record and client notice with the `asd-ste100` skill. Load it before you write.

1. Do not change production data, configuration, or code during an incident. An operational owner must approve each production action.
2. Do not ask for a password, a live token, real personal data, or a copy of the production database.
3. Do not run tests or attacks against production to reproduce a problem. Reproduce it in an isolated environment with sample data.
4. When a security or data problem is possible, stop the investigation. Tell the owner at once. The owner starts the security response.
5. Separate the facts from the guesses. Write "Unknown" when a fact is not known.
6. Use evidence that you already have, such as logs and error IDs, before you ask the reporter more questions.
7. Remove personal data and secrets from each record in the repository. Keep the full evidence in the restricted location that the owner chose.
8. An incident is closed when the cause is fixed and the fix is checked. A symptom that stops is not a fix.

## Records

Put each incident record in `docs/incidents/`. Name it with the project code, `INC`, a 3-digit number, and a short description:

```text
docs/incidents/JAMES-INC-004-export-timeout.md
```

1. The project code is the one in `docs/README.md`. The `docs-features` skill defines it.
2. Never reuse an incident number.
3. Use [assets/incident-template.md](assets/incident-template.md).
4. Link each confirmed defect, and each feature ID that it affects.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| A new report: the questions to ask, the record | [references/intake.md](references/intake.md) |
| Urgency, handoff, fixing, and closing | [references/resolution.md](references/resolution.md) |
| Emails to a client: first notice, updates, resolution | [references/client-notices.md](references/client-notices.md) |
