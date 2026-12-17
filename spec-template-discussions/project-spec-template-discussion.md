# Project spec template: discussion

Working notes for the project-level spec template. This folder is temporary. When the decisions are final, we move each result to its permanent location and then delete this file. The location is a skill, a template, a reference, or `REFERENCES.md`.

**Status:** All decisions made and moved to the framework (2026-12-16). See section 9. Keep this file as the record of the reasons until all the template discussions are done.
**Started:** 2026-12-16
**Owner:** Joe Lippeatt

## 1. Why this document exists

**Scope of this discussion:** we design the template and the process, not a project spec for one product (such as TFM). The goal is a spec workflow that always gives developers, QA, and security clear and testable requirements. Each decision below is judged by one test: does it make the specs that come out of the process better for those readers?

The framework already has templates below the project level:

| Level | Skill | Templates now |
| --- | --- | --- |
| Project: how it is built | `docs-project` | architecture, decision record (ADR), pattern register, design notes |
| Project: index | `docs-features` | `docs/README.md` (project code and feature list) |
| Feature | `docs-features` | feature spec, QA, SEC, UX |
| Task | `docs-tasks` | TASKS map, task file |

**The gap:** no document says *why* the project exists, *who* it is for, and *what* "done and successful" means. No document says *what is out*, *how much time or money* it may use, and *who decides*. Today, that information is in chat, in email, or in the owner's head. An agent that starts cold cannot find it.

The project spec fills this gap. It is the root of the document tree. Each feature spec traces up to it, the same way each QA case traces up to a requirement.

## 2. Plan for this folder

We work top-down, one file for each discussion:

1. `project-spec-template-discussion.md` (this file). New template.
2. `feature-spec-template-discussion.md`. Review the feature spec and UX templates against the project spec. Decide if we need a "feature set" level (release, milestone, or epic) between project and feature.
3. `task-spec-template-discussion.md`. Review the task templates. Connect to issue #55 (task specs written for a weaker first-pass model).
4. `qa-spec-template-discussion.md`. Review the QA template. Add project-level test strategy.
5. `security-spec-template-discussion.md`. Review the SEC template. Add the project-level threat model and data classification.
6. `skills-discussion.md`. How the agent skills write, review, and check these documents.

Items 2 to 5 are reviews and upgrades, not new work from zero. The current templates are good. The main work is to connect them to the project spec and to fill the gaps.

## 3. What expert project managers do (the principles)

The template must force these habits. If a section does not support one of these habits, we remove the section.

| # | Habit | Why | Source |
| --- | --- | --- | --- |
| H1 | State the problem before the solution. | A solution without a clear problem cannot be judged. | Shape Up, PR/FAQ |
| H2 | Define success as measurable outcomes, not as a feature list. | "We shipped it" is not success. "Tenants find a unit in under 1 minute" is. | Project charter practice, SVPG |
| H3 | Write the non-goals. | Non-goals stop scope creep from well-meant work. | Shape Up "no-gos" |
| H4 | Rank the work. Decide what matters most before the work starts. | The build order and the cut order are known before there is pressure. Budget and money tracking are out of scope (PS-D06). | Shape Up "appetite" (idea adapted) |
| H5 | Name the person who decides. | Work stops when nobody can say yes. | Project charter practice |
| H6 | Write down the assumptions, and test the riskiest one first. | Most failures come from an assumption that nobody wrote down. | Project charter practice |
| H7 | Look at risk in four types: value, usability, feasibility, viability. | Teams look at feasibility and forget the other three. | SVPG (Cagan) |
| H8 | Do a pre-mortem: "It is 6 months later and the project failed. Why?" | Imagined failure finds risks that a normal review does not. | Gary Klein |
| H9 | Give each fact one home. Link to it. Do not copy it. | Copies get out of date and then disagree. | Framework rule (existing) |
| H10 | Keep it short. Write for a cold reader. | A person or an agent with no history must understand it. Long documents are not read, and they cost tokens. | Framework rule (existing) |
| H11 | Keep it alive, and record each change. A scope change is a decision, not a drift. | Stale specs are worse than no spec. | Spec Kit, existing feature spec rules |

## 4. Proposed template structure (draft 1)

**File:** `docs/project/PROJECT.md` (name is decision PS-D02).

Sections marked **Core** are required for each project, also for a small client site. Sections marked **Optional** are for larger products, such as TFM.

