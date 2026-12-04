# Measuring

**Goal:** a measurement that another person can repeat, and that compares the same thing before and after.

## Steps

1. Name the action or the job, the data size, and the number of users at the same time.
2. Use sample data of a real size. Never use real customer data.
3. Record the environment: the hardware, the runtime, the database, and the settings.
4. Measure the code before the change. This is the baseline.
5. Run the action several times. Discard the first run when it warms a cache.
6. Record the median time and the 95th percentile (p95) time. Record the slowest run too.
7. Record the other costs that the change can affect: memory, processor, queries, requests, and bytes sent.
8. Make the change. Measure again, with the same data and the same environment.
9. Record the commit, the commands, and the results in the pull request.

A measurement on a laptop describes the laptop. It does not prove the speed in production.

## Budgets

The project can set budgets, such as "The order list loads in 500 ms or less at p95 with 10,000 orders."

1. Record the budgets in `docs/project/architecture.md`.
2. A change that goes over a budget needs the owner's approval.
3. When there is no budget, compare with the baseline. Report a change of 20% or more to the owner. The project can set a different limit.
