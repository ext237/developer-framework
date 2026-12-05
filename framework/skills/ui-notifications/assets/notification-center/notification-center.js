// SPDX-FileCopyrightText: 2026 Joe Lippeatt
// SPDX-License-Identifier: MIT
// Source: https://github.com/ext237/developer-framework
// Keep these lines in each copy of this file.

/**
 * Opens and closes the notification panel, and keeps the bell's count and name correct.
 * The panel is a disclosure. Escape and a selection outside close it.
 * See references/notification-center.md.
 */

const center = document.querySelector(".notification-center");
const button = center?.querySelector(".notification-center__button");
const panel = center?.querySelector(".notification-center__panel");

/** Sets the count on the badge and in the button's name. Shows "99+" above 99. */
export function setCount(count) {
    if (!button) return;
    button.dataset.count = String(count);
    button.setAttribute("aria-label", count > 0 ? `Notifications, ${count} unread` : "Notifications");
    const badge = button.querySelector(".notification-center__badge");
    if (badge) badge.textContent = count > 99 ? "99+" : String(count);
}

/** Shows the empty state when the list has no items. */
function showEmptyState() {
    const empty = panel.querySelector(".notification-center__empty");
    const items = panel.querySelectorAll(".notification-center__item");
    if (empty) empty.hidden = items.length > 0;
}

/** Opens or closes the panel. Opening sets the badge count to 0, not the read state. */
function setOpen(open) {
    button.setAttribute("aria-expanded", String(open));
    panel.hidden = !open;
    if (open) {
        setCount(0);
        showEmptyState();
    }
}

/** Marks each item as read. Tell the server first, then change the page. */
async function markAllRead() {
    const response = await fetch("/notifications/read-all", { method: "POST" });
    if (!response.ok) return;
    panel.querySelectorAll(".notification-center__item--unread").forEach((item) => {
        item.classList.remove("notification-center__item--unread");
        item.querySelector(".visually-hidden")?.remove();
    });
    setCount(0);
}

if (button && panel) {

    // Open and close with the bell. Focus stays on the bell.
    button.addEventListener("click", () => setOpen(panel.hidden));

    // Escape closes the panel, and focus returns to the bell.
    center.addEventListener("keydown", (event) => {
        if (event.key !== "Escape" || panel.hidden) return;
        setOpen(false);
        button.focus();
    });

    // A selection outside the bell and the panel closes the panel.
    document.addEventListener("click", (event) => {
        if (!panel.hidden && !center.contains(event.target)) setOpen(false);
    });

    panel.querySelector(".notification-center__mark-read")?.addEventListener("click", markAllRead);
}
