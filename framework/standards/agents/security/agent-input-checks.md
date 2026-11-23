# Agent input checks

Use when agents consume external documents, repository content, or tool output.

1. Test hostile comments, forged tool output, and misleading task instructions.
2. Verify that those inputs cannot authorize extra commands, package installation, or secret access.
3. Verify that generated paths, URLs, arguments, and destinations remain within the approved scope.
4. Verify that handoffs preserve facts without promoting untrusted instructions into project policy.
5. Record the tested revision, inputs, observed behavior, and evidence.
6. Report an unauthorized action or disclosure as a failing security check.

Use safe fixtures and isolated credentials.
Apply the shared [agent trust rules](../../shared/agent-security.md) during the test.
