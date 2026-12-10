# Agentic IAM glossary and logical object model

| | |
|---|---|
| Status | Working draft, version 0.2.1, unreleased (prepared 2026-12-10; the last released version is 0.2 of 2026-12-10) |
| Part of | [Enterprise Agentic IAM Reference Architecture](agentic-iam-reference-architecture.md) |
| Rule | Articles, pages, and diagrams use these terms with these meanings. If a term is needed that is not here, add it here first. |

The point of this glossary is to keep six things apart that are often blurred: **identity, account, credential, entitlement, authority, and execution.** An agent can keep one logical identity while each of its runs has different authority, context, constraints, credentials, and permitted actions.

## Terms

### What the agent is

- **Agent definition.** The configuration that makes an agent what it is: its purpose, model, instructions, tools, and code, at a given version. A new version of the definition can change what the agent does without changing who it is. Each run records the definition version it ran.
- **Agent identity.** The persistent, unique identity of one agent across its definitions, instances, and runs. It is what ownership, entitlements, reviews, and evidence attach to. It outlives any single run.
- **Agent account.** A representation of the agent identity in one system (an IdP application, a service principal, a directory object, a SaaS integration user). One agent identity can have several accounts. An account is not the identity, and the account's type in that system is a property of the account.
- **Workload identity.** The cryptographic identity of the software that is running (for example a SPIFFE ID or a cloud workload identity). It proves which workload is calling. It does not say which agent identity that workload is acting as, or for whom. Several agent identities can share one workload identity (for example agents hosted in one runtime); each run must then carry its agent identity separately.
- **Workload instance.** One running copy of the agent's software: a process, container, or function invocation. Instances come and go; the agent identity stays.

### Who answers for it

- **Business owner (accountable owner).** The named person who answers for what the agent does, approves what it is for and what it may touch, and attests to its access. Always a person.
- **Technical custodian.** The person or team that builds and runs the agent: code, model, tools, credentials. A team can be a custodian.
- **Delegating principal (sponsor).** The person or system whose authority an agent exercises in a particular task. For agents that act for people, this changes with every request.
- **Risk owner.** The person who accepts the residual risk of the agent operating, usually at the production decision.
- **Ownership assignment.** The record that a person or team holds one of these roles for an agent identity, from a date until a date. Keeping assignments with dates gives the ownership history.

### What it may do

