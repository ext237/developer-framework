# Writing instructions for agents

**Goal:** an agent completes the task correctly without making a decision that belongs to the author.

An agent fills every gap with an assumption. An unstated goal, limit, or boundary becomes a guess.
Each guess can produce code that works today and fails later.

## Parts of an instruction

Give these parts in this order. Leave out a part only when it does not apply.

| Part | What it says | Example |
| --- | --- | --- |
| Goal | The result, and why it matters | "Add CSV export so office staff can send the tenant list to the landlord." |
| Scope | What is included and what is not | "Export tenants only. Do not change the import feature." |
| Inputs | Files, data, and decisions already made | "Use the columns in `docs/export-columns.md`." |
| Steps | Ordered actions, one per line | "1. Add the export button to the tenant screen." |
| Limits | Values, sizes, versions, permissions | "Only users with `manage_tenants` can export." |
| Done when | Observable results that prove completion | "The file opens in Excel with UTF-8 names intact." |
| Do not | Actions the agent must avoid | "Do not add a new dependency." |
| Ask when | Decisions the agent must not make alone | "Ask before you change a database column." |

## Rules

1. Write the goal as an outcome, not an activity. "Users can reset their password" is a goal. "Work on password reset" is not.
2. Give the reason for a rule when the reason is not obvious. The reason lets the agent apply the rule to cases you did not list.
3. Write "Done when" as checks that a test, a command, or a person can confirm.
4. List each forbidden action explicitly. An agent does not infer a prohibition from silence.
5. Give the decision rule, not only the example. Examples show one case; rules cover all cases.
6. Label each example as an example. An agent can copy an example as a requirement.
7. Name exact files, functions, and commands. Do not write "the config" when you mean `phpcs.xml.dist`.
8. State one rule in one place. Link to that place from other documents. Two copies drift apart.
9. Do not give two instructions that conflict. If a rule has an exception, write the exception next to the rule.

## Skills and reference files

1. Write the skill `description` as a trigger: what the skill covers, then "Use when …".
2. Keep `SKILL.md` to the rules that apply to every task in its scope.
3. Move detail to reference files. In `SKILL.md`, say when to read each one: "When the task involves X, read Y."
4. Write rules as numbered imperative sentences. Number them so a reviewer can cite "rule 4".
5. Use a table when the reader must choose between options.

## Task handoff template

```markdown
**Goal:** <outcome, and why it matters>
**Scope:** <included> / Not included: <excluded>
**Inputs:** <files, data, decisions>
**Steps:**
1. <action>
2. <action>
**Limits:** <values, permissions, versions>
**Done when:** <observable checks>
**Do not:** <forbidden actions>
**Ask when:** <decisions reserved for a person>
```
