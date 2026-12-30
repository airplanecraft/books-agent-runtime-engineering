# Scheduled dispatch and reconciliation

From the extracted Runtime Lab root, use Python 3.11.

    python run.py 15 plan
    python run.py 15 demo
    python run.py 15 change
    python run.py 15 check

Each command prints an absolute path to a fresh folder in work/15. The plan records configuration only. The other commands create desk.db and a separate receiver ledger, inbox.db. Read report.json, events.jsonl, operator-log.json, reconciliation.json and inventory.json. The check run models an interrupted deletion and resumes against the owned manifest. Preserve any evidence needed before removing the specific local run folder. No deployed resources, credentials, SDK calls or live billing records are involved.

routes.py (Listing 15.1) checks age and attempt budgets. desk.py handles the serialized local desk, main.py drives the cases, and inventory.py runs the offline resource dependency exercise. The receiver uses job numbers from this independent single-run store. The simulator uses fixed retry spacing and deliberately loses a target acknowledgement in change. Cloud systems can interleave these stages. The local gate and worker are exercised sequentially. A live design needs coordinated cutoff for workers already committing external effects.

## AWS design references

Use a one-time UTC schedule with flexible window off. Map each approved schedule to team, recipient and edition. Include the original schedule time in target input. Resolve scope from trusted configuration. Scheduler assumes its target role to invoke the specific Lambda asynchronously. The Lambda execution role calls the scoped runtime. The runtime's own execution role grants needed workload access. Each role requires its own trust relationship. Use an external durable job store and receiver contract. An AgentCore invocation alone does not implement the simulated atomic keyed start.

- [Scheduler integration and asynchronous Lambda invocation](https://docs.aws.amazon.com/lambda/latest/dg/with-eventbridge-scheduler.html)
- [Scheduled time and schedule identifier substitutions](https://docs.aws.amazon.com/scheduler/latest/UserGuide/managing-schedule-context-attributes.html)
- [Scheduler target retry limits and event age](https://docs.aws.amazon.com/scheduler/latest/APIReference/API_RetryPolicy.html)
- [Lambda asynchronous queue settings](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-configuring.html)
- [Lambda function errors, throttles, duplicates and expiry](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-error-handling.html)
- [AgentCore Runtime IAM permissions](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-permissions.html)
- [Scheduler CloudWatch metrics and delivery limitations](https://docs.aws.amazon.com/scheduler/latest/UserGuide/monitoring-cloudwatch.html)
- [Lambda metrics and asynchronous queue measurements](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-types.html)
- [Deletion of one-time schedules](https://docs.aws.amazon.com/scheduler/latest/UserGuide/managing-schedule-delete.html)
- [Cost Explorer refresh timing](https://docs.aws.amazon.com/cost-management/latest/userguide/ce-what-is.html)

Capture the two retry policies separately. The example target retry policy allows one retry and up to 120 seconds. Lambda's asynchronous configuration separately allows one function-error retry and up to 120 seconds in its queue. The business cutoff is exclusive at 180 seconds from the original scheduled instant. Actual AWS retries use service-specific timing. Use stage-specific failed-event handling and correlate logs with the application job number. A missing telemetry point cannot establish absence of a recipient effect.

For a real authorized shutdown, first close business admission and stop schedules. Account for queued events, started work and failed destinations. Reconcile by job and key. Export redacted evidence. Remove owned invokers before their dedicated targets, packages, versions, log groups and roles as dependencies allow. List again by region and manifest ID; retain shared resources. Reconcile prior usage separately in a later billing view. A delayed or incomplete figure stays pending.
