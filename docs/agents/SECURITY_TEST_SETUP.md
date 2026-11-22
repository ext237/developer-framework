# OWASP Security Test Setup and Failure Procedure

**Use when:** A required OWASP ZAP test cannot start, authenticate, reach its target, or complete.

Never substitute a proposed command for an executed scan.
A missing required scanner is a failed security gate until the test can run.

## 1. Check the approved test requirements

1. Identify the required test cases and authorized target URL.
2. Confirm that the target uses synthetic data in an isolated environment.
3. Confirm that active scans will not affect production or irreversible operations.
4. Check the approved scanner name, version, add-ons, and scan plan.
5. Check whether the scanner is installed and can run on this machine.
6. Check whether the target and scanner can communicate without unsafe network binding.
7. Record missing programs, blocked access, and observed error messages.

## 2. Request installation approval

1. Report the missing scanner to the human project manager.
2. Provide the official OWASP ZAP download and setup links below.
3. State the proposed version, installation method, and required dependencies.
4. Explain which security gate will remain blocked until setup works.
5. Obtain explicit approval before installing ZAP, Docker, or any new package.
6. Follow `docs/standards/DEPENDENCIES.md` for dependency security review.

Official installer: https://www.zaproxy.org/download/

Official setup guide: https://www.zaproxy.org/getting-started/

Official Automation Framework: https://www.zaproxy.org/docs/automate/automation-framework/

## 3. Prepare the approved local scanner

1. Install the approved ZAP release using its official installer or approved container image.
2. On macOS, use the official installer that includes the required Java runtime.
3. On Windows or Linux, install the supported Java runtime when the installer requires it.
4. Use a pinned container digest when the project approves a container-based scanner.
5. Restrict scanner API access to the local test operator.
6. Do not expose the scanner control API to untrusted networks.
7. Confirm the scanner starts and report its actual version.
8. Confirm that the scan plan loads without a configuration error.
9. Confirm that authenticated test accounts work before interpreting access findings.

A scanner running inside a container does not share the host machine's loopback address.
The scanner may not reach a host application bound to `127.0.0.1`.
Do not change the application bind address to `0.0.0.0` as a workaround.
Use an approved isolated topology, or run an approved native scanner against loopback.

## 4. Run controlled security tests

1. Verify that the application binds explicitly to `127.0.0.1` in local development.
2. Verify that the application rejects an unapproved Host header.
3. Run authenticated and unauthenticated API checks using synthetic actors.
4. Run passive ZAP analysis against the approved target.
5. Run active scans only when the target and endpoint list have explicit approval.
6. Record the actual routes scanned and any routes that ZAP did not reach.
7. Record scanner errors, warnings, exit codes, and report paths.
8. Run separate authorization, CORS, field manipulation, SQL injection, and rebinding tests.
9. Record the exact tested commit, test environment, and observed outcomes.

An approved plan can use ZAP's `-cmd -autorun` option.
Do not use a generic scan plan without confirmed application routes and test credentials.
The exit code alone does not prove that protected endpoints were tested.

## 5. Stop on failure

1. Set the required security gate to FAIL when ZAP cannot run or cannot reach required endpoints.
2. Keep failed setup output in the redacted QA evidence.
3. Create a blocking defect or environment Issue with clear reproduction steps.
4. Tell the human project manager which installation or access problem blocks the gate.
5. Correct the environment without changing approved application security defaults.
6. Run the affected checks again after the correction.
7. Permit acceptance only after the required tests produce verified passing evidence.

The approved project security policy can require additional tools or human penetration testing.
ZAP does not replace unit, integration, API authorization, or manual security tests.

**Official source:** https://www.zaproxy.org/docs/automate/automation-framework/
