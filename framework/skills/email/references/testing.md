# Test an email before a send

Read this file before the first send of a new email design, and before a send to a list.

## 1. Check the code

```sh
python3 -I .agents/skills/email/scripts/check_email.py [--marketing] <file.html>
```

The checker finds code that email apps remove or ignore, a size over the Gmail limit, and missing alt text. It does not show the email in an email app.

Then read the text that an AI reader or a reader with images off gets:

```sh
python3 -I .agents/skills/email/scripts/check_email.py --text <file.html>
```

The offer and the action must be clear from this text alone.

## 2. Send test emails

Send the email to the owner's test addresses only. Use the same sending service and domain as the real send.

| Email app | Why |
| --- | --- |
| Gmail on the web, and the Gmail app on a phone | The most common app. It removes some CSS, and cuts off a large message. |
| Classic Outlook for Windows | It uses a word processor engine. Tables and widths break here first. |
| New Outlook or Outlook on the web | A different engine from classic Outlook |
| Apple Mail on a Mac and on an iPhone | Many readers. It changes colors in the dark theme. |
| One more app that the readers use, such as Yahoo Mail | Ask the owner which apps the readers use |

For each test email, check:

1. The layout at full width and on a phone.
2. The dark theme.
3. The email with images off.
4. Each link and each button.
5. The plain-text version.
6. The headers: SPF, DKIM, and DMARC pass. In Gmail, use "Show original".
7. For a marketing email: the unsubscribe link, and the one-click unsubscribe in the app.

Record each app and each result in the hand-back.

## Paid preview services

Litmus and Email on Acid show an email in many email apps at one time. Use one when the owner has an account, or for a large send. A test send to real apps is still necessary for the headers and the links.
