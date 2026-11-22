# Layout Research Notes

These official sources support the native directory choices in the development standards.
The standards use independent instructions, not copied source text.

- PHP PSR-4: https://www.php-fig.org/psr/psr-4/index.html
- Composer autoloading: https://getcomposer.org/doc/04-schema.md
- Laravel directory structure: https://laravel.com/framework/docs/12.x/structure
- Python source layout: https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/
- Swift packages: https://developer.apple.com/documentation/xcode/creating-a-standalone-swift-package-with-xcode
- Swift resources: https://developer.apple.com/documentation/packagedescription/resource
- Apple asset catalogs: https://developer.apple.com/documentation/xcode/managing-assets-with-asset-catalogs
- Apple app file locations: https://developer.apple.com/documentation/foundation/using-the-file-system-effectively
- React file organization: https://legacy.reactjs.org/docs/faq-structure.html
- TypeScript output layout: https://www.typescriptlang.org/tsconfig/outDir.html
- WinUI application project: https://learn.microsoft.com/en-us/windows/apps/tutorials/winui-notes/project
- PowerShell module manifests: https://learn.microsoft.com/en-us/powershell/scripting/developer/module/how-to-write-a-powershell-module-manifest
- PowerShell module files: https://learn.microsoft.com/en-us/powershell/scripting/developer/module/understanding-a-windows-powershell-module
- Windows application data: https://learn.microsoft.com/en-us/windows/apps/develop/files/file-access-permissions
- .NET logging: https://learn.microsoft.com/en-us/aspnet/core/fundamentals/logging
- XDG user directories: https://specifications.freedesktop.org/basedir/
- GitHub Actions workflow paths: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax

## Design decision

The active technology guides use native conventions where a tool defines them.
For optional application folders, the guides use one consistent default.
The project manager must approve changes to existing approved layouts.
The generic script detects common conflicts but cannot prove full layout compliance.
