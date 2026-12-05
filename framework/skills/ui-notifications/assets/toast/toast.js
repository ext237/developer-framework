// SPDX-FileCopyrightText: 2026 Joe Lippeatt
// SPDX-License-Identifier: MIT
// Source: https://github.com/ext237/developer-framework
// Keep these lines in each copy of this file.

/**
 * Shows toast messages in the stack that is in the page when it loads.
 * Announces each message once in a polite live region. Never moves focus.
 * See references/toast.md.
 */

const MIN_TIME = 6000;
const TIME_PER_CHARACTER = 60;
const MAX_TOASTS = 3;

/** Closes one toast and stops its timer. */
function closeToast(toast) {
    clearTimeout(toast.timer);
    toast.remove();
}

/** Starts the close timer. A toast with an action has no timer. */
function startTimer(toast) {
    if (toast.hasAction) return;
    clearTimeout(toast.timer);
    toast.timer = setTimeout(() => closeToast(toast), toast.time);
}

/** Keeps 3 toasts or fewer: close the oldest toasts that have no action. */
function limitStack(stack) {
    const extra = stack.children.length - MAX_TOASTS;
    const removable = [...stack.children].filter((toast) => !toast.hasAction);
    removable.slice(0, Math.max(extra, 0)).forEach(closeToast);
}

/** Announces the text. Clear first, so the same text is announced again. */
function announce(text) {
    const announcer = document.querySelector(".toast-announcer");
    if (!announcer) return;
    announcer.textContent = "";
    setTimeout(() => { announcer.textContent = text; }, 100);
}

/** Makes a button with a visible label and an optional accessible name. */
function makeButton(className, label, name) {
    const button = document.createElement("button");
    button.type = "button";
    button.className = className;
    button.textContent = label;
    if (name) button.setAttribute("aria-label", name);
    return button;
}

/**
 * Shows a toast.
 * options.type: "success", "info", or "warning".
 * options.actionLabel and options.onAction: one action. The toast then stays until closed.
 */
export function showToast(message, options = {}) {
    const stack = document.querySelector(".toast-stack");
    if (!stack) return null;

    // Build the toast: text, optional action, close button.
    const toast = document.createElement("li");
    toast.className = `toast toast--${options.type ?? "info"}`;
    toast.hasAction = Boolean(options.actionLabel && options.onAction);
    toast.time = Math.max(MIN_TIME, message.length * TIME_PER_CHARACTER);

    const text = document.createElement("p");
    text.className = "toast__text";
    text.textContent = message;
    toast.append(text);

    if (toast.hasAction) {
        const action = makeButton("toast__action", options.actionLabel);
        action.addEventListener("click", () => {
            options.onAction();
            closeToast(toast);
        });
        toast.append(action);
    }

    const close = makeButton("toast__close", "×", "Dismiss message");
    close.addEventListener("click", () => closeToast(toast));
    toast.append(close);

    // Stop the timer while the user reads or uses the toast.
    toast.addEventListener("pointerenter", () => clearTimeout(toast.timer));
    toast.addEventListener("pointerleave", () => startTimer(toast));
    toast.addEventListener("focusin", () => clearTimeout(toast.timer));
    toast.addEventListener("focusout", (event) => {
        if (!toast.contains(event.relatedTarget)) startTimer(toast);
    });

    // Show, limit the stack, announce, and start the timer.
    stack.append(toast);
    limitStack(stack);
    announce(options.actionLabel ? `${message}. ${options.actionLabel} is available.` : message);
    startTimer(toast);
    return toast;
}
