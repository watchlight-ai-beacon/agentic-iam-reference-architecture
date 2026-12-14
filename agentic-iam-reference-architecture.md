# Enterprise Agentic IAM Reference Architecture

| | |
|---|---|
| Status | **Working draft, version 0.2.1** (2026-12-10). Proposed architecture. Not an industry standard, and not endorsed by NIST or any standards body. |
| Editor | Aldo Pietropaolo, Watchlight AI. See [GOVERNANCE.md](GOVERNANCE.md) for how decisions are made and how affiliations are disclosed. |
| License | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Share and adapt with credit. |
| Web edition | https://www.watchlight.ai/resources/agentic-iam-reference-architecture |
| Related | [Glossary](agentic-iam-glossary.md), [Standards mapping](standards-mapping.md), [Control catalog](control-catalog.md), [Enforcement coverage](enforcement-coverage.md), [Ownership RACI](ownership-raci.md), [Scenarios](scenarios.md), [Validation cases](validation-cases.md), [Implementation pattern using existing IAM](implementation-pattern-existing-iam.md) |

*A practical, vendor-neutral architecture for extending enterprise identity infrastructure to discover, manage, authorize, and govern AI agents throughout their identity and execution lifecycles.*

The question it answers: **how do we extend the IAM, PAM, and IGA we already operate to govern AI agents, and how do we know the controls worked?**

## 1. Scope and status

The architecture describes **responsibilities, outcomes, and tests**, not products. Every control in the [control catalog](control-catalog.md) can be met by existing enterprise identity infrastructure, native agent framework controls, in-house code, open-source projects, or commercial products. The architecture never requires a particular product, and a logical responsibility never implies buying or running a separate service. Implementations that want to show how they meet the controls can submit to [implementations/](implementations/README.md), under the same rules for everyone. The architecture is complete without that directory.

Every element is marked with one of three maturity labels:

| Label | Meaning |
|---|---|
| **Proposed** | Recommended pattern, reasoned from standards and practice. Not yet shown working end to end. |
| **Demonstrated** | Shown working in a reproducible example that anyone can run from public materials, with stated versions and limits, and a recorded run of the relevant [validation cases](validation-cases.md). |
| **Validated** | Implemented in a production enterprise environment and reviewed by someone other than the implementer. Nothing is in this state in version 0.2.1. |

In version 0.2.1, everything is **Proposed** unless the text says otherwise.

