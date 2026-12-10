# Enterprise Agentic IAM Reference Architecture

| | |
|---|---|
| Status | **Working draft, version 0.1** (2026-12-09). Proposed architecture. Not an industry standard, and not endorsed by NIST or any standards body. |
| Editor | Aldo Pietropaolo, Watchlight AI |
| License | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Share and adapt with credit. |
| Web edition | https://www.watchlight.ai/resources/agentic-iam-reference-architecture |
| Related | [Glossary](agentic-iam-glossary.md), [Standards mapping](standards-mapping.md) |

*A practical, vendor-neutral architecture for extending enterprise identity infrastructure to discover, manage, authorize, and govern AI agents throughout their identity and execution lifecycles.*

## 1. Scope and status

The architecture describes **responsibilities and capabilities**, not products. Any capability can be met by existing enterprise identity infrastructure, native agent framework controls, open-source technology, custom code, or a commercial product, including Watchlight's. Watchlight AI Beacon and Watchlight Developer Edition implement parts of it, and are identified as such where mentioned.

Every element is marked with one of three maturity labels:

| Label | Meaning |
|---|---|
| **Proposed** | Our recommended pattern, reasoned from standards and practice. Not yet shown working end to end. |
| **Demonstrated** | Shown working in a reproducible example (for example a Developer Edition test or showcase) with stated versions and limits. |
| **Validated** | Implemented in a production enterprise environment and reviewed. Nothing is in this state in version 0.1. |

In version 0.1, everything is **Proposed** unless the text says otherwise.

## 2. Design principles

1. **Extend, don't replace.** The IdP, IGA, PAM, secrets management, and SIEM an enterprise already runs participate in the architecture. Agents are added as identities; the foundation is not rebuilt.
2. **Separate identity from execution.** Ownership, eligibility, and lifecycle attach to the persistent agent identity. Authority, credentials, and decisions attach to each run. (See the [glossary](agentic-iam-glossary.md).)
3. **Authority narrows; it never widens.** Delegated authority can only be equal to or less than the delegator's, at every hop.
4. **Decide before the action, at the point of action.** Persistent access is necessary but not sufficient. Consequential actions are decided individually, under current conditions, before they run.
5. **Every agent has a named, accountable person.** An agent without an owner does not run.
6. **Evidence is a product of the architecture, not an afterthought.** Decisions, approvals, and containment produce records that a third party can verify, and those records feed back into identity governance.
7. **No single choke point is assumed.** Enforcement happens in several places (inside the agent, at gateways, at MCP servers, at resources). The architecture does not require all traffic to pass one proxy.

## 3. The five planes

The planes are **logical responsibilities**. They are not deployment tiers or network zones.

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
      E2[Runs and sub-agent runs]
      E3[MCP clients, A2A calls]
    end
    subgraph P4["4 Agent Runtime Governance"]
      G1[Policy decision]
      G2[Policy enforcement points]
      G3[Approval, attenuation, containment]
      G4[Runtime evidence]
    end
    subgraph P5["5 Enterprise resources"]
      R1[MCP tools, APIs, SaaS]
      R2[Data, cloud, systems of record]
    end
    P1 -- "owns, sponsors" --> P2
    P2 -- "identity, eligibility, credentials" --> P3
    P3 -- "each action" --> P4
    P4 -- "allowed actions" --> P5
    P4 -. "evidence" .-> P2
    P4 -. "evidence" .-> P1
