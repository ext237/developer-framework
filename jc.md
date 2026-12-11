# jc.md: fluff to cut

Working notes. Do not commit. Line numbers are from 2026-12-11. Saving is in bytes.
Each item: the text, the change, the saving, the risk, and a recommendation (Do / Ask / Keep).

**Status 2026-12-11:** all Do items done, checks PASS. Item 1: no change (setup already removes line 3). Keep items: closed, owner agreed. Ask items: open, except items 4, 8, 19, 26, 28, and 29: owner decision Keep, closed, no change. Item 13: owner decision, cut row 2 only ("Make sure the data is validated ..."). Keep row 3. Done.

## setup/templates/AGENTS-template.md

1. **Lines 3-4.** "Setup copies this file ... Delete this line." and "Each agent reads this file ... Keep it short. Put details in the skills." Change: setup removes both lines, or cut them. Saving: 200. Risk: none for agents. **Do**, after a check of what setup does with line 3.
2. **Line 47.** "For interface work, read `docs/project/patterns.md` first, when it exists." Line 57 has the same rule. Change: cut the line 47 sentence; keep "Name the entries that the work uses in the handoff." Saving: 75. Risk: low. **Do.**
3. **Line 73.** "Claude Code also keeps its own memory notes ... this file wins." Change: "Put each project rule here, not only in Claude Code memory notes. When a note does not agree with this file, this file wins." Saving: 170. Risk: low. **Do.**

## framework/agents/developer/AGENT.md

4. **Lines 41-42.** "Read the checks that your work will be tested against ..." and "Run the `preflight` script in session mode." Template lines 35 and 37 have the same rules. Change: cut line 41. Keep line 42, because "session mode" is new. Saving: 90. Risk: an agent that does not load the AGENTS template skips the step. **Ask.**

## framework/agents/developer, performance, qa, security AGENT.md

5. **"Hand back" paragraph 1.** "Before you hand back, run the checker of each skill ... NOT RUN with the reason." Template "Finishing" has the same rule. Change: cut from the 4 agent files. Saving: 280 × 4. Risk: a required check. An agent that does not load the template skips its checks. **Keep.**

## framework/skills/code-design/SKILL.md

6. **Line 16.** "Example: a 100-line function holds four separate 25-line jobs ..." Change: cut. Line 88 has a better example. Saving: 125. **Do.**
7. **Line 22.** "Do not use 2 spaces." Change: cut. The 4-space rule stays. Saving: 21. **Do.**
8. **Lines 31-43.** The `applyTheme` code example. Change: cut. Saving: 329. Risk: the blank-line rule has no example. **Ask.**

## framework/skills/team-workflow/SKILL.md

9. **Line 29.** "Setup writes the agent files to `.claude/agents/` ... `.codex/agents/` for Codex." The template has the paths. Change: cut. Saving: 98. **Do.**
10. **Line 70.** "A spreadsheet opens it." Change: cut. Saving: 24. **Do.**
11. **Line 73.** "Example: "T03 ran on `t3`, but its tier is `t1` ..."" Change: cut the example. Saving: 115. **Do.**

## framework/skills/definition-of-done/SKILL.md

12. **Line 16.** "This skill does not repeat the other skills' checks. It confirms that they ran." Change: cut. Saving: 80. **Do.**

## framework/skills/asd-ste100/SKILL.md

13. **Lines 48-49.** Two of the four before-and-after examples ("Make sure the data is validated ..." and "You should probably avoid large queries ..."). Change: cut. Saving: 255. Risk: fewer examples of the method. **Ask.**
14. **Line 75.** "These rules are based on ASD-STE100 Issue 9. They are not the full standard." Change: cut. `references/rules.md` has the edition. Saving: 77. **Do.**

## framework/skills/docs-repository/SKILL.md

15. **Line 29.** "9. You are responsible for the documents at each commit ..." Line 62 and the template have the same rule. Change: cut. Saving: 123. **Do.**
16. **Line 39.** "The checker and the hook find only some gaps. The author finds the rest." Change: cut. Saving: 73. **Do.**
17. **Line 132.** The second link to `assets/pre-commit-template.sh`. Line 119 has the first. Change: cut. Saving: 87. **Do.**

