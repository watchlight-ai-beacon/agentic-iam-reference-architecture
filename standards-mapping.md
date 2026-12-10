# Standards-to-capabilities mapping

| | |
|---|---|
| Status | Working draft, version 0.1 |
| Status of sources checked | 2026-12-09, from primary sources (rfc-editor.org, datatracker.ietf.org, openid.net, nist.gov, pages.nist.gov, modelcontextprotocol.io, a2a-protocol.org, genai.owasp.org, iso.org, cncf.io, github.com/cedar-policy, github.com/spiffe) |
| Links checked | 2026-12-10, every link opened and matched to its document |
| Maintained with | [Reference architecture](agentic-iam-reference-architecture.md), [Glossary](agentic-iam-glossary.md) |

This file can change without any article changing. Articles cite it; they do not copy it. Re-check status before each publication that relies on it: drafts move fast.

## How to read the status column

| Status | Meaning |
|---|---|
| Ratified standard | Approved by a standards body: an IETF RFC (Proposed Standard or BCP), an ISO/IEC or ANSI/INCITS standard, or a final NIST publication. |
| Published specification | Final specification from a foundation or consortium that is not a formal standards body (for example an OpenID Final specification, a project specification with version numbers). |
| Internet-Draft | Work in progress at the IETF. A working-group draft has the group's standing; an individual draft has none. Neither is a standard. |
| Emerging proposal | A concept paper, public draft for comment, or announced effort with no final text. |
| Open-source technology | A project or engine. Useful to build with, not a standard. |
| Security guidance | Lists of risks and recommended practice (for example OWASP). Not a standard. |

**Rule for authors:** never call anything in the bottom four rows a standard. Never credit a specification with solving delegation, intent, runtime containment, or evidence integrity unless its text does.

## The sources

