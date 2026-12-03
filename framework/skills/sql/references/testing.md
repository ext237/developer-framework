# SQL testing

1. Run integration tests on the production engine and version, such as in a container.
2. Test reads and writes with an allowed actor, a denied actor, and an actor from another tenant.
3. Replace a record ID in a request with another tenant's ID. The query returns nothing and changes nothing.
4. Check that results do not contain protected columns.
5. Test two concurrent updates to one record. The second gets a conflict, not a lost update.
6. Force an error in the middle of a transaction. Check that nothing was saved.
7. Run each migration up on an empty database and on a copy of the earlier schema with data.
8. Run the reverse migration on a copy when the project claims it can roll back.
9. Count the queries for list requests. The count does not grow with the number of rows.
10. Use synthetic data only. Never copy production data into tests.
11. Record the commands, the engine version, the results, and the tested commit.
