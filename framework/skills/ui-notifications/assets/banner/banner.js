// SPDX-FileCopyrightText: 2026 Joe Lippeatt
// SPDX-License-Identifier: MIT
// Source: https://github.com/ext237/developer-framework
// Keep these lines in each copy of this file.

/**
 * Closes an info banner and remembers the choice for that message in this browser.
 * When the project has user accounts, also save the choice on the server.
 * See references/banner.md.
 */

const KEY = "closed-banners";

/** Returns the IDs of the banners that the user closed. */
function closedBanners() {
    try {
        return JSON.parse(localStorage.getItem(KEY) ?? "[]");
    } catch {
        return [];
    }
}

// Hide each banner that the user closed before.
const closed = closedBanners();
document.querySelectorAll(".banner[data-banner-id]").forEach((banner) => {
    if (closed.includes(banner.dataset.bannerId)) banner.hidden = true;
});

// Close a banner, and remember its ID. Focus moves to the main content.
document.addEventListener("click", (event) => {
    if (!(event.target instanceof Element)) return;
    const banner = event.target.closest(".banner__close")?.closest(".banner");
    if (!banner) return;
    banner.hidden = true;
    if (banner.dataset.bannerId) {
        localStorage.setItem(KEY, JSON.stringify([...closedBanners(), banner.dataset.bannerId]));
    }
    document.querySelector("main")?.focus();
});
