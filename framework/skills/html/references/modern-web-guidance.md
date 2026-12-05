# Modern Web Guidance

**Goal:** the agent builds each web feature with current browser features and correct fallbacks, from guides that the browser makers keep up to date.

Modern Web Guidance is a set of guides for HTML, CSS, and browser JavaScript. The Chrome, Edge, and Firefox teams and MDN maintain the guides.
Each guide includes browser support data from Baseline.
Use these rules only when the project has the tool. The `html` skill's [tools.json](../tools.json) lists the tool.

## Which rule wins

1. If a guide and a framework skill give different ways to build a web feature, follow the guide.
   Examples: the element, the CSS feature, the browser API, and the fallback.
2. A guide does not change a control. Controls are the accessibility target, security rules, permissions, approval rules, dependency rules, and required checks.
3. If the way in a guide weakens a control, keep the control. Use the guide's way only when the code also meets the control.
4. Report each conflict in the hand-back. Give the skill and its rule, the guide ID, and the way that you used.
   The owner decides if the skill must change.

## Browser support

1. Read the **Browser support** line in the project's `AGENTS.md`.
2. If the line is not there, use Baseline Widely available. Baseline Widely available features work in the main browsers for 30 months or more.
3. For each feature that is not in the project's browser support, apply the fallback that the guide gives.

## Use the guides

1. Before you build or change a web feature, search the guides.
   Use a query of 2 to 5 English words that names one feature or one interface pattern, such as `light dismiss dialog`.
   Do not put framework names or project names in the query. Search one time for each feature.

   ```sh
   npx --no-install modern-web-guidance search "<query>"
   ```

2. If no result matches, search one more time with a different word, such as `dialog` for `modal`.
   If no result matches after the second search, continue without a guide.
3. Get each guide that matches. You can give more than one ID, with commas between the IDs.

   ```sh
   npx --no-install modern-web-guidance retrieve "<id>"
   ```

4. If the command saves its output to a temporary file, read the full file.
5. The guides use plain HTML, CSS, and JavaScript. In a framework project, keep the browser feature from the guide, and use the framework's way to write the code.
6. Before you hand back the work, compare the code with each guide that you used. Name each guide ID in the hand-back.

On Windows, use `npx.cmd` in place of `npx`.

## Run the project copy only

The project installs one approved version of the tool, with the `dependencies` skill. The lock file records the version.

1. Run the tool with `npx --no-install`. This command uses the project copy, and it does not download a different version.
2. Do not run `npx -y modern-web-guidance@latest`. That command gets a version that the owner did not approve.
3. The tool's own plugin and skill tell agents to use `@latest`. If your agent program has the plugin, use the commands in this file.
4. If the project copy is not installed, do not install it. Tell the owner, and use the framework skills only.
5. The tool sends anonymous usage data to Google by default. Put this fact in the dependency report.
   If the owner refuses the data collection, set the environment variable `DISABLE_TELEMETRY=1` for each agent session.

## Modernize old code

Run `legacy-scan` only when the owner asks you to scan or modernize a folder or the full project.
Do not run `legacy-scan` for one feature or one component.

```sh
npx --no-install modern-web-guidance legacy-scan <path> --json
```

1. Check each finding against its `keepWhen` and `dropWhen` rules. Remove each false finding, such as a fallback, a helper in a different file, or vendor code.
2. Report the findings to the owner. Tell the owner that the scan checks only about 20% of the guides.
3. If the owner asked only for a report, stop there.
4. If the owner asked for a modernization, get the guide for each finding, and apply the guide.
   Keep a library that the guide names as a fallback.
5. Run `legacy-scan` again on the changed files. Do not change correct code only to remove a finding.
