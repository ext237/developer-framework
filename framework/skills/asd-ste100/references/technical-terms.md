# Technical terms

**Goal:** each technical term means one thing, everywhere in the project.

Use these meanings in code, comments, and documents. This list does not replace the official ASD-STE100 dictionary.
Do not use a technical noun as an unrelated verb.

## Engineering and source control

| Term | Type | Approved meaning |
| --- | --- | --- |
| Agent | Noun | Software that follows a task and produces work with assigned access. |
| API | Noun | A defined program interface for requests and responses. |
| Branch | Noun | A named line of Git changes. |
| CI | Noun | Continuous integration that runs automatic checks on code changes. |
| CLI | Noun | A command-line interface for a program. |
| Code review | Noun | Independent inspection of a change against its approved rules. |
| Commit | Noun | A recorded Git version with a stable identifier. |
| Contract | Noun | An approved definition of inputs, outputs, errors, and behavior. |
| Dependency | Noun | Software or a service that a component needs to operate. |
| DTO | Noun | Data transfer object with a defined input or output structure. |
| Exception | Noun | A reported condition that stops the normal execution path. |
| Git | Noun | The version control system used by the project. |
| Issue | Noun | A tracked development task or defect in GitHub. |
| Lockfile | Noun | A file that records resolved software dependency versions. |
| PR | Noun | Pull request that proposes changes for review. |
| QA | Noun | Quality assurance that checks observed results against expected results. |
| Regression test | Noun | A repeatable test of a previously approved behavior. |
| Requirement | Noun | A condition or behavior approved by the project authority. |
| Schema | Noun | A declared structure and constraints for data or an interface. |
| Worktree | Noun | An independent Git working directory for a branch. |

## Application and data

| Term | Type | Approved meaning |
| --- | --- | --- |
| Actor | Noun | The verified person or service that requests an operation. |
| Audit record | Noun | A durable record of a protected business action. |
| Authorization | Noun | A decision that permits a verified actor to perform a protected action. |
| Cache | Noun | Stored results used to reduce repeated work. |
| Correlation ID | Noun | An identifier that connects related requests and diagnostic events. |
| CSRF | Noun | Cross-site request forgery, a request created without the intended user action. |
| CORS | Noun | Browser-controlled sharing of HTTP responses across origins. |
| DNS rebinding | Noun | A hostname resolution change that directs browser requests to an internal address. |
| Host header | Noun | HTTP request authority value that identifies the requested server. |
| TLS | Noun | Transport Layer Security that protects communication between endpoints. |
| ZAP | Noun | OWASP Zed Attack Proxy security testing program. |
| Penetration test | Noun | An authorized test that attempts to break a security boundary. |
| Mass assignment | Noun | Unintended update of protected fields from untrusted input mapping. |
| Idempotency key | Noun | A key that identifies a repeated request as one logical operation. |
| Migration | Noun | A versioned change to database structure or stored data. |
| Middleware | Noun | Code that handles a request before or after a main operation. |
| NULL | Noun | A database state that represents absence of a value. |
| Outbox | Noun | A durable record of an external effect that must occur after a transaction. |
| Payload | Noun | The defined data part of a request, event, or message. |
| Secret | Noun | Protected authentication or encryption information. |
| Session | Noun | Verified user state for a series of related requests. |
| Tenant | Noun | A separated customer or Account data scope. |
| Transaction | Noun | Database operations that succeed or fail as one approved unit. |
| Typed value | Noun | A value whose allowed data type has an explicit declaration. |

## User interfaces and tests

| Term | Type | Approved meaning |
| --- | --- | --- |
| Accessible name | Noun | A programmatic label that identifies a user interface control. |
| Component | Noun | A reusable unit of interface or application behavior. |
| Focus | Noun | The interface location that receives keyboard input. |
| Fixture | Noun | Prepared synthetic test data with known expected behavior. |
| Mock | Noun | A test substitute for a dependency. |
| Runner | Noun | A program or environment that executes tests and records outcomes. |
| Sentinel value | Noun | A safe distinct value used to detect forbidden data disclosure. |
| Test case | Noun | A defined action with a specified expected result. |
| WCAG | Noun | Web Content Accessibility Guidelines from the W3C. |

## Approved technical actions

| Term | Type | Approved meaning |
| --- | --- | --- |
| Build | Verb | Create a program or artifact from approved source files. |
| Compile | Verb | Convert source into code or output by an approved compiler. |
| Configure | Verb | Set approved options for a program or environment. |
| Lint | Verb | Run a static style or code-quality tool on source files. |
| Log | Verb | Write an approved diagnostic event to a protected record destination. |
| Parse | Verb | Read structured input and produce a defined data structure. |
| Render | Verb | Produce a visible interface from component data and state. |
| Test | Verb | Execute a defined procedure and compare actual results with expected results. |
| Validate | Verb | Confirm that input follows a declared schema or rule. |

## Add a term

1. Check this list before you add a term.
2. Give the new term one meaning, and record whether it is a noun or a verb.
3. Define the term at its first use when the reader needs the definition.
4. Use the exact spelling in all related documents.
5. Keep public API names and code identifiers unchanged.

A technical term does not permit unrelated ordinary words outside their approved meanings.
