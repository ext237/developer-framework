// SPDX-FileCopyrightText: 2026 Joe Lippeatt
// SPDX-License-Identifier: MIT
// Source: https://github.com/ext237/developer-framework
// Keep these lines in each copy of this file.

/**
 * Dismisses a notice box and moves focus to a named element outside it.
 * Each close button names its focus target in data-focus-return.
 * Load once per page. See references/notice.md.
 */

/** Hides the notice that contains the clicked close button, then moves focus. */
function dismissNotice(close) {
    const notice = close.closest(".notice");
    const next = document.getElementById(close.dataset.focusReturn ?? "");
    if (!notice || !next) return;
    notice.hidden = true;
    next.focus();
}

document.addEventListener("click", (event) => {
    if (!(event.target instanceof Element)) return;
    const close = event.target.closest(".notice__close");
    if (close instanceof HTMLElement) dismissNotice(close);
});
