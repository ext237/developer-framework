// SPDX-FileCopyrightText: 2026 Joe Lippeatt
// SPDX-License-Identifier: MIT
// Source: https://github.com/ext237/developer-framework
// Keep these lines in each copy of this file.

/**
 * Theme switch: System, Light, and Dark. System follows the computer's setting.
 * Sends a "themechange" event on document when the shown theme changes. Code that draws
 * with JavaScript, such as a canvas chart, listens for it and redraws.
 * Load once per page. See references/theme-switch.md.
 */

const THEME_KEY = "theme";
const systemDark = matchMedia("(prefers-color-scheme: dark)");

/** Returns the saved choice: "system", "light", or "dark". */
function savedTheme() {
    try {
        const theme = localStorage.getItem(THEME_KEY);
        return theme === "light" || theme === "dark" ? theme : "system";
    } catch {
        return "system";
    }
}

/** Saves the choice. System removes the saved value. */
function saveTheme(theme) {
    try {
        if (theme === "system") localStorage.removeItem(THEME_KEY);
        else localStorage.setItem(THEME_KEY, theme);
    } catch {
        // Storage is blocked. The choice lasts until the page closes.
    }
}

/** Returns true when the page shows the dark theme. */
function isDark(theme) {
    return theme === "dark" || (theme === "system" && systemDark.matches);
}

/** Sets the root class for a choice, and tells listeners which theme shows. */
function applyTheme(theme) {
    const root = document.documentElement;
    root.classList.remove("light-mode", "dark-mode");
    if (theme !== "system") root.classList.add(`${theme}-mode`);
    document.dispatchEvent(
        new CustomEvent("themechange", { detail: { theme, dark: isDark(theme) } }),
    );
}

/** Checks the radio button for the choice in each theme switch on the page. */
function showChoice(theme) {
    for (const input of document.querySelectorAll('.theme-switch input[type="radio"]')) {
        if (input instanceof HTMLInputElement) input.checked = input.value === theme;
    }
}

document.addEventListener("change", (event) => {
    const input = event.target;
    if (!(input instanceof HTMLInputElement) || !input.closest(".theme-switch")) return;
    saveTheme(input.value);
    showChoice(input.value);
    applyTheme(input.value);
});

// The computer's theme changed. Only the System choice follows it.
systemDark.addEventListener("change", () => {
    if (savedTheme() === "system") applyTheme("system");
});

// Another tab changed the choice.
window.addEventListener("storage", (event) => {
    if (event.key !== THEME_KEY && event.key !== null) return;
    const theme = savedTheme();
    showChoice(theme);
    applyTheme(theme);
});

showChoice(savedTheme());