## framework/skills/docs-features/SKILL.md

18. **Line 38.** "The full ID stays in the file name, so a file sent alone still says what it is." Change: cut. Saving: 80. **Do.**

## framework/skills/defects/SKILL.md

19. **Lines 16-29.** "The rule" section with the `quantity` example. `references/diagnosis.md` has the same example. Change: cut. Saving: 534. Risk: the main rule of the skill loses its example. **Ask.**

## framework/skills/code-review/SKILL.md

20. **Lines 16-17.** "The technology rules are not in this skill. Each technology ..." The procedure says the same. Change: cut. Saving: 192. **Do.**

## framework/skills/security-review/SKILL.md

21. **Lines 16-18.** "The technology rules are not in this skill ..." The task table and the procedure say the same. Change: cut. Saving: 215. **Do.**

## framework/skills/wordpress/SKILL.md

22. **Lines 60-61.** Topic table rows for `references/plugin.md` and `references/theme.md`. Lines 22-24 link both files. Change: cut. Saving: 294. **Do.**

## framework/skills/email/SKILL.md

23. **Line 16.** "An email app is not a browser ... This skill adds the checks and the test sends." Change: cut. Saving: 216. **Do.**

## framework/skills/site-operations/SKILL.md

24. **Line 16.** "A live site belongs to a client ... change one thing at a time." Lines 20 and 24 have the rules. Change: cut. Saving: 142. **Do.**
25. **Line 28.** "The SSH program uses the key. The agent does not need to see it." Change: cut. Saving: 65. **Do.**

## framework/skills/ui-design/SKILL.md

26. **Line 50.** "Give each effect a job ... The patterns to avoid are in references/smells.md." Change: "13. Apply the [test for each effect](references/smells.md#the-test-for-each-effect)." Saving: 122. Risk: an agent that does not open the link makes effects with no job. **Ask.**

## framework/skills/ui-notifications/SKILL.md

27. **Line 17.** "This skill gives the types. The project's pattern register ..." Change: "Use the `docs-project` skill for the pattern register." Line 45 keeps the read step. Saving: 119. **Do.**

## framework/skills/ui-navigation/SKILL.md

28. **Line 18.** "Before you build a behavior that repeats, read the project's ... pattern register ..." Change: shorten. Saving: 56. **Ask**: the saving is small.

## framework/skills/settings/SKILL.md

29. **Lines 19-26.** The field example. `references/register.md` has the same example. Change: one sentence and a link. Saving: 90. Risk: an agent uses a wrong path separator. **Ask.**

## framework/skills/ci/SKILL.md

30. **Line 42.** "An AI reviewer can read each pull request before the merge. Use it only when the owner selects it." Change: "Use AI review only when the owner selects it." Saving: 53. **Do.**

## framework/skills/ui-charts/SKILL.md

31. **Line 32.** "Setup picks one level from the project's goals and records it." Change: cut. Saving: 63. **Do.**

## framework/skills/lightroom-cloud-api/SKILL.md

32. **Line 28.** "Adobe can stop an undocumented API with no warning." Change: cut. Saving: 52. **Keep**: the reason stops an agent from using an undocumented API.

## framework/skills/preflight/SKILL.md

33. **Line 48.** "The script checks only the tools of the skills in `--skills` ..." Change: shorten. Saving: 54. **Do.**

## Controls that repeat in other files: recommendation Keep

A skill can load without the other copy, for example in a Codex run. Total saving: about 1.2 KB.

34. "Report PASS, FAIL, or NOT RUN with a reason.": thunderbird-addons, containers, lightroom-classic-plugins, ci, lightroom-cloud-api.
35. Security rules: javascript line 29, python line 28, php line 32, csharp line 22, react line 37, code-review line 23.
36. Approval: laravel line 30. Required checks: team-workflow line 92, web-testing line 24, performance line 27, ecwid line 30. Accessibility: ui-hierarchy line 36.
37. Guide precedence: css line 59, html lines 23-24.

## Scope decisions (owner, 2026-12-11)

- Code and data assets (`.js`, `.css`, `.json`, and others): out of scope.
- Hook messages in `framework/hooks/`: checked, all short and needed. No change.
- Examples: as long as clarity needs, no longer.

