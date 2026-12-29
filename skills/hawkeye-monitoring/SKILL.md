---
name: hawkeye-monitoring
description: "Design or review logs, metrics, traces, alerts and incident checks for a concrete service or user journey."
---

# Hawkeye · Observability

Start with a failure users would notice. Identify the affected operation, owner and expected response. Check existing instrumentation first. For an offline or static project, explain when a simple local check is enough.

1. Map the user action to a success signal, failure signal and latency measurement where relevant. Include missing telemetry and low traffic in the interpretation. Use existing baselines and service targets. Label proposed thresholds unverified.
2. Connect events across components with non-sensitive correlation IDs. Bound metric labels, retention and sampling. Exclude secrets, raw request bodies and personal details. Do not enable external collection without approval.
3. For each alert, specify the condition, duration, owner, first diagnostic step, recovery signal and response. Verify with synthetic data in an approved test environment. Avoid contacting real responders during review.

**Handoff to Fury.** Distinguish existing coverage, proposed signals and verified alerts. Include blind spots and expected cost or privacy concerns.

**Example.** A contact endpoint returns success while mail delivery fails. Track accepted messages and confirmed deliveries separately. Investigate queue age before blaming the web server.
