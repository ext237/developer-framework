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

**Supports:** [`php.md`](../framework/standards/agents/dev/technologies/php.md), [`laravel.md`](../framework/standards/agents/dev/technologies/laravel.md), [`python.md`](../framework/standards/agents/dev/technologies/python.md).

- [PHP-FIG PSR-12 code style](https://www.php-fig.org/psr/psr-12/)
- [Laravel 12.x Pint formatter](https://laravel.com/framework/docs/12.x/pint)
- [Python PEP 8 style guide](https://peps.python.org/pep-0008/)
- [Python Ruff formatter](https://docs.astral.sh/ruff/formatter/)

### WordPress

**Supports:** [`wordpress.md`](../framework/standards/agents/dev/technologies/wordpress.md).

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

**Supports:** [`javascript.md`](../framework/standards/agents/dev/technologies/javascript.md), [`typescript.md`](../framework/standards/agents/dev/technologies/typescript.md), [`react.md`](../framework/standards/agents/dev/technologies/react.md), [`css.md`](../framework/standards/agents/dev/technologies/css.md), [`html.md`](../framework/standards/agents/dev/technologies/html.md).

- [JavaScript ESLint camelcase rule (frozen; optional project convention)](https://eslint.org/docs/latest/rules/camelcase)
- [TypeScript ESLint naming convention](https://typescript-eslint.io/rules/naming-convention/)
- [Prettier configuration options](https://prettier.io/docs/options)
- [React Hooks rules](https://react.dev/reference/rules/rules-of-hooks)
- [CSS Stylelint rules](https://stylelint.io/user-guide/rules/)
- [MDN HTML code-example style (editorial reference)](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Code_style_guide/HTML)

### Apple, .NET, and command-line tools

**Supports:** [`swift.md`](../framework/standards/agents/dev/technologies/swift.md), [`csharp-dotnet.md`](../framework/standards/agents/dev/technologies/csharp-dotnet.md), [`windows.md`](../framework/standards/agents/dev/technologies/windows.md), [`powershell.md`](../framework/standards/agents/dev/technologies/powershell.md), [`shell.md`](../framework/standards/agents/dev/technologies/shell.md).

- [Swift API naming](https://www.swift.org/documentation/api-design-guidelines/)
- [Swift format configuration](https://github.com/swiftlang/swift-format)
- [C# identifier naming](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/coding-style/identifier-names)
- [.NET naming analyzer rules](https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/style-rules/naming-rules)
- [Windows XAML names](https://learn.microsoft.com/en-us/windows/apps/develop/platform/xaml/x-name-attribute)
- [PowerShell approved verbs](https://learn.microsoft.com/en-us/powershell/scripting/developer/cmdlet/approved-verbs-for-windows-powershell-commands)
- [Shell style guidance](https://google.github.io/styleguide/shellguide.html)
- [Shell formatter](https://github.com/mvdan/sh)

## Project Structure Standards

Sources for required directories, file locations, package resources, and project organization.

### PHP and Laravel

**Supports:** [`php.md`](../framework/standards/agents/dev/technologies/php.md), [`laravel.md`](../framework/standards/agents/dev/technologies/laravel.md).

- [PHP PSR-4 autoloading](https://www.php-fig.org/psr/psr-4/)
- [Composer package and autoload configuration](https://getcomposer.org/doc/04-schema.md)
- [Laravel migration filenames](https://laravel.com/framework/docs/12.x/migrations)
- [Laravel directory structure](https://laravel.com/framework/docs/12.x/structure)

### Python

**Supports:** [`python.md`](../framework/standards/agents/dev/technologies/python.md).

- [Python module naming, PEP 8](https://peps.python.org/pep-0008/)
- [Python source layout: src versus flat layout](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/)

### Apple platforms

**Supports:** [`swift.md`](../framework/standards/agents/dev/technologies/swift.md), [`ios.md`](../framework/standards/agents/dev/technologies/ios.md), [`macos.md`](../framework/standards/agents/dev/technologies/macos.md).

- [Creating Swift packages](https://developer.apple.com/documentation/xcode/creating-a-standalone-swift-package-with-xcode)
- [Swift package resources](https://developer.apple.com/documentation/packagedescription/resource)
- [Apple asset catalogs](https://developer.apple.com/documentation/xcode/managing-assets-with-asset-catalogs)
- [Apple application file locations](https://developer.apple.com/documentation/foundation/using-the-file-system-effectively)

### Web and TypeScript

**Supports:** [`react.md`](../framework/standards/agents/dev/technologies/react.md), [`typescript.md`](../framework/standards/agents/dev/technologies/typescript.md), [`html.md`](../framework/standards/agents/dev/technologies/html.md).

The React organization guide is archived background, not a current requirement.

- [Next.js routing filenames and layouts](https://nextjs.org/docs/app/getting-started/layouts-and-pages)
- [React file organization, archived guidance](https://legacy.reactjs.org/docs/faq-structure.html)
- [TypeScript declaration file configuration](https://www.typescriptlang.org/tsconfig/declaration.html)
- [TypeScript output directory configuration](https://www.typescriptlang.org/tsconfig/outDir.html)
- [Basic web filenames and folders](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Environment_setup/Dealing_with_files)

### Windows, .NET, and cross-platform files

**Supports:** [`csharp-dotnet.md`](../framework/standards/agents/dev/technologies/csharp-dotnet.md), [`windows.md`](../framework/standards/agents/dev/technologies/windows.md), [`powershell.md`](../framework/standards/agents/dev/technologies/powershell.md), [`logging.md`](../framework/standards/agents/dev/logging.md).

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

**Supports:** [`api.md`](../framework/standards/agents/dev/technologies/api.md), [`coding.md`](../framework/standards/agents/dev/coding.md).

The active API guide references OpenAPI 3.1.2. A newer edition does not automatically change the guide.

- [OpenAPI operation IDs](https://spec.openapis.org/oas/v3.1.2.html)
- [HTTP Semantics, RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html)

## Product UX/UI Standards

Sources for interface usability, accessible controls, responsive layout, and platform-specific design patterns.

### Web accessibility and interaction

**Supports:** [`accessibility.md`](../framework/standards/shared/accessibility.md), [`html.md`](../framework/standards/agents/dev/technologies/html.md), [`css.md`](../framework/standards/agents/dev/technologies/css.md).

WCAG contains measurable accessibility requirements. The other references provide interaction and usability guidance.

- [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- [W3C ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/)
- [Nielsen Norman Group usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/)

### Platform interfaces

**Supports:** [`ios.md`](../framework/standards/agents/dev/technologies/ios.md), [`macos.md`](../framework/standards/agents/dev/technologies/macos.md), [`windows.md`](../framework/standards/agents/dev/technologies/windows.md).

Use a platform's guidance only when that platform applies.

- [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/)
- [Microsoft Fluent 2 layout and spacing guidance](https://fluent2.microsoft.design/layout)

## Security and Privacy Standards

Sources for protecting user data, enforcing permissions, reviewing application security, and managing supply-chain risks.

### Application and API security

**Supports:** [`security.md`](../framework/standards/agents/dev/security.md), [`review.md`](../framework/standards/agents/security/review.md), [`api.md`](../framework/standards/agents/dev/technologies/api.md).

- [OWASP Application Security Verification Standard](https://asvs.owasp.org/)
- [OWASP API Security Top 10](https://api-security.owasp.org/)
- [NIST Secure Software Development Framework, SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final)

### Dependencies and supply chain

**Supports:** [`dependencies.md`](../framework/standards/shared/dependencies.md).

- [OWASP Software Supply Chain Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)

## Performance and Reliability Standards

Sources for performance measurements, browser responsiveness, resource budgets, and operational monitoring.

### Web performance and reliability

**Supports:** [`performance.md`](../framework/standards/shared/performance.md), [`html.md`](../framework/standards/agents/dev/technologies/html.md), [`css.md`](../framework/standards/agents/dev/technologies/css.md).

- [web.dev Core Web Vitals](https://web.dev/articles/vitals)
- [MDN web performance reference](https://developer.mozilla.org/en-US/docs/Web/Performance)
- [Google SRE monitoring guidance (foundational background)](https://sre.google/sre-book/monitoring-distributed-systems/)

## Testing and Quality Standards

Sources for testing procedures, continuous integration, and reliable verification evidence.

### Testing and CI

**Supports:** [`testing.md`](../framework/standards/agents/qa/testing.md), [`ci-checks.md`](../framework/standards/agents/supervisor/ci-checks.md), [`test-execution.md`](../framework/standards/shared/test-execution.md).

- [GitHub Actions workflow syntax (only for projects that choose GitHub CI)](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- [OWASP Web Security Testing Guide, stable v4.2](https://wstg.owasp.org/v4.2/)

## Documentation Standards

Sources for the wording and structure of written framework instructions.

### Technical language and Markdown

**Supports:** [`general-writing.md`](../framework/standards/shared/general-writing.md), [`technical-writing.md`](../framework/standards/shared/technical-writing.md), [`documentation.md`](../framework/standards/shared/documentation.md).

The framework is inspired by ASD-STE100. The references do not establish formal compliance. The official downloads site may deny automated requests; a 403 response from a checker is not proof that the official resource was removed.

- [ASD-STE100 official downloads](https://www.asd-ste100.org/STE_downloads.html)
- [CommonMark specification](https://spec.commonmark.org/)

## Agent Skills

- [Agent Skills specification](https://agentskills.io/specification)
- [OpenAI skill evaluation guidance](https://developers.openai.com/blog/eval-skills)

## Settings and operational lifecycle references

- Android settings patterns: https://developer.android.com/design/ui/mobile/guides/patterns/settings
- Apple settings guidance: https://developer.apple.com/design/human-interface-guidelines/settings
- GOV.UK tabs: https://design-system.service.gov.uk/components/tabs/
- W3C accessible tabs pattern: https://www.w3.org/WAI/ARIA/apg/patterns/tabs/
- OpenTelemetry signals and sampling: https://opentelemetry.io/docs/concepts/signals/ and https://opentelemetry.io/docs/concepts/sampling/
- Semantic Versioning 2.0.0: https://semver.org/spec/v2.0.0.html

These sources support general design concepts. The framework requirements and procedures are independently authored.
