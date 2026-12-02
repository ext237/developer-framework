# Requirement quality

**Goal:** each requirement tells a developer exactly what to build and tells a tester exactly what to check.

A requirement can follow every writing rule and still fail these checks. Check both.

## Form

Write each requirement in this form, when it fits:

> **[ID]** When `<condition>`, the `<actor or system>` must `<action>` `<object>` `<limit>`.

Example: **[ORD-07]** When an order ships, the system must email the customer within 5 minutes.

## Checks

| Check | A requirement passes when | Fails | Passes |
| --- | --- | --- | --- |
| **Singular** | It states one requirement. It has one "must". | "The system must save the order and email the customer." | Two requirements: one to save, one to email. |
| **Testable** | A test can show pass or fail with a measured value. | "The page must load fast." | "The page must load in 2 seconds or less on a 10 Mbps connection." |
| **Unambiguous** | Only one reading is possible. | "Admins and editors with approval can publish." | "Admins can publish. Editors can publish when an admin approved the post." |
| **Complete** | It names the actor, the trigger or condition, the action, and the limits. | "Send a reminder." | "When an invoice is 7 days overdue, the system must email a reminder to the billing contact." |
| **Consistent** | No other requirement contradicts it. | REQ-3 "keep data 30 days"; REQ-9 "delete data after 14 days". | One retention period, in one requirement. |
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