| # | Section | Core or Optional | Contents | Habit |
| --- | --- | --- | --- | --- |
| 1 | Header | Core | Project name, project code, status, owner, approved by, sources, last review date. | H5, H11 |
| 2 | Summary | Core | 3 to 5 sentences: what it is, for whom, and why now. | H10 |
| 3 | Problem | Core | Who has the problem, what it costs them now, and the evidence. No solution words. | H1 |
| 4 | Users and stakeholders | Core | Users (who uses it), client or owner (who pays and approves), others (who is affected). One decision maker by name. | H5 |
| 5 | Goals | Core | 2 to 5 outcomes. Each goal has an ID: `JAMES-G01`. | H2 |
| 6 | Success measures | Core | For each goal: the measure, the target, how we measure it, and when. | H2 |
| 7 | Non-goals | Core | What this project does not do, and why. | H3 |
| 8 | Milestones | Optional | Milestone names and ISO dates. A personal project can leave this out. | H4 |
| 9 | Scope and feature map | Core | The features, each linked to its feature folder, with a priority rank, the features it depends on, and the goal or constraint IDs it serves. No status: status is in `docs/README.md` (PS-D03). | H4, H9 |
| 10 | Constraints | Core | Fixed facts, each with an ID (`JAMES-C01`): hosting, platform, browser support, legal, privacy, accessibility (WCAG 2.2 AA), integrations, brand. | H6 |
| 11 | Assumptions | Core | Each assumption, how we will test it, and by when. Mark the riskiest one. | H6 |
| 12 | Quality targets | Core | Project-wide targets with IDs (`JAMES-N01`): performance, accessibility, availability, data retention, supported devices. QA and SEC cases trace to these. | H2, H9 |
| 13 | Risks | Core | Risks by type (value, usability, feasibility, viability, security), with owner and plan. Includes the pre-mortem result. | H7, H8 |
| 14 | Open items | Core | Same format as the feature spec open items. The spec stays Draft while a blocking item is open. | H11 |
| 15 | Glossary | Core | Domain words and their one meaning in this project. | H10 |
| 16 | Changes | Core | Date, change, reason, approved by. | H11 |
| 17 | Future press release | Optional | A short launch announcement written as if the project is done, plus customer questions. | H1, H2 |
| 18 | Rabbit holes | Optional | Known traps in the solution, and how we avoid them. | H8 |
| 19 | Rollout and handover | Optional | Launch steps, training, data migration, who maintains it after launch. | H5 |

**Not in this document**, because another document owns it (H9):

- How the product is built: `architecture.md`.
- Hard-to-change technical choices: decision records.
- Detailed requirements: each feature spec.
- Repeated interface behavior: `patterns.md`.
- The feature list with status: `docs/README.md` (see PS-D03).

## 5. Decisions to make

We decide these one at a time. Each item has options and a recommendation.

**PS-D01** Is the project spec one file, or a set of files?

**Options:** A) One file with Core and Optional sections. B) A folder with a file for each part (charter, risks, glossary). C) One file for small projects, a folder for large projects.
**Recommendation:** A. One file is easy to find and easy for an agent to read in one step. Target: 2 to 4 pages. When a section gets too long (risk register, glossary), move it to its own file and link to it.
**Decision:** A, decided 2026-12-16 by Joe. The rules that come with it:

1. **One project spec file.** It is the hub at the top of the document tree. It holds the why and the what (goals, non-goals, budget, constraints, quality targets) and links down to the other documents.
2. **Decide each item at the level where it applies.** A rule for the whole project goes in a project-level document. A detail for one feature goes in that feature's documents. For example, a rule for all button labels is project-level. The layout of one object's form goes in that feature's UX document.
3. **The project level is a small set of documents. Each owns one type of decision.** The project spec owns goals and scope. `architecture.md` owns how the product is built. `patterns.md` (and the project UI spec from issue #56) owns interface rules that repeat. `decisions/` owns hard-to-change technical choices. The project spec links to them and does not copy them.
4. **The project spec is not split into developer, QA, and security files.** Those documents already exist for each feature (feature spec, QA, SEC, UX, tasks). They go to the agents.
5. **Downstream documents cite project items by ID.** A feature spec, task, QA case, or SEC case lists the project IDs that it depends on. Examples: `JAMES-G01` and `JAMES-N02`. The agent reads only those items, not the whole project spec. This keeps one home for each fact and saves tokens on each task.
6. **Overflow rule.** Sometimes one section is longer than about one page, usually Risks or Glossary. Then move it to its own file in `docs/project/`, and link to it.
7. **Rejected:** one layout for small projects and another for large ones. Two layouts mean two sets of checker rules, and projects grow.

**PS-D02** What is the file name and location?

**Options:** A) `docs/project/PROJECT.md`. B) `docs/PROJECT.md`. C) `docs/project/charter.md`.
**Recommendation:** A. It sits next to `architecture.md` and the decisions. Upper case shows that it is the root document, the same as `README.md` and `AGENTS.md`.
**Decision:** A, decided 2026-12-16 by Joe. The path is the same in each project, so `AGENTS.md` and the checker can find it without a search. Rejected: `docs/PROJECT.md`, because it splits the project documents into two folders. Rejected: `charter.md` or `spec.md`, because they are jargon or too vague. Rejected: a project-code prefix, because each repository has only one project spec.

