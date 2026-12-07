# Upgrade a framework or a major version

Use this procedure for a major version of a dependency, or an upgrade of a framework or a platform. Examples: Laravel 11 to 12, Drupal 9 to 10, a new Lightroom Classic SDK, or a Thunderbird ESR.
An upgrade table changes each breaking change into a search, a fix, and a check. The same table works again for the next project.

## Procedure

1. Read the installed version from the lock file or the manifest. Write the current version and the target version.
2. Find the official upgrade guide and the release notes for each major version between the two. Use the documents in the package when it has them. Do not upgrade over more than one major version in one step, unless the upgrade guide says that you can.
3. Write the upgrade table, as in the example below. Make one row for each breaking change that can apply to the project.
4. Give the dependency report from [report.md](report.md), and wait for the owner's approval.
5. For each row, run the search, and list each result. A row with no results needs no change. Record "0 results".
6. Change the code for one row, or one group of related rows, at a time. Run the tests after each group.
7. Run each search again. A search for a removed API must find 0 results.
8. Run the full test suite, and do the manual checks for the parts that have no automated test.
9. Put the upgrade table, with the results, in the pull request.

## Upgrade table

| Breaking change | Search | Before | After | Check |
| --- | --- | --- | --- | --- |
| `Astro.glob()` removed | `rg "Astro\.glob\("` | `Astro.glob("./posts/*.md")` | `getCollection("posts")` | 0 results, and the blog list page shows the posts |

1. Write a search that finds each use. Use `rg` with a fixed string or a regular expression. Include the file types that can use the API, such as templates and configuration files.
2. Copy the before and after code from the upgrade guide. Do not write them from memory.
3. Write a check that proves the change: a search result, a test, or a manual step.

## Stop conditions

Stop, and ask the owner, when:

1. The upgrade guide is not available for a version step.
2. A dependency of the project does not support the target version.
3. A breaking change has no search, because the change is in behavior and not in code. Add a test for the behavior first.
