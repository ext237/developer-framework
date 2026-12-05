// SPDX-FileCopyrightText: 2026 Joe Lippeatt
// SPDX-License-Identifier: MIT
// Source: https://github.com/ext237/developer-framework
// Keep these lines in each copy of this file.

/**
 * Tooltips for each element with data-tooltip="<tooltip id>".
 * Shows on hover after a delay and at once on keyboard focus. Escape closes it.
 * Load once per page. See references/tooltip.md.
 */

const HOVER_DELAY = 300;
const WARM_PERIOD = 500;
const LEAVE_GRACE = 100;
const GAP = 8;

// When the browser supports CSS anchor positioning, tooltip.css places the tooltip, and place() is not used.
const CSS_ANCHORS = CSS.supports("anchor-name: --tooltip") && CSS.supports("position-area: inline-end");

let openTrigger = null;
let showTimer = 0;
let hideTimer = 0;
let warmUntil = 0;

/** Returns the tooltip element for a trigger. */
function tooltipFor(trigger) {
    return document.getElementById(trigger.dataset.tooltip ?? "");
}

/** Keeps a value between a minimum and a maximum. */
function clamp(value, min, max) {
    return Math.min(Math.max(value, min), max);
}

/** Connects the tooltip to its trigger, so tooltip.css can place it. */
function anchor(trigger, tip) {
    const name = `--tooltip-${tip.id}`;
    trigger.style.setProperty("anchor-name", name);
    tip.style.setProperty("position-anchor", name);
}

/** Fallback for browsers without CSS anchor positioning.
 *  Puts the tooltip beside the trigger, on the side with space, or below it. */
function place(trigger, tip) {
    const t = trigger.getBoundingClientRect();
    const r = tip.getBoundingClientRect();
    const rtl = getComputedStyle(trigger).direction === "rtl";
    const after = rtl ? t.left - GAP - r.width : t.right + GAP;
    const before = rtl ? t.right + GAP : t.left - GAP - r.width;
    const fits = (left) => left >= 0 && left + r.width <= innerWidth;
    let left = [after, before].find(fits);
    let top = t.top + t.height / 2 - r.height / 2;
    if (left === undefined) {
        left = clamp(t.left + t.width / 2 - r.width / 2, 0, innerWidth - r.width);
        top = t.bottom + GAP;
    }
    tip.style.left = `${left}px`;
    tip.style.top = `${clamp(top, 0, innerHeight - r.height)}px`;
}

/** Closes the open tooltip. */
function hide() {
    clearTimeout(showTimer);
    clearTimeout(hideTimer);
    if (!openTrigger) return;
    tooltipFor(openTrigger)?.hidePopover();
    openTrigger = null;
    warmUntil = performance.now() + WARM_PERIOD;
}

/** Opens the tooltip for one trigger, and closes any other. */
function show(trigger) {
    clearTimeout(hideTimer);
    const tip = tooltipFor(trigger);
    const skip =
        trigger.hasAttribute("data-tooltip-collapsed-only") &&
        trigger.closest('[data-expanded="true"]');
    if (!tip || skip || openTrigger === trigger) return;
    hide();
    if (CSS_ANCHORS) anchor(trigger, tip);
    tip.showPopover();
    if (!CSS_ANCHORS) place(trigger, tip);
    openTrigger = trigger;
}

/** Adds the pointer and focus events to one trigger and its tooltip. */
function initTrigger(trigger) {
    const tip = tooltipFor(trigger);
    if (!tip) return;
    trigger.addEventListener("pointerenter", (event) => {
        if (event.pointerType !== "mouse") return;
        const warm = openTrigger !== null || performance.now() < warmUntil;
        const delay = warm ? 0 : HOVER_DELAY;
        showTimer = setTimeout(() => show(trigger), delay);
    });
    trigger.addEventListener("pointerleave", () => {
        clearTimeout(showTimer);
        hideTimer = setTimeout(hide, LEAVE_GRACE);
    });
    tip.addEventListener("pointerenter", () => clearTimeout(hideTimer));
    tip.addEventListener("pointerleave", () => {
        hideTimer = setTimeout(hide, LEAVE_GRACE);
    });
    trigger.addEventListener("focus", () => {
        if (trigger.matches(":focus-visible")) show(trigger);
    });
    trigger.addEventListener("blur", hide);
}

document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && openTrigger) hide();
});

for (const trigger of document.querySelectorAll("[data-tooltip]")) {
    if (trigger instanceof HTMLElement) initTrigger(trigger);
}
