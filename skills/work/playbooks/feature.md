# Feature

1. Trace all systems the change touches, and the existing patterns.
2. For changes across function boundaries: follow `../../architect/SKILL.md`. The intent card may cover the OK for it.
3. First clear away whatever stands in the way of the design.
4. Build in small units, each with an executed check (Sequence Verifiable Units). The smallest diff that is enough (Laziness Protocol). If several actors write the same thing, give each its own target (Separate Before Serializing Shared State).
5. Check the behavior on the running app, the way a user operates it (Prove It Works).