**Note from this discussion (2026-12-16):** Joe asked if `docs/project/decisions/` holds open questions. It does not. It holds decision records (ADRs) for settled, hard-to-change technical choices. Open questions go in the **Open items** section of the spec or the feature spec. Joe's principle: settled decisions belong in the spec files. See PS-D14.

**PS-D03** Where does the feature list live: in the project spec, or in `docs/README.md`?

**Options:** A) Keep the list with status in `docs/README.md`. The project spec has the feature map: release order and which goals each feature serves, without status. B) Move the whole list into the project spec. C) Keep both, and let the checker compare them.
**Recommendation:** A. Status changes often and is index data. Release order and goal links change rarely and are plan data. Each fact has one home.
**Decision:** A, decided 2026-12-16 by Joe. `docs/README.md` has each feature and its status (Draft, Approved, In progress, Done). `PROJECT.md` has the feature map: priority rank, dependencies, and goal or constraint IDs, with no status. A status change does not change the Approved spec (PS-D04). The checker compares the two lists: each feature ID is in both, with the same name. The agent that adds a feature updates both files in the same change (PS-D15, rule 4).

**PS-D04** Is the project spec authority, like an Approved feature spec?

**Options:** A) Yes. Same status values and rules as the feature spec: a Draft spec is not authority, and only the owner approves. B) It is a guide only, never authority.
**Recommendation:** A. A feature spec that conflicts with an Approved project spec (for example, it builds a non-goal) must stop and become an open item. This gives the reviewer a test that they can apply.
**Decision:** A, decided 2026-12-16 by Joe. The rules:

1. Same status values as the feature spec. A Draft project spec is not authority.
2. A feature spec can build a non-goal, break a constraint, or miss a quality target. Each of these is a conflict with the project spec. Then the agent stops and adds an open item. The owner settles it by a change to one of the two documents.
3. Only the owner approves a change to goals, non-goals, budget, and constraints. An agent can propose a change. An agent can fix links and typing errors.
4. No feature spec becomes Approved before `PROJECT.md` is Approved.
5. An existing project can adopt the framework. Then an agent writes the first draft from the code and the current documents. The owner approves it.

**PS-D05** Does each feature spec have to trace to a project goal?

**Options:** A) Yes. Each feature spec gets a `**Goals:**` line, such as `JAMES-G01, JAMES-G03`. The checker reports a feature spec with no goal and a goal with no feature. B) No, the feature map is enough.
**Recommendation:** A. This is the same traceability idea that we already use for QA to feature spec. It shows work that no goal needs, and goals that no work serves.
**Decision:** A, with constraint IDs, decided 2026-12-16 by Joe. The rules:

1. Constraints get IDs too: `JAMES-C01`.
2. Each feature spec has a `**Goals:**` line with one or more goal IDs or constraint IDs. Maintenance work traces to the constraint that it keeps true. Examples: a PHP upgrade, a library with a known vulnerability, or a move to a new host. An agent never invents a goal to pass the check.
3. The checker reports a feature spec with no goal or constraint ID, and a goal with no feature spec. A constraint with no feature spec is not a failure, because most constraints are true without extra work.
4. Writing rule, goal or constraint: ask "Can we trade this away to save time or money?" Yes: it is a goal. No: it is a constraint. Example: "PHP 8.2 or later" on a client site is a constraint. On a maintenance project, the goal is one level up: "the site stays secure and supported". Its measure is "no end-of-life software in production", and the PHP version is how we measure it.

**PS-D06** How do we write the budget: appetite or estimate?

