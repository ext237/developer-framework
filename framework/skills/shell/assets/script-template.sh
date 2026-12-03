#!/usr/bin/env bash
# Copies the files in one folder to a backup folder.
# Replace this description, the options, and run_backup with the script's own work.
# See the shell skill and the cli skill for the rules.
set -euo pipefail

readonly SCRIPT_NAME="${0##*/}"
# Global, because the EXIT trap runs after main returns, when main's local variables are gone.
tmp_dir=""

# Removes the temporary folder. Runs on each exit, also after an error or Ctrl+C.
cleanup() {
    if [[ -n "${tmp_dir}" ]]; then
        rm -rf -- "${tmp_dir}"
    fi
}

# Prints the help text.
usage() {
    cat <<USAGE
Usage: ${SCRIPT_NAME} [--dry-run] [--yes] --source DIR --target DIR

Copies the files in DIR to a backup folder.

Options:
    --source DIR   Folder to copy. Required.
    --target DIR   Backup folder. Required.
    --dry-run      Show what would be copied. Change nothing.
    --yes          Do not ask for confirmation.
    -h, --help     Show this help.

Example:
    ${SCRIPT_NAME} --source ./data --target ./backup --dry-run
USAGE
}

# Prints an error to standard error and exits with the given code.
fail() {
    printf '%s: %s\n' "${SCRIPT_NAME}" "$2" >&2
    exit "$1"
}

# Asks for confirmation when standard input is a terminal. Exits when the user declines.
confirm() {
    [[ -t 0 ]] || fail 2 "No terminal for confirmation. Use --yes."
    local answer
    read -r -p "$1 [y/N] " answer
    [[ "${answer}" == "y" || "${answer}" == "Y" ]] || fail 1 "Cancelled."
}

# Copies each file from the source to the target, or prints the plan in a dry run.
run_backup() {
    local source="$1" target="$2" dry_run="$3"
    local file
    while IFS= read -r -d '' file; do
        if [[ "${dry_run}" == "true" ]]; then
            printf 'Would copy: %s\n' "${file}"
        else
            cp -p -- "${file}" "${target}/"
        fi
    done < <(find "${source}" -maxdepth 1 -type f -print0)
}

# Parses the arguments, checks them, and runs the work.
main() {
    local source="" target="" dry_run="false" assume_yes="false"
    while [[ $# -gt 0 ]]; do
        case "$1" in
            --source) source="${2:-}"; shift 2 ;;
            --target) target="${2:-}"; shift 2 ;;
            --dry-run) dry_run="true"; shift ;;
            --yes) assume_yes="true"; shift ;;
            -h | --help) usage; exit 0 ;;
            *) usage >&2; fail 2 "Unknown option: $1" ;;
        esac
    done

    [[ -n "${source}" && -n "${target}" ]] || { usage >&2; fail 2 "--source and --target are required."; }
    [[ -d "${source}" ]] || fail 2 "Source folder not found: ${source}"

    # A private work folder. This example does not use it. Put partial output here, then move it.
    tmp_dir="$(mktemp -d)"
    trap cleanup EXIT

    if [[ "${dry_run}" == "false" ]]; then
        [[ "${assume_yes}" == "true" ]] || confirm "Copy the files in ${source} to ${target}?"
        mkdir -p -- "${target}"
    fi
    run_backup "${source}" "${target}" "${dry_run}"
}

main "$@"
