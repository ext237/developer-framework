# Client notices

**Goal:** the client hears about a problem from you first, knows what you know, and knows when they will hear from you again.

Send notices for Critical and High incidents that a client can see. A Normal incident needs a notice only when the client asked about it.

## The usual sequence

Status pages and service providers use these stages. Send one notice for each stage that the incident reaches.

| Notice | When | Template |
| --- | --- | --- |
| First notice | Within 1 hour after you confirm that the client is affected | [assets/client-notice-first-template.md](../assets/client-notice-first-template.md) |
| Update | At the time that the last notice gave, also when there is no news | [assets/client-notice-update-template.md](../assets/client-notice-update-template.md) |
| Resolution | After the fix is checked | [assets/client-notice-resolved-template.md](../assets/client-notice-resolved-template.md) |
| Incident report | With the resolution notice, for a Critical incident | A client copy of the incident record, with the internal details removed |

The project or the client contract can set other times. Use those times.

## Rules

1. An agent writes the draft. A person reviews it and sends it. An agent never sends a client notice.
2. Write for a person who is not technical. Explain each technical term in a few words the first time.
3. Say only what you confirmed. Write "we think" or "we do not know yet" for the rest.
4. Each notice before the resolution gives the time of the next update. Send the update at that time.
5. Tell the client what they must do, if anything. Put it near the top.
6. Do not blame a person. You can name a vendor when the vendor published the problem. Link to the vendor's notice.
7. Do not give details that help an attacker: file paths, passwords, keys, or the steps of the attack.
8. Do not say "all clear" or "no data was taken" until a check confirms it. Name the check.
9. When personal data can be affected, tell the client at once. The client can have a legal duty to report a data breach within a fixed time. Do not give legal advice. Tell the client to ask their legal advisor.
10. Record each notice in the History table of the incident record: the time, the sender, and the stage.

## Resolution notice contents

A good resolution notice answers these questions, in this order:

1. Is the problem fixed? What is the state now?
2. What happened, and why?
3. What did you do?
4. What did you check, and what did you find?
5. What will you do to stop it from happening again?
6. What must the client do, if anything?