## Full skill survey (pass 2)

Done 2026-12-11: Codex applied 59 Do cuts; Claude read the full diff and reverted 5 that removed real rules (swift actor state across `await`, cli exit 0 after an error, docs-tasks copy the requirement text, docs-tasks write all tasks at the start, ecwid code restyle). Checks PASS. Saved so far: 7.5 KB (SKILL.md 3.9 KB, references 3.4 KB, template 0.2 KB).

### Ask items from the survey (owner decides)

Full text: `cleanup/survey2/batch*.md`, by ID.

**Owner decision 2026-12-11: Keep** each item that saves less than 100 bytes (18 items, about 1.2 KB): http-api-1, wordpress-2, javascript-1, javascript-2, php-2, site-operations-1, sql-2, lightroom-cloud-api-2, ui-notifications-2, swift-2, react-1, email-2, react-2, thunderbird-addons-1, settings-1, csharp-1, seo-1, docs-features-1. Closed. No change.

**Owner decision 2026-12-11: Keep** docs-incidents-2 and docs-incidents-3. The files load rarely. Closed. No change.

**Owner rule 2026-12-11 for swaps (code example to asset link):** do the swap when the reference already sends the agent to the asset. Then the agent usually loads both files, and the swap removes the second copy.

**css-1: Done.** Replaced the code blocks with a table of each layout, its use, and its classes. The table keeps the 16rem minimum, the 48rem breakpoint, and the span classes. Saved 1,059 bytes.

**ui-components-1, ui-charts-1, ui-charts-2, ui-navigation-1: Done.** Each asset holds the same values. Kept the two rules that the assets do not give: negative bars grow from the top, and the region's child needs `min-block-size: 0` and `overflow: hidden`.

