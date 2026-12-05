// SPDX-FileCopyrightText: 2026 Joe Lippeatt
// SPDX-License-Identifier: MIT
// Source: https://github.com/ext237/developer-framework
// Keep these lines in each copy of this file.

/**
 * Tree grid: the W3C treegrid keyboard model. Focus starts on rows; Right moves into the cells.
 * Load once per page. See references/tree-table.md.
 */

// Small helpers to read rows and levels.
const rowsOf = (grid) => [...grid.querySelectorAll("tbody tr")];
const visibleRows = (grid) => rowsOf(grid).filter((row) => !row.hidden);
const levelOf = (row) => Number(row.getAttribute("aria-level") ?? "1");

/** Returns the nearest row above this row with a lower level, or null for a top row. */
function parentRow(row) {
    const level = levelOf(row);
    for (
        let previous = row.previousElementSibling;
        previous;
        previous = previous.previousElementSibling
    ) {
        if (levelOf(previous) < level) return previous;
    }
    return null;
}

/** Sets the position, the set size, and the indent of each row from aria-level. */
function setPositions(grid) {
    const groups = new Map();
    const stack = [];
    for (const row of rowsOf(grid)) {
        const level = levelOf(row);
        while (stack.length > 0 && levelOf(stack[stack.length - 1]) >= level) stack.pop();
        const parent = stack[stack.length - 1] ?? grid;
        if (!groups.has(parent)) groups.set(parent, []);
        groups.get(parent).push(row);
        stack.push(row);
        row.style.setProperty("--depth", String(level - 1));
    }
    for (const siblings of groups.values()) {
        siblings.forEach((row, index) => {
            row.setAttribute("aria-posinset", String(index + 1));
            row.setAttribute("aria-setsize", String(siblings.length));
        });
    }
}

/** Hides each row inside a closed parent. */
function updateVisibility(grid) {
    let closedLevel = Infinity;
    for (const row of rowsOf(grid)) {
        const level = levelOf(row);
        if (level <= closedLevel) closedLevel = Infinity;
        row.hidden = level > closedLevel;
        if (!row.hidden && row.getAttribute("aria-expanded") === "false") closedLevel = level;
    }
}

/** Makes one row or cell the grid's only tab stop, and focuses it. */
function focusItem(grid, item) {
    for (const other of grid.querySelectorAll("tbody tr, tbody td")) other.tabIndex = -1;
    item.tabIndex = 0;
    item.focus();
}

/** Opens or closes a parent row. Focus inside a hidden row moves to the parent row. */
function setExpanded(grid, row, open) {
    if (!row.hasAttribute("aria-expanded")) return;
    row.setAttribute("aria-expanded", String(open));
    updateVisibility(grid);
    const focused = document.activeElement?.closest("tr");
    if (focused instanceof HTMLElement && focused.hidden) focusItem(grid, row);
}

/** Returns the arrow keys that go forward and back in the reading direction. */
function directionKeys(grid) {
    const rtl = getComputedStyle(grid).direction === "rtl";
    return rtl ? ["ArrowLeft", "ArrowRight"] : ["ArrowRight", "ArrowLeft"];
}

/** Returns the row or cell that a key moves to, or null. */
function targetFor(grid, item, event) {
    const row = item.closest("tr");
    const cells = [...row.cells];
    const column = item === row ? -1 : cells.indexOf(item);
    const rows = visibleRows(grid);
    const [forward, back] = directionKeys(grid);

    // Find the cell in the same column on another row.
    const inColumn = (other) => (other && column >= 0 ? other.cells[column] : other);

    if (event.key === "ArrowDown") return inColumn(rows[rows.indexOf(row) + 1]);
    if (event.key === "ArrowUp") return inColumn(rows[rows.indexOf(row) - 1]);
    if ((event.key === "Home" || event.key === "End") && (event.ctrlKey || column < 0)) {
        return inColumn(event.key === "Home" ? rows[0] : rows[rows.length - 1]);
    }
    if (event.key === "Home") return cells[0];
    if (event.key === "End") return cells[cells.length - 1];
    if (event.key === forward) {
        return column >= 0 ? cells[column + 1] : cells[0];
    }
    if (event.key === back) {
        if (column > 0) return cells[column - 1];
        return column === 0 ? row : parentRow(row);
    }
    return null;
}

/** Applies the keyboard model to the focused row or cell. */
function handleKey(event) {
    if (!(event.target instanceof HTMLElement)) return;
    const grid = event.target.closest('[role="treegrid"]');
    const item = event.target.closest("tbody tr, tbody td");
    if (!grid || item !== event.target) return;
    const row = item.closest("tr");
    if (event.key === "Enter" && item === row) {
        event.preventDefault();
        if (row.hasAttribute("aria-expanded"))
            setExpanded(grid, row, row.getAttribute("aria-expanded") === "false");
        else row.dispatchEvent(new CustomEvent("treegrid-open", { bubbles: true }));
        return;
    }
    const keys = ["ArrowDown", "ArrowUp", "ArrowLeft", "ArrowRight", "Home", "End"];
    if (!keys.includes(event.key)) return;
    event.preventDefault();
    const [forward, back] = directionKeys(grid);
    const open = row.getAttribute("aria-expanded");
    if (
        item === row &&
        ((event.key === forward && open === "false") || (event.key === back && open === "true"))
    ) {
        setExpanded(grid, row, open === "false");
        return;
    }
    const target = targetFor(grid, item, event);
    if (target instanceof HTMLElement) focusItem(grid, target);
}

/** Opens or closes a row from its toggle, and keeps the tab stop on the clicked item. */
function handleClick(event) {
    if (!(event.target instanceof Element)) return;
    const grid = event.target.closest('[role="treegrid"]');
    const item = event.target.closest("tbody td, tbody tr");
    if (!grid || !(item instanceof HTMLElement)) return;
    const row = item.closest("tr");
    if (event.target.closest(".treegrid__toggle")) {
        setExpanded(grid, row, row.getAttribute("aria-expanded") === "false");
        focusItem(grid, row);
        return;
    }
    focusItem(grid, item);
}

/** Prepares each tree grid on the page. The first visible row is the tab stop. */
function initTreegrids() {
    for (const grid of document.querySelectorAll('[role="treegrid"]')) {
        setPositions(grid);
        updateVisibility(grid);
        for (const item of grid.querySelectorAll("tbody tr, tbody td")) item.tabIndex = -1;
        const first = visibleRows(grid)[0];
        if (first) first.tabIndex = 0;
    }
}

document.addEventListener("keydown", handleKey);
document.addEventListener("click", handleClick);
initTreegrids();
