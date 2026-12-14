# Refactoring

1. Pin down the current behavior (test or comparison script) before you change structure.
2. Name the target structure: how would you build it new today (Redesign from First Principles, Model the Domain)?
3. First delete dead code and unnecessary layers (Subtract Before You Add). The smallest diff that reaches the target structure wins (Laziness Protocol).
4. Move in small steps. Migrate all callers and delete the old API in the same pass. If a very broad mechanical change does not stay green this way, use expand–contract: put the new next to the old, move callers over in groups, delete the old, all as part of the same undertaking. Replace tests on dissolved intermediate layers with tests on the new interface.
5. Prove identical behavior on the real artifact (Prove It Works). Deliver in steps that are each green on their own (Sequence Verifiable Units). If the code does not become easier to read, discard the change.
