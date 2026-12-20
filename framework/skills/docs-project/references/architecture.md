# Architecture document

**Goal:** a reader learns the parts of the system, what each part does, and which parts can use which, in 10 minutes.

## Rules

1. Keep one file: `docs/project/architecture.md`. Link to it from the README and from `CONTRIBUTING.md`.
2. Start with a short overview: what the product does, and its main parts.
3. Give each component an ID, its paths, its job, and its public interface.
4. List the allowed dependencies between components. Anything not on the list is not allowed.
5. Say how each dependency is used: an import, a call, a shared database table, or a message.
6. List the external services and the storage, with the component that uses each one.
7. Mark the security boundaries: where untrusted input enters, and where the code checks permissions.
8. Use a diagram when the text is not enough. Keep the diagram as text, such as Mermaid, so that a diff shows each change.
9. Describe the system as it is now. Put plans in a decision record, not in this document.
10. Link each structure choice to its decision record.

## Allowed dependencies

The `code-design` skill makes developers and reviewers follow this list.

1. Write each rule as a source, a target, and the relationship: "`orders` calls `payments` through `PaymentService`."
2. Name the dependencies that are not allowed when a developer can easily add them: "`ui` does not query the database."
3. When the language has a tool that checks imports, the project can add it. Ask the owner before you install it.
4. A component cannot change the list to allow its own new dependency. A person accepts the change in a decision record.

## Sections

| Headings |
| --- |
| Overview, Components, Allowed dependencies, Services and storage, Security boundaries, Decisions |

## Code conventions

Record shared code conventions in `architecture.md` before task planning. Include naming, serialization, error types, concurrency, and storage rules that apply to the project. Record hard-to-change choices in an ADR. Keep feature-specific choices in the feature design. Tasks cite the exact section as their source.
