# Watchlight AI

This entry follows the same [template](TEMPLATE.md) and rules as every other entry. It moves the product descriptions that were in the architecture's version 0.1 out of the architecture.

**Disclosure.** Watchlight AI maintains this repository and employs its editor. This entry was prepared by Watchlight AI. No one independent of Watchlight AI has reviewed it. See [GOVERNANCE.md](../GOVERNANCE.md).

## 1. Watchlight Developer Edition

| | |
|---|---|
| Name | Watchlight Developer Edition |
| Category | Commercial product (SDKs and examples open source; decision engine under a separate free license) |
| Maintained by | Watchlight AI |
| Version or revision | Public repository `watchlight-ai-beacon/watchlight-de`, commit 5bba418 (2026-12-08); Python package `watchlight` 0.15.1 at that commit |
| License or availability | From the repository README: the SDKs, CLI, dashboard, framework plugins, the MCP enforcement point's transport layer and the examples are Apache-2.0; the decision engine ships compiled under the Watchlight Developer Edition license, free to use including in production, with a commercial license needed only to re-offer the engine as a hosted authorization service |
| Public materials | https://github.com/watchlight-ai-beacon/watchlight-de (README, `docs/audit-trail.md`, `docs/enforcement-effects.md`, `docs/editions.md`) |
| Submitted by | Watchlight AI |
| Affiliation disclosure | Submitter is the maintainer. The repository editor is employed by the maintainer. |

**Scope and deployment assumptions.** In-process authorization inside the agent's own process, using Cedar policies, plus an MCP enforcement point that sits in front of an MCP server. The README states that it authorizes the principal the caller **asserts** (the agent name, or a header on an MCP request) and does not prove the caller; a non-loopback listener needs something in front of it that authenticates callers.

| Control | Meets | How | Evidence type | Evidence | Limits | Maturity |
|---|---|---|---|---|---|---|
| RTG-01 | Partly | Each governed tool call is decided by Cedar policy before it runs, in-process | Public, reproducible | README and examples at 5bba418 | In-process hook: a compromised agent can bypass it; only governed calls are decided | Proposed |
| RTG-01 (MCP) | Partly | MCP enforcement point decides tool calls to an upstream MCP server | Public, reproducible | README "Govern an MCP server you didn't write" | Covers only calls through it; caller identity is asserted, not proven | Proposed |
| APR-01 | Partly | A permit annotated `require_approval` returns NeedsApproval; the docs describe a single-use approval token for exactly that call | Public, reproducible | `docs/enforcement-effects.md` | Approval queue is not included (README editions table) | Proposed |
| DEL-02 | Partly | Delegation attenuation: narrowed scopes for sub-agents; scope tokens across processes are HMAC-signed | Public, reproducible | README "Delegation attenuation", signing-secret note | HMAC signing holds integrity only within one trust domain (README) | Proposed |
| CON-01 | Partly | A containment policy (quarantine, terminate, sever, revoke) denies the call | Public, reproducible | README, paragraph after the editions table | The containment action itself does not fire; the call is only denied | Proposed |
| CON-02, CON-03 | No | Runtime quarantine and fleet-wide revocation are listed as not included | Public | README editions table | | |
| EVD-01 | Partly | Local decision records with agent, actor chain, decision, decision ID, reason | Public, reproducible | `docs/audit-trail.md` | Local records only; integrity not protected (see EVD-02) | Proposed |
| EVD-02 | No | The local audit is unsigned and not hash-chained; the editions table lists the hash-chained, signed audit log as not included | Public | README editions table | | |
| EVD-04 | Partly | Decision records never hold argument values | Public, reproducible | `docs/audit-trail.md` | | Proposed |
| IDF-01 | No | Identity is asserted, not attested | Public | README "Identity" | | |

**Validation runs.** None recorded.

| | |
|---|---|
| Reviewer | Watchlight AI (prepared for the editor) |
| Reviewer affiliation | Watchlight AI |
| Independent of the implementation? | No |
| Verified on | 2026-12-10 |
| What the reviewer checked | Read the public README and docs at commit 5bba418. Did not run the tests or the validation cases. |

## 2. Watchlight AI Beacon

| | |
|---|---|
| Name | Watchlight AI Beacon |
| Category | Commercial product |
| Maintained by | Watchlight AI |
| Version or revision | Not stated publicly |
| License or availability | Commercial |
| Public materials | Product descriptions on watchlight.ai; the Developer Edition README editions table lists the capabilities it says the enterprise edition adds |
| Submitted by | Watchlight AI |
| Affiliation disclosure | Submitter is the maintainer. The repository editor is employed by the maintainer. |

**Scope and deployment assumptions.** As described by its maintainer: enforcement both inside the agent's software and on the network, with the same policies, and a control plane outside the agent's process.

| Control | Meets | How (as asserted by the maintainer) | Evidence type | Evidence | Limits | Maturity |
|---|---|---|---|---|---|---|
| RTG-01 | Asserted | Enforcement in the agent's software and on the network path with the same policies | Maintainer assertion | Not available to reviewers | Not independently checked | Proposed |
| APR-01 | Asserted | Approvals bound to the exact call | Maintainer assertion | Not available to reviewers | Not independently checked | Proposed |
| CON-01, CON-02 | Asserted | Run and agent containment, including delegation subtree containment and runtime quarantine | Maintainer assertion | Not available to reviewers | Not independently checked | Proposed |
| IDF-04 | Asserted | Credential brokering | Maintainer assertion | Not available to reviewers | Not independently checked | Proposed |
| EVD-02 | Asserted | Hash-chained, signed decision record with verification | Maintainer assertion | Not available to reviewers | Integrity of records does not show the recorded events are true; not independently checked | Proposed |
| RTG-04 | Asserted | Behavioral drift detection | Maintainer assertion | Not available to reviewers | Not independently checked | Proposed |

**Validation runs.** None recorded.

| | |
|---|---|
| Reviewer | None |
| Reviewer affiliation | n/a |
| Independent of the implementation? | No review |
| Verified on | Not verified for this repository. Version 0.1 stated that product descriptions were "verified against the code before each publication"; that check was internal to Watchlight AI and is recorded here as a maintainer assertion. |
| What the reviewer checked | Nothing; the source code is private and was not inspected for this entry. |
