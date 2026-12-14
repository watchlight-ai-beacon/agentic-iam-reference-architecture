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
| Version or revision | Public repository `watchlight-ai-beacon/watchlight-de`, commit 5bba418 (2026-12-08); Python package `watchlight` 0.15.1 at that commit. The VC-41 run uses commit a133bbd (2026-12-11) with the same `watchlight` 0.15.1 package |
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
| CON-01 | Partially supported | A stop flag the integrator owns is read into the Cedar context of every governed call, and a `forbid` on it denies the run, its delegated sub-agents and their queued work (the kill-switch pattern). A containment policy (quarantine, terminate, sever, revoke) also denies the call | Public, reproducible evidence | [VC-41 showcase](https://github.com/watchlight-ai-beacon/watchlight-de/tree/a133bbd/examples/showcase/vc41-stop-a-run) at a133bbd; [recorded run](runs/watchlight-de-vc41-2026-12-11.md) | VC-41 run: outcomes 1 (later actions by the run and its sub-agent denied), 2 (queued work refused) and 5 (in-flight action recorded, by joining the audit trail's Allow before the stop with the downstream system's own completion record) achieved; 3 (cancellation) and 4 (termination) not achieved: the action already running completed. In one process, for governed calls only: setting the flag and getting it to every process that runs the agent is the integrator's code, and an agent with a direct path to the downstream system bypasses it. The containment effects deny but do not act (README): they do not end the run. A recorded run exists; Demonstrated also needs an unaffiliated reviewer to confirm the run record ([GOVERNANCE.md](../GOVERNANCE.md)) | Proposed |
| CON-02 | Unsupported | Runtime quarantine is listed as not included | Public documentation | README editions table | | n/a |
| CON-03 | Unsupported | Fleet-wide revocation is listed as not included | Public documentation | README editions table | | n/a |
| EVD-01 | Partially supported | Local decision records with agent, actor chain, decision, decision ID, reason | Public documentation | `docs/audit-trail.md` | Local records only; integrity not protected (see EVD-02) | Proposed |
| EVD-02 | Unsupported | The local audit is unsigned and not hash-chained; the editions table lists the hash-chained, signed audit log as not included | Public documentation | README editions table | | n/a |
| EVD-04 | Partially supported | Decision records never hold argument values | Public documentation | `docs/audit-trail.md` | Retention and access by data classification are not described | Proposed |
| IDF-01 | Unsupported | Identity is asserted, not attested | Public documentation | README "Identity" | | n/a |

**Validation runs.**

| Case | Date | Version | Environment | Result | Run by (affiliation) | Record |
|---|---|---|---|---|---|---|
| VC-41 Stop a run with mixed work | 2026-12-11 | `watchlight-de` a133bbd; `watchlight` 0.15.1 (PyPI); Python lane | macOS 27.0.1, Python 3.14.0, offline, one process | CON-01 outcomes 1, 2, 5 achieved; 3, 4 not achieved. Coverage in this setup: Partially supported | Watchlight AI (maintainer) | [Run record](runs/watchlight-de-vc41-2026-12-11.md) |

| | |
|---|---|
| Review status | Maintainer-reviewed |
| Verified on | Not verified (no independent review; one validation case executed by the maintainer, see Validation runs) |
| Reviewer | Watchlight AI (prepared for the editor) |
| Reviewer affiliation | Watchlight AI |
| Independent of the implementation? | No |
| What the reviewer checked | Read the public README and docs at commit 5bba418 on 2026-12-10. On 2026-12-11, ran validation case VC-41 from the public showcase at commit a133bbd and recorded the run. Did not run the other validation cases. |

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

Every claim below is an unverified commercial claim: stated by the maintainer and not assessed. Only CON-01 has evidence beyond the maintainer's statement: a validation run the maintainer recorded on its own deployment. Its summary is public and its records are private evidence (see Validation runs).

| Control | Coverage | How | Evidence classification | Evidence | Limits | Maturity |
|---|---|---|---|---|---|---|
| RTG-01 | Not assessed | Maintainer states: enforcement in the agent's software and on the network path with the same policies | Maintainer assertion | Not available to reviewers | Not independently checked | n/a |
| APR-01 | Not assessed | Maintainer states: approvals bound to the exact call | Maintainer assertion | Not available to reviewers | Not independently checked | n/a |
| CON-01 | Not assessed | Maintainer states: run containment, including delegation subtree containment. In the maintainer's VC-41 run on release 0.9.30, an operator stop in the control plane ended the run and, by cascade, its sub-agents' runs; later calls and the queued sub-agent were refused. In the maintainer's runs on an unreleased build (0.9.30 plus unreleased changes), the stop also reached a model call in flight through the network enforcement point | Private evidence | [Run record summary, release 0.9.30](runs/watchlight-beacon-vc41-2026-12-11.md); [run record summary, unreleased build](runs/watchlight-beacon-vc41-2026-12-14.md); the logs, decision records and audit entries are not public, and no named reviewer has inspected them | Release 0.9.30: outcomes 1, 2 and 5 reached; 3 (cancellation) not exercised, with no A2A peer, and the maintainer does not claim A2A cancellation on stop; 4 (termination) not reached: the action already running in the agent's own code completed; the refusals after the stop appear in service logs, not in the audit trail. Unreleased build, not available to users until released: the refusals are in the signed audit trail, and outcome 4 is reached for a model call through the network enforcement point (cut while the model worked when the agent uses the SDK; its answer withheld when the agent does not). Code running in the agent's own process is still not stopped | n/a |
| CON-02 | Not assessed | Maintainer states: runtime quarantine of an agent | Maintainer assertion | Not available to reviewers | Coverage of existing runs, credentials, delegated work, and unmediated paths is not documented publicly | n/a |
| IDF-04 | Not assessed | Maintainer states: credential brokering | Maintainer assertion | Not available to reviewers | Not independently checked | n/a |
| EVD-02 | Not assessed | Maintainer states: hash-chained, signed decision record with verification | Maintainer assertion | Not available to reviewers | Integrity of records does not show the recorded events are true or complete; not independently checked | n/a |
| RTG-04 | Not assessed | Maintainer states: behavioral drift detection | Maintainer assertion | Not available to reviewers | Not independently checked | n/a |

**Validation runs.**

| Case | Date | Version | Environment | Result | Run by (affiliation) | Record |
|---|---|---|---|---|---|---|
| VC-41 Stop a run with mixed work | 2026-12-11 | Beacon release 0.9.30 (signed images) | Maintainer's local demonstration deployment: control plane, agent workload and operator in separate containers | CON-01 outcomes 1, 2, 5 reached; 3 not exercised; 4 not reached. Not assessed: private evidence, no independent review | Watchlight AI (maintainer) | [Run record summary](runs/watchlight-beacon-vc41-2026-12-11.md) (private evidence) |
| VC-41 Stop a run with mixed work (two runs) | 2026-12-14 | Beacon 0.9.30 plus unreleased changes, private commit 31b288688; three images built locally, not signed | Same deployment as 2026-12-11, with a model call in flight through the network enforcement point | CON-01 outcomes 1, 2, 5 reached; 3 not exercised; 4 reached for the model call, not for code in the agent's own process. Not a release. Not assessed: private evidence, no independent review | Watchlight AI (maintainer) | [Run record summary](runs/watchlight-beacon-vc41-2026-12-14.md) (private evidence) |

| | |
|---|---|
| Review status | Unreviewed |
| Verified on | Not verified |
| Reviewer | None |
| Reviewer affiliation | n/a |
| Independent of the implementation? | No review |
| What the reviewer checked | Nothing. Version 0.1 stated that product descriptions were "verified against the code before each publication"; that check was internal to Watchlight AI and is recorded here as a maintainer assertion. The source code is not public; that is not evidence for or against any claim. Reviewable evidence (recorded validation runs, an independent reviewer's report) could be provided without publishing the code. |
