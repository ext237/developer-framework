#!/usr/bin/env node
// SPDX-FileCopyrightText: 2026 Joe Lippeatt
// SPDX-License-Identifier: MIT
// Source: https://github.com/ext237/developer-framework
// Keep these lines in each copy of this file.

/**
 * Checks each image on web pages for size, format, weight, and loading problems.
 *
 * Read-only: it reports problems and the fix for each one. It never changes files.
 * Opens each URL at each viewport width, scrolls so lazy images load, and measures
 * each <img> and CSS background image against its displayed size.
 *
 * Needs the project's Playwright ("playwright" or "@playwright/test") and its Chromium browser.
 * Run from the project folder. See references/images.md.
 *
 * Exit codes: 0 = no failures, 1 = failures, 2 = error (no Playwright, no URLs, or a page did not load).
 */

import { createRequire } from "node:module";
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import path from "node:path";

const DEFAULTS = {
    viewports: [375, 768, 1280],
    dpr: 2,
    maxRatio: 1.5,
    maxKb: 200,
    minKb: 10,
    height: 900,
};

const FIXES = {
    BROKEN: "Fix the image URL. The image did not load.",
    OVERSIZED: "Serve a smaller file near the needed width. Add srcset and sizes for other screens.",
    FORMAT: "Convert to WebP or AVIF. Keep the original as the source file.",
    HEAVY: "Compress the image, serve a smaller size, or convert it to WebP or AVIF.",
    NO_DIMENSIONS: "Add width and height attributes, or a CSS aspect-ratio, to stop layout shift.",
    LAZY_ABOVE_FOLD: 'Remove loading="lazy". Add fetchpriority="high" if it is the main image.',
    NOT_LAZY: 'Add loading="lazy". The image is below the first screen.',
    NO_SRCSET: "Add srcset and sizes, so each screen gets a file of the right width.",
};

const FAIL_TYPES = new Set([
    "BROKEN",
    "OVERSIZED",
    "FORMAT",
    "HEAVY",
    "NO_DIMENSIONS",
    "LAZY_ABOVE_FOLD",
]);
const LEGACY_FORMATS = new Set(["image/png", "image/jpeg", "image/jpg", "image/gif", "image/bmp"]);

/** Parses the command-line options and the URL list. */
function parseArgs(argv) {
    const options = { ...DEFAULTS, urls: [], json: null, markdown: null };
    for (let i = 0; i < argv.length; i += 1) {
        const arg = argv[i];
        const next = () => argv[++i];
        if (arg === "--viewports") options.viewports = next().split(",").map(Number);
        else if (arg === "--dpr") options.dpr = Number(next());
        else if (arg === "--max-ratio") options.maxRatio = Number(next());
        else if (arg === "--max-kb") options.maxKb = Number(next());
        else if (arg === "--min-kb") options.minKb = Number(next());
        else if (arg === "--json") options.json = next();
        else if (arg === "--markdown") options.markdown = next();
        else if (arg === "--urls") options.urls.push(...readUrlFile(next()));
        else options.urls.push(arg);
    }
    return options;
}

/** Reads one URL per line from a file. Lines that start with # are comments. */
function readUrlFile(file) {
    return readFileSync(file, "utf8")
        .split("\n")
        .map((line) => line.trim())
        .filter((line) => line !== "" && !line.startsWith("#"));
}

/** Loads Chromium from the project's Playwright package, or returns null. */
function loadChromium() {
    const require = createRequire(path.join(process.cwd(), "package.json"));
    for (const name of ["playwright", "@playwright/test"]) {
        try {
            return require(name).chromium;
        } catch {
            // Try the next package name.
        }
    }
    return null;
}

