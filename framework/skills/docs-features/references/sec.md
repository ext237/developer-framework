# Security document (SEC)

**Goal:** a tester proves that the feature refuses what it must refuse and protects what it must protect.

Copy [../assets/SEC-template.md](../assets/SEC-template.md) to start.
QA tests what each user sees and can do in the interface. SEC tests authorization at the protected operation. A missing or disabled control is not evidence that the app enforces permission.

## Rules

1. Give each case an ID: `**JAMES-001-S01**`. Put the ID at the start of the line.
2. Give each case a `**Covers:**` line with the requirement IDs it tests. Cover each `[security]` requirement. Add the quality target IDs from `PROJECT.md`, such as `JAMES-N02`, when the case tests one.
3. Start with the threat summary. Link the project summary when it exists. State the feature's data, actors, or trust boundaries that differ from the shared facts.
    Never add an attacker that the project summary puts out of scope. To add one, ask the owner to change the project summary.
4. Write each case as a misuse attempt and the expected refusal. For a permission case, call the protected operation with a denied test account. Check the refusal and that no protected output or change occurs. Use the security requirement ID in **Covers**.
5. State the expected protection exactly: the status code, the message, and what must not change.
6. Test only systems and accounts you have permission to test. State the permitted scope or link the approved project scope. State any narrower limits.
7. Use synthetic data and test accounts. Never use real credentials or customer data.
8. Record each weakness in **Findings**: the case, the impact, the fix, the defect link, and the status.
9. Use these finding statuses: Open, Fixed, or Accepted risk. An Accepted risk needs the owner's name and a reason.
    The validation statuses of the `security-review` skill's `references/validation.md` stay in the run's `security-findings.md`. A Confirmed, Unconfirmed, Disputed, or Rejection recommended finding is Open here. Do not list a Rejected finding here: it is not a weakness.
    Accepted risk is for a real weakness that the owner does not fix now. Rejected is for a finding that is false.
10. Put the reproduction steps in the defect record, not in the SEC document. Do not put exploit details in public places.
11. List each area from the table below that you did not test in **Not tested**, with the reason.
12. Give each case a `**Source:**` line. Write `feature spec` for a case that you wrote before the code.

## Results

Keep the **Results** table empty until the first run. Record each run of each case as a new row.

## Cases from the code

Cases from the feature spec find missing protection. Cases from the code find the entry points that the feature spec does not name.

1. At merge, after the merge review stage, read the diff at the final commit.
2. List each new or changed entry point. Entry points: routes, form fields, API parameters, file uploads, and command-line arguments.
    Webhooks and calls to external services are entry points too.
3. Add a case for each entry point that no case covers. Use the "Cases to consider" table.
4. Write `**Source:** Code at commit <commit>` in each new case. In **Covers**, write the requirement that the entry point serves.
5. Keep each feature spec case. Do not change a feature spec case to match the code. When the code and a feature spec case do not agree, report a finding.
6. When an entry point serves no requirement, report a Decision finding. Do not write a case for it.

## Cases to consider

Write a case for each one that applies to the feature:

| Area | Example case |
| --- | --- |
| Authorization | A user opens another user's record by changing the ID in the URL. |
| Authentication | A logged-out visitor calls the endpoint directly. |
| Request forgery | A form submits without a valid CSRF token or nonce. |
| Input | A field gets script text, SQL text, a very long value, or the wrong type. |
| Files | An upload has the wrong type, a double extension, or a very large size. |
| Data exposure | A response or a log contains fields the user must not see. |
| Rate limits | A login or a form gets many attempts in a short time. |
| Secrets | A secret appears in the page source, a response, or a log. |
