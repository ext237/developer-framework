# CSS review checks

Run these alongside the security checks in [security.md](security.md).
If a framework skill is in use, also run its review checks, and accept its documented replacements.

- Repeated values use existing tokens. No new token duplicates an existing one.
- Color values are only in the tokens file. Component styles use tokens, with no fallback values, except for data values such as `--value`.
- Space between components uses the parent's `gap`, not child margins.
- Selectors are classes with low specificity. No ID selectors. Each `!important` has a reason.
- Layouts use Flexbox or Grid. No tables, iframes, floats, or fixed pixel widths for layout.
- Layouts work at 320 CSS pixels with one column and no sideways scroll.
- Class and token names follow the project's recorded convention.
- Focus is visible on each control. No `outline: none` without a replacement.
- Text and control contrast meet the minimum.
- Animations respect `prefers-reduced-motion`.
- Overshoot effects have a standard timing fallback and stop under reduced motion. Peak movement does not clip or move the hit area.
- Animations use `transform` and `opacity`. No `will-change` without a measured reason.
- Mobile form fields use 16-pixel text or larger.
- No external font or stylesheet without approval.
- Stylelint and the Prettier check ran. Commands and exit codes are recorded.
