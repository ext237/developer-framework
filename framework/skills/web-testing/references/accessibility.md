# Accessibility tests

**Goal:** a person who uses a keyboard, a screen reader, or zoom can do each task in the feature.

The target is WCAG 2.2 level AA, unless the project states a different level.
Automated tools find only part of the problems. Do the manual checks too.

## Automated: axe in Playwright

Scan each page and each screen state: empty, loading, normal, error, and an open dialog or menu.

```ts
import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

test('JAMES-001-Q09: export page has no accessibility violations', async ({ page }) => {
    await page.goto('/wp-admin/admin.php?page=acme-export');
    const results = await new AxeBuilder({ page })
        .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'])
        .analyze();
    expect(results.violations).toEqual([]);
});
```

1. Do not turn off an axe rule to make a test pass. Fix the page, or record the reason and the owner's approval.
2. When the rest of the page belongs to someone else, such as the WordPress admin, scan only the feature. Use `.include()`.

## Manual checks

Do each check on each new or changed screen. Record the result in the QA document.

| Check | How | Pass when |
| --- | --- | --- |
| Keyboard | Put the mouse away. Use Tab, Shift-Tab, Enter, Space, Escape, and the arrow keys. | You can reach and use each control. Focus never gets stuck. |
| Focus | Watch the focus while you press Tab. | You can always see which control has focus. The order follows the page. |
| Screen reader | Turn on VoiceOver (Command-F5 on macOS) or NVDA. Move through the page. | Each control says its name, its role, and its state, such as "Export, button". |
| Zoom | Zoom the browser to 200%. Then make the window 320 pixels wide. | No text is cut off, and you do not need to scroll sideways. |
| Color | Look at the page in grayscale. | No information depends on color only. |
| Motion | Turn on "Reduce motion" in the system settings. | Animations stop or become very short. |
| Errors | Submit a form with errors. | Each error is in text, next to its field, and the screen reader says it. |
| Text spacing | Add the CSS below to the page, with a browser extension or Playwright `page.addStyleTag()`. | No text is cut off or covered, and each control still works. |

Text spacing CSS (the WCAG 1.4.12 values):

```css
* {
    line-height: 1.5 !important;
    letter-spacing: 0.12em !important;
    word-spacing: 0.16em !important;
}

p {
    margin-block-end: 2em !important;
}
```

## Lighthouse

The Lighthouse accessibility score uses axe rules. It does not replace the checks above.