```

### Plane 1: Ownership and accountability

Who answers for each agent and each run. Business ownership, technical custodianship, delegating principals, risk ownership, production approval authority, human oversight, and organizational accountability.

Key requirements:
- Every agent identity records a named business owner and a technical custodian.
- Every run that acts for someone records the delegating principal.
- Ownership transfers through the same joiner, mover, leaver process that handles the people involved.
- A production decision names who accepted the residual risk.

### Plane 2: Enterprise identity foundation

The systems that establish who the agent is, what it is eligible for, and how it is credentialed: identity providers, IGA, an agent identity registry, workload identity, PAM, secrets management, credential brokers, entitlement catalogs, lifecycle management, and access certification.

Key requirements:
- Agents are a recorded account type with their own identities; no agent runs on a person's credentials or a shared key.
- A registry is the system of record for agent identities, owners, classification, and status.
- Entitlements for agents live in the same catalog as other entitlements, so certification covers them.
- Credentials are short-lived and issued as late as possible; standing secrets are the exception and are recorded.

### Plane 3: Agent execution

Where agents run: enterprise-built, third-party, and SaaS-embedded agents; orchestration frameworks; persistent and ephemeral workloads; instances; runs; delegated sub-agents; agent-to-agent communication; MCP clients and servers.

Key requirements:
- The persistent agent identity is distinguishable from each instance and each run.
- Each run carries its task, its delegating principal (if any), and its effective authority.
- Sub-agents are started under a parent run, with equal or narrower authority, and do not outlive it.
- Agent-to-agent and MCP calls carry enough identity context for the receiving side to decide.

### Plane 4: Agent Runtime Governance

The decisions and controls applied to individual runs and actions: intent and task-scope declaration, runtime authorization, policy decision and enforcement points, delegation chain validation, authority attenuation, context-sensitive authorization, human approval, drift and anomaly detection, blast-radius reduction, containment (termination, quarantine, delegation subtree containment), authority and credential revocation, and verifiable runtime evidence.

Key requirements:
- Consequential actions are decided before they execute, against current policy, with the action's details and the run's context as inputs.
- Approvals are bound to one specific action and its details, are single-use and expiring, and cannot be granted by the principal they were raised for.
- An operator can stop a run, quarantine an agent across all its runs, and revoke its credentials, and each of those is recorded.
- Decisions, allowed and refused, produce evidence linked to the agent identity, the run, and the delegating principal.

### Plane 5: Enterprise resources

What agents act on: MCP tools, APIs, enterprise applications, SaaS, databases, cloud infrastructure, financial systems, and systems of record.

Key requirements:
- Resources continue to enforce their own access control; runtime governance adds to it, it does not replace it.
- Where a resource can receive the delegating principal and task context, it should, so it can decide too.

### Cross-cutting: governance feedback

Runtime evidence flows back into identity governance (unused or misused entitlements), access reviews (what the agent actually did), risk management, security operations (SIEM and SOAR), incident response, compliance reporting, lifecycle decisions (retire, re-scope), and policy refinement.

## 4. Agentic IAM and Agent Runtime Governance

Two complementary disciplines. Neither is a product category, and some platforms cover parts of both.

| | Agentic IAM (mostly planes 1 and 2) | Agent Runtime Governance (plane 4) |
|---|---|---|
| Question | Who or what is this agent, who owns it, should it exist, what may it be eligible for, are its credentials managed, is its access still appropriate? | What authority is this run exercising, is this action permitted now, is delegated authority still bounded, is the run off its mandate, must it be stopped, can the outcome be verified? |
| Time scale | Days to months (provisioning, certification cycles) | Milliseconds to minutes (each action) |
| Object | Agent identity, accounts, entitlements, credentials | Runs, actions, grants, decisions, containment state |
| Evidence it needs from the other | Runtime evidence of what was actually used and refused | Identity, ownership, eligibility, and delegation grants |

## 5. Control plane, data plane, trust boundaries

- **Control plane:** the registry, policy administration, entitlement catalog, approval workflow, and containment controls. Changes here are administrative and recorded.
- **Data plane:** the agent's actions and the enforcement points that see them. Decisions are made here, per action.
- **Enforcement points can sit in several places**, and most enterprises will use more than one:
  - inside the agent or framework (hooks around tool calls), which sees intent, task, and arguments;
  - at a gateway or proxy on the network path, which sees traffic regardless of framework;
  - at MCP servers, which see tool requests;
  - at the resource itself, which sees the final operation.
  Each sees different context. The architecture recommends at least one point that sees the action's details and the run's context, and one that does not depend on the agent's own cooperation.
- **Trust boundaries** to mark on any deployment diagram: between the agent's model and its tools (untrusted input enters here); between the agent and the enforcement point; between your tenant and a third-party or SaaS agent; between trust domains when authority crosses organizations.

## 6. Series deliverables and status

Each part of the Agentic IAM Architecture and Governance series adds one artifact to this architecture.

| Part | Subject | Deliverable | Status |
|---|---|---|---|
| 1 | Agent identity and ownership | Ownership model, classification taxonomy, RACI matrix | Article published 2026-12-09. Ownership roles and classification published in the article and refined in the [glossary](agentic-iam-glossary.md). RACI matrix: not yet published. |
| 2 | Agent registry | Logical identity schema and registry requirements | Upcoming |
| 3 | Joiner, mover, leaver | Lifecycle state machine and provisioning workflows | Upcoming |
| 4 | On-behalf-of | Delegation sequence diagrams and authority model | Upcoming |
| 5 | Entitlements | Entitlement and effective authority model | Upcoming |
| 6 | Access reviews | Agent access certification template | Upcoming |
| 7 | Secrets and credentials | Credential issuance, rotation, revocation architecture | Upcoming |
| 8 | Third-party agents | Third-party onboarding and governance framework | Upcoming |
| 9 | Governance operating model | Decision rights, accountability, control matrix | Upcoming |
| 10 | Reference architecture | Integrated architecture and implementation roadmap | Upcoming; this document becomes version 1.0 only when it is complete and reviewed |

## 7. Implementation options

For each plane, the [standards mapping](standards-mapping.md) lists the standards and implementation options available today and where gaps remain. Watchlight's products, as one option:

- **Watchlight Developer Edition** (SDK and examples under Apache-2.0; the compiled engine is free under the Developer Edition license): in-process runtime authorization with Cedar policy, approval-required effects, scope attenuation for sub-agents, and an unsigned, value-free local audit. Containment verbs deny the action only. A good place to reproduce plane 4 patterns locally.
- **Watchlight AI Beacon:** plane 4 at enterprise scale, enforcing inside the agent's software and on the network with the same policies, with approvals bound to the exact call, run and agent containment, and a hash-linked, signed decision record.

These descriptions are verified against the code before each publication that uses them.

## 8. Versioning

- Semantic: **0.x** while working draft; **1.0** when Part 10 is published and the architecture is reviewed.
- MINOR for a new deliverable or plane change; PATCH for corrections.
- Every version has a date and a changelog entry. The public page shows the version, the date, and what changed.
- Published articles are not rewritten to match a later version; the architecture links to them and notes what changed since.

## Changelog

- **0.1 (2026-12-09).** First working draft: five planes, design principles, Agentic IAM and Agent Runtime Governance split, enforcement and trust-boundary guidance, series deliverables, glossary, and standards mapping.
