# Naming, formatting, and layout

Framework skills (WordPress, Laravel) can replace this file's rules for their own files. Check the framework skill first.

## Formatting

1. Follow [PSR-12](https://www.php-fig.org/psr/psr-12/) or its successor [PER Coding Style](https://www.php-fig.org/per/coding-style/).
2. Four spaces for indentation, no tabs.
3. Add `declare(strict_types=1);` to every first-party PHP file.
4. Let the formatter decide braces, import order, line wrapping, and quotes. Do not format by hand.

## Names

| Element | Form | Example |
| --- | --- | --- |
| Class, interface, trait, enum | `PascalCase` noun | `InvoiceApprovalPolicy` |
| Method, function, variable | `camelCase`; verbs for actions | `approveInvoice()`, `$approvedCount` |
| Constant | `UPPER_SNAKE_CASE` | `MAX_BATCH_SIZE` |
| Boolean | Names the true condition | `$canApprove`, `$isActive` |
| Value object | Its domain meaning | `InvoiceReference` |
| Exception | The failure | `InvoiceNotFoundException` |

1. Use precise nouns for returned values and action verbs for commands.
2. No Hungarian notation, redundant type suffixes, or single-letter domain names.
3. Keep names required by an interface, trait, or external API.

## PHPDoc

1. Add PHPDoc to each named function and method, and to each nontrivial class (state its responsibility).
2. Describe the observable result in the first sentence.
3. Document authorization, side effects, concurrency, and transactions when they apply.
4. Use `@param` and `@return` only when native types cannot show the full contract. Use `@throws` for expected exceptions.
5. Explain why, not what. Do not repeat the function name or types.
6. Remove comments that no longer match the code.
7. Write the comment text with the `asd-ste100` skill's `references/comments.md` rules.

```php
/**
 * Approves an invoice after the current actor passes an authorization check.
 *
 * Records the approved state in the same transaction as the audit event.
 *
 * @throws AuthorizationException If the actor cannot approve this invoice.
 * @throws InvoiceVersionConflict If another request changed the invoice.
 */
public function approveInvoice(ApproveInvoiceRequest $request): Invoice
{
    return $this->invoiceService->approve($request);
}
```

## File layout (standalone projects)

```text
composer.json, composer.lock   Package root.
public/index.php               Front controller; the only web-served PHP.
public/assets/                 Static images and fonts.
src/                           Autoloaded classes, PSR-4.
templates/                     Server templates.
config/                        Non-secret settings.
database/migrations/           SQL migrations, when no tool owns them.
tests/                         Mirrors src/: tests/Orders/OrderServiceTest.php
```

1. Map namespaces to paths with PSR-4. Name each class file for its class: `OrderService.php`.
2. Keep the namespace prefix and base directory set in `composer.json`.
3. Do not create parallel `classes/`, `includes/`, and `lib/` roots.
4. Keep uploads, runtime state, logs, and caches outside tracked source and outside `public/`.
5. Commit `composer.json` and `composer.lock` (for applications). Ignore `vendor/` and local test output.
6. Set the target PHP version in `composer.json` (`config.platform.php`) and match it to production.

## Run the checks

Copy [../assets/phpcs.xml.dist](../assets/phpcs.xml.dist) and [../assets/.editorconfig](../assets/.editorconfig) to the project root, after human approval of PHP_CodeSniffer as a development dependency.

```sh
vendor/bin/phpcs                       # formatting, check mode
vendor/bin/phpcbf                      # fix formatting, then review the diff
php <skill-path>/scripts/check_php_structure.php <changed-php-paths>
```

Run PHPStan or Psalm at the project's configured level when the project uses one.
Any nonzero exit code is a failure.
