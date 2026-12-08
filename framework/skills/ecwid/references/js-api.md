# Storefront JavaScript API

Read this file before you add JavaScript to an Ecwid storefront.

## Where the script runs

1. On one WordPress site: a script that the theme or a site plugin loads on the pages with the store. See [wordpress.md](wordpress.md).
2. On each site where the store shows: a custom app's JavaScript file. Ecwid loads it each time the storefront loads. One app has one script file.

## Start the code

1. Wait for `Ecwid.OnAPILoaded` before you call another `Ecwid` method.
2. Run page code in `Ecwid.OnPageLoaded`. It runs after each page change in the store, with a `page` object. Use `page.type`, such as `PRODUCT` or `CATEGORY`, and the IDs in the object.
3. Do not use only the browser's page load event. The store changes pages with no browser page load.
4. Make each function safe to run many times. Remove what an earlier page added before you add it again.

```js
// Wait for the Ecwid API, then add the code for each storefront page.
Ecwid.OnAPILoaded.add(function () {
    Ecwid.OnPageLoaded.add(function (page) {
        if (page.type === "PRODUCT") {
            // Add the product page change here. page.productId gives the product.
        }
    });
});
```

## Other methods

| Need | Method |
| --- | --- |
| The store ID | `Ecwid.getOwnerId()`, after `OnAPILoaded` |
| The storefront language | `Ecwid.getStorefrontLang()` |
| A change to the cart | `Ecwid.OnCartChanged` |
| Store settings in code | `window.ec.config`, set in `OnAPILoaded` |

Read the current method list and the page types in the Ecwid JS API documents before you use a method. The new-gen Instant Site supports only some methods.

## Rules

1. Load another script with `async`, from HTTPS. Do not use `document.write`.
2. Do not change the cart, the prices, or the checkout steps with JavaScript unless the owner approved it. A broken checkout stops all sales.
3. Do not read or send customer data to another service.
4. Use only the public token in the storefront.
5. Check the browser console for errors on each page type.