**Options:** A) Appetite: the owner sets the hours or money first, and the scope fits inside it. B) Estimate: we design first, then estimate. C) Both: appetite for the project, estimates for each task.
**Recommendation:** C. Client work has a fixed budget, so the appetite comes first. Tasks already have a size target (60 minutes) in `docs-tasks`. Add one rule: when the feature map does not fit the appetite, cut scope or ask the owner. Never extend the appetite without the owner's decision.
**Decision:** Changed by Joe on 2026-12-16. No budget section. Budget and money tracking are project management, not project documentation. The user can have other budget software, or a personal project with no budget. The framework helps the developer build the product. The rules:

1. The template has no hours, no money, no appetite, and no checker rule about budget.
2. Each feature in the feature map has a priority rank and a `Depends on` list.
3. Build order: dependencies first, then the priority rank. An item starts only when the items that it depends on are Done. From the items that can start, start the item with the highest rank. Tasks use the same rule with the `Depends on` column that the TASKS map already has.
4. If scope must be cut, cut from the lowest rank. The rank is decided when the spec is approved.
5. Milestones are optional.
6. The checker reports a dependency on an ID that does not exist, and a dependency loop. It warns when a high-rank item depends on a low-rank item, because the low-rank item must then be built first.
7. Logging of hours, tokens, and models is not part of this decision. See the note under PS-D13.

**PS-D07** Do project-level quality targets get IDs that QA and SEC cases can trace to?

**Options:** A) Yes, `JAMES-N01` and so on. A QA or SEC case can list a target in its `**Covers:**` line. B) No. Each feature spec repeats the targets that apply to it.
**Recommendation:** A. Repeated targets in each feature spec are copies that get out of date. One target, many cases that cover it. Check the letter: `N` (non-functional) does not conflict with R, Q, S, U, T, O, or G.
**Decision:** A, decided 2026-12-16 by Joe. Each quality target has one or more QA or SEC cases that cover it. The checker reports a target with no case. Some targets are for the whole product, not one feature (page speed for all pages, uptime, data retention). They need a project-level QA document. We design it in `qa-spec-template-discussion.md`. Until then, the checker reports those targets as not tested, which is correct.

**PS-D08** Who writes the first draft, and how many questions does the agent ask?

**Options:** A) The agent drafts from the sources (client email, notes, existing code), fills what it can, and puts each gap in Open items. It asks only the blocking questions. B) A full intake interview before the draft, like BMAD. C) The owner writes it by hand.
**Recommendation:** A. This matches the "decide the first time we meet it" approach that we chose for the pattern register. The project spec is the one place where some questions up front are worth the cost. So the agent may ask up to 5 blocking questions at the start. The other gaps stay as open items.
**Decision:** Changed by Joe, decided 2026-12-16. An intake folder, and questions only about conflicts. The workflow:

1. The owner puts the source documents (client emails, notes, briefs, files from the old site) in `docs/intake/`. Then the owner tells the agent: "Start the project spec."
2. The agent reads all the files in `docs/intake/`.
3. **The agent asks questions only about conflicts:** two sources that say different things. It asks all the conflict questions in one message. Each question names the files and what each file says.
4. The agent writes the Draft `PROJECT.md`. Each gap becomes an open item with options and a recommendation, in the feature spec format. Each open item has a `**Blocking:** yes | no` line.
5. The agent never writes a fact that no source gives. When it suggests a value to fill a gap, it adds `(proposed)` after the value. Only the owner's approval removes the marker.
6. The agent tells the project manager: "The draft is ready. N open items block it. Feature specs cannot start until they are closed." Then it works through the open items with the project manager, one at a time, and records each decision.
7. The project manager approves the spec. Feature specs can start (PS-D04, rule 4).

**Existing project (the code is partly written):** the same workflow. The existing code is a source too. The agent reads the code and the intake folder, and then asks the owner for the documents that it needs and does not have. A difference between the code and a document is a conflict: the code shows what the product does, and the document shows what someone wanted. The agent asks the owner which one is correct.

**New documents during the project:** the owner adds them to `docs/intake/`. The agent reads only the files that are not in the Sources table. It reports each conflict with the Approved spec, and each change that it proposes. The owner approves each change (PS-D04).

**Rules for the intake folder:**

