# Agentic IAM glossary and logical object model

| | |
|---|---|
| Status | Working draft, version 0.1 (2026-12-09) |
| Part of | [Enterprise Agentic IAM Reference Architecture](agentic-iam-reference-architecture.md) |
| Rule | Articles, pages, and diagrams use these terms with these meanings. If a term is needed that is not here, add it here first. |

The point of this glossary is to keep six things apart that are often blurred: **identity, account, credential, entitlement, authority, and execution.** An agent can keep one logical identity while each of its runs has different authority, context, constraints, credentials, and permitted actions.

## Terms

### What the agent is

- **Agent definition.** The configuration that makes an agent what it is: its purpose, model, instructions, tools, and code, at a given version. A new version of the definition can change what the agent does without changing who it is.
- **Agent identity.** The persistent, unique identity of one agent across its definitions, instances, and runs. It is what ownership, entitlements, reviews, and evidence attach to. It outlives any single run.
- **Agent account.** A representation of the agent identity in one system (an IdP application, a service principal, a directory object, a SaaS integration user). One agent identity can have several accounts. An account is not the identity.
- **Workload identity.** The cryptographic identity of the software that is running (for example a SPIFFE ID or a cloud workload identity). It proves which workload is calling. It does not say which agent identity that workload is acting as, or for whom.
- **Workload instance.** One running copy of the agent's software: a process, container, or function invocation. Instances come and go; the agent identity stays.

### Who answers for it

- **Business owner (accountable owner).** The named person who answers for what the agent does, approves what it is for and what it may touch, and attests to its access. Always a person.
- **Technical custodian.** The person or team that builds and runs the agent: code, model, tools, credentials. A team can be a custodian.
- **Delegating principal (sponsor).** The person or system whose authority an agent exercises in a particular task. For agents that act for people, this changes with every request.
- **Risk owner.** The person who accepts the residual risk of the agent operating, usually at the production decision.

### What it may do

- **Entitlement.** A permission an identity is eligible to receive in a target system, as recorded in an entitlement catalog (a role, group, scope, or permission set). Eligibility, not use.
- **Assigned authority.** The authority granted to the agent identity itself, for work it does on its own (scheduled or event-driven work under its own mandate).
- **Delegated authority.** Authority the agent exercises because a principal granted it for a task. It can never exceed the delegating principal's own authority.
- **Delegation grant.** The record of one delegation: who delegated, to which agent, for which task, with which constraints, until when. A grant is the unit that can be narrowed, audited, and revoked.
- **Effective execution authority.** What a specific run may actually do at a specific moment: the intersection of the agent's entitlements, the assigned or delegated authority, the constraints of the grant, the declared task scope, and current conditions. This is what runtime authorization evaluates.
- **Credential.** The secret or token a workload presents to prove identity or authority to a system (a key, a certificate, an access token). A credential is evidence of authority, not the authority itself. Credentials can be long-lived (standing) or issued per run or per action.

### What happens at runtime

- **Agent run (execution).** One bounded unit of work by an agent, from start to finish, with its own task, delegating principal (if any), effective authority, and evidence. Sub-agents run inside their parent's run.
- **Action.** One operation a run attempts against a resource: a tool call, API call, query, or write, with its arguments.
- **Authorization decision.** The result of evaluating one action against policy: allow, deny, or require approval, with the reason and the policies that decided it.
- **Runtime evidence.** The record of decisions, approvals, and containment actions for runs, linked to the agent identity, the run, and the delegating principal. Evidence is verifiable when a third party can check that it is complete and unaltered.
- **Containment state.** The current enforcement status of an agent or run: active, suspended, terminated, quarantined (blocked across all its runs), or revoked (credentials and trust withdrawn). Changing it is a recorded action with a named operator and reason.

## Logical object model

```mermaid
erDiagram
    AGENT_IDENTITY ||--o{ AGENT_DEFINITION : "has versions"
    AGENT_IDENTITY ||--o{ AGENT_ACCOUNT : "represented by"
    AGENT_IDENTITY }o--|| BUSINESS_OWNER : "accountable"
    AGENT_IDENTITY }o--|| TECHNICAL_CUSTODIAN : "operated by"
    AGENT_IDENTITY ||--o{ ENTITLEMENT : "eligible for"
    AGENT_IDENTITY ||--o{ WORKLOAD_INSTANCE : "runs as"
    WORKLOAD_INSTANCE ||--|| WORKLOAD_IDENTITY : "authenticates with"
    AGENT_IDENTITY ||--o{ AGENT_RUN : "executes"
    DELEGATING_PRINCIPAL ||--o{ DELEGATION_GRANT : "issues"
    DELEGATION_GRANT }o--|| AGENT_IDENTITY : "to"
    AGENT_RUN }o--o| DELEGATION_GRANT : "acts under"
    AGENT_RUN ||--o{ AGENT_RUN : "spawns sub-agent run"
    AGENT_RUN ||--o{ ACTION : "attempts"
    ACTION ||--|| AUTHORIZATION_DECISION : "decided by"
    AGENT_RUN ||--o{ CREDENTIAL : "receives"
    AUTHORIZATION_DECISION ||--|| RUNTIME_EVIDENCE : "recorded in"
    AGENT_IDENTITY ||--|| CONTAINMENT_STATE : "has"
    AGENT_RUN ||--|| CONTAINMENT_STATE : "has"
```

Reading it: ownership, entitlements, and accounts attach to the **identity**. Authority, credentials, actions, and decisions attach to the **run**. That split is what lets one agent be both well-reviewed and dangerous in a particular run.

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

An agent can hold more than one authority value at once (for example, it acts on its own at night and for a person during the day). Record each.

### Relation to Part 1 of the series

Part 1 (published 2026-12-09) introduced three kinds of agent identity: agents that act on their own, agents that act for a person, and agents built into products you buy. These are the most common combinations of two dimensions above: **authority** (assigned, human-delegated) and **origin** (third-party or SaaS-embedded). The dimensions refine Part 1; they do not replace it. Part 1 stays as published.
