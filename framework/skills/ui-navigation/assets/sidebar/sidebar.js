// SPDX-FileCopyrightText: 2026 Joe Lippeatt
// SPDX-License-Identifier: MIT
// Source: https://github.com/ext237/developer-framework
// Keep these lines in each copy of this file.

/**
 * Sidebar navigation: the collapse button and the group buttons.
 * Load once per page. See references/sidebar.md and references/nested-menu.md.
 */

const NARROW = matchMedia("(width < 48rem)");

/** Opens or closes one group. Moves focus out of a group before it closes. */
function setGroup(button, open) {
    const region = document.getElementById(button.getAttribute("aria-controls") ?? "");
    if (!region) return;
    if (!open && region.contains(document.activeElement)) button.focus();
    button.setAttribute("aria-expanded", String(open));
    region.dataset.expanded = String(open);
    region.inert = !open;
}

/** Opens or collapses the sidebar. Moves focus out of a group before groups hide. */
function setSidebar(sidebar, open) {
    const toggle = sidebar.querySelector(".sidebar__toggle");
    const focusInGroup = document.activeElement?.closest(".sidebar__region");
    if (!open && toggle instanceof HTMLElement && focusInGroup) toggle.focus();
    sidebar.dataset.expanded = String(open);
    toggle?.setAttribute("aria-expanded", String(open));
}

/** Handles a click on the toggle button or on a group button. */
function handleClick(event) {
    if (!(event.target instanceof Element)) return;
    const sidebar = event.target.closest(".sidebar");
    if (!(sidebar instanceof HTMLElement)) return;
    const isOpen = sidebar.dataset.expanded === "true";
    if (event.target.closest(".sidebar__toggle")) {
        setSidebar(sidebar, !isOpen);
        return;
    }
    const disclosure = event.target.closest(".sidebar__disclosure");
    if (!disclosure) return;
    if (!isOpen) setSidebar(sidebar, true);
    const groupOpen = disclosure.getAttribute("aria-expanded") === "true";
    setGroup(disclosure, isOpen ? !groupOpen : true);
}

/** Opens the groups that hold the current page. Collapses the sidebar on narrow screens. */
function initSidebar(sidebar) {
    if (NARROW.matches) setSidebar(sidebar, false);
    const current = sidebar.querySelector('[aria-current="page"]');
    let region = current?.closest(".sidebar__region");
    while (region) {
        const button = sidebar.querySelector(`[aria-controls="${region.id}"]`);
        if (button) setGroup(button, true);
        region = region.parentElement?.closest(".sidebar__region");
    }
}

document.addEventListener("click", handleClick);
for (const sidebar of document.querySelectorAll(".sidebar")) initSidebar(sidebar);
