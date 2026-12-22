# Requirement quality

**Goal:** each requirement tells a developer exactly what to build and tells a tester exactly what to check.

A requirement can follow every writing rule and still fail these checks. Check both.

## Form

Write each requirement in one of these five forms. They come from EARS (Easy Approach to Requirements Syntax). The opening words tell the reader which form it is.

| Form | Use it for | Pattern |
| --- | --- | --- |
| Always | A rule that is always true | The `<system>` must `<response>`. |
| Event | A response to a trigger | When `<trigger>`, the `<system>` must `<response>`. |
| State | A rule that applies during a state | While `<state>`, the `<system>` must `<response>`. |
| Unwanted behavior | Errors, failures, and misuse | If `<condition>`, then the `<system>` must `<response>`. |
| Optional part | A rule for a part that a setting turns on | Where `<setting or part is on>`, the `<system>` must `<response>`. |

1. Use "If ..., then" only for unwanted behavior. Then each error case is easy to find.
2. For each "When" requirement that can fail, write its "If ..., then" partner. Do this only when the failure has a result that the user sees, or an effect on data. Leave a small failure to the developer.
3. You can join a state and a trigger in this order: "While `<state>`, when `<trigger>`, the `<system>` must `<response>`."
4. Use "must" or "must not". Do not use "shall".

Examples:

- **[ORD-07]** When an order ships, the system must email the customer within 5 minutes.
- **[ORD-08]** If the email server rejects the email, then the system must retry 3 times, 10 minutes apart.
- **[ORD-09]** While an order is on hold, the system must not ship it.

## Checks

| Check | A requirement passes when | Fails | Passes |
| --- | --- | --- | --- |
| **Singular** | It states one requirement. It has one "must". | "The system must save the order and email the customer." | Two requirements: one to save, one to email. |
| **Testable** | A test can show pass or fail with a measured value. | "The page must load fast." | "The page must load in 2 seconds or less on a 10 Mbps connection." |
| **Unambiguous** | Only one reading is possible. | "Admins and editors with approval can publish." | "Admins can publish. Editors can publish when an admin approved the post." |
| **Complete** | It names the actor, the trigger or condition, the action, and the limits. | "Send a reminder." | "When an invoice is 7 days overdue, the system must email a reminder to the billing contact." |
| **Consistent** | No other requirement contradicts it. | feature spec-3 "keep data 30 days"; feature spec-9 "delete data after 14 days". | One retention period, in one requirement. |
| **Mandatory word** | It uses "must" or "must not". Optional behavior uses "can". | "should", "may", "will try to" | "must" |
| **Identified** | It has a unique, stable ID. | No ID, or an ID reused after deletion. | A new ID for each new requirement. |
| **Bounded** | Each list is closed. | "such as PDF, CSV, etc." | "PDF and CSV only." |
| **Error behavior** | It states what happens when the action fails, if failure is possible. | "Upload the file." | "If the upload fails, keep the form data and show the error." |
| **Permission** | It states who can do the action, if access is limited. | "Users can delete records." | "Users can delete only records they created." |

## Words that signal a failed check

These words usually hide a missing value or a choice the author did not make:

- Speed and size: "fast", "quick", "large", "small", "minimal", "efficient".
- Quality: "user-friendly", "intuitive", "robust", "secure", "appropriate".
- Scope: "etc.", "and so on", "such as" (in an open list), "including but not limited to".
- Optional: "should", "may", "if possible", "as needed", "where applicable".
- Time: "promptly", "soon", "periodically", "in real time" without a number.

Report each as a **Meaning** finding with options, unless the document states the value somewhere else.
