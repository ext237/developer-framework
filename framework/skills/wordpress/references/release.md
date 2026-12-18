# Dependencies, build, and release

## Dependencies and build

The `php` skill's Composer rules apply. WordPress adds:

1. Prefer no runtime Composer packages. Other plugins can load conflicting versions of the same package.
2. Prefix the namespaces of approved runtime packages with an approved tool, to avoid those conflicts.
3. Ship `composer.json` when the distributed plugin includes Composer packages. Install with `composer install --no-dev` for a release.
4. Use npm and `@wordpress/scripts` for JavaScript and CSS tooling. Pin its version and commit `package-lock.json`.
5. Use `npm ci` in a release build.
6. Make each bundled library GPL-compatible and record it in the project's dependency list.
7. Ship the source of minified or built files, or link to it in `readme.txt`.
8. Exclude development files from the release package with `.distignore`.

## Documentation

1. Update `readme.txt` when behavior, requirements, or external services change.
2. Add a changelog entry to `readme.txt` for each release.
3. Document each public hook, shortcode attribute, and REST route for site developers.

## Deployment and recovery

Apply the `definition-of-done` skill's release rules. If the project uses the `site-operations` skill, use its backup and restore procedures.

1. Release the [reviewed and tested package](testing.md#deploy-to-a-test-site) only after all required checks pass. Record the package checksum and the tested commit.
2. Before a live deployment, back up the site files and database. Test the restore in a separate environment.
3. Keep the previous package. Document how to disable the change or reinstall the previous version.
4. If the deployment changes stored data, record how to recover it. Test recovery on staging before release.
5. If recovery uses a database restore, record which writes after the backup it would replace.
6. After the approved deployment, check the live workflows with the owner's approved checks.
7. Name the person responsible for maintenance. Rerun the cases that apply when the custom code, WordPress, PHP, or a dependency changes.

See the [WordPress backup handbook](https://developer.wordpress.org/advanced-administration/security/backup/).

## WordPress.org plugin distribution

Apply only when the plugin is distributed through WordPress.org.

1. License all code, data, and images under GPLv2 or later, or a GPL-compatible license. Declare the same license in the header and `readme.txt`.
2. Keep all code human-readable. Do not obfuscate.
3. Do not lock features behind payment, time limits, or quotas inside the plugin.
4. Do not contact external servers without explicit opt-in consent. Document each external service in `readme.txt` with links to its terms and privacy policy.
5. Do not load executable code from servers other than WordPress.org. Do not add update checks for your own server.
6. Do not add credit links to public pages unless the user turns them on.
7. Use `readme.txt`, not `readme.md`, with five tags or fewer. Validate it with the WordPress.org readme validator.
8. Increase the `Version` header for each release, and make the `readme.txt` stable tag match it.
9. Commit only release-ready code to the WordPress.org SVN repository.
10. Do not start the slug with another product's trademark. Choose the name with care: WordPress.org derives the slug from it and cannot change it after approval.

## WordPress.org theme distribution

Apply only when the theme is distributed through WordPress.org.

1. Pass Theme Check. See [testing.md](testing.md#theme-check).
2. Read the official [Theme Directory requirements](https://make.wordpress.org/themes/handbook/review/required/) before each submission. They change; do not rely on memory.
3. License the theme and all bundled fonts, images, and scripts under GPL-compatible licenses, and list them in `readme.txt`.
4. Increase the `Version` header in `style.css` for each release.
