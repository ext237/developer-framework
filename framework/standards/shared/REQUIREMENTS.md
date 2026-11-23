# Requirement Authority and Traceability

**Scope:** Development tasks that implement or change product behavior.

## Source authority

Before work, use `framework/standards/agents/dev/TASK_PREFLIGHT.md` to verify the assignment.
An implementation task above 60 estimated human minutes must be split and approved.
Feature requirements retain their complete behavior across linked implementation tasks.

1. Use the approved project specification as the source of product behavior.
2. Record the source path, revision, and requirement ID in each implementation Issue.
3. Identify the actor, required operation, inputs, and expected result.
4. Record denied operations and important failure conditions.
5. Record dependencies that must exist before the task can start.
6. Distinguish approved decisions from open or deferred decisions.
7. Stop affected work when a necessary decision is not approved.
8. Do not copy an agent's summary over the authoritative specification.

## Change control

1. Record an approved architecture decision before changing a public contract.
2. Update the requirement-to-test mapping when approved behavior changes.
3. Preserve the original source revision in the Issue history.
4. Confirm the effect on security, accessibility, migration, and performance.
5. Request a separate decision when a change alters a product guarantee.
6. Do not treat an example, an old test, or a UI mockup as a new requirement.

## Verification

1. Link each testable requirement to an automated test or human QA case.
2. Link each test to the exact commit and permanent QA case revision.
3. Check both expected success and forbidden behavior where applicable.
4. Use NOT VERIFIED when a required implementation or test does not exist.
5. Have independent code, QA, and security reviewers check implementation coverage before acceptance.

## Source location authority

1. Keep approved public API and storage paths stable until a change is authorized.
2. Treat an established file owner as part of the project contract.
3. Document approved changes to imports, namespaces, routes, or deployed paths.
4. Require human project manager approval for new structural exceptions.
5. Do not infer a new directory structure from an unrelated example.