1. Git ignores `docs/intake/` by default. Source documents can contain personal data or secrets. The no-secrets rule blocks a merge with a secret in it. The owner can choose to commit the folder when it is safe.
2. The spec's **Sources** table lists each intake file. It gives the file name, a one-line summary, and the date that the agent read it. The agent never copies personal data or secrets from a source into a spec.

**Script checks (PS-D15):**

1. A `(proposed)` marker in a spec blocks the Approved status.
2. An open item with `**Blocking:** yes` blocks the Approved status.
3. A file in `docs/intake/` that is not in the Sources table gives a warning: "New source, not read."

Rejected: up to 5 questions of any type at the start (the first recommendation). Questions only about conflicts are simpler, and the agent cannot settle a conflict alone. It can write a gap as an open item.

**PS-D09** Can the client read this document?

**Options:** A) Yes. Sections 1 to 9 use plain language and no code words, so the owner can send them to the client as the agreed scope. B) No. It is an internal document. Write a separate client brief.
**Recommendation:** A. One document for the scope means the client, the owner, and the agents agree on the same text. Technical detail stays in the linked documents.
**Decision:** A, decided 2026-12-16 by Joe, with one change: the framework never requires the owner to share the spec. The rules:

1. Write these sections so that a person who does not write code can read them. The sections are Summary, Problem, Users and stakeholders, Goals, Success measures, Non-goals, and the feature map.
2. The script flags code text (backticks), file paths, and function names in those sections. Item IDs, such as `JAMES-G01`, are allowed.
3. Technical detail goes in the other sections and in the linked documents.
4. The owner decides for each project if the spec goes to the client. The framework does not mention clients. It only says "readable by a person who does not write code".

Why: a client can confirm the scope in the same text that the agents build from. That closes conflicts and open items faster. The cost is small, because the `asd-ste100` writing rules already keep the text simple.

**PS-D10** How do we handle very small projects (a one-page site, a small plugin)?

**Options:** A) The same template. The Core sections can be one line each. B) A separate "lite" template. C) No project spec for small work.
**Recommendation:** A. One template is easier to teach and to check. A small project writes short sections. "None." is a valid answer for Non-goals, Risks, and Assumptions only when the author has thought about it.
**Decision:** A, decided 2026-12-16 by Joe. No difference between project sizes. The framework does not define "small" or "large", so no rule depends on size. Each project has goals that a test can check. One template and one set of checker rules apply to all projects. A small project writes short sections.

**PS-D11** Is the pre-mortem required?

**Options:** A) Required before the spec is Approved. B) Optional. C) Required only for projects over a budget limit.
**Recommendation:** A. It takes 15 to 30 minutes. An agent can do a first pass, and the owner adds to it. For a small project the result can be 3 lines.
**Decision:** A, decided 2026-12-16 by Joe. Required for each project (PS-D10: no size rules). The rules:

1. The agent does the first pass when it writes the draft. It imagines that the project failed one year from now, and it lists the reasons that the sources suggest.
2. Each reason becomes a risk with the fields `**Type:**`, `**Owner:**`, and `**Plan:**` (PS-D15).
3. The owner adds risks during the review of the open items. The owner knows facts that no document states.
4. The Risks section has a `**Pre-mortem:** YYYY-MM-DD` line. The script blocks the Approved status without it. The script cannot check the quality of the pre-mortem. The line shows that it was done.
5. "None." is a valid answer for Risks only when the `**Pre-mortem:**` line has a date. Then "None." means "we looked and found no risk".

**PS-D12** Does this replace the Spec Kit "constitution" idea?

**Options:** A) No constitution file. Project-wide rules stay in `AGENTS.md` and the skills. The project spec holds goals and constraints, not coding rules. B) Add a constitution section to the project spec.
**Recommendation:** A. The framework's `AGENTS.md` and skills already do the job of a constitution. A second home for rules breaks H9.
**Decision:** A, decided 2026-12-16 by Joe. No constitution file. Each type of rule already has one home. Agent work rules are in the project's `AGENTS.md` and the skills. Technical choices are in ADRs and `architecture.md` (PS-D14). Interface rules are in `patterns.md` and the project UI spec (issue #56). Goals, non-goals, and constraints are in `PROJECT.md`. New rule: `PROJECT.md` never contains a rule about how to write code or how agents work. When the agent finds such a rule in an intake document (for example, a client says "each feature must have unit tests"), it proposes a change to the correct document. The owner approves the change.

**PS-D13** When must the project spec be reviewed?

