# Bugfix

Replace secrets in shown output and logs with `<REDACTED>`.

1. **Red command.** Build a command (test, script, `curl`, browser run) that fails exactly on the reported symptom, and run it. It should run fast, repeatably and without humans. No theory about the cause before that. If the error only occurs sometimes, raise the rate (loop, load, tighter time windows). If no such command is possible, say what you tried and ask for access or recordings.
2. **Shrink.** Remove inputs, callers, configuration and steps one by one until every remaining part is necessary to keep it red.
3. **Hypotheses.** Write down 3 to 5, by likelihood, each with a prediction: "If X is the cause, then Y changes the result like this." Show the list and continue without an answer.
4. **Measure.** Every probe tests one prediction, one variable per run: debugger before logs. Every debug output gets a common prefix such as `[DEBUG-a4f2]`.
5. **Test.** Turn the shrunken reproduction into a failing test at the spot where the error actually arises (Sequence Verifiable Units). If no existing interface is enough for that, this is a finding of its own about the architecture: report it instead of writing a test that secures nothing.
6. **Fix.** Fix the cause and every other spot with the same error (Fix Root Causes). A guard is only a fix if the handled state is legitimate. If two fixes with the same assumption failed, Attack the Premise applies.
7. **Prove.** Test and the original, unshrunken command red before, green after.
8. **Clean up.** Remove all debug output by grepping for the prefix, revert throwaway scripts and changes from disproven guesses. Name the correct hypothesis in the report.
