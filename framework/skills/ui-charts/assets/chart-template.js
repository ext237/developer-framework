/**
 * Sets the size and the entrance order of each chart shape from its data attributes.
 * Removes the entrance state after the first entrance, so a data refresh does not replay it.
 * Load once per page. See references/bar.md.
 */

/** Copies data-value to the --value custom property. */
function applyValues(root) {
    for (const fill of root.querySelectorAll("[data-value]")) {
        if (fill instanceof HTMLElement) fill.style.setProperty("--value", fill.dataset.value ?? "0");
    }
}

/** Gives each animated shape its place in the entrance order. */
function applyOrder(container) {
    const shapes = container.querySelectorAll(".chart__bar, .progress-row__fill");
    shapes.forEach((shape, index) => {
        if (shape instanceof HTMLElement || shape instanceof SVGElement) {
            shape.style.setProperty("--index", String(index));
        }
    });
    const done = container.getAnimations({ subtree: true }).map((animation) => animation.finished);
    Promise.allSettled(done).then(() => container.removeAttribute("data-entering"));
}

applyValues(document);
for (const container of document.querySelectorAll("[data-entering]")) applyOrder(container);
