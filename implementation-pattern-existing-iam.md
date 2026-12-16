# Implementation pattern: extending existing IAM

| | |
|---|---|
| Status | Working draft, version 0.2.1 (2026-12-10). **Proposed.** A design, not a record of a deployment. Every assessment below is a design walkthrough; nothing has been executed. |
| Part of | [Enterprise Agentic IAM Reference Architecture](agentic-iam-reference-architecture.md), section 7 |
| Scenario | [Invoice and payment processing](scenarios.md#1-invoice-and-payment-processing) |

This pattern builds the finance scenario from four things most enterprises already run. No named product is needed; any identity provider, credential broker, API layer, and logging system with the listed capabilities will do. It then assesses, control by control, how far that design goes. Having an identity provider, PAM, an API gateway, IGA, or a SIEM does not by itself make a control effective; each assessment names the mechanism, what it assumes, and what is missing.

## Components

| Component | Capability it must have | What it does here |
|---|---|---|
| Identity provider (with a token service) | Application or workload identities; OAuth token exchange (RFC 8693) or an equivalent that names both subject and actor; audience-restricted tokens (RFC 8707) | Gives the finance agent its own identity. For delegated runs, exchanges the clerk's token for one naming the clerk as subject and the agent as actor |
| Credential broker | Issues short-lived credentials on request, scoped and audience-restricted; revocation | Issues each run a token for the invoice and payment APIs only, lasting no longer than the run |
| Policy enforcement at the API | A policy check before each operation, with the caller's claims and the request as input; a counter or transaction for budgets; idempotency keys | Decides each prepare against task scope and budget; denies submit for the agent; records each decision |
| Resource audit records | The payment system's own log of each operation, with the idempotency key | Records what actually happened, joined to decisions in the SIEM |

Supporting processes the enterprise already has: the IGA catalog for the agent's entitlements and reviews, the HR-driven leaver process for owners, change approval for definition versions, and a SIEM for reconciliation.

## Flow

1. The orchestrator starts a run with a run ID, the task, and the mandate, and records them in a run table the API can read. It asks the credential broker for a run credential; for a delegated run, the broker performs token exchange with the clerk's token.
2. The agent calls the payment API with the credential and an idempotency key. In the simplest form of the pattern the agent also sends the run ID and task identifier in request headers. That form is not enough for RTG-01; see [trusted run context](#trusted-run-context-rtg-01).
3. The API's policy check reads the token (subject, actor, scopes, audience), looks up the run's task and budget in the run table, reserves the amount in a database transaction, and allows or denies.
4. The payment system performs its own role check and writes its audit record with the idempotency key.
5. The SIEM joins decision records and payment records by idempotency key and alerts on unmatched entries.
6. To stop a run, an operator revokes its credential at the broker and marks the run stopped in the run table; the API denies the run from then on.

## Control-by-control assessment

Coverage uses the definitions in the [control catalog](control-catalog.md#assessing-a-design-or-an-implementation-against-a-control). Coverage is not maturity: every row is **Proposed**, and none has been tested.

| Control | Objective (short) | Coverage | Mechanism | Assumptions | Missing | Residual risk | Evidence needed to show coverage |
|---|---|---|---|---|---|---|---|
| OWN-01 | Owner and custodian before the agent runs | Conditional | IGA or registry record; the broker refuses credentials for an agent without an owner | The broker consults the registry before issuing | Nothing, if the check exists | An agent with a credential issued outside the broker | VC-08 run: refusal record for an ownerless agent |
| OWN-02 | Ownership follows people | Conditional | HR-driven leaver process covers agent owners | Agent identities are linked to their owners in IGA | Nothing, if the link exists | Agents not in the registry | VC-09 run: lifecycle records |
| OWN-03 | Named acceptance of residual risk | Conditional | Change approval records the risk owner for each definition version | Deployment is blocked without the approval | Nothing, if deployment is gated | Changes deployed outside the pipeline | VC-30 run: refusal of an unaccepted promotion |
| IDF-01 | Own identity, no borrowed credentials | Conditional | The agent has its own IdP application identity | The agent's environment holds no other credentials | An inventory of credentials the workload can reach | A personal token left in the environment | VC-25 run: credential inventory |
| IDF-02 | Registry linking every account | Partially supported | The IdP's application record | None | A registry that links the agent identity to all its accounts in other systems | Accounts in the payment system that no one links to the agent | VC-26 run: account-to-identity mapping |
| IDF-03 | Agent entitlements cataloged and reviewed | Conditional | IGA catalog and certification | Agent entitlements are in the catalog; decision records feed usage to reviewers | Usage data, unless decision records are exported to IGA | Reviewers certify without usage | VC-27 run: certification record and a denied action after removal |
| IDF-04 | Short-lived, late-issued credentials | Supported by design | The broker issues a per-run, audience-restricted token | The broker is the only source of credentials | Nothing within the scope | A locally validated token after revocation, until it expires | VC-18 run: issuance records and measured window |
| IDF-05 | Delegated context without personal credentials | Conditional | Token exchange naming subject and actor | The IdP supports it; resources read the actor claim | Actor attribution at resources that cannot read it | Resources that see only the agent or only the person | VC-28 run: token exchange record and resource log |
| IDF-06 | Definition changes reviewed | Conditional | Change approval for definition versions | New tools cannot reach production without approval | Detection of changes made outside the pipeline | Prompt or configuration changes outside the pipeline | VC-29 run |
| EXE-01 | Every run identified | Conditional | Run ID, task, and mandate written by the orchestrator to the run table | The run ID the API uses is bound to the caller's credential (see [trusted run context](#trusted-run-context-rtg-01)) | That binding, in the header form | A caller presenting another run's ID | VC-24 run |
| EXE-02 | Child runs bounded by the parent | Unsupported | None: the API sees only the caller | n/a | Lineage the API can trust, and a check of the parent's current authority | A child acting beyond its parent | VC-14, VC-15 runs |
| EXE-03 | Calls carry verifiable identity context | Not applicable | No agent-to-agent or MCP calls in this scenario | Stated scope | n/a | Applies once such calls are added | n/a |
| DEL-01 | Grants are records; amendments versioned | Partially supported | The token exchange records subject and actor; the run table holds task and budget | None | A grant record with constraints, expiry, parent grant, and versioned amendments | Changes to the run table with no authorizing principal recorded | VC-32, VC-37 runs |
| DEL-02 | Non-amplification at every hop | Partially supported | Token exchange can issue narrower scopes for one hop | One hop only | Trusted lineage; a check of each ancestor's current authority on every action (see [non-amplification](#non-amplification-del-02)) | A delegated run keeping authority after the principal's own authority shrinks | VC-37, VC-38 runs |
| DEL-03 | Aggregate limits reserved atomically | Conditional | Reservation in a database transaction with idempotency keys | Every prepare goes through the API; the payment system honors idempotency keys | Nothing, if both hold | A duplicate at the resource if it ignores the key | VC-02, VC-03, VC-36 runs |
| DEL-04 | Revocation reaches queued and in-flight work | Partially supported | The API denies a stopped run; the broker revokes its credential | Queued work uses the API | Revocation of derived grants; queued work outside the API | Work on other paths | VC-01, VC-07 runs |
| RTG-01 | Decide consequential actions, with trusted context | Conditional | Policy check at the API before each operation | Run context is bound to the caller by a trusted source; the API is the only path to money | The binding, in the header form; decisions for actions that do not reach the API | A caller asserting another task; local tools and other SaaS | VC-23, VC-24 runs |
| RTG-02 | Fail closed | Conditional | The API's policy check | It is configured to deny when the policy data cannot be read | Nothing, if configured | Misconfiguration | VC-16 run |
| RTG-03 | Decisions record versions | Conditional | The decision log | The policy version and definition version are logged with each decision | The definition version, unless the run table carries it | Records that cannot be replayed | VC-34 run |
| RTG-04 | Detect drift | Unsupported | None designed | n/a | Detection over decision records | Drift found only after harm | VC-35 run |
| APR-01 | Approval bound to one action | Unsupported | Approval workflows usually approve a ticket | n/a | A hash of the approved parameters, checked at the API, single-use and expiring | A changed amount passing on an old approval | VC-04, VC-05 runs |
| APR-02 | Approval cannot create authority | Supported by design | The agent has no `payments.submit`; the API denies submit regardless of approval | Approval systems never grant entitlements | Nothing within the scope | None identified | VC-06, VC-36 runs |
| CON-01 | Stop a run | Partially supported | Deny the run at the API; revoke its credential (see [stopping a run](#stopping-a-run-con-01)) | The API is the only path | Queued-work prevention outside the API; cancellation; termination | Work on unmediated paths; accepted actions | VC-41 run |
| CON-02 | Quarantine an agent | Partially supported | Disable the agent's IdP application to stop new credentials | Disabling is reflected by the broker | Denial of every run at the API; revocation of existing credentials; delegated work (see [quarantining an agent](#quarantining-an-agent-con-02)) | Existing tokens and other paths | VC-17 run |
| CON-03 | Revoke credentials and grants | Partially supported | Broker revocation | The payment API checks tokens online | Online checks or a revocation signal at every resource | Locally validated tokens until expiry | VC-18 run |
| CON-04 | Restoration is a decision | Unsupported | None designed | n/a | A restoration step by the assigned role | Restoration by whoever holds console access | VC-39 run |
| CON-05 | Control plane changes are authorized | Partially supported | Administrative roles in the IdP, the broker, and the API policy store; change approval for policy | The agent's credentials carry no administrative scope; policy changes go through change approval | Authenticated delivery of policy to the API; one role model across the IdP, broker, and run table | An administrator of any one component changing it alone; direct edits to the run table | VC-42, VC-43, VC-44 runs |
| CON-06 | Enforced state is reported and reconciled | Unsupported | None designed | n/a | Each enforcement point reporting the policy version and containment state it enforces, compared with the intended state | Containment counted as effective at a point that never received it | VC-45, VC-46 runs |
| RES-01 | Resources keep their own control | Supported by design | The payment system's own role check | It is enforced on every request | Nothing within the scope | None identified | VC-10 run |
| RES-02 | Resources report outcomes | Conditional | Payment system audit log | It records the idempotency key | Nothing, if it does | Other resources without correlation | VC-40 run |
| EVD-01 | Decision records | Partially supported | API decision log | None | Parent run ID, grant ID, and definition version, unless the run table supplies them | Records that cannot be traced to a grant | VC-33 run |
| EVD-02 | Records tamper-evident | Unsupported | None: logs are administered by the operating teams | n/a | Forwarding to a separately administered store, or signed and chained records | Undetected alteration | VC-19 run |
| EVD-03 | Decisions reconcile with resource outcomes | Conditional | SIEM join by idempotency key (see [outcome reconciliation](#outcome-reconciliation-evd-03)) | The payment system records the key and the credential; a reconciliation window is set | An explicit unknown state and alert | Changes at resources without records | VC-11, VC-12, VC-40 runs |
| EVD-04 | Evidence excludes secrets | Conditional | API decision log | Tokens and sensitive arguments are excluded from the log | Nothing, if configured | Tokens logged by default | VC-20 run |
| DSC-01, DSC-02 | Discovery and reconciliation | Not assessed | Outside this scenario | n/a | n/a | n/a | n/a |
| DSC-03 | Record what cannot be inspected | Not applicable | No SaaS-embedded agent in this scenario | Stated scope | n/a | n/a | n/a |

## Notes on the hardest controls

### Trusted run context (RTG-01)

If the run ID and task arrive in headers the agent sets, a compromised or misbehaving agent can claim another run's task. RTG-01 is then only conditionally met. Any one of these establishes the binding, and the architecture does not prefer one:

- **Trusted server-side context.** The orchestrator writes run, task, and mandate to the run table; the credential the broker issues names the run, and the API reads the context from the table by that name, ignoring anything the agent sends.
- **Token claims.** The broker or authorization server puts the run ID, task, and mandate into the token it issues for the run.
- **Signed execution context.** The orchestrator signs the run context, and the API verifies the signature and checks it matches the credential's subject.
- **Authenticated orchestration metadata.** The orchestration platform supplies run metadata to the API over an authenticated channel.

### Non-amplification (DEL-02)

Token exchange can issue a narrower token at one hop. It does not keep checking, on every action, that each ancestor still holds the authority: RFC 8693 records prior actors as "informational only." Continuous non-amplification needs (1) a lineage the decision point can trust (which grant and run each run derives from), (2) the current state of each ancestor grant and each delegating principal's authority, and (3) a policy evaluation on each action that intersects them, with a denial when any ancestor has narrowed or been revoked.

### Stopping a run (CON-01)

| Outcome | This pattern |
|---|---|
| Deny subsequent actions | Yes, for calls through the API, from the time the run table is updated |
| Prevent queued work | Only for queued work that calls the API |
| Request cancellation | Not designed |
| Terminate execution | Not designed; needs the execution environment |
| Handle actions already accepted | Recorded through reconciliation; not reversed |

### Quarantining an agent (CON-02)

Stopping one run is not quarantine. To quarantine the finance agent this pattern would also need: a deny at the API for every run of the agent identity (by actor or client ID), not one run ID; refusal of new credentials at the broker; revocation of existing credentials and of delegation grants to the agent; the same deny at every other enforcement point that decides the agent's actions; handling of its unmediated paths through credential revocation; and a measured propagation window for each. As written, only the second is designed.

### Outcome reconciliation (EVD-03)

A decision record shows the API allowed a prepare, not that the payment system made it. The join by idempotency key uses the payment system's own record as the outcome. An allowed action with no matching record after the window is marked **unknown** and alerted, never completed. A payment-system change made with the agent's credential and no matching decision is an unmediated change, sent to discovery.

## Where this design is enough

When the agent's only path to money is the payment API, it holds no other credentials, every consequential operation is an API call the enterprise controls, and the IdP, broker, and API are in one trust domain, the rows marked supported or conditional above can be met with controls the enterprise already operates, once their conditions are shown to hold. An enterprise in that position can reasonably conclude that it needs no additional product for this agent. [Scenario 4](scenarios.md#4-when-existing-controls-are-enough) is a case where even less is needed.

## Ways to close the gaps

| Gap | Affected controls | Ways to close it |
|---|---|---|
| Run context asserted by the agent | EXE-01, RTG-01 | Any of the [trusted run context](#trusted-run-context-rtg-01) options |
| Child runs and lineage | EXE-02, DEL-02, DEL-04 | Issue child credentials through the broker with the parent's run and grant, and check ancestors on each action |
| Actions that do not reach the API | RTG-01, CON-01 | Framework hooks inside the agent; egress controls in the execution environment |
| Approval binding | APR-01 | Store a hash of the approved parameters and check it at the API, single-use and expiring |
| Stopping and quarantine | CON-01, CON-02, CON-03, CON-04 | Short token lifetimes; online token checks or revocation signals; workload termination; agent-wide deny; a restoration step |
| Evidence integrity | EVD-02 | Forward to a separately administered store, or sign and chain records |
| Drift | RTG-04 | Detection rules over decision records |
| SaaS-embedded agents | DSC-03 | Integration scopes, SaaS audit logs, recorded exceptions |

None of these gaps needs a particular product to close. Each can be closed with additional in-house work, open-source components, or commercial products.
