# Storefront CSS

Read this file before you change the look of an Ecwid store with CSS.

## Where the CSS goes

| Place | Applies to | Use it when |
| --- | --- | --- |
| Ecwid admin > Design: a CSS theme | Each site where the store shows | The store shows on more than one site, or on no WordPress site |
| WordPress > Appearance > Customize > Additional CSS, or the theme's CSS | That WordPress site only | The store shows on one WordPress site. Ecwid recommends this place for WordPress. |
| New-gen Instant Site: site editor > Fonts and styles > Advanced custom CSS | The Instant Site | The store uses Ecwid's own Instant Site |
| A custom app's CSS file | Each store that installs the app | The same CSS goes to many stores. See [wordpress.md](wordpress.md). |

Use one place for each store. Record it in the project documents.

## Selectors

1. Start each rule with `.ec-size .ec-store`. Ecwid's own CSS examples use this prefix.
2. Find the class names in the browser's developer tools. Use Ecwid's `ec-` classes and their part names, such as `.grid-product__title-inner` or `.form-control__button`.
3. For one page type, use Ecwid's page classes, such as `.ec-store__product-page`, `.ec-store__category-page`, and `.ec-confirmation`.
4. Do not use class names from the old storefront, such as `ecwid-productBrowser-` or `gwt-`. They do not apply to the current storefront.
5. Do not use IDs, or classes that look generated.
6. Use `!important` only when a rule with the same prefix still loses. Write the reason in a comment.
7. Prefix each CSS custom property, such as `--client-accent`. Ecwid's own properties can have the same names.

## Rules

1. Do not hide prices, taxes, shipping costs, or legal text.
2. Keep the contrast of text and buttons at 4.5:1 or more. Check the buttons in each state: normal, hover, and disabled.
3. Keep each tap target 44 pixels high or more on a phone.
4. Ecwid updates the storefront without notice. Check the store after each Ecwid update, and keep the selectors simple.
5. Put a comment above each rule group with its purpose, such as `/* Product page: larger price */`.

## Check

1. Check each changed page type on a phone and a desktop. The page types are the store home, a category, a product, search, the cart, and the checkout start.
2. The store with a logged-in customer and with no customer, when the change depends on it.
3. The browser console has no CSS errors.
