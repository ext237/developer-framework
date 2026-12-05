// SPDX-FileCopyrightText: 2026 Joe Lippeatt
// SPDX-License-Identifier: MIT
// Source: https://github.com/ext237/developer-framework
// Keep these lines in each copy of this file.

/**
 * Tabs: arrow keys, Home, and End move between tabs and show the tab's panel.
 * Load once per page. See references/tabs.md.
 */

/** Selects one tab, shows its panel, and hides the others. */
function selectTab(tab, moveFocus) {
    const list = tab.closest('[role="tablist"]');
    if (!list) return;
    for (const other of list.querySelectorAll('[role="tab"]')) {
        const selected = other === tab;
        other.setAttribute("aria-selected", String(selected));
        other.tabIndex = selected ? 0 : -1;
        const panel = document.getElementById(other.getAttribute("aria-controls") ?? "");
        if (panel) panel.hidden = !selected;
    }
    if (moveFocus) tab.focus();
    tab.scrollIntoView({ block: "nearest", inline: "nearest" });
}

/** Returns the tab that a key moves to, or null for other keys. */
function targetTab(tab, key) {
    const tabs = [...(tab.closest('[role="tablist"]')?.querySelectorAll('[role="tab"]') ?? [])];
    const index = tabs.indexOf(tab);
    const rtl = getComputedStyle(tab).direction === "rtl";
    const next = rtl ? "ArrowLeft" : "ArrowRight";
    const previous = rtl ? "ArrowRight" : "ArrowLeft";
    if (key === next) return tabs[(index + 1) % tabs.length];
    if (key === previous) return tabs[(index - 1 + tabs.length) % tabs.length];
    if (key === "Home") return tabs[0];
    if (key === "End") return tabs[tabs.length - 1];
    return null;
}

document.addEventListener("click", (event) => {
    if (!(event.target instanceof Element)) return;
    const tab = event.target.closest('[role="tab"]');
    if (tab instanceof HTMLElement) selectTab(tab, false);
});

document.addEventListener("keydown", (event) => {
    if (!(event.target instanceof HTMLElement) || event.target.getAttribute("role") !== "tab") return;
    const target = targetTab(event.target, event.key);
    if (!(target instanceof HTMLElement)) return;
    event.preventDefault();
    selectTab(target, true);
});
