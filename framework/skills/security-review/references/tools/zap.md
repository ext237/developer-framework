# ZAP setup and scans

**Goal:** scan the running site for common web weaknesses, with a scanner that can reach only the local test site.

ZAP is a free, open-source web security scanner. It runs here in Docker.
ZAP finds missing headers, cookie problems, injection signs, and information leaks.
ZAP cannot prove that authorization works. Use the authorization tests in [../testing.md](../testing.md) for that.

## Install

1. Install Docker Desktop and start it.
2. Get the ZAP image: `docker pull ghcr.io/zaproxy/zaproxy:stable`.
3. Check it: `docker image inspect ghcr.io/zaproxy/zaproxy:stable --format '{{.Id}}'`.
4. Make a `zap/` folder in the project for the reports and the rules file. Add `zap/*.html` and `zap/*.json` to `.gitignore`.

## Rules for each scan

1. Scan only the local test site, such as `http://localhost:8888` from wp-env.
2. Never scan a production site or a site you do not own, unless the owner approves it in writing.
3. Use test accounts and synthetic data only.
4. Inside Docker, `localhost` is the container. Use `host.docker.internal` to reach the site on your Mac.

## Baseline scan

The baseline scan only reads pages. It does not attack. Run it on each project with a web interface.

```sh
docker run --rm -v "$(pwd)/zap:/zap/wrk:rw" -t ghcr.io/zaproxy/zaproxy:stable \
    zap-baseline.py -t http://host.docker.internal:8888 -r baseline.html -c rules.tsv
```

| Exit | Meaning |
| --- | --- |
| 0 | No warnings or failures. |
| 1 | One or more failures. |
| 2 | One or more warnings, no failures. |
| 3 | Another error. The scan did not finish. |

## Rules file

The rules file sets each ZAP rule to FAIL, WARN, or IGNORE.

1. Make a first version: add `-g rules.tsv` to the baseline command. ZAP writes every rule as WARN.
2. Change the rules that must block a merge to FAIL.
3. Change a rule to IGNORE only with a reason in a comment line. Lines that start with `#` are comments.
4. Commit `zap/rules.tsv`.

## Full scan

The full scan sends attacks, such as injection text. It can change or delete data.

1. Run it only on a disposable local copy with a database you can reset.
2. Get approval from the project owner before the first full scan.
3. Use the same command, with `zap-full-scan.py` in place of `zap-baseline.py`.
4. Reset the site and the data after the scan.

## API scan

For a REST API with an OpenAPI file:

```sh
docker run --rm -v "$(pwd)/zap:/zap/wrk:rw" -t ghcr.io/zaproxy/zaproxy:stable \
    zap-api-scan.py -t /zap/wrk/openapi.json -f openapi -r api.html
```

## Logged-in pages

The baseline scan sees only public pages. To scan pages behind a login, use one of these:

1. The ZAP Automation Framework, with a plan file that logs in a test user. Run it with `zap.sh -cmd -autorun /zap/wrk/plan.yaml`.
2. Send the Playwright tests through ZAP as a proxy, so ZAP sees each logged-in request.

Check the report to confirm that ZAP reached the logged-in pages. A scan that never logged in proves nothing about them.

## Evidence

Record the ZAP version, the command, the exit code, the target, and the report file. Do not commit reports that contain secrets.
