/*
 * Component test template for the ui-* skills.
 * Copy to tests/e2e/<component>.spec.ts. Change the case ID, the URL, and the component locator.
 * Add the checks from the component's reference file. See references/functional.md.
 */
import AxeBuilder from "@axe-core/playwright";
import { expect, test, type Page } from "@playwright/test";

const CASE_ID = "PROJ-001-Q01";
const URL = "/components/example/";

// Find the component on the page.
const component = (page: Page) => page.getByRole("navigation", { name: "Main" });

// Tests for the example component.
test.describe(`${CASE_ID}: example component`, () => {
    // Check for axe accessibility violations.
    test("has no axe violations", async ({ page }) => {
        await page.goto(URL);
        const results = await new AxeBuilder({ page }).include("main").analyze();
        expect(results.violations).toEqual([]);
    });

    // Check the keyboard reaches each control in order.
    test("each control is reachable with the keyboard, in DOM order", async ({ page }) => {
        await page.goto(URL);
        const controls = component(page)
            .locator('a[href], button:not([disabled]), input, select, textarea, [tabindex="0"]')
            .filter({ visible: true });
        const count = await controls.count();
        expect(count).toBeGreaterThan(0);
        await controls.first().focus();
        for (let i = 1; i < count; i += 1) {
            await page.keyboard.press("Tab");
            await expect(controls.nth(i)).toBeFocused();
        }
    });

    // Check the component fits a 320px screen.
    test("fits 320 CSS pixels with no sideways scroll", async ({ page }) => {
        await page.setViewportSize({ width: 320, height: 640 });
        await page.goto(URL);
        const overflow = await page.evaluate(
            () => document.documentElement.scrollWidth - document.documentElement.clientWidth,
        );
        expect(overflow).toBeLessThanOrEqual(0);
    });

    // Check reduced motion shows the end state.
    test("shows the final state at once with reduced motion", async ({ page }) => {
        await page.emulateMedia({ reducedMotion: "reduce" });
        await page.goto(URL);
        // Do the action that starts the animation, such as a click on the toggle button.
        const running = await page.evaluate(
            () =>
                document.getAnimations().filter((animation) => animation.playState === "running").length,
        );
        expect(running).toBe(0);
    });
});