/** Runs in the page. Returns the measurements of each image and background image. */
async function measurePage(viewportHeight) {
    /* global document, window, Image, getComputedStyle */
    const describe = (element, src, kind, natural) => {
        const box = element.getBoundingClientRect();
        return {
            kind,
            src,
            naturalWidth: natural.width,
            naturalHeight: natural.height,
            shownWidth: Math.round(box.width),
            shownHeight: Math.round(box.height),
            top: Math.round(box.top + window.scrollY),
            aboveFold: box.top + window.scrollY < viewportHeight,
            loading: element.getAttribute("loading") ?? "",
            hasDimensions:
                (element.hasAttribute("width") && element.hasAttribute("height")) ||
                getComputedStyle(element).aspectRatio !== "auto",
            hasSrcset: element.hasAttribute("srcset") || element.closest("picture") !== null,
            broken: kind === "img" && element.complete && natural.width === 0,
        };
    };

    // Read the natural size of each image in the page.
    const naturalSize = (url) =>
        new Promise((resolve) => {
            const image = new Image();
            image.onload = () => resolve({ width: image.naturalWidth, height: image.naturalHeight });
            image.onerror = () => resolve({ width: 0, height: 0 });
            image.src = url;
        });
    const results = [];
    for (const img of document.querySelectorAll("img")) {
        const natural = { width: img.naturalWidth, height: img.naturalHeight };
        results.push(describe(img, img.currentSrc || img.src, "img", natural));
    }
    for (const element of document.querySelectorAll("body *")) {
        const match = /url\(["']?([^"')]+)["']?\)/.exec(getComputedStyle(element).backgroundImage);
        if (!match || element.getBoundingClientRect().width === 0) continue;
        const url = new URL(match[1], document.baseURI).href;
        results.push(describe(element, url, "background", await naturalSize(url)));
    }
    return results;
}

/** Scrolls to the bottom in steps so lazy images load, then back to the top. */
async function scrollThrough(page, viewportHeight) {
    const total = await page.evaluate(() => document.documentElement.scrollHeight);
    for (let y = 0; y < total; y += viewportHeight) {
        await page.evaluate((top) => window.scrollTo(0, top), y);
        await page.waitForTimeout(100);
    }
    await page.waitForLoadState("networkidle");
    await page.evaluate(() => window.scrollTo(0, 0));
}

/** Records the content type and byte size of each image response. */
function trackImageResponses(page) {
    const responses = new Map();
    page.on("response", async (response) => {
        if (response.request().resourceType() !== "image") return;
        try {
            const body = await response.body();
            const type = (response.headers()["content-type"] ?? "").split(";")[0].trim();
            responses.set(response.url(), { type, bytes: body.length });
        } catch {
            // Redirects and aborted requests have no body.
        }
    });
    return responses;
}

/** Returns the problem types for one measured image. */
function findProblems(image, file, options) {
    if (image.broken) return ["BROKEN"];
    const problems = [];
    const kb = file ? file.bytes / 1024 : 0;
    const isSvg = file?.type === "image/svg+xml" || image.src.endsWith(".svg");
    const neededWidth = image.shownWidth * options.dpr;
    if (
        !isSvg &&
        neededWidth > 0 &&
        image.naturalWidth > neededWidth * options.maxRatio &&
        kb >= options.minKb
    ) {
        problems.push("OVERSIZED");
    }
    if (file && LEGACY_FORMATS.has(file.type) && kb >= options.minKb) problems.push("FORMAT");
    if (kb > options.maxKb) problems.push("HEAVY");
    if (image.kind === "img") problems.push(...findMarkupProblems(image, isSvg));
    return problems;
}

/** Returns the markup and loading problems for one <img>. */
function findMarkupProblems(image, isSvg) {
    const problems = [];
    if (!image.hasDimensions) problems.push("NO_DIMENSIONS");
    if (image.aboveFold && image.loading === "lazy") problems.push("LAZY_ABOVE_FOLD");
    if (!image.aboveFold && image.loading !== "lazy") problems.push("NOT_LAZY");
    if (!isSvg && image.shownWidth >= 300 && !image.hasSrcset) problems.push("NO_SRCSET");
    return problems;
}

/** Opens one URL at one viewport width and returns its findings. */
async function checkPage(browser, url, width, options) {
    const context = await browser.newContext({
        viewport: { width, height: options.height },
        deviceScaleFactor: options.dpr,
    });
    const page = await context.newPage();
    const responses = trackImageResponses(page);
    try {
        const response = await page.goto(url, { waitUntil: "networkidle" });
        if (!response || !response.ok()) throw new Error(`HTTP ${response?.status() ?? "no response"}`);
        await scrollThrough(page, options.height);
        const images = await page.evaluate(measurePage, options.height);
        return images
            .map((image) => {
                const file = responses.get(image.src);
                return { url, width, image, file, problems: findProblems(image, file, options) };
            })
            .filter((finding) => finding.problems.length > 0);
    } finally {
        await context.close();
    }
}

/** Merges findings for the same page and image across viewport widths. Keeps the widest display size. */
function groupFindings(findings) {
    const groups = new Map();
    for (const finding of findings) {
        const key = `${finding.url}|${finding.image.src}`;
        const group = groups.get(key) ?? { ...finding, widths: [], problems: new Set() };
        group.widths.push(finding.width);
        finding.problems.forEach((type) => group.problems.add(type));
        if (finding.image.shownWidth > group.image.shownWidth) group.image = finding.image;
        groups.set(key, group);
    }
    return [...groups.values()].map((group) => ({ ...group, problems: [...group.problems] }));
}

