#!/bin/sh
# Git pre-commit hook: warn when staged code changes have no matching document changes.
# Copy to .git/hooks/pre-commit and make it executable. Setup does this with the owner's approval.
# It does not block a commit. Set REPO_DOCS_STRICT=1 to block when the check finds a problem.

# Where this project keeps the checker, and the documents it needs. Setup sets both.
CHECKER=".agents/skills/docs-repository/scripts/check_repo_docs.py"
EXPECT=""

# Skip with a note when Python or the checker is missing. A missing tool is not a pass.
if ! command -v python3 >/dev/null 2>&1 || [ ! -f "$CHECKER" ]; then
    echo "docs-repository hook: python3 or the checker is missing. Documents not checked." >&2
    exit 0
fi

# Check the documents against the staged files.
if [ -n "$EXPECT" ]; then
    python3 -I "$CHECKER" . --staged --strict --expect "$EXPECT"
else
    python3 -I "$CHECKER" . --staged --strict
fi
status=$?

# Block the commit only in strict mode. Otherwise the output is a reminder.
if [ "$status" -ne 0 ]; then
    if [ "${REPO_DOCS_STRICT:-0}" = "1" ]; then
        echo "docs-repository hook: update the documents, or commit with --no-verify and say why in the pull request." >&2
        exit 1
    fi
    echo "docs-repository hook: check the documents above before you push." >&2
fi
exit 0
