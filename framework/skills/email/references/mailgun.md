# Mailgun

Read this file when you send, store templates, read logs, or connect an agent to Mailgun.

## Keys

1. A domain sending key can only send email for its one domain. Use it for websites and for scripts that only send.
2. The account key can do each action in the account. Give it to an agent only when the task needs more than sending, such as templates or logs. Ask the owner first.
3. Keep each key in an environment variable or a secrets store. Never put a key in the code, a prompt, a log, or Git.
4. Use the API address of the domain's region: `api.mailgun.net` in the US, or `api.eu.mailgun.net` in the EU.

## Send

1. Send the HTML and the plain-text version together.
2. To test the request with no delivery, add `o:testmode=yes`. Mailgun accepts the message, and does not deliver it.
3. Send a real test only to the owner's test addresses.
4. A send to a list, or to customers, needs the owner's approval for each send.

## Templates

1. Mailgun stores templates for each domain, with versions. Templates use a version of Handlebars, such as `{{first_name}}`.
2. Keep the source of each template in the project too. The template in Mailgun is a copy.
3. Run `check_email.py` on the HTML before you upload a new version.
4. Add a new version. Do not change the active version until the owner approves the test email.

## The Mailgun MCP server

Mailgun publishes an MCP server. It lets an agent send email, manage templates, lists, routes, and webhooks, and read logs and stats.

1. Install it only with the `dependencies` skill's report and the owner's approval. It runs on the owner's computer.
2. Use a key with the smallest access that the work needs.
3. With the server, an agent can send real email. Before each send, the agent shows the owner the recipients, the subject, and the template, and waits for approval.
4. Use it to read logs, check stats, find bounces, and upload template versions. These actions do not need a send.
5. An open or a click in the logs does not prove that a person read the email. Apple Mail Privacy Protection loads images, and AI agents open emails and follow links. Report opens and clicks as signals. Take the business result from the site or the store.
