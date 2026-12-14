# Enterprise Agentic IAM Reference Architecture

A practical, vendor-neutral architecture for extending enterprise identity infrastructure to discover, manage, authorize, and govern AI agents throughout their identity and execution lifecycles.

It answers one question: **how do we extend the IAM, PAM, and IGA we already operate to govern AI agents, and how do we know the controls worked?**

**Status: working draft, version 0.2.1 (2026-12-10).** A corrective release of 0.2. This is a proposed architecture. It is not an industry standard, and it is not endorsed by NIST or any standards body. Each element is labeled Proposed, Demonstrated, or Validated so readers can see how far it has been proven.

Web edition: https://www.watchlight.ai/resources/agentic-iam-reference-architecture

## One agent, two runs

A finance agent has one persistent identity. It is entitled to read invoices and to prepare payments. It is not entitled to submit them.

| | Run A | Run B |
|---|---|---|
| Actor | The finance agent | The same finance agent |
| Acting for | An accounts payable clerk (delegation grant) | Nobody: its own assigned mandate |
| Task | Summarize overdue invoices for one supplier | Prepare this week's payment batch, up to $10,000 |
| Effective authority | Read that supplier's invoices, for one hour | Read invoices; prepare payments totalling at most $10,000 |
| Credential | Short-lived token naming the clerk as subject and the agent as actor | Short-lived token for the agent, for the invoice and payment systems only |
| Evidence | Read decisions linked to the clerk and the grant | Prepare decisions, budget reservations, and the payment system's own records |

Submitting the batch needs the `payments.submit` permission and any approval policy requires. The agent does not hold that permission, so neither run can submit, and **approval alone cannot create a missing entitlement**. Ownership, eligibility, and reviews attach to the identity; authority, credentials, and decisions attach to each run. The architecture is built on that split. See [effective authority](agentic-iam-reference-architecture.md#effective-authority).

## What is here

| Document | What it covers |
|---|---|
| [Reference architecture](agentic-iam-reference-architecture.md) | Scope, principles, the five planes, effective authority, delegation limits, stopping work, evidence and outcomes, discovery, enforcement points, series status, versioning |
| [Glossary and object model](agentic-iam-glossary.md) | Terms, the logical object model, and classification dimensions |
| [Control catalog](control-catalog.md) | Controls with stable IDs, each with an objective, location, test, expected result, evidence, and limits |
| [Enforcement coverage](enforcement-coverage.md) | What each enforcement location sees and can stop, and a SaaS partial-coverage case |
| [Ownership RACI](ownership-raci.md) | One accountable role per decision, separation of duties, emergency authority |
| [Scenarios](scenarios.md) | Finance (end to end), IT service desk, coding agent deployment, and a case where existing controls are enough |
| [Validation cases](validation-cases.md) | Reusable tests with pass criteria |
| [Implementation pattern using existing IAM](implementation-pattern-existing-iam.md) | The finance scenario built from an IdP, a credential broker, API enforcement, and resource audit records, with its gaps |
| [Standards mapping](standards-mapping.md) | What each standard does and does not do for agents, with publisher status, sections, and check dates |
| [Implementations](implementations/README.md) | Optional: how specific implementations meet controls, under identical rules for all |
| [Governance](GOVERNANCE.md) | Who decides, disclosure, recusal, dissent, and appeals |

## The five planes

1. **Ownership and accountability**: a named owner for every agent, and who answers for what it does.
2. **Enterprise identity foundation**: the IAM, PAM, and IGA you already run, extended to agents.
3. **Agent execution**: runs, tools, MCP servers, and delegation between agents.
4. **Agent Runtime Governance**: per-action decisions at the moment of action, bounded delegation, containment, and decision records.
5. **Enterprise resources**: the systems and data agents act on.

Evidence from decisions and from resources, and discovery of agents nobody registered, flow back into identity, ownership, and policy. The planes are logical responsibilities, not products or services, and they are open to challenge.

## How it is built

The architecture describes responsibilities, outcomes, and tests. Any control can be met by existing identity infrastructure, framework controls, in-house code, open-source projects, or commercial products, and no control depends on a particular one. It is developed in the open, one deliverable at a time, alongside the Agentic IAM Architecture and Governance article series published by Watchlight AI. Watchlight AI maintains the repository and employs the editor; see [GOVERNANCE.md](GOVERNANCE.md).

## Versioning

0.x while it is a working draft; 1.0 when the series is complete and the architecture has been reviewed. MINOR for a new deliverable or a change to a plane, PATCH for corrections. Every version has a date and a changelog entry in the architecture document. A version is released only when the editor tags it. Run `python3 scripts/validate_architecture.py` to check the documents' consistency (see [CONTRIBUTING](CONTRIBUTING.md#checking-consistency)).

## Contributing

No single company should write this alone. It needs the people who run identity, security, and platform programs every day. You can:

- **Share field experience** in a few minutes, anonymized, without writing any text for the documents: use the "Field experience" issue template.
- **Correct** a claim, a term, or a standard's status.
- **Propose** a change, including to the planes themselves.
- **Submit an implementation** (existing controls, framework features, in-house systems, open-source projects, or products) under the [same rules for everyone](implementations/README.md).

See [CONTRIBUTING.md](CONTRIBUTING.md), and the [guides](guides/README.md) for step-by-step help for contributors, reviewers, triagers, and collaborators, including links for people new to GitHub.

## Contributors

Every accepted contribution is credited here and in the changelog entry of the version it ships in, using the attribution the contributor chooses (name, name and organization, GitHub username only, or anonymous).

- Aldo Pietropaolo, Watchlight AI (editor)

## License

Licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). See [LICENSE](LICENSE).

You may share and adapt it, including commercially, as long as you give appropriate credit, link to the license, and indicate if changes were made. Suggested attribution:

> Enterprise Agentic IAM Reference Architecture, Watchlight AI and contributors, https://www.watchlight.ai/resources/agentic-iam-reference-architecture, licensed under CC BY 4.0.

"Watchlight", "Watchlight AI", and "Beacon" are trademarks of Watchlight AI and are not licensed under CC BY 4.0.

Maintained by Watchlight AI. Editor: Aldo Pietropaolo.