| Name | Identifier | Status | Current version | Primary source |
|---|---|---|---|---|
| OAuth 2.0 and Bearer Token Usage | RFC 6749, RFC 6750 | Ratified standard | Oct 2012 | [RFC 6749](https://www.rfc-editor.org/info/rfc6749), [RFC 6750](https://www.rfc-editor.org/info/rfc6750) |
| OAuth 2.0 Security Best Current Practice | RFC 9700 (BCP 240) | Ratified standard | Jan 2025 | [RFC 9700](https://www.rfc-editor.org/info/rfc9700) |
| OAuth 2.0 Token Exchange | RFC 8693 | Ratified standard | Jan 2020 | [RFC 8693](https://www.rfc-editor.org/info/rfc8693) |
| OAuth 2.0 Rich Authorization Requests | RFC 9396 | Ratified standard | May 2023 | [RFC 9396](https://www.rfc-editor.org/info/rfc9396) |
| OpenID Connect Core | 1.0, errata set 2 | Published specification (OpenID Final) | 2023-12-15 | [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html) |
| SCIM 2.0 | RFC 7643, RFC 7644 (updated by later RFCs) | Ratified standard | Sep 2015 | [RFC 7643](https://www.rfc-editor.org/info/rfc7643), [RFC 7644](https://www.rfc-editor.org/info/rfc7644) |
| SCIM extensions for agents | individual drafts only | Internet-Draft (individual) | 2026 | individual drafts; search [datatracker.ietf.org](https://datatracker.ietf.org/) |
| SPIFFE | SPIFFE ID, X509-SVID, JWT-SVID, Workload API, Federation | Published specification | not versioned | [SPIFFE standards](https://github.com/spiffe/spiffe/tree/main/standards) |
| SPIRE | CNCF Graduated project | Open-source technology | graduated 2022-08-22 | [CNCF: SPIRE](https://www.cncf.io/projects/spire/) |
| OpenID AuthZEN Authorization API | 1.0 | Published specification (OpenID Final) | 2026-01-11 | [Authorization API 1.0](https://openid.net/specs/authorization-api-1_0.html) |
| NIST Next Generation Access Control | NIST SP 800-178; ANSI/INCITS 499, 526 | Ratified standard | SP 800-178: Oct 2016 | [NIST SP 800-178 (PDF)](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-178.pdf) |
| Cedar | cedar-policy (v4.x) | Open-source technology | 2026 | [cedar-policy/cedar](https://github.com/cedar-policy/cedar) |
| Model Context Protocol | spec revision 2026-07-28 | Published specification | 2026-07-28 | [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) |
| Agent2Agent (A2A) | v1.0.1 | Published specification | 2026-05-26 | [A2A specification](https://a2a-protocol.org/latest/specification/) |
| NIST AI Risk Management Framework | NIST AI 100-1 | Ratified standard (NIST final) | Jan 2023 | [NIST: AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) |
| NIST Generative AI Profile | NIST AI 600-1 | Ratified standard (NIST final) | 2024-07-26 | [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1) |
| NIST Super Intelligence RMF 2.0, draft | NIST SP 2400-101 ipd | Emerging proposal (comments due 2027-02-08) | 2026-12-09 | [NIST SP 2400-101 ipd (PDF)](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.2400-101.ipd.pdf), [resources](https://www.nist.gov/itl/si-risk-management-framework/si-risk-management-framework-resources) |
| NCCoE agent identity and authorization project | concept paper, initial public draft | Emerging proposal | 2026-02-05 | [NCCoE project hub](https://pages.nist.gov/nccoe-ai-identity/) |
| OWASP Top 10 for LLM Applications | 2026 edition | Security guidance | Sep 2026 | [OWASP LLM Top 10](https://genai.owasp.org/llm-top-10/) |
| OWASP Top 10 for Agentic Applications | 2026 edition (ASI01 to ASI10) | Security guidance | 2025-12-09 | [OWASP Agentic Top 10](https://genai.owasp.org/top-10-for-agentic-applications-2026/) |
| OWASP Agentic AI Threats and Mitigations | v1.0 | Security guidance | 2025-02-17 | [OWASP Agentic AI Threats and Mitigations](https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/) |
| ISO/IEC 42001 | 42001:2023 | Ratified standard | Dec 2023 | [ISO/IEC 42001](https://www.iso.org/standard/42001) |
| ISO/IEC 27001 | 27001:2022 | Ratified standard | 2022 | [ISO/IEC 27001](https://www.iso.org/standard/27001) |
| OAuth Transaction Tokens | draft-ietf-oauth-transaction-tokens-11 | Internet-Draft (working group) | 2026-07-30 | [draft-ietf-oauth-transaction-tokens](https://datatracker.ietf.org/doc/draft-ietf-oauth-transaction-tokens/) |
| OAuth Identity and Authorization Chaining Across Domains | draft-ietf-oauth-identity-chaining-17 | Internet-Draft (approved, RFC Editor queue) | 2026-07-19 | [draft-ietf-oauth-identity-chaining](https://datatracker.ietf.org/doc/draft-ietf-oauth-identity-chaining/) |
| OAuth 2.1 | draft-ietf-oauth-v2-1-17 | Internet-Draft (working group) | 2026-10-30 | [draft-ietf-oauth-v2-1](https://datatracker.ietf.org/doc/draft-ietf-oauth-v2-1/) |
| WIMSE architecture and related drafts | draft-ietf-wimse-arch-09 and others; no RFCs yet | Internet-Draft (working group) | Aug to Nov 2026 | [WIMSE documents](https://datatracker.ietf.org/wg/wimse/documents/), [draft-ietf-wimse-arch](https://datatracker.ietf.org/doc/draft-ietf-wimse-arch/) |
| Agent delegation, actor chain, attenuating tokens, evidence binding | several individual drafts | Internet-Draft (individual) | 2026 | individual drafts; search [datatracker.ietf.org](https://datatracker.ietf.org/) |

**Federal naming.** Executive Order 14434 (September 29, 2026) moved federal usage from "artificial intelligence" to "super intelligence". NIST pages published after it use the new term (for example the NCCoE project hub is now titled "Agentic SI"). Documents published earlier keep their titles. Cite each document by the title it carries.

**Not yet verified from a primary page** (do not cite these as fact until checked): whether OIDC Core is also published as an ISO/IEC standard; CNCF status of SPIFFE itself (SPIRE is confirmed); the year of ANSI/INCITS 565; the full text of A2A on delegation; OWASP Agentic Threats and Mitigations v1.1; the exact ISO/IEC 27001:2022 Annex A control wording (the text is paywalled).

## What each one actually does for agents

- **OAuth 2.0, RFC 9700, OAuth 2.1 draft.** Delegated access tokens and how to protect them. No concept of an agent, a delegation chain, or intent. Nothing limits what the holder does with a valid token.
- **RFC 8693 Token Exchange.** A token service swaps one token for another. The `act` claim names the current actor and can be nested to record earlier actors, but the RFC says only the current actor is used for access control; earlier ones are informational. `may_act` says who may act for the subject. No containment, no proof of what each actor did.
- **RFC 9396 Rich Authorization Requests.** Structured, fine-grained permissions (an amount, a specific action) in place of plain scopes. The closest ratified OAuth comes to transaction-level intent. Checked when the token is issued, not when the action runs.
- **OpenID Connect.** Who the end user is. Nothing agent-specific.
- **SCIM 2.0.** Provisioning users and groups across systems. No standard agent resource type; only individual drafts.
- **SPIFFE and SPIRE.** Cryptographic workload identity with short-lived credentials and federation. Proves which workload is calling. Carries no delegating human, intent, or policy.
- **AuthZEN Authorization API 1.0.** A standard request and response between an enforcement point and a decision point (subject, action, resource, context in; decision out). Can be called on every action. Says nothing about how decisions are made, delegation chains, or evidence.
- **NGAC.** A relation-based attribute access control model with obligations that change access state on events. Not agent-specific.
- **Cedar.** An open-source policy language and engine (permit and forbid) with formal analysis tooling. A way to evaluate policy, not an identity or delegation standard.
- **MCP.** Authorization is optional. Over HTTP it builds on the OAuth 2.1 draft and related RFCs; tokens must be issued for the specific server, and servers must not pass tokens through to other services. Over STDIO, credentials come from the environment. No delegation chain, intent, containment, or audit.
- **A2A.** Agent Cards declare security schemes (API key, HTTP auth, OAuth 2.0, OIDC, mTLS); the spec covers card signing and authorization within a task. No delegation-chain mechanism found in the sections read.
- **NIST AI RMF and AI 600-1.** Voluntary risk management (Govern, Map, Measure, Manage). No technical identity controls.
- **NCCoE project.** Concept stage. More than 600 public comments; next steps are an enterprise software factory use case, then consumer-controlled agents, toward an SP 1800 practice guide. Nothing final.
- **OWASP.** Named risks and mitigations. The Agentic Top 10 includes Agent Goal Hijack (ASI01), Tool Misuse and Exploitation (ASI02), Identity and Privilege Abuse (ASI03), and Rogue Agents (ASI10).
- **ISO/IEC 42001 and 27001.** Certifiable management systems. 27001 Annex A access, identity, privileged access, and logging controls apply to agents as to any identity; 42001 governs the AI management process.
- **Transaction Tokens draft.** Short-lived signed tokens that carry identity and authorization context along a call chain inside one trust domain.
- **WIMSE drafts.** Workload identity across systems. One working-group draft (AIMS) treats an agent as a workload and discusses delegation and tamper-evident audit logs.

**Summary.** Ratified tools cover authentication, workload identity, token exchange, fine-grained requests, provisioning, and a standard decision API. Carrying a full delegation chain, attenuating authority along it, and binding evidence to actions exist only as individual drafts. Nothing ratified or published covers runtime containment or the integrity of evidence about what an agent did. The architecture therefore treats those as capabilities an implementation must provide, and says so.

## Capability matrix

Columns: what the capability needs, what exists today to build it, and the gap. "Implementation options" are examples, not endorsements; Watchlight is listed only where it implements the capability, and as one option.

| Plane | Capability | Standards and specifications that help | Implementation options | Gap |
|---|---|---|---|---|
| Ownership | Accountable owner, custodian, sponsor per agent | none specific; [NIST SP 800-53](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) AC-2 (account managers); ISO/IEC 27001 access control | IGA owner attributes, CMDB, agent registry | No standard attribute set for agent ownership |
| Identity foundation | Distinct agent identity | OIDC, OAuth client identity, SPIFFE | IdP app or workload identities, SPIRE | No standard agent identity type; SCIM agent schema only in individual drafts |
| Identity foundation | Agent registry | SCIM 2.0 (provisioning), individual SCIM agent drafts | IGA, CMDB, custom registry | No standard registry schema (Part 2 proposes a logical one) |
| Identity foundation | Workload authentication | SPIFFE, mTLS, WIMSE drafts, OAuth client authentication | SPIRE, cloud workload identity | Cross-domain workload identity still in drafts |
| Identity foundation | Short-lived credentials and brokering | RFC 8693, RFC 9700, Transaction Tokens draft | Secrets managers, PAM, credential brokers, Beacon secrets broker | Binding a credential to one action is not standardized |
| Identity foundation | Lifecycle (joiner, mover, leaver) | SCIM 2.0 | IGA workflows, HR-driven events | No standard agent lifecycle states (Part 3 proposes them) |
| Identity foundation | Access certification | none specific; ISO/IEC 27001 access rights review | IGA certification campaigns | Reviewers lack runtime context by default (Part 6) |
| Execution | On-behalf-of delegation | RFC 8693 `act` and `may_act`; Identity Chaining draft | Token exchange at the IdP or STS; Beacon run delegation | Full chain with attenuation only in individual drafts |
| Execution | Agent-to-agent calls | A2A security schemes, mTLS, OAuth | Framework-native auth; DE scope attenuation | No standard for carrying narrowed authority between agents |
| Execution | MCP tool access | MCP authorization (OAuth 2.1 based) | MCP gateways, per-server tokens; DE and Beacon MCP enforcement | MCP authorization is optional and does not decide individual tool actions |
| Runtime governance | Per-action authorization | AuthZEN API 1.0, RFC 9396, NGAC, Cedar | Policy engines (Cedar, OPA, NGAC), in-framework hooks, proxies; DE in-process, Beacon plugin plus proxy | Intent and task scope are not standardized inputs |
| Runtime governance | Human approval bound to one action | RFC 9396 (fine-grained request) | Workflow approvals, step-up; DE and Beacon approvals | No standard approval token bound to action details |
| Runtime governance | Delegation attenuation | individual drafts only | Custom; DE `scope().attenuate()`, Beacon sub-agent scope | Not standardized |
| Runtime governance | Drift and anomaly detection | OWASP guidance | UEBA, SIEM rules; Beacon | No standard |
| Runtime governance | Containment (terminate, quarantine, revoke) | none | SOAR playbooks, credential revocation; Beacon (DE denies only) | No standard |
| Runtime governance | Verifiable evidence | WIMSE AIMS draft discusses tamper-evident logs; individual evidence-binding drafts | Append-only and signed logs; Beacon hash-linked signed record (DE audit is unsigned) | No ratified standard for evidence integrity |
| Resources | Resource-side enforcement | OAuth resource servers, [RFC 8707](https://www.rfc-editor.org/info/rfc8707) audience, AuthZEN | API gateways, database and SaaS controls | Resources rarely see the delegating person or task |
| Cross-cutting | Evidence into governance, SIEM, compliance | NIST AI RMF, ISO/IEC 42001, [EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) Art. 12 logging | SIEM, GRC, IGA feeds | No standard event schema for agent decisions |

Watchlight rows reflect Beacon (Watchlight-Beacon origin/main) and Developer Edition as checked on 2026-12-09. Re-verify before publishing: Developer Edition limits are stated in its README (containment verbs deny only; audit is value-free, unsigned, and not hash-chained).
