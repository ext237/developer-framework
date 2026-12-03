# Source comments

**Goal:** a comment tells the next maintainer what the code cannot: why it exists, its limits, and its traps.

The language skill controls doc-comment syntax, such as PHPDoc or JSDoc tags. These rules control the words.
No tool checks comments. The author and the reviewer apply these rules.

## Rules

1. Explain why the code does something when the code does not show the reason.
2. Put a short comment before each major code block. Say what the block does for the task, and why. The `code-design` skill defines a major block.
3. Do not write a comment that only repeats the code. "Loop 5 times" above a loop of 5 adds nothing. Delete it or say what the loop is for.
4. Write one idea per sentence. Instructions: 20 words or fewer. Descriptions: 25 words or fewer.
5. Use the present tense and the active voice: "Returns the active users."
6. Use the imperative for an instruction to the maintainer: "Check the nonce before saving."
7. Put a condition before its action: "If the cache is empty, rebuild it."
8. State units, limits, and exceptions: "Timeout in seconds. Maximum 30."
9. Use the same term for a concept in code, comments, and documents.
10. Name the item when "it" or "this" can mean more than one item.
11. Use common words. No idioms, slang, or humor.
12. Keep exact identifiers, error text, and URLs unchanged.
13. Update the comment in the same change that changes the code. Delete a comment that is no longer true.

## Scope

1. Do not rewrite comments in third-party, vendored, or generated code.
2. Do not rewrite unchanged comments outside the assigned change.
3. A reviewer reports a comment that a shorter or clearer form can replace without loss of meaning.

## Examples

| Weak | Better |
| --- | --- |
| `i += 1  # Add one to i` | (Delete. The line shows it.) |
| `// Loop 5 times` | `// Find the panel with no content. The new node goes there.` |
| (No comment before a 40-line block) | `// Send the reminder email to each overdue customer.` |
| `// Fix for bug` | `// WordPress returns IDs as strings. Cast to int before comparing.` |
| `// This might break if it's too big` | `// Fails above 10,000 rows: the API limits one response to 10,000.` |
