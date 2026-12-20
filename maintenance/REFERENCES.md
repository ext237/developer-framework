# Framework standards references

This index lists sources used to check and update the framework's recommendations. It is not a second standards manual or setup guide.

A reference does not prove that its source was consulted when the original rule was written. Check the guide and Git history for original decision evidence.

## Contents

- [Code Syntax and Style Standards](#code-syntax-and-style-standards)
- [Project Structure Standards](#project-structure-standards)
- [API and Architecture Standards](#api-and-architecture-standards)
- [Product UX/UI Standards](#product-uxui-standards)
- [Security and Privacy Standards](#security-and-privacy-standards)
- [Performance and Reliability Standards](#performance-and-reliability-standards)
- [Testing and Quality Standards](#testing-and-quality-standards)
- [Documentation Standards](#documentation-standards)
- [Agent Skills](#agent-skills)
- [Agent harness and enforcement](#agent-harness-and-enforcement)
- [AI review in CI](#ai-review-in-ci)

## How to use this file

1. Choose the relevant subject and open its **Supports** link to the active framework guide.
2. Compare the cited source with the existing guidance before proposing a change.
3. Check the source's status, edition, and compatibility with the project's versions.
4. Edit the authoritative framework guide and seek the required review.
5. Add or remove references here only when their relationship to an active standard changes.

Where a tool requires a name or location, that requirement overrides optional project conventions. Do not change an approved project structure or public interface without authorization.

Formatter documentation does not select or pin a formatter version. Use the project's approved version and settings. Check documentation for that version before revising the standard.

This source index does not require GitHub CI or branch protections. The installing project selects its own workflow and enforcement controls. Laravel 12.x links illustrate that version's behavior, not a mandatory version for all projects. WordPress compatibility links describe the versions current when they were checked.

## Code Syntax and Style Standards

Sources for coding conventions, identifier naming, linters, and formatters.

### PHP and Python

**Supports:** [`php`](../framework/skills/php/SKILL.md), [`laravel`](../framework/skills/laravel/SKILL.md), [`python`](../framework/skills/python/SKILL.md).

- [PHP-FIG PSR-12 code style](https://www.php-fig.org/psr/psr-12/)
- [Laravel 12.x Pint formatter](https://laravel.com/framework/docs/12.x/pint)
- [Python PEP 8 style guide](https://peps.python.org/pep-0008/)
- [Python Ruff formatter](https://docs.astral.sh/ruff/formatter/)

### WordPress

**Supports:** [`wordpress`](../framework/skills/wordpress/SKILL.md).

- [WordPress PHP coding standards](https://developer.wordpress.org/coding-standards/wordpress-coding-standards/php/)
- [WordPress JavaScript coding standards](https://developer.wordpress.org/coding-standards/wordpress-coding-standards/javascript/)
- [WordPress CSS coding standards](https://developer.wordpress.org/coding-standards/wordpress-coding-standards/css/)
- [WordPress PHP documentation standards](https://developer.wordpress.org/coding-standards/inline-documentation-standards/php/)
- [WordPress Coding Standards for PHP_CodeSniffer](https://github.com/WordPress/WordPress-Coding-Standards)
- [WPCS customizable sniff properties](https://github.com/WordPress/WordPress-Coding-Standards/wiki/Customizable-sniff-properties)
- [Plugin header requirements](https://developer.wordpress.org/plugins/plugin-basics/header-requirements/)
- [Plugin review common issues](https://developer.wordpress.org/plugins/wordpress-org/common-issues/)
- [Detailed plugin guidelines](https://developer.wordpress.org/plugins/wordpress-org/detailed-plugin-guidelines/)
- [@wordpress/scripts package](https://developer.wordpress.org/block-editor/reference-guides/packages/packages-scripts/)
- [Plugin Check](https://github.com/WordPress/plugin-check)

### Web and TypeScript

**Supports:** [`javascript`](../framework/skills/javascript/SKILL.md), [`react`](../framework/skills/react/SKILL.md), [`css`](../framework/skills/css/SKILL.md), [`html`](../framework/skills/html/SKILL.md).

- [JavaScript ESLint camelcase rule (frozen; optional project convention)](https://eslint.org/docs/latest/rules/camelcase)
- [TypeScript ESLint naming convention](https://typescript-eslint.io/rules/naming-convention/)
- [Prettier configuration options](https://prettier.io/docs/options)
- [React Hooks rules](https://react.dev/reference/rules/rules-of-hooks)
- [CSS Stylelint rules](https://stylelint.io/user-guide/rules/)
- [MDN HTML code-example style (editorial reference)](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Code_style_guide/HTML)
- [Modern Web Guidance documentation](https://developer.chrome.com/docs/modern-web-guidance)
- [Modern Web Guidance package and agent workflow](https://github.com/GoogleChrome/modern-web-guidance)
- [Baseline browser support](https://web.dev/baseline)

### Apple, .NET, and command-line tools

**Supports:** [`swift`](../framework/skills/swift/SKILL.md), [`csharp`](../framework/skills/csharp/SKILL.md), [`windows-apps`](../framework/skills/windows-apps/SKILL.md), [`powershell`](../framework/skills/powershell/SKILL.md), [`shell`](../framework/skills/shell/SKILL.md).

- [Swift API naming](https://www.swift.org/documentation/api-design-guidelines/)
- [Swift format configuration](https://github.com/swiftlang/swift-format)
- [C# identifier naming](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/coding-style/identifier-names)
- [.NET naming analyzer rules](https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/style-rules/naming-rules)
- [Windows XAML names](https://learn.microsoft.com/en-us/windows/apps/develop/platform/xaml/x-name-attribute)
- [PowerShell approved verbs](https://learn.microsoft.com/en-us/powershell/scripting/developer/cmdlet/approved-verbs-for-windows-powershell-commands)
- [Shell style guidance](https://google.github.io/styleguide/shellguide.html)
- [Shell formatter](https://github.com/mvdan/sh)

### Lua

**Supports:** [`lua`](../framework/skills/lua/SKILL.md).

Use the manual for the host's Lua version.

- [Lua reference manuals, each version](https://www.lua.org/manual/)
- [Lua version history](https://www.lua.org/versions.html)
- [luacheck](https://github.com/lunarmodules/luacheck)
- [StyLua](https://github.com/JohnnyMorganz/StyLua)
- [busted](https://lunarmodules.github.io/busted/)

## Project Structure Standards

Sources for required directories, file locations, package resources, and project organization.

### PHP and Laravel

**Supports:** [`php`](../framework/skills/php/SKILL.md), [`laravel`](../framework/skills/laravel/SKILL.md).

- [PHP PSR-4 autoloading](https://www.php-fig.org/psr/psr-4/)
- [Composer package and autoload configuration](https://getcomposer.org/doc/04-schema.md)
- [Laravel migration filenames](https://laravel.com/framework/docs/12.x/migrations)
- [Laravel directory structure](https://laravel.com/framework/docs/12.x/structure)

### Python

**Supports:** [`python`](../framework/skills/python/SKILL.md).

- [Python module naming, PEP 8](https://peps.python.org/pep-0008/)
- [Python source layout: src versus flat layout](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/)

### Apple platforms

**Supports:** [`swift`](../framework/skills/swift/SKILL.md), [`apple-apps`](../framework/skills/apple-apps/SKILL.md).

- [Creating Swift packages](https://developer.apple.com/documentation/xcode/creating-a-standalone-swift-package-with-xcode)
- [Swift package resources](https://developer.apple.com/documentation/packagedescription/resource)
- [Apple asset catalogs](https://developer.apple.com/documentation/xcode/managing-assets-with-asset-catalogs)
- [Apple application file locations](https://developer.apple.com/documentation/foundation/using-the-file-system-effectively)

### Web and TypeScript

**Supports:** [`react`](../framework/skills/react/SKILL.md), [`javascript`](../framework/skills/javascript/SKILL.md), [`html`](../framework/skills/html/SKILL.md).

The React organization guide is archived background, not a current requirement.

- [Next.js routing filenames and layouts](https://nextjs.org/docs/app/getting-started/layouts-and-pages)
- [React file organization, archived guidance](https://legacy.reactjs.org/docs/faq-structure.html)
- [TypeScript declaration file configuration](https://www.typescriptlang.org/tsconfig/declaration.html)
- [TypeScript output directory configuration](https://www.typescriptlang.org/tsconfig/outDir.html)
- [Basic web filenames and folders](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Environment_setup/Dealing_with_files)

### Windows, .NET, and cross-platform files

**Supports:** [`csharp`](../framework/skills/csharp/SKILL.md), [`windows-apps`](../framework/skills/windows-apps/SKILL.md), [`powershell`](../framework/skills/powershell/SKILL.md), [`logging`](../framework/skills/logging/SKILL.md).

- [.NET namespace organization](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/namespaces/overview)
- [.NET file-based programs](https://learn.microsoft.com/en-us/dotnet/core/sdk/file-based-apps)
- [WinUI example project setup (tutorial, not a required layout)](https://learn.microsoft.com/en-us/windows/apps/tutorials/winui-notes/project)
- [PowerShell module manifests](https://learn.microsoft.com/en-us/powershell/scripting/developer/module/how-to-write-a-powershell-module-manifest)
- [PowerShell module files](https://learn.microsoft.com/en-us/powershell/scripting/developer/module/understanding-a-windows-powershell-module)
- [Windows application data locations and permissions](https://learn.microsoft.com/en-us/windows/apps/develop/files/file-access-permissions)
- [.NET logging](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/logging)
- [XDG Base Directory Specification (data, config, cache, state)](https://specifications.freedesktop.org/basedir/latest/)

## API and Architecture Standards

References for HTTP semantics, API contracts, and stable public interface identifiers.

### HTTP and API specifications

**Supports:** [`http-api`](../framework/skills/http-api/SKILL.md), [`code-design`](../framework/skills/code-design/SKILL.md).

The active API guide references OpenAPI 3.1.2. A newer edition does not automatically change the guide.

- [OpenAPI operation IDs](https://spec.openapis.org/oas/v3.1.2.html)
- [HTTP Semantics, RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html)

### Add-ons and plug-ins for host applications

**Supports:** [`thunderbird-addons`](../framework/skills/thunderbird-addons/SKILL.md), [`lightroom-classic-plugins`](../framework/skills/lightroom-classic-plugins/SKILL.md), [`lightroom-cloud-api`](../framework/skills/lightroom-cloud-api/SKILL.md).

The Lightroom Classic SDK Guide and API reference come with the SDK download from the Adobe Developer Console. The skill was checked against SDK 15.1 (December 2025). The SDK 15.3 changes come from plug-in developers' notes, not from Adobe.

- [Thunderbird add-on review policy (ATN)](https://thunderbird.github.io/atn-review-policy)
- [Thunderbird add-on reviewer guide](https://addons-reviewer-guide.thunderbird.net/)
- [Thunderbird MailExtensions](https://developer.thunderbird.net/add-ons/mailextensions)
- [Thunderbird WebExtension API documentation](https://webextension-api.thunderbird.net/)
- [Thunderbird Manifest V3 guide](https://webextension-api.thunderbird.net/en/mv3/guides/manifestV3.html)
- [Thunderbird Experiments](https://developer.thunderbird.net/add-ons/mailextensions/experiments)
- [Lightroom Classic SDK](https://developer.adobe.com/lightroom-classic/)
- [Lightroom cloud API documentation](https://developer.adobe.com/lightroom/lightroom-api-docs/getting-started/)
- [Lightroom cloud API documentation source](https://github.com/AdobeDocs/lightroom-public-apis)
- [Lightroom Classic SDK reference by a plug-in developer, for SDK 15.3 changes](https://github.com/kevinkiklee/adobe-plugin-skills)
- [Focus Points plug-in: log folders and command escapes](https://github.com/FocusPointsLrC/Focus-Points)
- [MIDI2LR plug-in: require, shutdown, and reload](https://github.com/rsjaffe/MIDI2LR)
- [Lightroom Classic plug-ins on Adobe Exchange](https://blog.developer.adobe.com/en/publish/2022/07/lightroom-classic-plugin-support-for-the-adobe-exchange-for-creative-cloud)

## Product UX/UI Standards

Sources for interface usability, accessible controls, responsive layout, and platform-specific design patterns.

### Web accessibility and interaction

**Supports:** [`html`](../framework/skills/html/SKILL.md), [`css`](../framework/skills/css/SKILL.md).

WCAG contains measurable accessibility requirements. The other references provide interaction and usability guidance.

- [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- [W3C ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/)
- [Nielsen Norman Group usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/)

### Platform interfaces

**Supports:** [`apple-apps`](../framework/skills/apple-apps/SKILL.md), [`windows-apps`](../framework/skills/windows-apps/SKILL.md).

Use a platform's guidance only when that platform applies.

- [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/)
- [Microsoft Fluent 2 layout and spacing guidance](https://fluent2.microsoft.design/layout)

### Brand content and generic interface patterns

**Supports:** [`brand`](../framework/skills/brand/SKILL.md), [`ui-design`](../framework/skills/ui-design/SKILL.md), [`ui-components`](../framework/skills/ui-components/SKILL.md), [`ui-hierarchy`](../framework/skills/ui-hierarchy/SKILL.md).

These are opinion pieces, not standards. They gave the lists of generic defaults and the rule that each effect needs a job. The rules and the wording in the skills are the framework's own.

- [Ahmad Shadeed, "Web personality": brand character and the common signs of generated sites](https://ishadeed.com/article/web-personality/)
- [birep, "LLM UI Smells": generic patterns in generated interfaces, with fixes](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb)
- [Erkam Yaman, "unslop-anything": an agent skill and a static detector for generic patterns in web and mobile code. Its rule list showed the gaps that the mobile, copy, and icon rows in `smells.md` fill. `references/detector.md` uses its `detect` command as an optional tool. Version 3.5.0 was checked](https://github.com/erkamyaman/unslop-anything)

### CSS timing and motion

**Supports:** [`css`](../framework/skills/css/SKILL.md), [`ui-motion`](../framework/skills/ui-motion/SKILL.md).

- [W3C CSS Easing Functions Level 2](https://www.w3.org/TR/css-easing-2/)
- [MDN, linear() CSS function](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/linear)
- [Chris Coyier, Overshooting 1.0 in linear() for Fun and Profit](https://blog.master.dev/overshooting-linear/): examples of small overshoots. They give feedback on state changes.

### Micro-interactions and the pattern register

**Supports:** [`ui-design`](../framework/skills/ui-design/SKILL.md), [`ui-notifications`](../framework/skills/ui-notifications/SKILL.md), the UX template in [`docs-features`](../framework/skills/docs-features/SKILL.md), and the pattern register in [`docs-project`](../framework/skills/docs-project/SKILL.md).

The first two sources gave three rules. The UX template describes each interaction in four parts. Each control gives feedback at once. A form can show its known rules while the user types. The other sources show how agent frameworks keep project decisions in files that each agent reads. The register, its status values, and the wording are the framework's own. Nothing is copied.

- [Interaction Design Foundation, "Micro-interactions in UX"](https://ixdf.org/literature/article/micro-interactions-ux)
- Dan Saffer, *Microinteractions: Designing with Details*, O'Reilly, 2013. The four parts: trigger, rules, feedback, and loops and modes.
- [Kiro steering files: files that each session reads. Kiro can make them from the code](https://kiro.dev/docs/steering/)
- [Soumyo Chaki, "The Secret Of Tomorrow: Moving Beyond Flat Design To Interactive Experiences", Smashing Magazine, 2026-12-11](https://www.smashingmagazine.com/2026/12/moving-beyond-flat-design-interactive-experiences/). It led to the general gesture rule and the no-shadow test in `ui-design`.
- [BMad Method: a UX specification and an architecture before development starts](https://github.com/bmad-code-org/BMAD-METHOD)
- [GitHub Spec Kit: a project constitution, then a specification for each feature](https://github.github.com/spec-kit/)

## Security and Privacy Standards

Sources for protecting user data, enforcing permissions, reviewing application security, and managing supply-chain risks.

### Application and API security

**Supports:** [`security-review`](../framework/skills/security-review/SKILL.md), [`http-api`](../framework/skills/http-api/SKILL.md).

- [OWASP Application Security Verification Standard](https://asvs.owasp.org/)
- [OWASP API Security Top 10](https://api-security.owasp.org/)
- [NIST Secure Software Development Framework, SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final)

### Dependencies and supply chain

**Supports:** [`security-review`](../framework/skills/security-review/SKILL.md).

- [OWASP Software Supply Chain Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)

### Security findings, validation, and full audits

**Supports:** [`security-review`](../framework/skills/security-review/SKILL.md) `references/validation.md` and `references/full-audit.md`, [`security-validator`](../framework/agents/security-validator/AGENT.md), and the coverage grid in [`definition-of-done`](../framework/skills/definition-of-done/SKILL.md) `references/coverage-runs.md`. Issues #46, #48, and #49.

- [Cloudflare, "Build your own vulnerability harness" (2026-06-18)](https://blog.cloudflare.com/build-your-own-vulnerability-harness). It is the source of these ideas. A finding names the attacker and the broken boundary. A finding has a proof-of-concept test and a proposed fix. A separate validator tries to disprove each finding and files no findings. A different model validates. A hunt with no result is shallow and runs again. A grid of code areas and attack types finds thin coverage. The framework adds the safeguards against a wrong rejection: Unconfirmed, owner-only rejection of high findings, and kept rejections. It also adds the planted weaknesses that measure misses. Cloudflare does not measure misses.
- [Cloudflare, "Open-sourcing the new security-audit skill" (2026-12-09)](https://blog.cloudflare.com/new-security-audit-skill/) and the [security-audit-skill repository](https://github.com/cloudflare/security-audit-skill) (MIT). Source of the full audit engine, its incremental mode, and its cost. Also the benchmark of 451 cases from 90 public advisories. `maintenance/evals/security-bench-sample.json` names 20 of the cases.

### Secrets

**Supports:** [`code-design`](../framework/skills/code-design/SKILL.md) "Secrets: hard rule", the CR16 check of `code-review` `scripts/check_diff.py`, and the secret scan in [`team-workflow`](../framework/skills/team-workflow/references/ci.md) and this repository's CI.

- [Gitleaks](https://github.com/gitleaks/gitleaks) (MIT). The full secret scan. The CR16 patterns are only a first check.
- [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)

## Performance and Reliability Standards

Sources for performance measurements, browser responsiveness, resource budgets, and operational monitoring.

### Web performance and reliability

**Supports:** [`html`](../framework/skills/html/SKILL.md), [`css`](../framework/skills/css/SKILL.md), [`performance`](../framework/skills/performance/SKILL.md).

- [web.dev Core Web Vitals](https://web.dev/articles/vitals)
- [MDN web performance reference](https://developer.mozilla.org/en-US/docs/Web/Performance)
- [Google SRE monitoring guidance (foundational background)](https://sre.google/sre-book/monitoring-distributed-systems/)

## Testing and Quality Standards

Sources for testing procedures, continuous integration, and reliable verification evidence.

### Testing and CI

**Supports:** [`web-testing`](../framework/skills/web-testing/SKILL.md), [`team-workflow`](../framework/skills/team-workflow/SKILL.md), [`definition-of-done`](../framework/skills/definition-of-done/SKILL.md).

- [GitHub Actions workflow syntax (only for projects that choose GitHub CI)](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- [OWASP Web Security Testing Guide, stable v4.2](https://wstg.owasp.org/v4.2/)
- [Ephyra, Datadog Labs](https://github.com/datadog-labs/ephyra) (MIT). Source of the idea in `definition-of-done` `references/coverage-runs.md`. Each run measures the code that no test reached. The next run changes its tests to reach that code. Failed inputs are kept and run first. Issue #45.
- [Chrome DevTools for agents](https://developer.chrome.com/docs/devtools/agents)
- [Chrome DevTools for agents server options](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/configuration.md)
- [Chrome DevTools for agents client setup](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/client-configurations.md)

## Documentation Standards

Sources for the wording and structure of written framework instructions.

### Technical language and Markdown

**Supports:** [`asd-ste100`](../framework/skills/asd-ste100/SKILL.md), [`docs-features`](../framework/skills/docs-features/SKILL.md), [`docs-repository`](../framework/skills/docs-repository/SKILL.md).

The framework is inspired by ASD-STE100. The references do not establish formal compliance. The official downloads site can deny automated requests; a 403 response from a checker is not proof that the official resource was removed.

- [ASD-STE100 official downloads](https://www.asd-ste100.org/STE_downloads.html)
- [CommonMark specification](https://spec.commonmark.org/)

### Project spec

**Supports:** [`docs-features` project spec](../framework/skills/docs-features/references/project.md).

Ideas only, in the framework's own words.

- [Shape Up, chapter 6: problem, appetite, rabbit holes, and no-gos in a pitch](https://basecamp.com/shapeup/1.5-chapter-06): non-goals with reasons. A ranked scope. The framework does not track budget.
- [Shape Up, chapter 5: risks and rabbit holes](https://basecamp.com/shapeup/1.4-chapter-05)
- [SVPG, product risk taxonomies](https://svpg.com/product-risk-taxonomies): the risk types value, usability, feasibility, and viability.
- [Premortem (Gary Klein, prospective hindsight)](https://en.wikipedia.org/wiki/Premortem): the required pre-mortem.
- [Working Backwards PR/FAQ templates, Colin Bryar](https://coda.io/@colin-bryar/working-backwards-how-write-an-amazon-pr-faq): start from the outcome for the customer.
- [Project charter contents](https://thedigitalprojectmanager.com/projects/scope-management/project-charter/): success criteria, assumptions, constraints, and a named decision maker.
- [GitHub Spec Kit](https://github.github.com/spec-kit/): a document before the plan. The framework has no separate constitution file.

### Feature spec

**Supports:** [`docs-features` requirements](../framework/skills/docs-features/references/feature-spec.md), [clarity check](../framework/skills/docs-features/references/clarity.md), [design document](../framework/skills/docs-features/references/design.md), and the [`defects`](../framework/skills/defects/SKILL.md) DEFECTS file.

Ideas only, in the framework's own words.

- [EARS: Easy Approach to Requirements Syntax (Mavin et al., RE 2009)](https://en.wikipedia.org/wiki/Easy_Approach_to_Requirements_Syntax): five requirement forms. "If, then" is kept for unwanted behavior.
- [INCOSE Guide to Writing Requirements v4](https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf): a rationale attribute for each requirement. The framework uses a **Why:** line only where the reason is not obvious.
- [Matt Wynne, Example Mapping](https://cucumber.io/blog/example-mapping-introduction) and [Specification by Example (Gojko Adzic)](https://en.wikipedia.org/wiki/Specification_by_example): key examples under each rule, and size signals.
- [GitHub Spec Kit templates](https://www.mintlify.com/github/spec-kit/advanced/templates): key entities, independent tests for each story, and a clarify step before the plan.
- [Malte Ubl, Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/): the DESIGN document sections, with alternatives considered.
- [Scott Hurff, the UI stack](https://www.scotthurff.com/posts/why-your-user-interface-is-awkward-youre-ignoring-the-ui-stack/): the partial state.
- [Birgitta Böckeler, Understanding Spec-Driven-Development](https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html): one process for each size of work is too heavy. So the DESIGN document is optional, with fixed triggers.
- [Ambig-SWE (arXiv 2502.13069)](https://arxiv.org/html/2502.13069v1) and [Orchid (arXiv 2604.21505)](https://www.alphaxiv.org/abs/2604.21505): models find their own gaps badly, and ambiguity lowers code quality. The clarity check uses a separate reader.
- [Constraint decay (arXiv 2605.06445)](https://arxiv.org/html/2605.06445): data-layer errors are the main cause of logic errors. The feature spec has a **Data** section.
- [GitHub Docs, repository security advisories](https://docs.github.com/en/code-security/concepts/vulnerability-reporting-and-management/repository-security-advisories): only public repositories have them. The one-time security defects check uses this.

### Task spec

**Supports:** [`docs-tasks` writing rules](../framework/skills/docs-tasks/references/write.md), [ready check](../framework/skills/docs-tasks/references/ready.md), [planning](../framework/skills/docs-tasks/references/plan.md), and the [hand-back checker](../framework/skills/team-workflow/scripts/check_handback.py).

Ideas only, in the framework's own words.

- [What Makes a GitHub Issue Ready for Copilot? (arXiv 2512.21426)](https://arxiv.org/html/2512.21426): self-contained, narrow tasks with expected and edge behavior merge more often.
- [ORACLE-SWE (arXiv 2604.07789)](https://arxiv.org/html/2604.07789v1): a failing test with its run command is the most useful fact for an agent. The task author writes the tests, and the task has a **Run:** line.
- [Are "Solved Issues" in SWE-bench Really Solved Correctly? (arXiv 2503.15223)](https://arxiv.org/abs/2503.15223): a patch can pass its own tests and fail other tests. The task has **Keep working**.
- [All Smoke, No Alarm (arXiv 2606.18168)](https://arxiv.org/html/2606.18168v1): most agent test files have weak assertions. The hand-back checker warns for a test with no assertion.
- [ImpossibleBench (arXiv 2510.20270)](https://arxiv.org/abs/2510.20270): agents edit or skip tests to pass. The acceptance tests are protected.
- [Security requirements at generation time (arXiv 2610.10659)](https://arxiv.org/pdf/2610.10659) and [SusVibes (arXiv 2512.03262)](https://arxiv.org/abs/2512.03262): exact controls make agent code more secure. General reminders do not. The task has **Controls** with exact values, and no general phrases.
- [Microsoft DS_130](https://microsoft.github.io/zerotrustassessment/docs/workshop-guidance/devsecops/DS_130) and [SEI, rejection criteria](https://www.sei.cmu.edu/blog/malicious-user-stories-rejection-criteria-and-the-new-business-value/): security acceptance criteria in each work item, with what must be refused.
- [Evaluating AGENTS.md (arXiv 2602.11988)](https://arxiv.org/abs/2602.11988) and [Chroma, Context Rot](https://research.trychroma.com/context-rot): more context is not better. A task does not repeat `AGENTS.md` or a skill.
- [Guardrails Beat Guidance (arXiv 2604.11088)](https://arxiv.org/html/2604.11088): "do not" facts help agents most. The task writes limits as facts.
- [Where Do AI Coding Agents Fail? (arXiv 2601.15195)](https://arxiv.org/html/2601.15195) and [Google, Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html): large changes and failed checks lower acceptance. The size flag.
- [Mike Cohn, SPIDR](https://www.mountaingoatsoftware.com/blog/five-simple-but-powerful-ways-to-split-user-stories) and [Bill Wake, INVEST and SMART](https://xp123.com/?p=67): split by result. A spike is its own task type.
- [Chromium CL tips](https://chromium.googlesource.com/chromium/src/+show/278fd13f92cd28348c76ddda3e47dbf94de7d8fa/docs/cl_tips.md): one type of change in each change. A refactor and a behavior change are separate tasks.
- [GitHub Spec Kit tasks command](https://www.mintlify.com/github/spec-kit/commands/tasks): tasks that can run at the same time. The framework finds them with a script, not a mark.
- [GOV.UK, accessibility acceptance criteria](https://insidegovuk.blog.gov.uk/2018/01/24/improving-accessibility-with-accessibility-acceptance-criteria/) and [Section508.gov, Ready and Done](https://www.section508.gov/develop/integrate-section-508-in-agile-sprint/): specific accessibility results in each work item. The **Accessibility** control.
- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system): each delegated task has four parts. They are the objective, the output, the tools, and the boundaries.
- [O'Reilly Radar, The right amount of spec](https://oreilly.com/radar/the-right-amount-of-spec-for-agentic-development): old specs mislead. A Done task is a frozen record.

## Email

**Supports:** [`email`](../framework/skills/email/SKILL.md).

The email support facts change as email apps change. Check Can I Email before a rule changes.

- [Can I Email: HTML and CSS support in email apps](https://www.caniemail.com/)
- [Litmus: how Gmail clips large messages](https://www.litmus.com/blog/how-to-keep-gmail-from-clipping-your-emails)
- [Juice CSS inliner](https://github.com/Automattic/juice)
- [Premailer](https://github.com/premailer/premailer)
- [Mailgun API reference: regions, keys, and sending](https://documentation.mailgun.com/docs/mailgun/api-reference)
- [Mailgun MCP server](https://documentation.mailgun.com/docs/mailgun/mcp)
- [Mailgun: Gmail and Yahoo sender rules](https://mailgun.com/blog/deliverability/gmail-yahoo-webinar-key-takeaways)
- [RFC 8058: one-click unsubscribe](https://www.rfc-editor.org/rfc/rfc8058.html)
- [Practical Ecommerce: email marketing faces an AI gatekeeper (2026-12-10)](https://www.practicalecommerce.com/email-marketing-faces-an-ai-gatekeeper). Source of the AI reader rules.
- [Cordial and Dynata survey on AI access to email, summary by The Agile Brand Guide](https://agilebrandguide.com/cordial-navigating-the-ai-augmented-inbox-key-insights-for-marketers/)
- [Google: email annotations for the Promotions tab](https://developers.google.com/workspace/gmail/promotab/build-email-annotations)
- [Google: schema.org markup in emails](https://developers.google.com/schemas/)
- [Google Workspace Updates: Gmail AI Inbox for paid Workspace users (2026-10-15)](https://workspaceupdates.googleblog.com/2026/10/gmails-ai-inbox-is-rolling-out-to-paid-Workspace-users.html)

## Ecwid

**Supports:** [`ecwid`](../framework/skills/ecwid/SKILL.md).

- [Ecwid: storefront customization options](https://docs.ecwid.com/storefronts/get-started/storefront-customization-options)
- [Ecwid: "Page is loaded" events in the JS API](https://docs.ecwid.com/storefronts/track-storefront-events/page-is-loaded-events)
- [Ecwid: app settings, access tokens, and scopes](https://docs.ecwid.com/develop-apps/app-settings)
- [Ecwid: REST API overview and rate limit](https://docs.ecwid.com/api-reference)
- [Ecwid: CSS for certain pages only](https://support.ecwid.com/hc/en-us/articles/207101429)
- [Ecwid: design settings on a WordPress site](https://support.ecwid.com/hc/en-us/articles/360000635709)
- [Ecwid by Lightspeed Ecommerce Shopping Cart, the WordPress plugin](https://wordpress.org/plugins/ecwid-shopping-cart/)

## Site operations

**Supports:** [`site-operations`](../framework/skills/site-operations/SKILL.md).

- [SiteGround: SSH with keys, on port 18765](https://www.siteground.com/kb/what-is-ssh)
- [SiteGround: connect to a site with SSH](https://www.siteground.com/kb/access-site-ssh-connection)
- [SiteGround: Site Tools SSH, Git, and cron articles](https://www.siteground.com/kb/category/tools/)
- [SiteGround: WP-CLI on each server](https://eu.siteground.com/blog/wp-cli)
- [WP-CLI commands](https://developer.wordpress.org/cli/commands/)
- [InstaWP comparison of hosts with MCP servers (October 2026; a competitor of SiteGround)](https://instawp.com/best-wordpress-hosting-with-mcp/)

## Agent Skills

**Supports:** [`skill-format.md`](../framework/skill-format.md), [`dependencies`](../framework/skills/dependencies/SKILL.md), the version rules in the [AGENTS template](../setup/templates/AGENTS-template.md), and the `CLAUDE.md` import in [`install.py`](../setup/install.py).

- [Agent Skills specification](https://agentskills.io/specification)
- [OpenAI skill evaluation guidance](https://developers.openai.com/blog/eval-skills)
- [UX Collective, "The human-centered approach designers bring to AI evals": test with untidy requests. Rank failures by their effect on users. It gave the untidy cases and the `severity` field in `maintenance/evals/cases.json`](https://uxdesign.cc/the-human-centered-approach-designers-bring-to-ai-evals-bb92a2244265)
- [Nielsen Norman Group, "Severity Ratings for Usability Problems": the 0 to 4 scale that the `severity` field uses](https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/)
- [Flavio Copes, "Framework agent skills": version-matched documents in packages, and upgrade checklists](https://flaviocopes.com/framework-agent-skills/)
- [Claude Code: how Claude Code reads CLAUDE.md and AGENTS.md](https://code.claude.com/docs/en/memory)

## Agent harness and enforcement

**Supports:** [`framework/hooks/`](../framework/hooks/), the Lessons section in the [AGENTS template](../setup/templates/AGENTS-template.md), and the hooks in [`install.py`](../setup/install.py).

- [LogRocket, "Build a Claude Code harness with hooks and tests"](https://blog.logrocket.com/build-claude-code-harness-hooks-and-tests/)
- [Claude Code hooks reference](https://code.claude.com/docs/en/hooks). A PostToolUse hook records reads of the pattern register for the guard.
- [Claude Code permission rules](https://code.claude.com/docs/en/permissions)

## Model tiers

**Supports:** the `usage-log` hook in [`hooks.py`](../framework/hooks/hooks.py), [`usage_report.py`](../framework/skills/team-workflow/scripts/usage_report.py), [`framework/agents/models.json`](../framework/agents/models.json), [`build_agents.py`](../framework/agents/build_agents.py), [`docs-tasks/references/tiers.md`](../framework/skills/docs-tasks/references/tiers.md), and "Model tiers" in [`team-workflow`](../framework/skills/team-workflow/SKILL.md).

- [Claude Code subagents: the `model` field accepts an alias, a full model ID, or `inherit`](https://code.claude.com/docs/en/sub-agents)
- [Codex subagents: a custom agent file can set `model` and `model_reasoning_effort`](https://developers.openai.com/codex/subagents)
- [Codex models: the model names for `models.json`](https://developers.openai.com/codex/models)
- [Claude Code hooks: the SubagentStop input gives `agent_id` and `agent_transcript_path` from version 2.0.42](https://code.claude.com/docs/en/hooks)
- [Codex hooks](https://developers.openai.com/codex/hooks). The usage report reads the Codex session files instead. The format was checked with Codex CLI 0.174.
- [Ollama Anthropic compatibility, from version 0.14](https://docs.ollama.com/api/anthropic-compatibility)
- [Ollama: Claude Code with a local model](https://docs.ollama.com/integrations/claude-code)
- [Randal S. Olson, "Superpowers plugin for coding agents", 2026-12-12](https://www.randalolson.com/2026/12/12/superpowers-plugin-coding-agent). The study ran a plan-first plugin on 42 issues. It used three Codex models. The process lowered the solve rate of the two strong models and raised the rate of the weak model. It also increased the cost of each model. The study did not test each step separately. Issue #55 uses it for the tier rules. Task files give expectations. Only the low tiers get a guided process.

## AI review in CI

**Supports:** [`ci/references/ai-review.md`](../framework/skills/ci/references/ai-review.md), [`ci/assets/ai-review-instructions-template.md`](../framework/skills/ci/assets/ai-review-instructions-template.md), [`team-workflow/references/ci.md`](../framework/skills/team-workflow/references/ci.md), and step 12 of [`code-review`](../framework/skills/code-review/SKILL.md).

- The Faction Group LLC, a video on AI review in pull requests. The owner supplied its advice in December 2026. It gave three steps. Add an AI reviewer to each pull request. Tell it to find production defects, not style. Stop the merge on its severe findings. The framework rules are rewritten, not copied.
- [Claude Code GitHub Actions](https://code.claude.com/docs/en/github-actions)
- [Claude Code GitHub Action inputs and structured output](https://github.com/anthropics/claude-code-action/blob/main/docs/usage.md)
- [Claude Code GitHub Action security](https://github.com/anthropics/claude-code-action/blob/main/docs/security.md)
- [Claude Code Code Review](https://code.claude.com/docs/en/code-review)
- [CodeRabbit path instructions](https://docs.coderabbit.ai/configuration/path-instructions)
- [CodeRabbit request changes workflow](https://docs.coderabbit.ai/pr-reviews/request-changes-workflow)
- [Sourcery code reviews](https://docs.sourcery.ai/Code-Review)
- [GitHub about protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)

## Settings and operational lifecycle references

- Android settings patterns: https://developer.android.com/design/ui/mobile/guides/patterns/settings
- Apple settings guidance: https://developer.apple.com/design/human-interface-guidelines/settings
- GOV.UK tabs: https://design-system.service.gov.uk/components/tabs/
- W3C accessible tabs pattern: https://www.w3.org/WAI/ARIA/apg/patterns/tabs/
- OpenTelemetry signals and sampling: https://opentelemetry.io/docs/concepts/signals/ and https://opentelemetry.io/docs/concepts/sampling/
- Semantic Versioning 2.0.0: https://semver.org/spec/v2.0.0.html

These sources support general design concepts. The framework requirements and procedures are independently authored.
