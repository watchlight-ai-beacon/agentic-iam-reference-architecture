# Implementation pattern: extending existing IAM

| | |
|---|---|
| Status | Working draft, version 0.2 (2026-12-10). **Proposed.** A design, not a record of a deployment. |
| Part of | [Enterprise Agentic IAM Reference Architecture](agentic-iam-reference-architecture.md), section 7 |
| Scenario | [Invoice and payment processing](scenarios.md#1-invoice-and-payment-processing) |

This pattern builds the finance scenario from four things most enterprises already run. No named product is needed; any identity provider, credential broker, API layer, and logging system with the listed capabilities will do.

## Components

| Component | Capability it must have | What it does here |
|---|---|---|
| Identity provider (with a token service) | Application or workload identities; OAuth token exchange (RFC 8693) or an equivalent that names both subject and actor; audience-restricted tokens (RFC 8707) | Gives the finance agent its own identity (IDF-01). For delegated runs, exchanges the clerk's token for one naming the clerk as subject and the agent as actor (IDF-05) |
| Credential broker | Issues short-lived credentials on request, scoped and audience-restricted; revocation | Issues each run a token for the invoice and payment APIs only, lasting no longer than the run (IDF-04, CON-03) |
| Policy enforcement at the API | A policy check before each operation, with the caller's claims, the request, and headers as input; a counter or transaction for budgets; idempotency keys | Decides each prepare against task scope and budget (RTG-01, DEL-03); denies submit for the agent (APR-02); records each decision (EVD-01) |
| Resource audit records | The payment system's own log of each operation, with the idempotency key | Confirms what actually happened (RES-02), joined to decisions in the SIEM (EVD-03) |

Supporting processes the enterprise already has: the IGA catalog for the agent's entitlements and reviews (IDF-03), the HR-driven leaver process for owners (OWN-02), change approval for definition versions (OWN-03, IDF-06), and a SIEM for reconciliation.

## Flow

1. The orchestrator starts a run with a run ID, the task, and the mandate, and asks the credential broker for a run credential. For a delegated run, the broker performs token exchange with the clerk's token.
2. The agent calls the payment API with the credential, the run ID, the task identifier, and an idempotency key in headers.
3. The API's policy check reads the token (subject, actor, scopes, audience) and the headers, looks up the run's task and budget in a small table the orchestrator writes, reserves the amount in a database transaction, and allows or denies.
4. The payment system performs its own role check and writes its audit record.
5. The SIEM joins decision records and payment records by idempotency key and alerts on unmatched entries.
6. To stop a run, an operator revokes its credential at the broker and marks the run stopped in the table; the API denies the run ID from then on.

## Where this is sufficient

- The agent's only path to money is the payment API, the agent holds no other credentials, and all consequential operations are API calls the enterprise controls.
- Tasks map cleanly to API operations and parameters.
- One trust domain: the IdP, broker, and API are all the enterprise's.

Under those conditions it meets OWN-01 to OWN-03, IDF-01 to IDF-06, RTG-01 to RTG-03, DEL-01 to DEL-03, APR-02, CON-02, CON-03, RES-01, RES-02, and EVD-01, EVD-03 and EVD-04, using controls the enterprise already operates.

## Where visibility or control is missing

| Gap | Why | Affected controls | Ways to close it |
|---|---|---|---|
| Task and run context are asserted by the agent | Headers come from the agent; a compromised agent can lie about its task or run ID | EXE-01, RTG-01 | Have the orchestrator sign the run context, or put it in the token at issuance |
| Child runs and lineage | The API sees only the caller; it cannot tell a child from its parent unless lineage is propagated and trusted | EXE-02, DEL-02, DEL-04 | Issue child credentials through the broker with the parent's run ID and narrower scope |
| Actions that do not reach the API | Local tools, shell, file access, other SaaS calls | RTG-01, CON-01 | Framework hooks inside the agent; egress controls in the execution environment |
| Approval binding | Approval workflows usually approve a ticket, not exact parameters | APR-01 | Store a hash of the approved parameters and check it in the API's policy |
| Stopping in-flight work | Revocation has a propagation delay; the API can only deny the next call | CON-01, CON-03 | Short token lifetimes; terminate the workload in the execution environment |
| Evidence integrity | API and SIEM logs are administered by the same teams that operate the system | EVD-02 | Forward to a store administered separately, or sign and chain records |
| SaaS-embedded agents | Never touch this API | DSC-03 | Integration scopes, SaaS audit logs, recorded exceptions |

None of these gaps needs a particular product to close. Each can be closed with additional in-house work, open-source components, or commercial products.
