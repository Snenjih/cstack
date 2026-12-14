# Writing for agents

- Every sentence must change the behavior compared to the default. Otherwise delete it entirely.
- Every fact lives in one place. Do not repeat what code, configuration or `--help` say.
- Every step ends with a verifiable condition ("every feature file compared" instead of "check docs").
- Describe the target behavior. Prohibitions only as hard guardrails, with the alternative next to them.
- What only one branch needs goes into its own file with a reference that says when to read it.
- A skill is only invocable by the model if the agent has to find it itself. Its `description` costs context in every session. Otherwise `disable-model-invocation: true`.