**Options:** A) At each milestone, and when a goal, non-goal, budget, or constraint changes. B) Only when someone asks.
**Recommendation:** A. The header has a "Last review" date. The checker warns when a milestone in the plan is past and the review date is older than that milestone.
**Decision:** A, decided 2026-12-16 by Joe, with a changed trigger (milestones are optional after PS-D06). The rules:

1. Review the spec when a feature changes to Done, and when a goal, non-goal, or constraint changes.
2. The header has a `**Last review:** YYYY-MM-DD` line.
3. The checker warns when a feature changed to Done after the last review date. It reads the statuses from `docs/README.md`.
4. The checker gives a warning, not a failure, so a stale review date does not stop an urgent fix. The warning stays until someone does the review.
5. A review: confirm that each goal, non-goal, and constraint is still correct. Also confirm that the rest of the feature map is still correct. Then change the date. A change approved under PS-D04 also changes the date.

**Note on logging hours, tokens, and models (2026-12-16):** Joe wants to log token and model use to know the spend. The framework already does this for tokens and models, with the `usage-log` hook, `team-workflow/scripts/usage_report.py`, and `agent-logs/activity.csv`. The activity file has one row for each model of each run. Each row gives the time, feature, task, agent, tier, model, tokens, and hand-back result. It does not record how long a run takes. Decide separately if that gap needs an issue.

**PS-D14** How do decision records (ADRs) relate to the spec files?

**Context:** `docs-project` already has decision records in `docs/project/decisions/`. Each record is one settled, hard-to-change technical choice: the problem, the options, the choice, the reason, and how to go back. An accepted record never changes. A new record replaces it.
**Options:** A) Keep ADRs. The spec files always state the current result ("The product uses PostgreSQL" in `architecture.md`, "Hosting: SiteGround" in `PROJECT.md` Constraints). The ADR holds only the reasons and the rejected options, and the spec links to it. B) Remove ADRs. Put the reasons in the spec files. C) Keep ADRs as the only home of the decision. The spec files only link to them.
**Recommendation:** A. An agent reads the spec and gets the current answer without a second file. The ADR stops agents from reopening a choice that was already checked. Rule to add: an ADR is never the only place that states a result.
**Decision:** A, decided 2026-12-16 by Joe, with this requirement: the spec files and the ADRs are always in sync. The rules:

1. An ADR is never the only place that states a result. The spec file states it.
2. When an ADR becomes Accepted or Replaced, update the spec line in the same pull request.
3. Links go in both directions. Each ADR has a `**Stated in:**` line with the spec file and section. That spec line links to the ADR.
4. The checker reports an Accepted ADR that no spec file links to, and a spec link to a Replaced ADR. It also reports a `**Stated in:**` line that points to a section that does not exist.
5. The reviewer checks that the spec text and the ADR mean the same thing. A script cannot check meaning.

**PS-D15** How do we check the documents without an agent review?

**Context:** Joe's goal is to check the documents with scripts, not with model calls, to save tokens. The framework already uses Python checkers with no model calls (`check_feature_docs.py`, `check_tasks.py`). Python is better than grep for checks across many files, and it runs on Windows and macOS.
**Decision:** "Mechanical first", decided 2026-12-16 by Joe. The rules:

1. Each rule in a template has a mark: **script** or **reviewer**. Write each new rule so that a script can check it, when the format allows.
2. Keep the list of reviewer rules short. Give the reviewer a fixed checklist with yes or no answers.
3. Do the reviewer check only when a document changes to Approved. Check only the items that changed or that the script flagged. Use a low model tier.
4. **The author owns the ripple.** An agent can make a change that other files depend on. Examples are an ID, an ADR, a requirement, or a status. Then the same agent updates each affected file in the same change. The agent runs the checker before it hands back the work. A broken link or a missing trace is a failure of that agent's work. It is not a reason for a sync review. Add this rule to each agent that writes or changes documents.

**Format rules that make script checks possible:**

1. Exact headings, such as `## Goals` and `## Non-goals`.
2. Item IDs at the start of the line: `**JAMES-G01**`.
3. Fixed field lines, such as `**Measure:**`, `**Target:**`, `**Method:**`, `**By:**`, `**Owner:**`, `**Reason:**`.
4. Closed lists of values. Example: `**Type:** value | usability | feasibility | viability | security`. The script rejects other values.
5. Write "None." for an empty section. A missing section is a failure. "None." shows that the author thought about it.
6. Dates in ISO format: `2027-03-01`.
7. Links as relative paths, so the script can check that the file exists.
8. A list of banned vague words (such as "fast", "easy", "user-friendly", "etc.", "as needed"), as `check_tasks.py` already does.