/** Returns FAIL when an image has one or more failing problems, or WARN. */
function severityOf(group) {
    return group.problems.some((type) => FAIL_TYPES.has(type)) ? "FAIL" : "WARN";
}

/** Returns one line of detail about an image: sizes, file weight, and format. */
function detail(finding, options) {
    const { image, file } = finding;
    const kb = file ? `${Math.round(file.bytes / 1024)} KB` : "size unknown";
    const needed = image.shownWidth * options.dpr;
    return (
        `${image.naturalWidth}x${image.naturalHeight} shown at ${image.shownWidth}x${image.shownHeight} ` +
        `(needs about ${needed}px wide at ${options.dpr}x); ${kb}; ${file?.type || "type unknown"}`
    );
}

/** Writes the findings as Markdown, one section per page, ready for a GitHub issue. */
function writeMarkdown(file, groups, options) {
    const byPage = Map.groupBy(groups, (group) => group.url);
    const lines = ["# Image problems", ""];
    for (const [url, pageGroups] of byPage) {
        lines.push(
            `## ${url}`,
            "",
            "| Severity | Image | Problems | Widths | Detail | Fix |",
            "| --- | --- | --- | --- | --- | --- |",
        );
        for (const group of pageGroups) {
            const fixes = group.problems.map((type) => FIXES[type]).join("<br>");
            const cells = [
                severityOf(group),
                `\`${group.image.src}\``,
                group.problems.join(", "),
                group.widths.join(", "),
                detail(group, options),
                fixes,
            ];
            lines.push(`| ${cells.map((cell) => String(cell).replaceAll("|", "\\|")).join(" | ")} |`);
        }
        lines.push("");
    }
    lines.push(
        `Checked at ${options.viewports.join(", ")} px wide, ${options.dpr}x density. Fixes: see the web-testing skill, references/images.md.`,
    );
    writeOutput(file, lines.join("\n") + "\n");
}

/** Writes a report file and makes its folder. */
function writeOutput(file, text) {
    mkdirSync(path.dirname(path.resolve(file)), { recursive: true });
    writeFileSync(file, text);
}

/** Prints the findings, one block per image, and returns the number of failing images. */
function printFindings(groups, options) {
    for (const group of groups) {
        process.stderr.write(
            `${severityOf(group)} ${group.image.src} on ${group.url} [${group.widths.join(",")}px]\n` +
                `  ${detail(group, options)}\n`,
        );
        for (const type of group.problems) process.stderr.write(`  - ${type}: ${FIXES[type]}\n`);
    }
    return groups.filter((group) => severityOf(group) === "FAIL").length;
}

/** Checks each URL at each width. Returns the findings and the number of pages that did not load. */
async function checkAllPages(browser, options) {
    const findings = [];
    let errors = 0;
    for (const url of options.urls) {
        for (const width of options.viewports) {
            try {
                findings.push(...(await checkPage(browser, url, width, options)));
            } catch (error) {
                errors += 1;
                process.stderr.write(`ERROR ${url} at ${width}px: ${error.message}\n`);
            }
        }
    }
    return { findings, errors };
}

/** Checks each URL at each width and returns the exit code. */
async function main() {
    const options = parseArgs(process.argv.slice(2));
    if (options.urls.length === 0) {
        process.stderr.write("ERROR Give one or more URLs, or --urls <file>.\n");
        return 2;
    }
    const chromium = loadChromium();
    if (chromium === null) {
        process.stderr.write("ERROR Playwright is not installed in this project.\n");
        process.stderr.write(
            "Ask the project owner to approve: npm install --save-dev @playwright/test && npx playwright install chromium\n",
        );
        return 2;
    }
    const browser = await chromium.launch();
    let results;
    try {
        results = await checkAllPages(browser, options);
    } finally {
        await browser.close();
    }
    const { findings, errors } = results;
    const groups = groupFindings(findings);
    const failures = printFindings(groups, options);
    if (options.json)
        writeOutput(options.json, JSON.stringify({ options, findings: groups }, null, 2));
    if (options.markdown) writeMarkdown(options.markdown, groups, options);
    process.stdout.write(
        `IMAGE CHECK: ${options.urls.length} pages; ${options.viewports.length} widths; ` +
            `${failures} images fail; ${groups.length - failures} images warn; ${errors} errors.\n`,
    );
    if (errors > 0) return 2;
    return failures > 0 ? 1 : 0;
}

process.exitCode = await main();
