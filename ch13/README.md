# Chapter 13 · Python Deployment on Amazon Bedrock AgentCore Runtime

Run from the Runtime Lab root with Python 3.11. Commands use the standard library. No SDK installation, cloud identity, account, remote endpoint or billable resource is involved.

| Command | Evidence |
|---|---|
| `python run.py 13 demo` | Live loopback GET and POST, ZIP contents, plan report |
| `python run.py 13 change` | Unknown desk rejected by handler, independent CPU declaration rejected by planner |
| `python run.py 13 plan` | Read-only local worksheet, proposed creations, borrowed resources, cost drivers |
| `python run.py 13 check` | Interrupted-removal fixture and ordered remaining owned resources |
| `python run.py 13 live` | Disabled, exits 2 |

`service.py` (Listing 13.1) is the complete source packaged at the archive root. `main.py` runs the probes on loopback and shuts the listener down. `plan.py` checks the ZIP layout, declared target, and selected execution role. `stack.json` is a local planning template, with no real identifiers. Cloud Python 3.13, role trust, regional access, running a session, logging and destruction require separate live verification. The generated zip contains only Python source. No native dependency or cloud SDK lock is asserted. Remove only the desired generated folder inside work/13 to discard local results.

## AWS reference map

| Review item | Official reference |
|---|---|
| Serving address, port, media type, request paths and health body | [HTTP contract](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-http-protocol-contract.html) |
| S3 object layout, managed Python selection, entry point, deployment and cleanup | [Direct code deployment for Python](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-get-started-code-deploy-python.html) |
| V2, x86_64 selection, endpoint, session billing, mutable and immutable settings | [microVMs](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-how-it-works.html) |
| Regional availability of runtime features | [Supported AWS Regions](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agentcore-regions.html) |
| Account-owned EC2 alternative and extra infrastructure permissions | [Instances security model](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-instances-security.html) |
| Execution trust, permissions for direct deployment, S3, logging and runtime identity | [Runtime permissions](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-permissions.html) |
| ARN, session identifier, encoded payload, returned stream | [Invoke an AgentCore Runtime agent](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-invoke-agent.html) |
| Isolation, session termination, ownership of conversation state | [Isolated sessions](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-sessions.html) |

## Operator worksheet for a separately authorized test

1. Obtain written approval for the account, region, limited spend, log retention and resource owner. Use an isolated profile with short-lived credentials. Verify the STS caller identity and compare account, role and selected region to the approved values. Recheck regional support through the region table linked from the microVM guide. Lock the approved SDK and dependency versions in a clean environment before packaging.
2. Check the deployer can manage the named runtime, put and clean the chosen object/version, pass the designated role only to AgentCore, and inspect the applicable logs. Check the execution role's trust principal is bedrock-agentcore.amazonaws.com with the approved source account and source ARN conditions. Follow the AWS direct-code execution role guidance for S3 package read, workload identity and log writes. Grant invocation to the intended caller. This application uses no model.
3. Record bucket/key/version, runtime ID/ARN, default endpoint, session ID, and log group in an owned-resource inventory as they become available. Upload, create runtime, wait for ready, invoke, read response and validate notice, inspect logs. Preserve failure identifiers. IAM and region failures require review of the named action and resource.
4. Stop new invocations, stop each lab session and delete the lab runtime. Inspect until absent. Remove only the uploaded lab-owned object/version. Inspect lab-owned log resources against retention requirements before removing them. Keep borrowed roles and bucket. Repeat inspection after interruptions. Record failed cleanup and its owner until settled.