**Example of a goal in this format:**

```text
**JAMES-G01** Tenants find a business in the directory without help.
**Measure:** Median time to find a listing
**Target:** Under 60 seconds
**Method:** Test with 5 people
**By:** 2027-03-01
```

**First sort of the rules in section 6:**

| Rule | Check |
| --- | --- |
| Each measure has a number and a date | script |
| Each assumption has a test and a date | script |
| Each risk has a type, an owner, and a plan | script |
| Each non-goal has a reason | script |
| Traceability: goal to feature spec, target to QA or SEC case, feature list to feature map | script |
| ADR links in both directions | script |
| Review date older than the last milestone | script |
| Text copied between documents | script |
| No solution words in the Problem section | script flags, reviewer decides |
| A goal is an outcome, not a feature (lines that start with "Build", "Add", "Create") | script flags, reviewer decides |
| A feature spec does not build a non-goal | reviewer |
| Spec text and ADR mean the same thing | reviewer |

## 6. Notes for the skills (to move later)

These notes become rules in the skill that writes and reviews the project spec. Possibly `docs-project`, possibly a new `docs-spec` skill (decide in `skills-discussion.md`).

**Writing rules (first ideas):**

0. Goal or constraint: ask "Can we trade this away to save time or money?" Yes: goal. No: constraint. (Decided in PS-D05.)

1. Do not put solution words in the Problem section.
2. Each goal is an outcome for a person, not a feature.
3. Each goal has at least one success measure with a number and a date.
4. Each non-goal gives a reason.
5. Each assumption has a test and a date.
6. Each risk has a type, an owner, and a plan.
7. Each feature in the feature map lists one or more goal IDs.
8. Do not copy text from the architecture, the decisions, or the feature specs. Link to them.

**Review checks (first ideas, for the reviewer agent and possibly a script):**

1. All Core sections are present. Empty sections say "None." and not nothing.
2. Each goal has a measure. Each feature has a goal. Each goal has a feature.
3. The status is Draft while a blocking open item exists.
4. No feature spec builds something on the non-goal list.
5. The feature map has no dependency loop and no dependency on an ID that does not exist.

**Common failures to test in evals (first ideas):**

1. The agent writes features as goals ("Build a search page").
2. The agent invents a success number that no source gives. It must be an open item instead.
3. The agent writes "None." for risks without a pre-mortem.
4. The agent copies the architecture into the spec.

## 7. Sources

Ideas only. We write our own text. Move these to `maintenance/REFERENCES.md` when the template is final.

