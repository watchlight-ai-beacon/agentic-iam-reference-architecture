# Enforcement coverage matrix

| | |
|---|---|
| Status | Working draft, version 0.2.1, unreleased (prepared 2026-12-10; the last released version is 0.2 of 2026-12-10). **Proposed.** |
| Part of | [Enterprise Agentic IAM Reference Architecture](agentic-iam-reference-architecture.md), section 5 |
| Controls | RTG-01, RTG-02, CON-01, RES-01, EVD-03 in the [control catalog](control-catalog.md) |

No single place can see and stop everything an agent does. This matrix compares five places an enforcement point can sit. "Independently enforced" means the point can stop an action even if the agent's own code is compromised or misbehaves.

| | Framework hook (inside the agent's process) | Gateway or proxy (network path) | MCP server | Resource server (API, database, SaaS) | Execution environment (container, VM, sandbox) |
|---|---|---|---|---|---|
| **Context visible** | Run, task, tool name, full arguments, model output, parent run | Destination, method, payload if TLS is terminated; run context only if propagated in headers | Tool name and arguments; caller identity if MCP authorization is used | The final operation, the credential's subject, actor and scopes; task only if sent (for example RFC 9396 details) | Processes, files, network connections; little semantic context |
| **Independently enforced** | No. A compromised agent can skip or alter the hook | Yes, for traffic routed through it | Yes, for calls to that server | Yes, for that resource | Yes, for what leaves or runs in the environment |
| **Unmediated paths** | Anything the agent does outside the hooked framework (direct HTTP, shell, other libraries) | Traffic that does not route through it; direct egress; SaaS-to-SaaS calls | Tools not behind an MCP server; other MCP servers | Other resources; actions already accepted | Remote work already sent; actions by other environments |
| **During its own outage** | Fails with the process; set fail-closed (RTG-02) | Fail closed blocks all agent traffic; fail open loses enforcement | As configured; consequential tools fail closed | Resource's own behavior | Workload cannot run, or runs without sandbox controls if misconfigured |
| **Residual risk** | Bypass by the agent itself | Encrypted or non-routed traffic; limited task context | Coverage limited to that server's tools | Cannot judge task fit; sees the agent and person only if the credential carries them | Coarse; cannot judge individual business actions |
| **Evidence produced** | Decision with full run context | Decision and traffic record | Decision per tool call | The authoritative record of what happened | Process and network records; termination events |

## How they combine

- **At least two.** RTG-01 needs a point that sees the action's details and the run's context (usually a framework hook or MCP server). Independence needs a point the agent cannot skip (gateway, MCP server, resource, or execution environment). One point can satisfy both for some actions, for example an MCP server that receives run context in a verified token.
- **Same policy, several places.** Where two points decide the same action, they should evaluate the same policy version (RTG-03) so that a deny at one is not an allow at the other.
- **The resource decides last.** Upstream points can deny; only the resource can confirm an effect. Its records close the loop (RES-02, EVD-03).
- **Execution environment for containment.** Stopping a run's future actions (CON-01) is reliable only where the run cannot bypass the point: termination in the execution environment and revocation at resources back up denials at hooks. A denial at one point is action denial, not containment; see [containment semantics](agentic-iam-reference-architecture.md#containment-semantics).
- **Reconciliation finds what was missed.** Changes at a resource with no matching decision show an unmediated path (EVD-03), which goes to discovery (DSC-01).

## SaaS case: partial coverage

A SaaS product's built-in agent reads and writes records inside the vendor's tenant on behalf of the enterprise's users.

| Point | Available? |
|---|---|
| Framework hook | No. The agent's code belongs to the vendor. |
| Gateway | Only for calls the agent makes out of the SaaS product to enterprise systems. Actions inside the SaaS tenant never cross the enterprise network. |
| MCP server | Only if the agent calls enterprise tools through an MCP server the enterprise runs. |
| Resource server | Partly. The SaaS product enforces its own permissions on the agent's integration account or the user's session. The enterprise controls those permissions. |
| Execution environment | No. |

What the enterprise can do: restrict the scopes and permissions granted to the SaaS integration (IDF-03); route the agent's calls into enterprise systems through points it controls (RTG-01); pull the SaaS audit log into reconciliation if the vendor exposes one (EVD-03); disconnect the integration (CON-02 at the boundary). What it cannot do: decide individual actions inside the vendor's tenant, stop a run mid-way, or see the agent's task. DSC-03 records these limits and who accepted them.
