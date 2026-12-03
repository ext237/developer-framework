# Laravel structure

The folder names here are Laravel's defaults. A class name, such as `OrderController`, is an example.

## Layers

| Layer | Job | Location |
| --- | --- | --- |
| Route | URL, method, middleware, name | `routes/web.php`, `routes/api.php` |
| Form request | Validation and the authorization rule for one request | `app/Http/Requests/StoreOrderRequest.php` |
| Controller | Calls one service or action, and returns a response | `app/Http/Controllers/OrderController.php` |
| Service or action | Business rules for one operation | One project folder, such as `app/Actions/` or `app/Services/` |
| Policy | Who can do what to a model | `app/Policies/OrderPolicy.php` |
| Model | Table, relations, casts, fillable fields | `app/Models/Order.php` |
| Resource | The fields that the API returns | `app/Http/Resources/OrderResource.php` |
| Job | Work that runs in the queue | `app/Jobs/SendInvoice.php` |

1. Keep business rules out of controllers, Blade views, and model observers.
2. Choose one folder for services or actions, and record it. Do not use both.
3. Pass a typed data object to a service when it takes three or more independent values.
4. Return an API response through a resource class. It lists the fields, so a new column is not exposed by accident.
5. Name each route: `orders.show`. Do not change a published route name.
6. Document each event, listener, middleware, and job that changes data.

## File layout rules

1. Keep Laravel's folders: `app/`, `bootstrap/`, `config/`, `database/`, `public/`, `resources/`, `routes/`, `storage/`, and `tests/`.
2. Keep Blade views in `resources/views/` with the `.blade.php` suffix.
3. Keep front-end source in `resources/css/` and `resources/js/`. Vite builds it into `public/build/`.
4. Keep migrations in `database/migrations/` with the file names that `artisan make:migration` creates.
5. Do not add a root `src/`, `views/`, or `logs/` folder.
6. Read settings with `config()`. Call `env()` only inside `config/` files, or the cached configuration breaks.
