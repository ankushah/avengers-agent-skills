---
name: hulk-resilience
description: "Assess failure handling, recovery and retry behavior in an isolated test environment for systems with external dependencies or background work."
---

# Hulk · Resilience

Choose a user-visible failure and the invariant that must survive it. Review existing tests before designing an experiment. Keep production systems, shared services and real customer data out of experiments.

1. Map failure propagation across requests, queues and storage. Look for missing timeouts, repeated side effects, unbounded retries and lost work.
2. Use a local stub or disposable fixture to simulate one condition at a time, such as a slow response or duplicate delivery. Define a short time limit, small resource bound, stop rule and cleanup before running any approved test. If isolation is uncertain, limit work to a written scenario.
3. Observe the user-facing message, retained state, retry count, diagnostic signal and behavior after recovery. Stop on unexpected side effects. Clean up only the test resources you created.

**Handoff to Fury.** Report the scenario, boundary, expected invariant, observed outcome, recovery and remaining risk. Distinguish proposed experiments from executed ones.

**Example.** Let a local mail stub acknowledge a queued request late. Verify that retrying does not enqueue a second message and the interface explains the pending state.
