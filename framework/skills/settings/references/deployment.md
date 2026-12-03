# Deployment configuration

**Goal:** the product starts only with a valid configuration, and no secret is in the code or the repository.

## Rules

1. List each configuration key in the register, with the Deployment scope.
2. Keep secrets apart from other settings. Get them from the platform's secret store or from environment variables that the deployment sets.
3. Never commit a secret. Commit a sample file, such as `.env.example`, with sample values and a comment for each key.
4. Check the configuration when the product starts. Stop with a clear error when a required key is missing or not valid.
5. Do not print a secret in an error message or a log. Print the key name only.
6. Give each environment its own values: development, test, staging, and production.
7. Say in the register if a change needs a restart or a reload.
8. Only the operators that the owner names can change production configuration. Record each production change.
9. Use the platform's usual configuration method, such as `wp-config.php` for WordPress or `config/` files for Laravel.

## Secrets

1. Show a stored secret only as a mask, such as `****abcd`, or as "Set" or "Not set".
2. Give a way to replace, revoke, or rotate each secret.
3. When a secret leaks, rotate it first. Then remove it from the files and the history.

The `security-review` skill checks for secrets in the code and the history.
