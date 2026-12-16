#!/bin/sh
# Git pre-push hook (definition-of-done hook): run the merge checks before each push.
# A failed check or a missing tool stops the push. The last lines of the output give the summary.
# To push without the checks: git push --no-verify. Say why in the pull request.

# Where this project keeps the merge checks script. Setup sets this path.
CHECKS=".agents/skills/definition-of-done/scripts/merge_checks.py"

# A missing Python or script stops the push. A check that did not run is not a pass.
if ! command -v python3 >/dev/null 2>&1; then
    echo "PRE-PUSH BLOCKED: MISSING DEPENDENCY python3. Install Python 3.10 or later, then push again." >&2
    exit 1
fi
if [ ! -f "$CHECKS" ]; then
    echo "PRE-PUSH BLOCKED: $CHECKS is missing. Run the framework setup again, then push again." >&2
    exit 1
fi

# Git sends the pushed refs on standard input. The script reads them.
exec python3 -I "$CHECKS" --pre-push