- **ui-charts-1** (long example, 784 bytes). framework/skills/ui-charts/references/bar.md, lines 36-71. Change: replace with "Use the progress-list markup in [chart-template.html](../assets/chart-template.html) and its styles in [chart-template.css](../assets/chart-tem... Risk: An agent that skips the templates can omit `aria-hidden` on the decorative track or animate from the wrong edge on a right-to-left page.
- **ui-charts-2** (long example, 254 bytes). framework/skills/ui-charts/references/bar.md, lines 13-28. Change: replace with "Use the bar animation in [chart-template.css](../assets/chart-template.css). Set `transform-origin: center top` on negative bars." Risk: An agent that skips the template can omit `transform-box: fill-box`, which can make a bar grow from the wrong point.
- **http-api-1** (long example, 78 bytes). framework/skills/http-api/references/errors.md, lines 36-40. Change: replace with the following text Risk: An agent can report only the first invalid field if it copies the sample and misses the rule to list each field.
- **defects-1** (repeat, 111). framework/skills/defects/references/records.md, lines 11-12. Change: cut Risk: An agent that reads only `records.md` can open an unnecessary record or omit the cause and fix from the pull request.
- **wordpress-2** (repeat, 98). framework/skills/wordpress/references/frontend.md, lines 17-18. Change: cut Risk: An agent can treat a shortcode as specific to a theme and overlook the more direct placement rule in this reference.
- **javascript-1** (repeat, 72 bytes). framework/skills/javascript/references/performance.md, lines 12-14. Change: replace with "6. Follow the [DOM rules](browser.md#dom-and-events) for layout reads, listener and timer cleanup, and delegation in long lists." Risk: An agent that skips the link can miss the order of layout reads and writes or leave timers active after a page section is removed.
- **javascript-2** (repeat, 63 bytes). framework/skills/javascript/SKILL.md, lines 48-49. Change: cut Risk: An agent that skips the testing reference can miss the pointer to `web-testing`.
- **php-1** (long example, 129). framework/skills/php/references/coding-style.md, lines 46-49. Change: cut Risk: The PHPDoc example would lose the native signature that shows why it needs no `@param` or `@return` tags.
- **php-2** (repeat, 95). framework/skills/php/references/design.md, lines 57-57. Change: cut Risk: An agent could read a passing result as proof of good design. Lines 47 and 50 still assign design to `code-design` and describe the flags as items for review.
- **site-operations-1** (repeat, 93). framework/skills/site-operations/SKILL.md, lines 37-37. Change: cut Risk: An agent that looks only at the task table could miss the log template. The required log step still links to it at line 25.
- **sql-2** (long example, 44). framework/skills/sql/references/coding-style.md, lines 13-23. Change: replace with Risk: The shorter query still has stable ordering. It drops the example of using a unique ID as a tie-break when sorting by a date.
- **ui-components-1** (repeat, 827). framework/skills/ui-components/references/notice.md, lines 46-53. Change: replace with “Use the size and color values for each notice type in [notice.css](../assets/notice/notice.css).” Risk: An agent that skips the stylesheet can miss a size or color value. The contrast and target-size rules stay in the reference.
- **ui-navigation-1** (long example, 204). framework/skills/ui-navigation/references/nested-menu.md, lines 32-41. Change: replace with “See [sidebar.css](../assets/sidebar/sidebar.css) for the grid and transition rules.” Risk: An agent that uses nested groups outside the sidebar can miss the child overflow and minimum-size rules if it skips the stylesheet.
- **lightroom-cloud-api-2** (repeat, 44). framework/skills/lightroom-cloud-api/references/workflows.md, lines 43-43. Change: replace with “1. Each photo has JPEG renditions: `thumbnail2x` (320 pixels), `640`, `1280`, and `2048`.” Risk: An agent that reads only the workflow reference can select a larger rendition than the screen needs.
- **ui-notifications-1** (long example, 135 bytes). framework/skills/ui-notifications/references/banner.md, lines 9-13. Change: replace with “Use a banner for a state of the whole site or account, such as planned maintenance, a payment delay, or a trial ending.” Risk: The agent loses two examples of complete banner messages. Line 21 still specifies what the message must say.
- **apple-apps-1** (long example, 131 bytes). framework/skills/apple-apps/references/project-layout.md, lines 5-22. Change: replace with “The `OrderApp.xcodeproj` example puts feature code in `OrderApp/Features/Orders/`. It puts the local package in `Packages/OrderKit/`. It uses `... Risk: The agent could miss where several files belong if it reads the example and skips the rules below it.
- **docs-repository-1** (repeat, 106 bytes). framework/skills/docs-repository/SKILL.md, lines 16-16. Change: cut Risk: An agent that sees only the skill body could miss the `docs-features` direction in the description on line 3.
- **ui-notifications-2** (repeat, 65 bytes). framework/skills/ui-notifications/references/toast.md, lines 44-44. Change: replace with “There is no error type.” Risk: An agent that reads the toast reference alone may skip a toast for a blocking error without adding a notice box or inline error. `SKILL.md:41` still names both options.
- **swift-2** (long example, 54 bytes). framework/skills/swift/references/coding-style.md, lines 35-45. Change: replace with “Example paths include `Package.resolved`, `Sources/OrderKit/Orders/`, `Sources/OrderKit/Resources/`, and `Tests/OrderKitTests/Orders/`.” Risk: The agent loses the full paths for the example source and test files. Line 49 still gives both file names.
- **css-1** (long example, 1,124 bytes). framework/skills/css/references/flex-grid.md, lines 28-92. Change: replace with " Risk: An agent that skips the template could use the wrong breakpoint or miss the column span classes.
- **dependencies-1** (long example, 145 bytes). framework/skills/dependencies/references/report.md, lines 62-79. Change: replace with " Risk: An agent that copies the example without reading the checks could cite GitHub without naming its advisory database or omit the archive status.
- **react-1** (repeat, 76 bytes). framework/skills/react/references/components.md, lines 33-33. Change: cut Risk: An agent that reads only the reference could use a state-watching effect for an event. `framework/skills/react/SKILL.md:32` keeps the rule.
- **email-2** (repeat, 54 bytes). framework/skills/email/references/mailgun.md, lines 14-14. Change: cut Risk: An agent that reads only the Mailgun reference could send HTML alone. `framework/skills/email/SKILL.md:23` keeps the rule for each send.
- **react-2** (repeat, 41 bytes). framework/skills/react/references/components.md, lines 29-29. Change: replace with "External systems: subscriptions, timers, browser APIs, and third-party widgets." Risk: An agent that reads only the reference could miss the limit on when to use an effect.
- **docs-incidents-1** (long example, 523 bytes). framework/skills/docs-incidents/references/intake.md, lines 16-27. Change: replace with “Use the Report table in the [incident template](../assets/incident-template.md) for the facts to collect.” Risk: Without the examples, an agent can record a symptom without its error ID or omit which users are affected.
- **docs-incidents-2** (long example, 198 bytes). framework/skills/docs-incidents/assets/client-notice-resolved-template.md, lines 29-31. Change: cut Risk: An agent can omit a confirmed check of other sites, core files, or user accounts. Line 28 still asks for each check and its result.
- **docs-incidents-3** (long example, 195 bytes). framework/skills/docs-incidents/assets/client-notice-resolved-template.md, lines 22-24. Change: cut Risk: An agent can omit a completed containment action or its effect on the client. Line 21 still asks for each action.
- **ui-motion-1** (long example, 120 bytes). framework/skills/ui-motion/references/entrances.md, lines 53-63. Change: replace with “Use the Collection pattern on `.table-enter > tr[data-entering] > :is(td, th)`. In the keyframes, set only `opacity: 0` in `from`. Set `animati... Risk: An agent can omit `backwards` when it adapts the Collection example. Cells can then show before their stagger delay ends.
- **powershell-1** (long example, 102 bytes). framework/skills/powershell/references/scripting.md, lines 10-13. Change: cut Risk: An agent can copy the example and omit parameter help. The synopsis, usage example, and parameter declarations stay.
- **thunderbird-addons-1** (repeat, 71 bytes). framework/skills/thunderbird-addons/references/manifest.md, lines 61-61. Change: cut Risk: An agent choosing permissions can miss the manual review requirement until it reads the publishing reference.
- **ui-hierarchy-1** (long example, 456). framework/skills/ui-hierarchy/references/org-chart.md, lines 21-35. Change: replace with "Center each sibling list with flexbox. Stack the parent above the list in a positioned branch. Leave space above the list for the connectors. U... Risk: An agent must calculate the connector offsets and can leave gaps between lines.
- **ui-hierarchy-2** (long example, 131). framework/skills/ui-hierarchy/references/nested-cards.md, lines 18-32. Change: replace with "Use CSS Grid for child cards. Use `repeat(auto-fill, minmax(min(14rem, 100%), 1fr))` so the cards wrap on narrow screens. Reset the list spacin... Risk: An agent can omit the gap above the child list when it resets the list spacing.
- **settings-1** (repeat, 99). framework/skills/settings/SKILL.md, lines 28-28. Change: cut Risk: An agent that skips the register reference can leave the interface location empty for a deployment setting.
- **csharp-1** (long example, 62). framework/skills/csharp/references/coding-style.md, lines 34-49. Change: replace with "Example root files: `Product.slnx`, `global.json`, `Directory.Build.props`, `Directory.Packages.props`, and `.editorconfig`. Example matching f... Risk: An agent can miss where `Program.cs` goes without the API project example. The rule for `appsettings.json` stays below the example.
- **windows-apps-1** (long example, 133 bytes). framework/skills/windows-apps/references/coding-style.md, lines 17-33. Change: replace with "For example, put `App.xaml`, `App.xaml.cs`, and `Package.appxmanifest` in `src/Product.Desktop/`. The other projects are `src/Product.Core/`, `... Risk: An agent loses the visual example of a view beside its code-behind file. Line 36 keeps the rule.
- **seo-1** (repeat, 67 bytes). framework/skills/seo/references/structured-data.md, lines 11-11. Change: replace with "7. Check the syntax and the requirements with a validator." Risk: An agent that reads only the reference could promise a rich result. `SKILL.md:16` keeps the rule for all SEO tasks.
- **docs-features-1** (long example, 61 bytes). framework/skills/docs-features/SKILL.md, lines 86-88. Change: replace with "Give the agent the feature folder path and goal. Tell the agent to read the REQ first, build the requirements, and pass the QA and SEC cases." Risk: An agent could omit the exact REQ file name from the handoff. The naming rule remains at line 38.