Maturity is one of four separate dimensions used when a design or implementation is assessed against a control: **coverage** (does the design address the objective), **evidence** (what supports the claim), **review status** (who checked it), and **maturity** (how far it has been proven). They are defined in the [control catalog](control-catalog.md#assessing-a-design-or-an-implementation-against-a-control). Writing a validation case for every control is design coverage; it is not evidence that any implementation works.

## 2. Design principles

1. **Extend, don't replace.** The IdP, IGA, PAM, secrets management, and SIEM an enterprise already runs participate in the architecture. Agents are added as identities; the foundation is not rebuilt.
2. **Separate identity from execution.** Ownership, eligibility, and lifecycle attach to the persistent agent identity. Authority, credentials, and decisions attach to each run. (See the [glossary](agentic-iam-glossary.md).)
3. **Authority never grows along a delegation.** Delegated authority is equal to or narrower than its source at every hop, evaluated against the source's current authority. This is non-amplification; strict attenuation (always narrower) is an option, not a requirement. See [effective authority](#effective-authority).
4. **Decide before the action, at the point of action.** Persistent access is necessary but not sufficient. Consequential actions are decided individually, under current conditions, before they run.
5. **Every agent has a named, accountable person.** An agent without an owner does not run.
6. **Evidence is a product of the architecture.** Decisions, approvals, containment, and resource outcomes produce records that someone other than their writer can check, and those records feed back into identity governance.
7. **No single choke point is assumed.** Enforcement happens in several places (inside the agent, at gateways, at MCP servers, at resources). The architecture does not require all traffic to pass one proxy.

## 3. The five planes

The planes are **logical responsibilities**. They are not deployment tiers, network zones, or product categories, and one system can carry responsibilities from several planes.

**Open question for reviewers.** Five planes is a working proposal. In particular, should the runtime decisions in plane 4 stay a separate plane, or be folded into planes 2 and 5 as extensions of IAM enforcement and resource control? Challenges are welcome as [proposals](CONTRIBUTING.md).

```mermaid
flowchart LR
    subgraph P1["1 Ownership and accountability"]
      O1[Business owner]
      O2[Technical custodian]
      O3[Delegating principals]
      O4[Risk and production approval]
    end
    subgraph P2["2 Enterprise identity foundation"]
      I1[IdP and workload identity]
      I2[Agent registry]
      I3[IGA: lifecycle, entitlements, certification]
      I4[PAM, secrets, credential brokers]
    end
    subgraph P3["3 Agent execution"]
      E1[First-party, third-party, SaaS-embedded agents]
      E2[Runs and child runs]
      E3[MCP clients, A2A calls]
    end
    subgraph P4["4 Agent Runtime Governance"]
      G1[Policy decision]
      G2[Policy enforcement points]
      G3[Approval, delegation limits, containment]
      G4[Decision records]
    end
    subgraph P5["5 Enterprise resources"]
      R1[MCP tools, APIs, SaaS]
      R2[Data, cloud, systems of record]
      R3[Resource audit records]
    end
    subgraph X["Cross-cutting"]
      D1[Discovery and reconciliation]
      V1[Evidence and outcome reconciliation]
    end
    P1 -- "owns, sponsors" --> P2
    P2 -- "identity, eligibility, credentials" --> P3
    P3 -- "each action" --> P4
    P4 -- "allowed actions" --> P5
    P4 -. "decision records" .-> V1
    R3 -. "outcomes" .-> V1
    V1 -. "usage, gaps, outcomes" .-> P2
    V1 -. "exceptions, risk" .-> P1
    D1 -. "observed agents, tools, accounts" .-> P2
```

### Plane 1: Ownership and accountability

Who answers for each agent and each run: business ownership, technical custodianship, delegating principals, risk ownership, production approval authority, human oversight, and organizational accountability. The [ownership RACI](ownership-raci.md) gives each decision one accountable role.

Key requirements (OWN-01 to OWN-03):
- Every agent identity records a named business owner and a technical custodian.
- Every run that acts for someone records the delegating principal.
- Ownership transfers through the same joiner, mover, leaver process that handles the people involved.
- A production decision names who accepted the residual risk.

### Plane 2: Enterprise identity foundation

The systems that establish who the agent is, what it is eligible for, and how it is credentialed: identity providers, IGA, an agent registry, workload identity, PAM, secrets management, credential brokers, entitlement catalogs, lifecycle management, and access certification.

Plane 2 keeps four things apart (see the [glossary](agentic-iam-glossary.md)):

- **Agent identity** is the persistent identity that ownership, entitlements, and evidence attach to.
- **Agent accounts** are how that identity appears in each system: an IdP application, a service principal, a SaaS integration user. One identity can have several accounts. The account's type in a given system (service account, application, integration user) is a property of the account, not of the agent.
- **Entitlements** are what the identity is eligible for.
- **Credentials** are what a workload presents at a moment in time.

Key requirements (IDF-01 to IDF-06):
- Each agent has its own identity, recorded in a registry that links every account representing it. No agent runs on a person's credentials or on a credential shared with other agents or people.
- When an agent acts for a person, it receives a credential naming both the person and the agent (for example through token exchange), never the person's own credentials or session.
- Entitlements for agents live in the same catalog as other entitlements, so certification covers them.
- Credentials are short-lived and issued as late as practical; standing secrets are the exception and are recorded.

Plane 2 is responsible for **eligibility and lifecycle**: who may hold what, and whether the agent should exist. Its systems also enforce in real time (an IdP refuses a token, a PAM vault refuses a checkout), and those real-time checks are part of the architecture's enforcement, alongside plane 4. The line between planes 2 and 4 is the question asked, not the speed: plane 2 asks whether this identity may hold this access; plane 4 asks whether this run may take this action now.

### Plane 3: Agent execution

Where agents run: enterprise-built, third-party, and SaaS-embedded agents; orchestration frameworks; persistent and ephemeral workloads; instances; runs; child runs; agent-to-agent communication; MCP clients and servers.

Key requirements (EXE-01 to EXE-03):
- The persistent agent identity is distinguishable from each workload instance and each run. Several agents may share one workload identity, as long as each run carries its own agent identity in a form the decision point trusts.
- Each run carries its task, its mandate (assigned, or a delegation grant), its delegating principal if any, and its definition version.
- Child runs are started under one parent run and are bounded by the parent's current authority.
- Agent-to-agent and MCP calls carry enough identity context for the receiving side to decide.

### Plane 4: Agent Runtime Governance

The decisions and controls applied to individual runs and actions: task-scope declaration, runtime authorization, policy decision and enforcement points, delegation grant checks, non-amplification and aggregate limits, human approval, drift and anomaly detection, containment (stopping runs, quarantining agents, revoking credentials and grants), and decision records.

Key requirements (DEL-01 to DEL-04, RTG-01 to RTG-04, APR-01, APR-02, CON-01 to CON-04):
- Consequential actions are decided before they execute, against current policy, with the action's details and the run's context as inputs.
- Approvals are bound to one specific action and its details, are single-use and expiring, cannot be granted by the principal or agent they were raised for, and cannot add authority the run lacks. Raising a limit or widening a grant is a grant amendment, a separate authorized change.
- An operator can stop a run and its descendants, quarantine an agent across all its runs, and revoke its credentials and grants, and each of those is recorded.
- Decisions, allowed and refused, produce records linked to the agent identity, the run, the grant, and the delegating principal.

### Plane 5: Enterprise resources

What agents act on: MCP tools, APIs, enterprise applications, SaaS, databases, cloud infrastructure, financial systems, and systems of record.

Key requirements (RES-01, RES-02):
- Resources continue to enforce their own access control on every request. Agent Runtime Governance adds to it; it does not replace it.
- Where a resource can receive the delegating principal and task details, it should, so it can decide too.
- Resources report the outcome of consequential operations in a form that can be correlated to the decision that allowed them.

### Cross-cutting: governance feedback

Runtime evidence flows back into identity governance (unused or misused entitlements), access reviews (what the agent actually did), risk management, security operations (SIEM and SOAR), incident response, compliance reporting, lifecycle decisions (retire, re-scope), and policy refinement.

### Cross-cutting: evidence and outcomes

A decision record shows that something was allowed. It does not show that anything happened. A signed allow decision, by itself, proves no business result. Evidence therefore follows each consequential action through these states:

| State | Meaning | Usual source |
|---|---|---|
| Proposed | The run intends the action | Agent or framework |
| Authorized | A decision allowed it (and any approval was satisfied) | Decision point |
| Attempted | It was sent to the resource | Enforcement point nearest the resource |
| Accepted | The resource acknowledged the request | Resource response |
| Completed | The resource confirms the effect | Resource audit record or event |
| Failed | The resource refused or the operation failed | Resource response or record |
| Unknown | No outcome within the reconciliation window | Reconciliation |

Requirements (EVD-01 to EVD-04):

- **Correlation.** Records share identifiers: run ID, parent run ID, action ID (one per logical action), attempt ID (one per retry), decision ID, grant ID, approval ID, and an idempotency key or request ID the resource also records. They also name the policy version and definition version.
- **Trusted sources.** The resource's own record is the stronger evidence of an effect; the agent's report of its own actions is the weakest. Each record names its source.
- **Gap detection.** Reconciliation flags allowed actions with no outcome (marked unknown, then investigated) and resource changes made with an agent's credentials that have no matching decision (an unmediated path, sent to discovery).
- **Integrity.** Records are tamper-evident to someone other than their writer. Integrity mechanisms can show that a record is unaltered, who signed it, and that records in a signed sequence are missing. They cannot show that every relevant event was captured in the first place, that a recorded event happened, or that a business outcome occurred; correlation with the resource's own record does that part.
- **Confidentiality and retention.** No secrets or credentials in evidence. Sensitive arguments are kept as references or keyed hashes. Access and retention follow the data's classification.

### Cross-cutting: discovery and reconciliation

The registry is only as good as what it misses. Discovery (DSC-01 to DSC-03) looks for agents from independent observations rather than self-registration: identity provider logs, network and gateway traffic, SaaS admin consoles, code and configuration repositories, procurement and expense records. It looks for shadow agents, agent features embedded in SaaS products, unregistered MCP servers and tools, shared or personal accounts used by agents, agents whose owner has left, and registered agents that are never observed.

Each finding goes through the same path:

1. **Observe**: record what was seen, where, and when.
2. **Verify**: confirm it is an agent or tool, and find who runs it.
3. **Resolve**: register it with an owner; restrict it (revoke its credentials or block it at the boundary); grant a time-bound exception with a risk owner; or retire it.
4. **Review**: exceptions and restrictions come back to access review until closed.

Some agents cannot be inspected or stopped by the enterprise: a vendor's agent inside its own SaaS product, or a partner's agent calling in. For these, the enterprise can control only its own side: the scopes it grants the integration, its own API and data boundaries, and the ability to disconnect. DSC-03 records what is visible, what can be stopped, and who accepted the rest.

## 4. Agentic IAM and Agent Runtime Governance

Two complementary disciplines. Neither is a product category, and some platforms cover parts of both.

| | Agentic IAM (mostly planes 1 and 2) | Agent Runtime Governance (plane 4) |
|---|---|---|
| Question | Who or what is this agent, who owns it, should it exist, what may it be eligible for, are its credentials managed, is its access still appropriate? | What authority is this run exercising, is this action permitted now, is delegated authority still bounded, is the run off its mandate, must it be stopped, did the outcome match? |
| Object | Agent identity, accounts, entitlements, credentials | Runs, actions, grants, decisions, containment state |
| Evidence it needs from the other | Runtime evidence of what was actually used and refused | Identity, ownership, eligibility, and delegation grants |

Both act at all time scales. An IGA review takes weeks; an IdP refusing a token takes milliseconds. A runtime decision takes milliseconds; a containment review can take days.

### Effective authority

**Rule.** A run may take an action only if every applicable condition below allows it, evaluated at the time of the action:

1. **Eligibility.** The agent identity holds an entitlement, through an assignment, covering the action on the resource.
2. **Mandate.** Exactly one mandate applies to the run: the agent's own **assigned** mandate, or one **delegation grant**. Under a grant, the delegating principal must also currently hold the authority delegated. Assigned and delegated authority are never combined: a run acting for a person cannot use privileges the agent holds for its own scheduled work, and the reverse.
3. **Grant constraints.** Limits recorded on the grant (amount, recipient, resource, time window, expiry, aggregate budget) are satisfied.
4. **Task scope.** The action is within the task declared when the run started.
5. **Parent.** For a child run, the parent run's current effective authority allows the action. A restriction added to the parent after the child started applies to the child from its next action.
6. **Current policy.** Policy allows the action, or requires approval and a valid approval bound to this action exists (APR-01). Approval satisfies a condition; it never adds authority (APR-02). See [approval, amendment, and new grants](#approval-amendment-and-new-grants).
7. **Containment.** Neither the run, any ancestor run, nor the agent identity is stopped, quarantined, or revoked.
8. **Resource.** The resource's own access control allows the request. This is the final decision.

**Absent versus inapplicable.** A constraint is *inapplicable* when it does not concern the action (an amount limit on a read). A constraint is *absent* when it concerns the action but nothing was recorded (a payment grant with no amount limit). Policy declares which constraint types apply to which action classes. An inapplicable constraint is ignored. An absent constraint on a consequential action denies it; on other actions, policy decides.

**Worked example.** A finance agent holds entitlements `invoices.read` and `payments.prepare`. It does not hold `payments.submit`.

- Run A acts under a grant from an accounts payable clerk: "summarize overdue invoices for supplier S", expiring in one hour. Effective authority: read invoices for supplier S, for one hour. Preparing a payment is denied: it is outside the task, even though the agent is eligible.
- Run B runs under the agent's assigned mandate: "prepare the weekly payment batch, up to $10,000". Effective authority: read invoices, and prepare payments totalling at most $10,000. Submitting the batch is denied, and no approval can change that, because the agent has no `payments.submit` entitlement. A person with that entitlement, or a separately entitled agent under its own approval rule, submits.

**Set notation (optional).** Treat each condition as the set of (action, resource) pairs it permits at time *t*. For run *r* of agent identity *g*:

`EA(r, t) = E(g) ∩ M(r, t) ∩ C(r, t) ∩ T(r) ∩ EA(parent(r), t) ∩ P(t) − X(t)`

where *E* is eligibility, *M* is the single applicable mandate (the assigned mandate *A(g)*, or the grant's delegated authority, itself bounded by the principal's current authority), *C* the grant constraints, *T* the task scope, *P* current policy, and *X* everything removed by containment. For a root run, the parent term is omitted. *M* is never *A(g) ∪ D*. The resource then applies its own check *R(x)* to the final request. Set intersection describes per-action limits only; aggregate limits need state (next section).

### Approval, amendment, and new grants

Three operations can look alike to a user. They are different, and only the last two can change authority.

| Operation | What it does | What it cannot do | Required |
|---|---|---|---|
| **Action approval** (APR-01, APR-02) | Satisfies a policy condition for one action that is already within the run's effective authority | Add an entitlement; expand delegated authority; increase a grant's budget; extend a grant's expiry; override an explicit denial; widen the permitted resources | Bound to the action's exact details, single-use, expiring, not given by the requester or the agent |
| **Grant amendment** (DEL-01, DEL-02) | Changes an existing delegation grant: a higher budget, a later expiry, another resource | Exceed the amending principal's own current authority; widen existing child grants by itself | Explicit authorization for the amendment; the authorizing principal recorded; a new grant version, with earlier versions and their evidence kept; the grant's constraints evaluated again; a stated treatment of existing child grants; a fresh decision before any pending action runs |
| **New delegation grant** (DEL-01) | Establishes new authority through a separately authorized delegation | Continue an expired or revoked grant, unless that continuation is itself explicitly authorized and recorded as a new grant | The same fields and checks as any grant |

An assigned mandate follows the same rule: its limits change only through a recorded change by the role that owns it, never through an action approval.

Changing a parent grant does not change its children. A child grant amended upward is a separate amendment, allowed only where the delegation policy permits it and authorized by a principal who holds the authority. A parent grant narrowed or revoked limits its children from their next action (DEL-02, DEL-04).

### Non-amplification and strict attenuation

- **Non-amplification (required):** a grant or child run receives authority equal to or narrower than its source's current authority. DEL-02.
- **Strict attenuation (optional):** each hop must be strictly narrower. Useful where depth itself is a risk; it cannot be the only control, because a chain of small narrowings can still reach a harmful action.

A subset check on each request cannot enforce an aggregate limit. Example: a grant allows payments up to a **$10,000 total**. Two child runs each request **$6,000** at the same time. Each request is a subset of the grant ($6,000 ≤ $10,000), so a per-request check allows both, and $12,000 goes out.

Prevention (DEL-03) needs an authoritative ledger for the grant's budget and an atomic reserve step before the action:

1. Child 1 reserves $6,000 with idempotency key *k1*. The ledger atomically checks $6,000 ≤ $10,000 remaining and records the reservation. Remaining: $4,000.
2. Child 2 tries to reserve $6,000 with *k2*. $6,000 > $4,000: denied, or held pending without executing. An action approval cannot release it, because approval cannot increase the grant's budget. If a principal who holds the authority amends the grant to a higher budget (a new grant version), the pending request is evaluated again against the amended grant before anything executes.
3. Child 1's payment completes: the reservation is committed. If it fails, the reservation is released. If the outcome is unknown, the reservation is held until reconciliation settles it.
4. Child 1 retries after a timeout with the same key *k1*. The ledger returns the existing reservation and the resource, given the same idempotency key, returns the original result. No second reservation, no second payment.

Any mechanism with the same effect (a database transaction, a counter in the decision point, a resource-side limit) meets the control.

### Work that continues after the call

Agents hand work off in three different ways, and each has different rules.

| Kind | What it is | Authority | When the source is revoked |
|---|---|---|---|
| Synchronous child | A child run the parent waits on | Bounded by the parent's current authority | Denied at its next action |
| Asynchronous work under a live grant | Queued jobs, scheduled follow-ups, A2A tasks that continue after the parent returns | Bounded by the grant, checked on every action | Queued items are denied when they start; in-flight items are denied at their next action |
| Transfer under a new mandate | Work handed to another agent or team that takes responsibility for it | Independently authorized: a new grant from a principal accountable for it, or the receiver's assigned mandate | Not stopped automatically. Lineage records the origin; the new mandate's owner decides |

Responsibility for queued and in-flight work stays with the owner of the grant it runs under. Transfer is a decision with its own record; it is never implied by a call.

### Stopping work: cancellation, expiry, revocation, containment

These are different mechanisms with different guarantees.

| Mechanism | What it does | What it does not do |
|---|---|---|
| Cooperative cancellation | Asks the receiver to stop. MCP: servers "SHOULD" stop and "MAY ignore" a cancellation; on Streamable HTTP a client disconnect counts as cancellation. A2A CancelTask: "success is not guaranteed." | Does not stop a receiver that ignores it or has already finished; a request treated as cancelled may already have had effects |
| Expiry | A grant or credential stops being valid at a set time, enforced at the next check | Does not stop an action already accepted |
| Revocation | Withdraws a grant or credential (RFC 7009 for OAuth tokens) | Takes effect only where it is checked. RFC 7009 acknowledges a propagation delay and sets no maximum; a self-contained token validated locally stays usable until it expires unless the deployment adds an online check or a revocation signal. Does not stop work already running |
| Denial of future actions | Enforcement points deny every action from the run and its descendants | Covers mediated paths only |
| Process termination | The execution environment stops the workload | Does not reach work already sent to remote agents or resources |
| Subtree containment | Applies denial, revocation, and termination to a run and all its descendants, through enforcement points that do not depend on the agents cooperating | Does not reverse committed effects |

After any of these, some work may still be in flight: requests already accepted by a resource, tasks at remote agents that ignored cancellation, tokens cached at resource servers, and actions on unmediated paths. Containment records each as in flight, and reconciliation (EVD-03) settles its final state. Reversing a committed effect, such as a payment, is a business process (a refund, a correction) with its own authority; containment does not claim it.

### Containment semantics

The same words are used across the controls, scenarios, validation cases, and implementation entries with these meanings. Each row states an outcome, not a mechanism; any mechanism that achieves the outcome meets it.

| Operation | Target | Intended outcome | Future actions | Active execution | Queued work | Descendants | Credentials | Possible residual exposure | Required evidence |
|---|---|---|---|---|---|---|---|---|---|
| **Action denial** | One action | This action does not run | Unaffected; each is decided on its own | Unaffected | Unaffected | Unaffected | Unaffected | None for this action on a mediated path | Decision record (EVD-01) |
| **Suspension** | An agent identity (lifecycle) | The agent does not start new work while a lifecycle question is settled, for example a departed owner (OWN-02) | New runs refused | As the suspension decision states; for security reasons use quarantine | Does not start | No new children | No new issuance | Runs allowed to finish | Lifecycle record with who decided and why |
| **Run termination (stop)** | One run and its descendants (CON-01) | The run takes no further action | Denied | Cancellation requested; terminated where the environment is controlled | Does not start | Denied from their next action | Revoked where issued per run (CON-03) | Actions already accepted; remote work that ignores cancellation; unmediated paths until terminated | Containment record; effective time per point; denials; cancellation results; in-flight records |
| **Agent quarantine** | An agent identity, all runs (CON-02) | No run of the agent acts | Denied for every run | As run termination, for every run | Does not start | Denied | No new issuance; existing revoked (CON-03) | As run termination; locally validated credentials until refused or expired | Containment record; per-point effective time; refusals; exposure windows |
| **Delegation subtree containment** | A run or grant and everything derived from it | No action under the subtree, without relying on the agents' cooperation | Denied | Terminated or denied at enforcement points independent of the agents | Does not start | Included | Revoked for the subtree | As run termination | Containment record naming the subtree; denials across it |
| **Grant revocation** | A delegation grant and grants derived from it (DEL-04) | No further action under the grant | Denied | Denied from the next action | Denied when it starts | Derived grants revoked | Credentials tied to the grant revoked | Actions already accepted | Revocation record; denials citing the grant |
| **Credential revocation** | A credential (CON-03) | The credential stops being accepted | Refused where the credential is checked online, or once a revocation signal reaches the checker | Work holding the credential fails at its next check | Fails when it presents the credential | Unaffected unless their credentials are revoked too | Revoked | Locally validated credentials, until expiry or a revocation signal | Revocation record; refusals; measured window |
| **Restoration** | A contained run or agent (CON-04) | Containment is lifted by a recorded decision | Decided normally again | None resumes by itself | Starts only if re-submitted | Only those named in the decision | Not reinstated; issued again | None | Restoration record with role, reason, and scope |

**Time matters, and is measured rather than assumed.** A containment record distinguishes the time of the administrative decision from the time enforcement became effective at each point. Actions accepted by a resource before that time are recorded as in flight; actions authorized but not yet executed are denied when they reach an enforcement point after that time; an enforcement point that cannot be reached is recorded as not yet effective; outcomes nobody can confirm are marked unknown (EVD-03). The architecture sets no universal latency limit. Each organization sets its own exposure limit per action class, justifies it, and measures it ([validation cases](validation-cases.md) record the measured window).

## 5. Control plane, data plane, trust boundaries

- **Control plane:** the registry, policy administration, entitlement catalog, grant store, approval workflow, and containment controls. Changes here are administrative and recorded. The control plane is itself a target: an attacker, an insider, or an agent that can change it can undo containment without touching the enforcement points. Changes are made only by the assigned roles and never by an agent (CON-05), and each enforcement point reports the state it actually enforces, so the gap between decision and enforcement is measured (CON-06).
- **Data plane:** the agent's actions and the enforcement points that see them. Decisions are made here, per action.
- **Enforcement points can sit in several places**, and most enterprises will use more than one: inside the agent or framework, at a gateway, at MCP servers, at the resource, and in the execution environment. Each sees different context and can be bypassed in different ways. The [enforcement coverage matrix](enforcement-coverage.md) compares them. The architecture recommends at least one point that sees the action's details and the run's context, and one that does not depend on the agent's own cooperation.
- **Trust boundaries** to mark on any deployment diagram: between the agent's model and its tools (untrusted input enters here); between the agent and the enforcement point; between your tenant and a third-party or SaaS agent; between trust domains when authority crosses organizations.

## 6. Series deliverables and status

Each part of the Agentic IAM Architecture and Governance series adds one artifact to this architecture. Draft artifacts can appear in this repository before their article; an article's status is listed separately.

| Part | Subject | Deliverable | Article | Draft in this repository |
|---|---|---|---|---|
| 1 | Agent identity and ownership | Ownership model, classification taxonomy, RACI matrix | Published 2026-12-09 | Ownership roles and classification in the [glossary](agentic-iam-glossary.md); [RACI](ownership-raci.md) added in 0.2 (Proposed; not in the published article) |
| 2 | Agent registry | Logical identity schema and registry requirements | Upcoming | Object model in the glossary; IDF-02, DSC-01, DSC-02. Schema: not yet |
| 3 | Joiner, mover, leaver | Lifecycle state machine and provisioning workflows | Upcoming | OWN-02, IDF-06. State machine: not yet |
| 4 | On-behalf-of | Delegation sequence diagrams and authority model | Upcoming | [Effective authority](#effective-authority); finance sequence in [scenarios](scenarios.md) |
| 5 | Entitlements | Entitlement and effective authority model | Upcoming | Effective authority rule; IDF-03 |
| 6 | Access reviews | Agent access certification template | Upcoming | IDF-03. Template: not yet |
| 7 | Secrets and credentials | Credential issuance, rotation, revocation architecture | Upcoming | IDF-04, IDF-05, CON-03 |
| 8 | Third-party agents | Third-party onboarding and governance framework | Upcoming | DSC-03; SaaS case in [enforcement coverage](enforcement-coverage.md) |
| 9 | Governance operating model | Decision rights, accountability, control matrix | Upcoming | [Control catalog](control-catalog.md), [RACI](ownership-raci.md) |
| 10 | Reference architecture | Integrated architecture and implementation roadmap | Upcoming | This document becomes version 1.0 only when the series is complete and the architecture has been reviewed |

What remains for later parts: the registry schema, the lifecycle state machine, the certification template, the third-party onboarding framework, and the implementation roadmap.

## 7. Implementation options

Every capability can be built from patterns most enterprises already have. For each capability, the [standards mapping](standards-mapping.md) lists the standards that help and the functional patterns that can provide it, with the control IDs it meets.

- **A product-independent example.** [Implementation pattern using existing IAM](implementation-pattern-existing-iam.md) builds the finance scenario from an existing identity provider, a credential broker, policy enforcement at an API, and resource audit records, and says where that design is sufficient and where visibility or control is missing.
- **Named implementations.** Existing enterprise controls, framework features, in-house systems, open-source projects, and commercial products can document how they meet specific controls in [implementations/](implementations/README.md). Every entry follows the same template and review criteria; entries are listed alphabetically within categories, with no rankings or endorsements. Entries are optional and the architecture does not depend on them.

## 8. Versioning

- Semantic: **0.x** while working draft; **1.0** when Part 10 is published and the architecture is reviewed.
- MINOR for a new deliverable or plane change; PATCH for corrections and clarifications (written *0.x.y*).
- Consistency checks run with `python3 scripts/validate_architecture.py` (see [CONTRIBUTING](CONTRIBUTING.md)).
- Every version has a date and a changelog entry. The public page shows the version, the date, and what changed.
- A version is released when the editor tags it and the web edition shows it. Until then it is marked unreleased.
- Published articles are not rewritten to match a later version; the architecture links to them and notes what changed since.

## Changelog

- **Unreleased.**
  - Two containment controls for the control plane itself: CON-05 (control plane changes are authorized and attributable; no agent can change its own policy, grants, or containment; enforcement points accept only authenticated updates) and CON-06 (each enforcement point reports the state it enforces, reconciled against the intended state, so time to effective containment is measured per point). Validation cases VC-42 to VC-46. RACI row and separation-of-duties rules for changing agent policy; the implementation pattern assesses both controls.
- **0.2.1 (2026-12-10).** A corrective release of 0.2. No plane, control ID, or license changes.
  - Assessment vocabulary: coverage, evidence classification, review status, and maturity defined as separate dimensions in the [control catalog](control-catalog.md#assessing-a-design-or-an-implementation-against-a-control).
  - Approval, grant amendment, and new grants separated; the $10,000 budget example corrected (an approval cannot raise a budget; an authorized amendment can, followed by a fresh decision); parent amendments do not widen child grants. Updated APR-02, DEL-01, DEL-02, DEL-03, the glossary, the RACI, and the scenarios.
  - Containment semantics table and timing rules; CON-01, CON-02, and CON-04 state their outcomes separately; a policy denial is not evidence of a stopped run.
  - RTG-01 requires run context bound to the caller by a trusted source; EVD-03 requires resource-side outcome evidence.
  - The [implementation pattern](implementation-pattern-existing-iam.md) now assesses each control separately instead of claiming broad coverage.
  - Validation cases VC-23 to VC-41 added, so every control has at least one case; a traceability table separates design coverage from execution.
  - Standards statements re-scoped against the primary texts (see the standards mapping changelog).
  - Implementation rules: five evidence classifications, review status, and coverage, applied identically to every entry; submission date separated from verification date.
  - Governance distinguishes editorial policy from repository settings and records the v0.2 waiver.
  - A standard-library consistency check (`scripts/validate_architecture.py`) and a read-only workflow that runs it on pull requests.
- **0.2 (2026-12-10).**
  - Product descriptions moved out of the architecture into [implementations/](implementations/README.md), with one template and review rules for every implementation; added a product-independent [implementation pattern](implementation-pattern-existing-iam.md) and [GOVERNANCE.md](GOVERNANCE.md).
  - Standards mapping re-checked against primary texts; corrected the descriptions of RFC 9700 §2.3, RFC 9396 §9, RFC 8693 §4.1, and A2A versioning; added RFC 7009, RFC 5848, RFC 8707, SSF and CAEP, MCP cancellation, and exact links for the SCIM and delegation drafts; replaced generic status labels with each publisher's designation; read the SCIM agent drafts and four individual delegation drafts; re-checked OpenID Connect (also ISO/IEC 26131:2024), SPIFFE and SPIRE, NIST, NCCoE, and OWASP entries; added the ANSI NGAC standard numbers cited by NIST SP 800-178; scoped gap statements to the documents reviewed; removed the federal naming paragraph.
  - Plane 2 separates agent identity from account type; removed the time-scale boundary between Agentic IAM and Agent Runtime Governance; added effective authority, non-amplification and aggregate limits, work that continues after the call, stopping work, evidence and outcomes, and discovery and reconciliation; added an open question on the planes.
  - Glossary: new terms and a corrected object model, split into identity and execution diagrams.
  - New: [control catalog](control-catalog.md), [enforcement coverage](enforcement-coverage.md), [ownership RACI](ownership-raci.md) (Part 1's missing deliverable), [scenarios](scenarios.md), [validation cases](validation-cases.md). All Proposed.
- **0.1 (2026-12-09).** First working draft: five planes, design principles, Agentic IAM and Agent Runtime Governance split, enforcement and trust-boundary guidance, series deliverables, glossary, and standards mapping.
