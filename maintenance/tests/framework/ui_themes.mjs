// Helper for test_ui_assets.py. THIS FILE IS NOT COPIED INTO PROJECTS.
//
// Opens each component test page in Chromium, in the light theme, the dark theme, and the dark theme at 320 pixels.
// For each page and theme, the helper runs the page actions, the axe checks, and the graphics contrast checks.
// Input: the path of a JSON file with the base URL and the component list. Output: one JSON report on stdout.

import { chromium } from "@playwright/test";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";

const AXE = fileURLToPath(new URL("../../node_modules/axe-core/axe.min.js", import.meta.url));
const AXE_TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"];
const MODES = [
    { name: "light", colorScheme: "light", width: 1280 },
    { name: "dark", colorScheme: "dark", width: 1280 },
    { name: "dark 320", colorScheme: "dark", width: 320 },
];

// Return the contrast problems of the graphics in the page.
// Each check compares the color of a shape with the color behind the shape. WCAG 1.4.11 needs 3:1.
function graphicsContrast(checks) {
    const parse = (value) => {
        const match = value.match(/rgba?\(([\d.]+),? ([\d.]+),? ([\d.]+)(?:,? \/? ?([\d.]+))?\)/);
        return match ? { rgb: match.slice(1, 4).map(Number), alpha: match[4] === undefined ? 1 : Number(match[4]) } : null;
    };
    const luminance = ([r, g, b]) => {
        const linear = (c) => ((c /= 255) <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4);
        return 0.2126 * linear(r) + 0.7152 * linear(g) + 0.0722 * linear(b);
    };
    const backgroundOf = (element) => {
        for (let node = element; node; node = node.parentElement) {
            const color = parse(getComputedStyle(node).backgroundColor);
            if (color && color.alpha === 1) return color.rgb;
        }
        // No opaque background: the browser canvas, white or the dark canvas color.
        return matchMedia("(prefers-color-scheme: dark)").matches ? [18, 18, 18] : [255, 255, 255];
    };
    const problems = [];
    for (const { selector, against } of checks) {
        for (const shape of document.querySelectorAll(selector)) {
            const box = shape.getBoundingClientRect();
            if (box.width === 0 || box.height === 0) continue;
            const style = getComputedStyle(shape);
            const own = parse(shape instanceof SVGElement ? style.fill : style.backgroundColor);
            const behind = against === "page" ? backgroundOf(document.body) : backgroundOf(shape.parentElement);
            if (!own) {
                problems.push(`${selector}: color not readable`);
                continue;
            }
            const [light, dark] = [luminance(own.rgb), luminance(behind)].sort((a, b) => b - a);
            const ratio = (light + 0.05) / (dark + 0.05);
            if (ratio < 3) problems.push(`${selector}: contrast ${ratio.toFixed(2)}:1, needs 3:1`);
        }
    }
    return [...new Set(problems)];
}

// Run the checks for one component in one theme.
async function checkPage(browser, baseUrl, component, mode) {
    const page = await browser.newPage({
        colorScheme: mode.colorScheme,
        reducedMotion: "reduce",
        viewport: { width: mode.width, height: 900 },
    });
    const errors = [];
    page.on("pageerror", (error) => errors.push(error.message));
    page.on("console", (message) => message.type() === "error" && errors.push(message.text()));
    await page.goto(`${baseUrl}/${component.name}/test.html`, { waitUntil: "networkidle" });
    if (component.action) await page.evaluate(component.action);
    await page.waitForTimeout(300);
    await page.addScriptTag({ path: AXE });
    const axe = await page.evaluate(async (tags) => {
        const result = await window.axe.run(document, { runOnly: { type: "tag", values: tags } });
        return result.violations.map((v) => `${v.id} (${v.nodes.length}): ${v.nodes[0].failureSummary.split("\n")[1]?.trim()}`);
    }, AXE_TAGS);
    const contrast = await page.evaluate(graphicsContrast, component.graphics ?? []);
    await page.close();
    return { component: component.name, mode: mode.name, axe, contrast, errors };
}

// Check each component in each theme, and print the report.
const config = JSON.parse(readFileSync(process.argv[2], "utf8"));
const browser = await chromium.launch();
const report = [];
for (const component of config.components) {
    for (const mode of MODES) report.push(await checkPage(browser, config.baseUrl, component, mode));
}
await browser.close();
process.stdout.write(JSON.stringify(report));