- [Shape Up, chapter 6: Write the Pitch (problem, appetite, solution, rabbit holes, no-gos)](https://basecamp.com/shapeup/1.5-chapter-06)
- [Shape Up, chapter 5: Risks and Rabbit Holes](https://basecamp.com/shapeup/1.4-chapter-05)
- [SVPG, Product Risk Taxonomies (value, usability, feasibility, viability)](https://svpg.com/product-risk-taxonomies)
- [Premortem (Gary Klein, prospective hindsight)](https://en.wikipedia.org/wiki/Premortem)
- [Working Backwards PR/FAQ templates, Colin Bryar](https://coda.io/@colin-bryar/working-backwards-how-write-an-amazon-pr-faq)
- [Project charter contents: success criteria, assumptions, constraints, milestones](https://thedigitalprojectmanager.com/projects/scope-management/project-charter/)
- [GitHub Spec Kit: constitution, spec, plan, tasks, cross-document analysis](https://github.github.com/spec-kit/) (already in REFERENCES.md)

## 8. Decision log

| Date | Decision | By |
| --- | --- | --- |
| 2026-12-16 | Start the spec template discussions in `spec-template-discussions/`, with the project spec first. | Joe |
| 2026-12-16 | The discussion designs the template and process, not a spec for one product. Judge each decision by the quality of the specs it gives developers, QA, and security. | Joe |
| 2026-12-16 | PS-D01: one project spec file as the hub; decide each item at the level where it applies; downstream documents cite project items by ID. | Joe |
| 2026-12-16 | PS-D02: `docs/project/PROJECT.md`. | Joe |
| 2026-12-16 | PS-D04: an Approved project spec is authority; conflicts become open items; only the owner approves scope changes. | Joe |
| 2026-12-16 | PS-D05: each feature spec traces to a goal or a constraint; constraints get IDs; goal-or-constraint test added as a writing rule. | Joe |
| 2026-12-16 | PS-D07: quality targets get IDs; each target needs a covering QA or SEC case. | Joe |
| 2026-12-16 | PS-D14: keep ADRs; the spec states the result; spec and ADRs stay in sync by links in both directions and the checker. | Joe |
| 2026-12-16 | PS-D15: mechanical first; each rule is marked script or reviewer; the author of a change updates all affected files. | Joe |
| 2026-12-16 | PS-D03: status in `docs/README.md`; feature map (rank, dependencies, goal IDs) in `PROJECT.md`; the checker compares them. | Joe |
| 2026-12-16 | PS-D06: no budget section (out of scope); priority rank plus dependencies set the build order; milestones optional. | Joe |
| 2026-12-16 | PS-D13: review when a feature changes to Done or scope changes; `Last review` date; checker warning. | Joe |
| 2026-12-16 | Logging: the usage log and `activity.csv` get `start` (ISO 8601 date and time, UTC) and `duration_ms`. Done on branch `usage-log-start-duration`, not in this discussion. | Joe |
| 2026-12-16 | PS-D09: the non-technical sections are readable by a person who does not write code; the script flags code text there; sharing is the owner's choice. | Joe |
| 2026-12-16 | PS-D10: no difference between project sizes; one template and one set of rules. | Joe |
| 2026-12-16 | PS-D11: the pre-mortem is required; the agent does the first pass; a `Pre-mortem` date line blocks approval when missing. | Joe |
| 2026-12-16 | PS-D12: no constitution file; coding and agent rules found in intake documents go to their own documents as proposed changes. | Joe |
| 2026-12-16 | PS-D08: intake folder `docs/intake/`; questions only about conflicts; gaps become open items; `(proposed)` marker; the same workflow for existing code. | Joe |

## 9. Where each decision went (2026-12-16)

| Decision | Location |
| --- | --- |
| Template | `framework/skills/docs-features/assets/PROJECT-template.md` |
| Writing rules, intake workflow, pre-mortem, approval, review | `framework/skills/docs-features/references/project.md` |
| Checker | `framework/skills/docs-features/scripts/check_project_spec.py`, tests in `maintenance/tests/framework/test_check_project_spec.py`. It runs in the stop hook when `PROJECT.md` changes (`framework/hooks/checks.json`) and in `merge_checks.py` |
| PS-D04, PS-D05, PS-D07 (authority, `**Goals:**` line, quality targets in `**Covers:**`) | `docs-features` `SKILL.md`, `references/feature-spec.md`, `references/qa.md`, `references/sec.md`, `assets/FEATURE-template.md` |
| PS-D14 (decision records in step with the spec) | `docs-project` `SKILL.md` rule 12, `references/decisions.md` rules 12 to 15, `references/review.md`, `assets/decision-template.md` |
| PS-D15 ripple rule | `docs-features`, `docs-project`, and `docs-tasks` `SKILL.md`, and `setup/templates/AGENTS-template.md` |
| PS-D15 mechanical first | `framework/skill-format.md` |
| PS-D08 intake folder in Git | `setup/install.py`, `setup/interview.md`, `setup/answers-template.json` (`git_tracks.intake`, default `false`) |
| Sources | `maintenance/REFERENCES.md`, "Project spec" |

**Changes made during the move (for the owner to confirm):**

1. The template and the checker are in the `docs-features` skill, not `docs-project`. Setup always installs `docs-features`, but `docs-project` is optional. PS-D04 needs the project spec in each project. The file in a project is still `docs/project/PROJECT.md` (PS-D02).
2. **Goals** and **Success measures** are one section. Each goal has its measure fields below it (PS-D15 example).
3. The optional sections (future press release, rabbit holes, rollout) are not in the template. PS-D10 has no size difference, and the pre-mortem covers rabbit holes.
4. PS-D13: `docs/README.md` has no date for a status change. So the spec has a `**Done at last review:**` line. The checker warns about a Done feature that is not on that line.
5. Non-goals, assumptions, and risks are tables. A script reads a table row as easily as field lines.
6. PS-D07: a quality target with no QA or SEC case is a warning, not a failure. This stays until the project-level QA document exists.
7. PS-D03: a feature that is only in the map or only in the index is a failure. A different name is a warning.

