# Simplified Technical English rules

These rules summarize the main ASD-STE100 Issue 9 writing rules. Use them for controlled documents.
They are not the full standard and do not include the official dictionary.

## Words

1. Use each word with one meaning only. If "clear" means "remove", do not also use it to mean "easy to understand".
2. Use a word only as one part of speech. Do not use a noun as a verb: "log the event", not "the event logs".
3. Prefer a simple verb to a phrasal verb: "start", not "kick off"; "configure", not "set up".
4. Use a verb, not a noun made from it: "validate the input", not "perform validation of the input".
5. Avoid noun clusters of more than three words. Write "the timeout of the login request", not "login request timeout value setting".
6. Use "a", "an", and "the" where normal English uses them. Do not drop them to save space.
7. Spell out abbreviations at first use, unless the reader knows them.

## Verbs

1. Use the active voice in procedures. Use the passive only in descriptions where the actor does not matter.
2. Use simple tenses: present, past, and future. Do not use "is checking" or "has been checked".
3. Do not use "-ing" words as nouns or to start a clause: "To save the file, …", not "Saving the file, …".
4. Use the imperative for instructions: "Run the tests."

## Sentences

1. Procedural sentence: 20 words or fewer.
2. Descriptive sentence: 25 words or fewer.
    Task files, agent handoffs, and hand-backs use the agent limit: 30 words or fewer for each sentence. Inline code and machine-readable tags do not count.
3. One topic per sentence.
4. Keep the subject near its verb.
5. Use a vertical list when a sentence has more than three items or conditions.
6. Do not split a security condition or an exception from its rule when you shorten a sentence.

## Procedures

1. Write one instruction per step. Combine actions in one step only when they occur at the same time.
2. Put steps in the order of execution.
3. Start each step with a verb, or with its condition: "If the test fails, stop."
4. State the expected result after a step when the reader must confirm it.
5. State what to do when the result is wrong.
6. Put a warning or caution before the step it applies to, not after.

## Descriptions

1. Start each paragraph with its main point.
2. Keep a paragraph to six sentences or fewer.
3. Give one idea per paragraph.

## Warnings and cautions

1. Start with a clear command: "Do not run the migration on production."
2. Then give the risk in a short sentence: "The migration deletes the old table."
3. Use a warning for risk to people or security. Use a caution for risk to data, equipment, or systems.

## Punctuation

1. Do not use em dashes. Use a period, a colon, or parentheses.
2. Do not use semicolons in procedures. Write two sentences.
3. Use a colon to introduce a list.
