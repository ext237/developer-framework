# Synthetic Authorization Test Data

**Scope:** Tests of identity, object access, field permissions, and data separation.

## Prepare test records

1. Create disposable users with different explicit capabilities.
2. Create two independent data scopes when the product supports tenancy.
3. Record the effective permission of each synthetic actor.
4. Add unique, safe sentinel values to protected fields.
5. Keep real customer data and production credentials out of fixtures.
6. Reset sessions and records between independent tests.
7. Keep parallel test runs in separate databases or namespaces.

## Verify permitted and denied access

1. Check that an authorized actor can complete the approved action.
2. Check that an unauthorized actor cannot complete the same action.
3. Request another actor's record by its direct identifier.
4. Test private fields when the product supports field permissions.
5. Test permission revocation during an active session.
6. Test search, counts, reports, exports, caches, and background work when present.
7. Confirm that denied operations do not change protected state.
8. Confirm that errors and diagnostic records do not expose sentinel values.

## Run independent layers

- **Service:** Verify trusted identity and authorization before protected data is returned.
- **API:** Verify direct requests, denial codes, and lack of unauthorized side effects.
- **Browser:** Use separate authenticated contexts for different actors when a UI exists.

Record the QA case ID, fixture version, tested commit, observed result, and redacted evidence.
A scanner such as ZAP cannot replace specific authorization tests.

## Request tampering and local network fixtures

1. Submit an authorized record ID with an unauthorized field change.
2. Add a privileged field that the original HTML form did not include.
3. Remove a required field and submit duplicate field names.
4. Confirm that valid input still fails when the actor lacks permission.
5. Confirm that protected fields never appear in outgoing response data.
6. Use a foreign Host value that resolves to `127.0.0.1`.
7. Test allowed and denied CORS origins against a synthetic logged-in session.
8. Check that the local service listens only on `127.0.0.1`.
9. Test a protected internal endpoint without authentication.
10. Confirm that denied operations leave the database unchanged.
