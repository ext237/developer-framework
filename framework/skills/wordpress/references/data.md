# Data storage and performance

## Storage

1. Use core storage first: post types, taxonomies, post meta, term meta, user meta, options.
2. Add a custom table only for an approved need, such as volume or query patterns.
3. Keep post type keys to 20 characters or fewer and taxonomy keys to 32 or fewer. Shorten the key when the prefix makes it too long, and record the shortened key in the project notes so later sessions reuse it.
4. Register meta with `register_post_meta()` or `register_term_meta()`, with a type, `single`, a sanitize callback, and an auth callback.
5. Add `show_in_rest` and a schema when the block editor or REST clients need the meta.
6. Store plugin settings in one array option when they are read together.
7. Set autoload to false for options most requests do not need.
8. Prefix transient names and keep them to 172 characters or fewer. Rebuild a transient when it is missing; never depend on it being present.
9. Use `wp_cache_get()` and `wp_cache_set()` with a plugin cache group for repeated lookups.
10. Create custom tables with `dbDelta()` and `$wpdb->get_charset_collate()`. Follow the `dbDelta()` statement format exactly: it does not report most format errors.
11. Do not change the schema of WordPress core tables.

## Performance

The `php` skill's `references/performance.md` applies. WordPress adds:

1. Delete or update cached values on the save hooks (`save_post`, `updated_option`, and similar) that change their source data.
2. Bound each `WP_Query`. Do not use `posts_per_page` of `-1` on data that can grow without limit.
3. Set `no_found_rows` to true when the query does not paginate.
4. Request `'fields' => 'ids'` when the code needs only IDs.
5. Prime meta and term caches in one query. Do not read meta in a loop of separate queries.
6. Measure `meta_query` and `tax_query` performance on representative data.
7. Check `wp_next_scheduled()` before scheduling a cron event. Do not schedule heavy work frequently: WordPress cron runs on site traffic.
8. Use REST routes, not `admin-ajax.php`, for frequent public requests.
