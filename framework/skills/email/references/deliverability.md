# Deliverability: get email to the inbox

Read this file when you set up a sending domain, or when email goes to spam or does not arrive.

## Set up a sending domain

1. Send from a subdomain, such as `mg.example.com`. Mailgun recommends it. Problems with marketing email then do not hurt the main domain.
2. Add the DNS records that Mailgun gives for the domain: SPF, DKIM, and the tracking record. Add them where the domain's DNS is managed, such as SiteGround or the domain registrar.
3. Publish one SPF record for each name. Two SPF records for the same name make SPF fail.
4. Publish a DMARC record at `_dmarc` of the main domain. Start with `p=none` and an address for reports. Change to `quarantine` or `reject` only when the reports show that each sending service passes.
5. Make sure that the From address uses the domain that DKIM signs, or its main domain. DMARC needs this alignment.
6. Wait until Mailgun shows the domain as verified. Then send a test, and read the headers.

## Rules from Gmail and Yahoo

Gmail and Yahoo have rules for each sender, and stricter rules for bulk senders: 5,000 messages or more each day to their addresses.

1. Each sender: SPF or DKIM passes.
2. Bulk senders: SPF and DKIM pass, and DMARC is published, with `p=none` or stricter.
3. Marketing email: one-click unsubscribe with the `List-Unsubscribe` and `List-Unsubscribe-Post` headers (RFC 8058). Remove the reader from the list within 2 days.
4. Keep spam complaints under 0.3%. Aim for under 0.1%.

## When email does not arrive

1. Read the Mailgun logs for the message: accepted, delivered, failed, or rejected. The log gives the reason.
2. A permanent failure puts the address on a suppression list. Mailgun does not send to it again. Do not remove an address from the list without the owner's approval.
3. Check the headers of a delivered test email: SPF, DKIM, and DMARC.
4. Check that the domain is not on a blocklist.
5. For a contact form on a website: the form sends through Mailgun with an authenticated domain. It does not use the web server's own mail function.

## WordPress sites

1. Send WordPress email through Mailgun with a plugin, such as Mailgun's own plugin or an SMTP plugin. Use a domain sending key.
2. Send a test from the plugin, and then submit each form on the site.
3. Put the key in `wp-config.php` or the plugin settings. Never put it in the theme or in Git.
