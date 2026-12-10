# Watchlight AI

This entry follows the same [template](TEMPLATE.md) and rules as every other entry. It moves the product descriptions that were in the architecture's version 0.1 out of the architecture.

**Disclosure.** Watchlight AI maintains this repository and employs its editor. This entry was prepared by Watchlight AI. No one independent of Watchlight AI has reviewed it. See [GOVERNANCE.md](../GOVERNANCE.md).

**Version 0.2.1 restatement (affiliated change, pending public comment).** This entry was restated under the 0.2.1 rules: claims that rested on reading the README are now classified as public documentation, not reproducible evidence; coverage uses the shared classifications; containment claims state which outcomes they reach; submission and verification dates are separate. No claim was raised. This affiliated change was merged without the 14-day comment period, as recorded in [GOVERNANCE.md](../GOVERNANCE.md#kinds-of-change-and-the-review-each-needs); comment on it remains open through issues.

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
| Submitted on | 2026-12-10 |
| Affiliation disclosure | Submitter is the maintainer. The repository editor is employed by the maintainer. |

**Scope and deployment assumptions.** In-process authorization inside the agent's own process, using Cedar policies, plus an MCP enforcement point that sits in front of an MCP server. The README states that it authorizes the principal the caller **asserts** (the agent name, or a header on an MCP request) and does not prove the caller; a non-loopback listener needs something in front of it that authenticates callers.

| Control | Coverage | How | Evidence classification | Evidence | Limits | Maturity |
|---|---|---|---|---|---|---|
| RTG-01 | Partially supported | Each governed tool call is decided by Cedar policy before it runs, in-process | Public documentation | README and examples at 5bba418 (code and examples are public; no validation case has been run from them) | In-process hook: a compromised agent can bypass it; only governed calls are decided; the caller's identity and run context are asserted, not bound to a credential | Proposed |
| RTG-01 (MCP) | Partially supported | MCP enforcement point decides tool calls to an upstream MCP server | Public documentation | README "Govern an MCP server you didn't write" | Covers only calls through it; caller identity is asserted, not proven | Proposed |
| APR-01 | Partially supported | A permit annotated `require_approval` returns NeedsApproval; the docs describe a single-use approval token for exactly that call | Public documentation | `docs/enforcement-effects.md` | Approval queue is not included (README editions table) | Proposed |
| DEL-02 | Partially supported | Delegation attenuation: narrowed scopes for sub-agents; scope tokens across processes are HMAC-signed | Public documentation | README "Delegation attenuation", signing-secret note | HMAC signing holds integrity only within one trust domain (README); re-checking each ancestor's current authority on every action is not documented | Proposed |
| CON-01 | Partially supported | A containment policy (quarantine, terminate, sever, revoke) denies the call | Public documentation | README, paragraph after the editions table | Reaches only action denial for governed calls. The containment action itself does not fire (README): no operator stop of a run, no prevention of queued work, no cancellation, no termination | Proposed |
| CON-02 | Unsupported | Runtime quarantine is listed as not included | Public documentation | README editions table | | n/a |
| CON-03 | Unsupported | Fleet-wide revocation is listed as not included | Public documentation | README editions table | | n/a |
| EVD-01 | Partially supported | Local decision records with agent, actor chain, decision, decision ID, reason | Public documentation | `docs/audit-trail.md` | Local records only; integrity not protected (see EVD-02) | Proposed |
| EVD-02 | Unsupported | The local audit is unsigned and not hash-chained; the editions table lists the hash-chained, signed audit log as not included | Public documentation | README editions table | | n/a |
| EVD-04 | Partially supported | Decision records never hold argument values | Public documentation | `docs/audit-trail.md` | Retention and access by data classification are not described | Proposed |
| IDF-01 | Unsupported | Identity is asserted, not attested | Public documentation | README "Identity" | | n/a |

**Validation runs.** None recorded.

| | |
|---|---|
| Review status | Maintainer-reviewed |
| Verified on | Not verified (no validation case executed; no independent review) |
| Reviewer | Watchlight AI (prepared for the editor) |
| Reviewer affiliation | Watchlight AI |
| Independent of the implementation? | No |
| What the reviewer checked | Read the public README and docs at commit 5bba418 on 2026-12-10. Did not run the tests or the validation cases. |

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
| Submitted on | 2026-12-10 |
| Affiliation disclosure | Submitter is the maintainer. The repository editor is employed by the maintainer. |

**Scope and deployment assumptions.** As described by its maintainer: enforcement both inside the agent's software and on the network, with the same policies, and a control plane outside the agent's process.

Every claim below is an unverified commercial claim: stated by the maintainer, with no evidence available to reviewers, and not assessed.

| Control | Coverage | How | Evidence classification | Evidence | Limits | Maturity |
|---|---|---|---|---|---|---|
| RTG-01 | Not assessed | Maintainer states: enforcement in the agent's software and on the network path with the same policies | Maintainer assertion | Not available to reviewers | Not independently checked | n/a |
| APR-01 | Not assessed | Maintainer states: approvals bound to the exact call | Maintainer assertion | Not available to reviewers | Not independently checked | n/a |
| CON-01 | Not assessed | Maintainer states: run containment, including delegation subtree containment | Maintainer assertion | Not available to reviewers | Which containment outcomes are reached (denial, queued work, cancellation, termination, accepted actions) is not documented publicly; a policy denial alone would not meet the control | n/a |
| CON-02 | Not assessed | Maintainer states: runtime quarantine of an agent | Maintainer assertion | Not available to reviewers | Coverage of existing runs, credentials, delegated work, and unmediated paths is not documented publicly | n/a |
| IDF-04 | Not assessed | Maintainer states: credential brokering | Maintainer assertion | Not available to reviewers | Not independently checked | n/a |
| EVD-02 | Not assessed | Maintainer states: hash-chained, signed decision record with verification | Maintainer assertion | Not available to reviewers | Integrity of records does not show the recorded events are true or complete; not independently checked | n/a |
| RTG-04 | Not assessed | Maintainer states: behavioral drift detection | Maintainer assertion | Not available to reviewers | Not independently checked | n/a |

**Validation runs.** None recorded.

| | |
|---|---|
| Review status | Unreviewed |
| Verified on | Not verified |
| Reviewer | None |
| Reviewer affiliation | n/a |
| Independent of the implementation? | No review |
| What the reviewer checked | Nothing. Version 0.1 stated that product descriptions were "verified against the code before each publication"; that check was internal to Watchlight AI and is recorded here as a maintainer assertion. The source code is not public; that is not evidence for or against any claim. Reviewable evidence (recorded validation runs, an independent reviewer's report) could be provided without publishing the code. |