- **Entitlement.** A permission an identity is eligible to receive in a target system, as recorded in an entitlement catalog (a role, group, scope, or permission set). Eligibility, not use. One entitlement can be assigned to many identities.
- **Entitlement assignment.** The record that one identity holds one entitlement, with who approved it and when it is reviewed.
- **Mandate.** The basis on which a run acts: either the agent's **assigned** mandate or one **delegation grant**. A run has exactly one.
- **Assigned authority.** The authority granted to the agent identity itself, for work it does on its own (scheduled or event-driven work under its own mandate).
- **Delegated authority.** Authority the agent exercises because a principal granted it for a task. It can never exceed the delegating principal's own current authority.
- **Delegation grant.** The record of one delegation: who delegated, to which agent, for which task, with which constraints, until when, and the parent grant it was narrowed from, if any. A grant is the unit that can be narrowed, audited, amended, and revoked. Grants derived from one another form a grant lineage. A grant missing a field its action class requires is invalid.
- **Grant amendment.** A separately authorized change to an existing delegation grant (for example a higher budget or a later expiry), made by a principal within their own current authority and recorded as a new grant version; earlier versions and their evidence are kept. An amendment to a parent grant does not change its child grants. Not an approval. See [approval, amendment, and new grants](agentic-iam-reference-architecture.md#approval-amendment-and-new-grants).
- **Task scope.** The task declared when a run starts, expressed as the action classes and resources it needs.
- **Effective execution authority.** What a specific run may actually do at a specific moment: the intersection of the agent's eligibility, its one applicable mandate, the grant's constraints, the declared task scope, the parent run's current authority, and current policy, minus anything removed by containment, with the resource's own decision applied last. This is what runtime authorization evaluates. See [effective authority](agentic-iam-reference-architecture.md#effective-authority).
- **Non-amplification.** A delegation or child run never receives more authority than its source currently holds. Equal is allowed.
- **Strict attenuation.** Each delegation hop must be strictly narrower than its source. Optional.
- **Aggregate limit.** A limit on the total across several actions (a budget, a count, a rate). It needs an authoritative counter or ledger; a check on each action alone cannot enforce it.
- **Credential.** The secret or token a workload presents to prove identity or authority to a system (a key, a certificate, an access token). A credential is evidence of authority, not the authority itself. Credentials can be long-lived (standing) or issued per run or per action.

### What happens at runtime

- **Agent run (execution).** One bounded unit of work by an agent, from start to finish, with its own task, mandate, delegating principal (if any), effective authority, and evidence. A **root run** has no parent. A **child run** has exactly one parent run and is bounded by it.
- **Transfer.** Handing work to another agent or team under a new mandate. The receiver is independently authorized; lineage records where the work came from.
- **Action.** One logical operation a run intends against a resource: a tool call, API call, query, or write, with its arguments. Retrying it does not create a new action.
- **Execution attempt.** One try at performing an action. An action can have several attempts; they share the action's idempotency key.
- **Authorization decision.** The result of evaluating one action against policy at one decision point: allow, deny, or require approval, with the reason, the policy version, and the inputs it relied on. An action can have several decisions (several enforcement points, or a re-evaluation after approval).
- **Approval (action approval).** A person's decision that satisfies an approval requirement for one action that is already within the run's effective authority, bound to that action's exact details, single-use, and expiring. An approval cannot add an entitlement, expand delegated authority, raise a budget, extend an expiry, override an explicit denial, or widen the permitted resources; those need a grant amendment or a new grant.
- **Resource outcome.** What the resource reports happened for an attempt: accepted, completed, failed, or nothing (unknown).
- **Runtime evidence.** The records of decisions, approvals, attempts, outcomes, and containment actions, linked by shared identifiers to the agent identity, the run, the grant, and the delegating principal. Evidence is verifiable when someone other than its writer can check that it is complete and unaltered. Integrity does not make a record true; correlation with the resource's own record is what links a decision to a real change.
- **Containment state.** The current enforcement status of an agent identity (active, suspended, quarantined, revoked) or of a run (active, stopped). Every change is a recorded containment or lifecycle event with a named operator and reason; the events form the history. The operations that change it (action denial, suspension, run termination, agent quarantine, subtree containment, grant and credential revocation, restoration) are defined in [containment semantics](agentic-iam-reference-architecture.md#containment-semantics).
- **Suspension.** A lifecycle hold on an agent identity, for example while a departed owner is replaced: no new runs or credentials until it is lifted. Quarantine is the security operation; suspension is administrative.
- **Exposure window.** The measured time between a containment or revocation decision and the moment it takes effect at a given enforcement point or resource. Each organization sets and justifies its own limit per action class.
- **Discovery observation.** A record that an agent, tool, account, or credential was seen in use, with the source and time. Reconciliation compares observations with the registry.

## Logical object model

The model is logical: it names records and relationships, not tables or products. It is split into two diagrams that share `AGENT_IDENTITY` and `AGENT_DEFINITION_VERSION`.

### Identity and accountability

```mermaid
erDiagram
    AGENT_IDENTITY ||--|{ AGENT_DEFINITION_VERSION : "has versions"
    AGENT_IDENTITY ||--o{ AGENT_ACCOUNT : "represented by"
    AGENT_IDENTITY ||--|{ OWNERSHIP_ASSIGNMENT : "answered for by"
    PARTY ||--o{ OWNERSHIP_ASSIGNMENT : "holds role"
    AGENT_IDENTITY ||--o{ ENTITLEMENT_ASSIGNMENT : "holds"
    ENTITLEMENT ||--o{ ENTITLEMENT_ASSIGNMENT : "assigned through"
    AGENT_IDENTITY ||--o{ AGENT_CONTAINMENT_EVENT : "agent-wide history"
    AGENT_IDENTITY ||--o{ DISCOVERY_OBSERVATION : "matched to"
```

Reading it:

- An agent identity has one or more definition versions and zero or more accounts.
- It has at least one ownership assignment. A `PARTY` is a person or team; each assignment names the role (business owner, custodian, risk owner) and its dates, so ownership history is kept.
- Entitlements are reusable: one entitlement is assigned to many identities, and each assignment is its own record.
- Agent-wide containment events (quarantine, revocation, restoration) belong to the identity only.
- Discovery observations match zero or one identity; an unmatched observation is a reconciliation finding.

### Execution, decisions, and outcomes

```mermaid
erDiagram
    AGENT_IDENTITY ||--o{ AGENT_RUN : "executes"
    AGENT_DEFINITION_VERSION ||--o{ AGENT_RUN : "run at version"
    WORKLOAD_IDENTITY ||--o{ WORKLOAD_INSTANCE : "authenticates"
    WORKLOAD_INSTANCE ||--o{ AGENT_RUN : "hosts"
    AGENT_RUN |o--o{ AGENT_RUN : "parent of"
    PARTY ||--o{ DELEGATION_GRANT : "issues"
    DELEGATION_GRANT |o--o{ DELEGATION_GRANT : "narrowed into"
    DELEGATION_GRANT |o--o{ AGENT_RUN : "mandate for"
    AGENT_RUN ||--o{ CREDENTIAL_ISSUANCE : "receives"
    AGENT_RUN ||--o{ ACTION : "intends"
    ACTION ||--o{ AUTHORIZATION_DECISION : "decided by"
    ACTION ||--o{ APPROVAL : "approved by"
    ACTION ||--o{ EXECUTION_ATTEMPT : "tried as"
    EXECUTION_ATTEMPT ||--o| RESOURCE_OUTCOME : "results in"
    AGENT_RUN ||--o{ RUN_CONTAINMENT_EVENT : "run history"
```

Reading it:

- A run belongs to one agent identity, records one definition version, and is hosted by one workload instance. One workload identity can authenticate many instances, and those instances can host runs of different agent identities.
- `parent of` is zero-or-one to many: a root run has no parent, a child run has exactly one, and a run can have many children.
- A run acts under zero or one delegation grant. Zero means it acts under the agent's assigned mandate. Grants narrowed from other grants keep a link to their parent grant.
- An action is the logical operation. It can have several decisions (more than one enforcement point, or a re-evaluation after approval), zero or more approvals (each bound to it), and several attempts (retries). Each attempt has zero or one resource outcome; zero means the outcome is unknown until reconciled.
- Run containment events belong to the run only. Whether a run may act depends on its own events, its ancestors' events, and its agent identity's events, without each record belonging to all of them.
- Each decision, approval, attempt, outcome, credential issuance, and containment event produces a runtime evidence record carrying the shared identifiers (see [evidence and outcomes](agentic-iam-reference-architecture.md#cross-cutting-evidence-and-outcomes)). Evidence is not drawn as a separate entity to keep the diagram readable.

The split is what lets one agent be both well-reviewed and dangerous in a particular run: ownership, eligibility, and accounts attach to the identity; authority, credentials, actions, and decisions attach to the run.

## Classification dimensions

Classify every agent on each dimension independently. The dimensions overlap; an agent is not one "type".

| Dimension | Values | What it changes |
|---|---|---|
| Origin | First-party (built by you); third-party (built by a partner or vendor and operated in your environment); SaaS-embedded (a feature of a product you use) | Who can change it, what you can inspect, how it is onboarded |
| Authority | Assigned; human-delegated; agent-delegated (narrowed from a parent agent) | Where its authority comes from and what bounds it |
| Execution | Interactive; scheduled; event-driven | When decisions happen and who is present to approve |
| Lifetime | Persistent; ephemeral | Whether lifecycle is managed per identity or per run |
| Ownership | Named business owner and technical custodian (or missing) | Whether it may run at all |
| Risk | Derived from reachable resources, possible actions, privileges, and business impact | Depth of review, approval requirements, containment priority |

An agent can hold more than one authority value at once (for example, it acts on its own at night and for a person during the day). Record each; each run still uses exactly one mandate.

### Relation to Part 1 of the series

Part 1 (published 2026-12-09) introduced three kinds of agent identity: agents that act on their own, agents that act for a person, and agents built into products you buy. These are the most common combinations of two dimensions above: **authority** (assigned, human-delegated) and **origin** (third-party or SaaS-embedded). The dimensions refine Part 1; they do not replace it. Part 1 stays as published.
