# Technical references for framework maintenance

This file lists sources behind the framework's recommendations for file locations, names, and code formatting.
It helps maintainers explain those recommendations and check whether they need updates.
It is not an installation guide or a second set of project rules.
The active instructions are in [the framework standards](../framework/standards/).

## What this file contains

- **How layout decisions work:** Which rules are mandatory and when project conventions apply.
- **File layout references:** Sources for folder structure, filenames, resources, and build-system requirements.
- **Naming and formatting references:** Sources for identifiers, code style, linters, and formatters.
- **How to maintain the references:** What to verify when a source or tool changes.

## How layout decisions work

Some filenames and locations are required by a compiler, runtime, framework, or build tool.
The framework follows those requirements.

Where the tool permits several layouts, the framework recommends a consistent default.
An existing project's approved layout remains in place if it meets the tool's requirements.
Changing that layout requires the project manager's approval.

The framework's generic layout checker can flag possible conflicts, such as duplicate folder names or case differences.
It cannot determine every language's naming rules or confirm that a project layout is valid.
A reviewer must check the relevant tool's requirements and the actual project configuration.

## File layout and filename references

These sources explain where applications, modules, assets, and configuration files belong.
Use the sources relevant to the technology being reviewed.

### PHP and Laravel

- [PHP PSR-4 autoloading](https://www.php-fig.org/psr/psr-4/)
- [Composer package and autoload configuration](https://getcomposer.org/doc/04-schema.md)
- [Laravel migration filenames](https://laravel.com/framework/docs/12.x/migrations)
- [Laravel directory structure](https://laravel.com/framework/docs/12.x/structure)

### Python

- [Python module naming, PEP 8](https://peps.python.org/pep-0008/)
- [Python source layout: src versus flat layout](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/)

### Apple platforms and Swift

- [Creating Swift packages](https://developer.apple.com/documentation/xcode/creating-a-standalone-swift-package-with-xcode)
- [Swift package resources](https://developer.apple.com/documentation/packagedescription/resource)
- [Apple asset catalogs](https://developer.apple.com/documentation/xcode/managing-assets-with-asset-catalogs)
- [Apple application file locations](https://developer.apple.com/documentation/foundation/using-the-file-system-effectively)

### Web applications and TypeScript

- [Next.js routing filenames and layouts](https://nextjs.org/docs/app/getting-started/layouts-and-pages)
- [React file organization, archived guidance](https://legacy.reactjs.org/docs/faq-structure.html)
- [TypeScript declaration file configuration](https://www.typescriptlang.org/tsconfig/declaration.html)
- [TypeScript output directory configuration](https://www.typescriptlang.org/tsconfig/outDir.html)
- [Basic web filenames and folders](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Environment_setup/Dealing_with_files)

### .NET, Windows, and PowerShell

- [.NET namespace naming](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/namespaces/)
- [.NET file-based programs](https://learn.microsoft.com/en-us/dotnet/core/sdk/file-based-apps)
- [WinUI application project structure](https://learn.microsoft.com/en-us/windows/apps/tutorials/winui-notes/project)
- [PowerShell approved verbs](https://learn.microsoft.com/en-us/powershell/scripting/developer/cmdlet/approved-verbs-for-windows-powershell-commands)
- [PowerShell module manifests](https://learn.microsoft.com/en-us/powershell/scripting/developer/module/how-to-write-a-powershell-module-manifest)
- [PowerShell module files](https://learn.microsoft.com/en-us/powershell/scripting/developer/module/understanding-a-windows-powershell-module)
- [Windows application data locations and permissions](https://learn.microsoft.com/en-us/windows/apps/develop/files/file-access-permissions)
- [.NET logging](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/logging)

### Cross-platform and repository tools

- [XDG user directories](https://specifications.freedesktop.org/basedir/)
- [GitHub Actions workflow paths](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)

## Identifier naming, code style, and formatter references

These sources support recommendations about code identifiers, style rules, and checking tools.
A style recommendation is not a reason to rename an existing public interface without approval.

### PHP and Python

- [PHP-FIG PSR-12 code style](https://www.php-fig.org/psr/psr-12/)
- [Laravel Pint formatter](https://laravel.com/docs/12.x/pint)
- [Python PEP 8 style guide](https://peps.python.org/pep-0008/)
- [Python Ruff formatter](https://docs.astral.sh/ruff/formatter/)

### Web, TypeScript, CSS, and APIs

- [JavaScript ESLint naming rule](https://eslint.org/docs/latest/rules/camelcase)
- [TypeScript ESLint naming convention](https://typescript-eslint.io/rules/naming-convention/)
- [Prettier configuration options](https://prettier.io/docs/options)
- [React Hooks rules](https://react.dev/reference/rules/rules-of-hooks)
- [CSS Stylelint rules](https://stylelint.io/user-guide/rules/)
- [HTML naming and style](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Code_style_guide/HTML)
- [OpenAPI operation IDs](https://spec.openapis.org/oas/v3.1.2.html)

### Apple, .NET, and Windows

- [Swift API naming](https://www.swift.org/documentation/api-design-guidelines/)
- [Swift format configuration](https://github.com/swiftlang/swift-format)
- [C# identifier naming](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/coding-style/identifier-names)
- [.NET naming analyzer rules](https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/style-rules/naming-rules)
- [Windows XAML names](https://learn.microsoft.com/en-us/windows/apps/develop/platform/xaml/x-name-attribute)

### Shell and PowerShell

- [PowerShell approved verbs](https://learn.microsoft.com/en-us/powershell/scripting/developer/cmdlet/approved-verbs-for-windows-powershell-commands)
- [Shell style guidance](https://google.github.io/styleguide/shellguide.html)
- [Shell formatter](https://github.com/mvdan/sh)

## Maintaining these references

1. Before changing framework guidance, read the applicable source and compare it with the active technology guide.
2. Check that the source applies to the project's language, framework, and tool versions.
3. Update a broken or superseded link when a current authoritative source is available.
4. In the change review, identify the source and explain which recommendation it supports.
5. Preserve existing approved behavior until a change has been reviewed and accepted.

**Formatter versions:** These links describe formatter behavior and configuration.
They do not select or pin a formatter version for a project.
Use the tool version and settings approved for that project.
Check documentation for that version before changing the framework's recommendation.
