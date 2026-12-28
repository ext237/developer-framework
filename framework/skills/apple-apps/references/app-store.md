# App Review and App Store Connect

**Goal:** the app passes App Review the first time, and a person can use it from the first launch.

The App Review Guidelines and the App Store Connect requirements change each year. Read the current versions before each submission. When a rule here and the current guideline disagree, the guideline wins. Record the difference as a lesson.

## A complete app

1. Submit only a finished app. Remove placeholder text, test screens, "beta" labels, and links that go nowhere.
2. Give the app a real purpose of its own. A website in a web view, or a template with new names, does not pass.
3. Make each feature in the description work in the submitted build.
4. Keep the server, the test account, and each paid feature online during the review.
5. Do not download or run code that adds or changes features. Code that WebKit or JavaScriptCore runs inside a web view is allowed.
6. Use each background mode, such as audio or location, only for its declared purpose.
7. Test the release build on the newest public OS release. App Review uses it.
8. Test on an IPv6-only network. App Review uses a NAT64 network. Use host names, not IPv4 addresses.

## Accounts and sign-in

1. Do not require an account when the features do not need one. Let the person see the app before sign-up.
2. When the app lets a person make an account, it also lets the person delete the account in the app. A link to a website or an email request is not enough.
3. Account deletion deletes the account and its personal data, not only the sign-in. Tell the person what stays and for how long, such as records that a law requires.
4. When the app offers a third-party or social sign-in, also offer a sign-in with less data. It collects only the name and email address, and lets the person hide the email address. Sign in with Apple meets this rule.
5. Support passkeys and Password AutoFill. Set `textContentType` on each sign-in field. See the `swiftui` skill's `references/forms.md`.
6. Give App Review a working demo account in the review notes. When the app needs special hardware or a location, give a video or the steps.

## Purchases and subscriptions

1. Sell digital content and features with In-App Purchase, through StoreKit 2. Physical goods and services outside the app use another payment method.
2. Some storefronts allow other payment links. Follow the current guideline for each storefront. Do not add a link to another payment method without that rule.
3. Add a "Restore Purchases" control for non-consumable products and subscriptions.
4. Before a subscription purchase, show the price, the period, what the person gets, and how to cancel. Show the price that StoreKit returns, not a fixed price in the code.
5. Check each transaction with StoreKit's verification result. Give the content only for a verified transaction. Call `finish()` after the content is delivered.
6. Handle a pending purchase, such as Ask to Buy, a cancelled purchase, a refund, and an expired subscription.
7. Test purchases with a StoreKit configuration file, then in the sandbox, then in TestFlight.

## Privacy and tracking

1. Put a privacy policy link in App Store Connect and in the app. The policy names the data that the app collects and how a person deletes it.
2. Keep the App Privacy answers in App Store Connect the same as the privacy manifest and each SDK.
3. Before the app tracks a person across apps or websites, ask with App Tracking Transparency. Add `NSUserTrackingUsageDescription`.
4. Do not track, or use an SDK that tracks, when the person says no. Do not block a feature when the person says no.
5. A screen before a system permission prompt explains the reason. Its button says "Continue" or "Next", not "Allow". Do not show it again after the person said no.
6. Do not ask for personal data that the feature does not need. Do not make a permission a condition for the app to start.

## Content from people

When people can post content that other people see, the app needs all of these:

1. a filter for objectionable content;
2. a way to report content, with a response from the developer in a set time;
3. a way to block a person;
4. contact information for the developer, in the app.

## Age rating and regulated content

1. Answer the age rating questions in App Store Connect for the real content. Include content from people and from web views.
2. Apps for children, health, medicine, money, gambling, VPN, and crypto have more rules. Read the guideline section for the category before the design is Approved.

## Metadata

1. Use screenshots of the real app on each required device size. Do not show features that the build does not have.
2. Keep the name, the subtitle, and the keywords true to the app. Do not use the names of other apps.
3. Keep the Accessibility Nutrition Labels true. Claim a feature, such as VoiceOver or Larger Text, only when the main tasks pass with it.
4. Write review notes for each feature that App Review cannot find without help.

## Build and upload

1. Build with the Xcode version and the SDK that App Store Connect requires on the upload date.
2. Increase `CFBundleVersion` for each upload. Change `CFBundleShortVersionString` for each release.
3. Set `ITSAppUsesNonExemptEncryption` in `Info.plist`. HTTPS alone is exempt. Other encryption can need an export document.
4. Give the app icon in each required form. On current OS versions, give the light, dark, and tinted versions.
5. Add a launch screen. Do no slow work before the first screen. Measure the launch time on the oldest supported device.
6. An iPhone app that runs on iPad also works on iPad. Test it there, or mark it iPhone-only.
7. Do not change the app's features with a server switch after the review. A change to the features needs a new review.

## When App Review rejects the app

1. Read the guideline number in the rejection. Fix the cause in the app, not only the text of the reply.
2. Reply in App Store Connect with what changed. Ask for a call when the reason is not clear.
3. Record the rejection as a lesson, with the guideline number.

## Sources

- [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- [Upcoming requirements](https://developer.apple.com/news/upcoming-requirements/)
- [Account deletion](https://developer.apple.com/support/offering-account-deletion-in-your-app/)
- [StoreKit](https://developer.apple.com/documentation/storekit)
- [User privacy and data use](https://developer.apple.com/app-store/user-privacy-and-data-use/)
- [App Tracking Transparency](https://developer.apple.com/documentation/apptrackingtransparency)
- [Supporting IPv6-only networks](https://developer.apple.com/support/ipv6/)
- [Export compliance](https://developer.apple.com/documentation/security/complying-with-encryption-export-regulations)
- [Accessibility Nutrition Labels](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/overview-of-accessibility-nutrition-labels)
