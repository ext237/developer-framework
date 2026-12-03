# Installation and administration

**Goal:** a person with a clean machine follows the steps and gets a working project, with no help.

## Installation rules

1. List each requirement with its version: operating system, runtime, database, services, and tools.
2. Separate what the project needs to run from the tools needed only to develop or test it.
3. Write the steps in order. Use one command or one action per step.
4. Give the result of each step that a person can check: "The server starts on port 8080."
5. Give each setting and environment variable by name, with its purpose, its default, and a sample value.
6. Never give a real secret. Say where the secret comes from: "Get the API key from the team password manager."
7. Include the database setup, the build, the first start, and a check that the project works.
8. Give the steps to update and to remove the project when they are not obvious.
9. List the common failures, with the error text and the fix.
10. Copy commands from a real run. Record the operating system and the versions that you tested with.

## Test the steps

1. Test changed steps in a clean environment: a new container, a virtual machine, or a new user account.
2. Run the steps as written. Do not use knowledge that is not in the document.
3. Record the commit, the environment, the commands, and the result in the pull request.
4. If no step changed and the requirements did not change, the last test result is still valid.

## Administration guide

Add `docs/administration/README.md` when someone deploys or operates the project.

1. Configuration: each setting, who can change it, and the effect of a change.
2. Operations: deploy, monitor, update, and the health checks.
3. Recovery: back up, restore, and fix common problems. Test the restore before you document it.
4. Do not document a step that turns off a security control.
5. Link to the installation steps. Do not copy them.

## Sections

| Document | Headings |
| --- | --- |
| `INSTALL.md` | Requirements, Installation, Configuration, Verification, Troubleshooting |
| Administration guide | Configuration, Operations, Recovery |
