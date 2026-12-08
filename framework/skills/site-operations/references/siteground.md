# SiteGround

Read this file before you connect to a site on SiteGround.

SiteGround has no API or MCP server for agents. An agent works on a SiteGround site through SSH, with WP-CLI and Git. Site Tools is the web control panel. The owner uses Site Tools for the actions that SSH cannot do.

## Connect with SSH

1. SiteGround accepts SSH keys only, on port 18765.
2. The owner makes a key pair in Site Tools > Devs > SSH Keys Manager. The owner saves the private key on the computer, with a passphrase.
3. The owner adds a host entry to `~/.ssh/config`. Then the agent uses a short name, and never sees the key:

```text
Host client-site
    HostName <host name from SSH Credentials in Site Tools>
    Port 18765
    User <user name from SSH Credentials in Site Tools>
    IdentityFile ~/.ssh/<key file>
```

4. Test the connection with a read-only command: `ssh client-site 'wp core version --path=<site path>'`.
5. WordPress sites are usually in `www/<domain>/public_html` in the account. Check the path with `ls` before the first WP-CLI command.

## What the agent can do with SSH

| Task | How |
| --- | --- |
| Check the site's health, and list updates | WP-CLI. See [wordpress.md](wordpress.md) |
| Update WordPress, plugins, and themes | WP-CLI, after a backup and the owner's approval |
| Export the database | `wp db export`, to a folder outside `public_html` |
| Read error logs | `tail` on the log file. Turn on the WordPress debug log only for a short time, and turn it off after. |
| Deploy code | Git, from the repository that Site Tools > Devs > Git sets up |
| List cron jobs | `crontab -l`, and `wp cron event list` |

## What the owner does in Site Tools

1. Makes and restores backups. Site Tools has automatic backups and on-demand backups.
2. Makes a staging copy, and pushes staging to the live site, when the plan has staging.
3. Changes DNS records, SSL certificates, email accounts, and PHP versions.
4. Adds collaborators, and SSH keys.
5. Clears the SiteGround cache, unless the Speed Optimizer plugin on the site does it.

The agent gives the owner the exact steps, and waits until the owner says that each step is done.

## Permissions in Claude Code

1. Leave each `ssh` command to ask for approval. Do not add an allow rule for all `ssh` commands.
2. An allow rule for one read-only command is acceptable, such as `Bash(ssh client-site 'wp plugin list*')`.
3. The framework's permission rules block reading `~/.ssh`. Keep that rule.
