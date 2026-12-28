# Localization and formats

**Goal:** the app shows correct text, numbers, dates, and layout in each supported language and region.

## Text

1. Put each string that a person sees in the string catalog (`Localizable.xcstrings`). A `Text("Save")` literal goes there on its own. A `String` variable does not: use `LocalizedStringResource` or `String(localized:)`.
2. Put the purpose strings and the app name in `InfoPlist.xcstrings`.
3. Use the catalog's plural rules for counts. Do not build "1 items" with string joins.
4. Do not join pieces of a sentence. Word order is different in other languages. Use one string with arguments.
5. Give the translator a comment for each string that is not clear alone.

## Formats

1. Format numbers, money, dates, times, and measurements with `FormatStyle`: `value.formatted(.currency(code: "EUR"))`.
2. Do not use a fixed date format for a person. Use `.dateTime` styles. Use a fixed format such as ISO 8601 only for data that goes to a server.
3. Store dates in UTC. Show them in the person's time zone and calendar.
4. Parse a number that a person types with the person's locale. A comma can be the decimal mark.

## Layout

1. Use leading and trailing, not left and right. The layout turns over for right-to-left languages.
2. Leave room for longer text. German text is often 30 percent longer than English.
3. Mirror an icon that shows a direction, such as an arrow. Do not mirror a logo or a media control.

## Checks

1. Run the app in a pseudo-language, such as the double-length and right-to-left languages in the scheme options.
2. Check the string catalog for strings with no translation before release.
3. When the app supports one language only, still use the string catalog and `FormatStyle`.

Sources: [Localization](https://developer.apple.com/documentation/xcode/localization), [String catalogs](https://developer.apple.com/documentation/xcode/localizing-and-varying-text-with-a-string-catalog), [Right to left](https://developer.apple.com/design/human-interface-guidelines/right-to-left), [FormatStyle](https://developer.apple.com/documentation/foundation/formatstyle).
