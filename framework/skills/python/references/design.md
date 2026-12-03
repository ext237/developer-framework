# Python design

Follow the `code-design` skill for function size and shared files. This file adds the Python rules.

## Types and data

1. Annotate each public function. Use `X | None` only when `None` has a defined meaning.
2. Use a frozen `dataclass`, a `TypedDict`, or a validated model for structured data. Do not pass loose dictionaries between modules.
3. Use `enum.Enum` or `Literal` for a closed set of values.
4. Put three or more independent options in one options object.
5. Do not use a mutable value, such as `[]` or `{}`, as a default argument.
6. Use `decimal.Decimal` for money and other exact decimals. Do not use `float`.
7. Use time-zone-aware `datetime` values for instants. Keep a calendar date as a `date`.
8. Run mypy or Pyright in strict mode on new code. Do not add `# type: ignore` without a reason in the same comment.

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class InvoiceLookup:
    invoice_id: str
    include_lines: bool = False
    expected_version: int | None = None


def find_invoice(request: InvoiceLookup, actor: Actor) -> Invoice:
    """Return the invoice when the actor may read it.

    Raises InvoiceNotFoundError when the invoice does not exist or the actor may not see it.
    """
```

## Errors

1. Raise a specific exception for each expected failure. Name it for the failure, with the `Error` suffix.
2. Do not catch `Exception` to hide a failure or to return a default value.
3. Use `raise NewError(...) from error` to keep the cause.
4. Catch an exception only where the code can recover, or at the program boundary. The boundary logs it and returns a safe response.
5. Map exceptions to responses in one place: the HTTP error handler or the command's `main()`.

## Resources

1. Use `with` for files, locks, connections, transactions, and temporary folders.
2. Close each resource on error and cancellation paths.
3. Do not open a network connection or write a file at import time.
4. Set a timeout on each network call. `requests` has no timeout by default.

## Concurrency

1. Choose one model for a program: `asyncio`, threads, or processes. Record it.
2. Do not call blocking code inside an `async` function. Use an async library or `asyncio.to_thread()`.
3. Keep a reference to each task you create. Use `asyncio.TaskGroup` so errors are not lost.
4. Protect shared mutable state with a lock, or keep it inside one owner.
5. Make a job safe to run twice when a queue can deliver it twice. Use an idempotency key.
6. Use processes, not threads, for heavy CPU work, unless the project uses a free-threaded Python build.

## Performance

1. Measure before you optimize. Use `cProfile`, `time.perf_counter()`, or a benchmark test.
2. Stream large files and query results. Do not load them into memory at once.
3. Do not run a query or a remote call inside a loop when one batch call works.
4. Use built-in functions and the standard library before a new dependency.
