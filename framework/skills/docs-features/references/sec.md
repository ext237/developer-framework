# Security document (SEC)

**Goal:** a tester proves that the feature refuses what it must refuse and protects what it must protect.

Copy [../assets/SEC-template.md](../assets/SEC-template.md) to start.
QA cases test that allowed actions work. SEC cases test that misuse fails.

## Rules

1. Give each case an ID: `**JAMES-001-S01**`. Put the ID at the start of the line.
2. Give each case a `**Covers:**` line with the requirement IDs it tests. Cover each `[security]` requirement.
3. Start the document with the threat summary: the protected data, the actors, and the trust boundaries.
4. Write each case as a misuse attempt and the expected refusal.
5. State the expected protection exactly: the status code, the message, and what must not change.
6. Test only systems and accounts you have permission to test. State the permitted scope in the document.
7. Use synthetic data and test accounts. Never use real credentials or customer data.
8. Record each weakness in **Findings**: the case, the impact, the fix, the defect link, and the status.
9. Use these finding statuses: Open, Fixed, or Accepted risk. An Accepted risk needs the owner's name and a reason.
10. Put the reproduction steps in the defect record, not in the SEC document. Do not put exploit details in public places.
11. List each area from the table below that you did not test in **Not tested**, with the reason.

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
