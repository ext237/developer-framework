# Layout Research Notes

These official sources support the native directory choices in the development standards.
The standards use independent instructions, not copied source text.

- PHP PSR-4: https://www.php-fig.org/psr/psr-4/
- Composer autoloading: https://getcomposer.org/doc/04-schema.md
- Laravel migration filenames: https://laravel.com/framework/docs/12.x/migrations
- Laravel directory structure: https://laravel.com/framework/docs/12.x/structure
- Python module naming (PEP 8): https://peps.python.org/pep-0008/
- Python source layout: https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/
- Swift packages: https://developer.apple.com/documentation/xcode/creating-a-standalone-swift-package-with-xcode
- Swift resources: https://developer.apple.com/documentation/packagedescription/resource
- Apple asset catalogs: https://developer.apple.com/documentation/xcode/managing-assets-with-asset-catalogs
- Apple app file locations: https://developer.apple.com/documentation/foundation/using-the-file-system-effectively
- Next.js route file names: https://nextjs.org/docs/app/getting-started/layouts-and-pages
- React file organization: https://legacy.reactjs.org/docs/faq-structure.html
- TypeScript declaration filenames: https://www.typescriptlang.org/tsconfig/declaration.html
- TypeScript output layout: https://www.typescriptlang.org/tsconfig/outDir.html
- .NET namespace naming: https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/namespaces/
- .NET file-based programs: https://learn.microsoft.com/en-us/dotnet/core/sdk/file-based-apps
- WinUI application project: https://learn.microsoft.com/en-us/windows/apps/tutorials/winui-notes/project
- PowerShell approved verbs: https://learn.microsoft.com/en-us/powershell/scripting/developer/cmdlet/approved-verbs-for-windows-powershell-commands
- PowerShell module manifests: https://learn.microsoft.com/en-us/powershell/scripting/developer/module/how-to-write-a-powershell-module-manifest
- PowerShell module files: https://learn.microsoft.com/en-us/powershell/scripting/developer/module/understanding-a-windows-powershell-module
- Windows application data: https://learn.microsoft.com/en-us/windows/apps/develop/files/file-access-permissions
- .NET logging: https://learn.microsoft.com/en-us/aspnet/core/fundamentals/logging
- XDG user directories: https://specifications.freedesktop.org/basedir/
- Basic web filenames: https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Environment_setup/Dealing_with_files
- GitHub Actions workflow paths: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax

## Design decision

The active technology guides use native conventions where a tool defines them.
For optional application folders, the guides use one consistent default.
The project manager must approve changes to existing approved layouts.
The generic script detects common conflicts but cannot prove full layout compliance.

## Filename and placement rule types

- Platform rules are required by a selected compiler, runtime, package manager, or router.
- Project conventions choose a stable default when the tool permits several valid layouts.
- Existing approved names remain in use when they meet platform requirements.
- Native route, package, migration, and resource names require independent review.
- The layout checker does not validate all native filename rules.

## Identifier and formatter references

- PHP-FIG PSR-12: https://www.php-fig.org/psr/psr-12/
- Laravel Pint: https://laravel.com/docs/12.x/pint
- Python PEP 8: https://peps.python.org/pep-0008/
- Python Ruff formatter: https://docs.astral.sh/ruff/formatter/
- JavaScript ESLint naming: https://eslint.org/docs/latest/rules/camelcase
- TypeScript ESLint naming: https://typescript-eslint.io/rules/naming-convention/
- Prettier options: https://prettier.io/docs/options
- React Hooks: https://react.dev/reference/rules/rules-of-hooks
- Swift API naming: https://www.swift.org/documentation/api-design-guidelines/
- Swift format configuration: https://github.com/swiftlang/swift-format
- C# identifier names: https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/coding-style/identifier-names
- .NET naming analyzer: https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/style-rules/naming-rules
- PowerShell verbs: https://learn.microsoft.com/en-us/powershell/scripting/developer/cmdlet/approved-verbs-for-windows-powershell-commands
- Shell style: https://google.github.io/styleguide/shellguide.html
- Shell formatter: https://github.com/mvdan/sh
- CSS Stylelint: https://stylelint.io/user-guide/rules/
- HTML naming and style: https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Code_style_guide/HTML
- OpenAPI unique operation IDs: https://spec.openapis.org/oas/v3.1.2.html
- Windows XAML names: https://learn.microsoft.com/en-us/windows/apps/develop/platform/xaml/x-name-attribute

Use approved formatter versions rather than assuming these pages fix a tool version.
