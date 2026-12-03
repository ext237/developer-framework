# Performance tests with Lighthouse

**Goal:** measure the load time of each public page, and find out when a change makes it slower.

## Run Lighthouse

1. Test a production build, not a development build. Development builds are slower.
2. Close other programs that use the processor.
3. Run each page three times. Use the middle result. One run can vary by many points.

```sh
npx lighthouse http://localhost:8888/ --output=html --output=json \
    --output-path=./lighthouse/home --chrome-flags="--headless"
```

The default is a mobile test with a slow network and a slow processor. Add `--preset=desktop` for a desktop test.
Add `lighthouse/` to `.gitignore`.

## Read the result

Look at the Core Web Vitals first. The "good" limits are from Google:

| Measure | What it means | Good |
| --- | --- | --- |
| LCP: Largest Contentful Paint | When the main content shows | 2.5 seconds or less |
| CLS: Cumulative Layout Shift | How much the page moves while it loads | 0.1 or less |
| TBT: Total Blocking Time | How long scripts block the page. Lighthouse uses it in place of INP. | 200 ms or less |

INP (Interaction to Next Paint) needs real users. Lighthouse cannot measure it.
For a check of each image at each screen width, use [images.md](images.md).
Then read the "Opportunities" list. It names the files and the fixes, such as large images.

## Set a budget

1. Record the first results as the baseline in the project.
2. Set a budget for each measure, such as "LCP 2.5 s, CLS 0.1, performance score 90".
3. A change that breaks the budget is a Major review finding.

## Lighthouse CI

Lighthouse CI runs Lighthouse on each pull request and fails it when a result breaks the budget.

1. Install it with the command in [../tools.json](../tools.json).
2. Add `lighthouserc.json` with the URLs, `numberOfRuns: 3`, and the budget as assertions.
3. Run it with `npx lhci autorun`.
