# Evaluator Feedback Prompt Template

Generate public feedback for the next mutation cycle.

Use:

- benchmark score
- token efficiency score
- fold-level results
- timeline logs
- token ledger
- tool call logs
- audit reports
- failed steps

The feedback must be step-level and actionable.

Required structure:

1. exact step or file location
2. evidence from logs
3. impact on benchmark or token efficiency
4. required repair action
5. suggested mutation direction

Do not reveal hidden scoring internals beyond public benchmark/token feedback.

