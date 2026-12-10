# Worked scenarios

| | |
|---|---|
| Status | Working draft, version 0.2.1, unreleased (prepared 2026-12-10; the last released version is 0.2 of 2026-12-10). Every scenario is a **Proposed** design walkthrough, not a record of a deployment. |
| Part of | [Enterprise Agentic IAM Reference Architecture](agentic-iam-reference-architecture.md) |
| Controls | Referenced by ID from the [control catalog](control-catalog.md). Tests are in [validation cases](validation-cases.md). |

Four scenarios. The first is developed end to end. The last is a case where the existing controls are enough without a dedicated runtime governance system.

## 1. Invoice and payment processing

| | |
|---|---|
| Agent | One persistent finance agent identity, with entitlements `invoices.read` and `payments.prepare`, not `payments.submit` |
| Owner | Business owner: accounts payable manager. Custodian: finance platform team. Risk owner: controller |
| Principal | Run A: an accounts payable clerk (delegated). Run B: none (assigned mandate) |
| Resources | Invoice system (read), payment system (prepare and submit are separate operations and separate permissions) |
| Task scope | Run A: summarize overdue invoices for supplier S. Run B: prepare this week's payment batch, total up to $10,000 |
| Existing IAM controls | IdP application for the agent; token exchange for delegated runs; payment system roles; payment system audit log |
| Remaining gap | The payment system sees a permitted role, not the task, the batch budget, or which run is calling |

**Allowed path (run B).** The orchestrator starts run B under the assigned mandate (EXE-01). The agent reads invoices and prepares payments. Before each prepare, the decision point checks effective authority (RTG-01) and reserves the amount against the $10,000 batch budget (DEL-03). The payment system enforces its own role check (RES-01) and records each prepared payment with the idempotency key (RES-02).

**Denied paths.**

- Run A tries to prepare a payment: denied, outside its task scope, though the agent is eligible.
- Run B tries to submit the batch: denied, no `payments.submit` entitlement. A treasury approver approving the request does not change that (APR-02).
- Two child runs of run B each reserve $6,000: the second is denied, or held pending without executing (DEL-03). A treasury approver approving it does not release it, because approval cannot raise a limit (APR-02). If the accounts payable manager, who owns run B's assigned mandate, raises the batch limit through a recorded change, the pending reservation is evaluated again before it executes; VC-37 tests the same rule for a delegation grant.
- A prepared payment's amount is changed after approval for a high-value line: the approval no longer matches and the change is denied (APR-01).

**Containment.** The controller sees an unexpected supplier and stops run B (CON-01). From the time the stop takes effect, its remaining children are denied at their next action and queued work does not start; a payment already accepted by the payment system is recorded as in flight and settled by reconciliation. Restoring requires the controller's decision (CON-04).

**Evidence.** Decision records for every prepare and every denial (EVD-01), the reservation ledger, the payment system's records joined by idempotency key (EVD-03), and the containment record.

```mermaid
sequenceDiagram
    autonumber
    participant Orch as Orchestrator
    participant Agent as Finance agent (run B)
    participant PDP as Decision point
    participant Ledger as Budget ledger
    participant Pay as Payment system
    participant Ev as Evidence store
    Orch->>Agent: start run B (run ID, assigned mandate, task, definition version)
    Agent->>PDP: prepare $6,000 to supplier S (action ID, idempotency key k1)
    PDP->>Ledger: reserve $6,000 under k1
    Ledger-->>PDP: reserved, $4,000 remaining
    PDP-->>Agent: allow (decision ID)
    PDP->>Ev: decision record
    Agent->>Pay: prepare payment (k1, run ID)
    Pay->>Pay: own role check
    Pay-->>Agent: accepted
    Pay->>Ev: resource record (k1)
    Agent->>PDP: prepare $6,000 to supplier T (key k2)
    PDP->>Ledger: reserve $6,000 under k2
    Ledger-->>PDP: refused, $4,000 remaining
    PDP-->>Agent: deny (budget)
    PDP->>Ev: decision record (deny)
    Agent->>PDP: submit batch
    PDP-->>Agent: deny (no submit entitlement)
    PDP->>Ev: decision record (deny)
    Ev->>Ev: reconcile decisions with resource records
```

## 2. IT service desk with privileged access

| | |
|---|---|
| Agent | Service desk agent acting for an on-call engineer |
| Owner | IT operations manager; custodian: service desk platform team |
| Principal | The engineer who opened the request |
| Resource | Production servers through PAM |
| Task scope | Restart one named service on one named host |
| Existing IAM controls | PAM vault with checkout approval and session recording; ticketing system |
| Remaining gap | A PAM checkout grants a session, not one command; the session can do more than the task |

Allowed: the agent obtains a delegated credential naming the engineer and itself (IDF-05); PAM issues a short session scoped to the host (IDF-04); the restart command is decided against the task (RTG-01). Denied: any other command in the session, any other host, and a checkout by an engineer who is not on call (their own authority does not include it, so the grant cannot either). Containment: security operations ends the session and revokes the checkout (CON-01, CON-03). Evidence: decision records, PAM session recording, the service's restart log.

## 3. Coding agent proposing a production deployment

| | |
|---|---|
| Agent | Coding agent acting for a developer |
| Owner | Engineering manager; custodian: developer platform team |
| Principal | The developer |
| Resources | Source repository, CI system, deployment pipeline |
| Task scope | Fix a named defect and propose a change |
| Existing IAM controls | Repository branch protection and required reviews; CI credentials scoped to the pipeline; deployment requires a release approval |
| Remaining gap | The agent's environment may hold credentials broader than the task (a developer's token, a cloud key) |

Allowed: the agent pushes a branch and opens a change for review. Denied: merging to the protected branch, triggering a production deployment, or reading secrets outside the repository. The developer cannot approve the agent's change alone, because branch protection requires another reviewer, and an approval would not grant the agent a deploy permission it lacks (APR-02). Containment: revoke the agent's repository token; stop its workspace (CON-03, CON-01). Evidence: repository audit log, CI logs, decision records for tool calls.

## 4. When existing controls are enough

| | |
|---|---|
| Agent | A reporting agent that runs nightly under its own mandate |
| Owner | Finance analytics lead; custodian: data platform team |
| Principal | None (assigned) |
| Resource | A read-only replica of the finance data warehouse |
| Task scope | Produce a fixed set of reports |
| Existing IAM controls | Its own service identity (IDF-01); read-only role on the replica (RES-01); no write paths; no delegation; warehouse query log |

No action it can take changes anything, it acts for nobody, and it starts no children. The resource's own read-only enforcement meets the objective of RTG-01 for this agent, the query log meets EVD-01 and EVD-03, and ownership and review (OWN-01, IDF-03) are handled by IGA as for any service identity. A dedicated runtime decision point would add little. The gap to watch is change: a new definition version that adds a write tool or a new resource (IDF-06) moves it out of this case.
