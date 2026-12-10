# Enterprise Agentic IAM Reference Architecture

A practical, vendor-neutral architecture for extending enterprise identity infrastructure to discover, manage, authorize, and govern AI agents throughout their identity and execution lifecycles.

**Status: working draft, version 0.1 (2026-12-09).** This is a proposed architecture. It is not an industry standard, and it is not endorsed by NIST or any standards body. Each element is labeled Proposed, Demonstrated, or Validated so readers can see how far it has been proven.

Web edition: https://www.watchlight.ai/resources/agentic-iam-reference-architecture

## What is here

| Document | What it covers |
|---|---|
| [Reference architecture](agentic-iam-reference-architecture.md) | Scope, design principles, the five planes, the split between Agentic IAM and Agent Runtime Governance, enforcement points, trust boundaries, series deliverables, versioning |
| [Glossary and object model](agentic-iam-glossary.md) | The terms the architecture uses, the logical object model, and the classification dimensions for agents |
| [Standards mapping](standards-mapping.md) | Which standards cover which capabilities, with status checked from primary sources and dated |

## The five planes

1. **Ownership and accountability**: a named owner for every agent, and who answers for what it does.
2. **Enterprise identity foundation**: the IAM, PAM, and IGA you already run, extended to agents.
3. **Agent execution**: runs, tools, MCP servers, and delegation between agents.
4. **Agent Runtime Governance**: per-action decisions at the moment of action, bounded delegation, containment, and evidence.
5. **Enterprise resources**: the systems and data agents act on.

Feedback from runtime evidence flows back into identity, ownership, and policy.

## How it is built

The architecture is built in the open, one deliverable at a time, through the Agentic IAM Architecture and Governance series on Watchlight Insights. It describes responsibilities and capabilities, not products: any capability can be met by existing identity infrastructure, framework controls, open-source technology, custom code, or a commercial product. Where a Watchlight product implements part of it, the document says so.

## Versioning

0.x while it is a working draft; 1.0 when the series is complete and the architecture has been reviewed. MINOR for a new deliverable or a change to a plane, PATCH for corrections. Every version has a date and a changelog entry in the architecture document.

## Contributing

No single company should write this alone. It needs the people who run identity, security, and platform programs every day: tell us where it matches what you see and where it is wrong, propose what is missing, or correct a standard that has moved. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Contributors

Every accepted contribution is credited here and in the changelog entry of the version it ships in. Contributors choose how they are named (name, name and organization, or GitHub username only).

- Aldo Pietropaolo, Watchlight AI (editor)

## License

Licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). See [LICENSE](LICENSE).

You may share and adapt it, including commercially, as long as you give appropriate credit, link to the license, and indicate if changes were made. Suggested attribution:

> Enterprise Agentic IAM Reference Architecture, Watchlight AI and contributors, https://www.watchlight.ai/resources/agentic-iam-reference-architecture, licensed under CC BY 4.0.

"Watchlight", "Watchlight AI", and "Beacon" are trademarks of Watchlight AI and are not licensed under CC BY 4.0.

Maintained by Watchlight AI. Editor: Aldo Pietropaolo.
