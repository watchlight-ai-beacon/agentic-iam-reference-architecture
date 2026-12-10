# Standards-to-capabilities mapping

| | |
|---|---|
| Status | Working draft, version 0.2 (unreleased) |
| Sources checked | Per row, in the "Checked" column. Rows checked on 2026-12-10 were read in the primary text named; rows still dated 2026-12-09 were not re-read for version 0.2. |
| Maintained with | [Reference architecture](agentic-iam-reference-architecture.md), [Glossary](agentic-iam-glossary.md), [Control catalog](control-catalog.md) |

This file can change without any article changing. Articles cite it; they do not copy it. Re-check status before each publication that relies on it: drafts move fast.

## How to read the status column

The status column uses the publisher's own designation. A document being final or published does not by itself make it a ratified standard, and a document's status says nothing about how widely it is implemented.

| Status used here | Meaning |
|---|---|
| IETF Proposed Standard | A standards-track RFC at the Proposed Standard level. |
| IETF Best Current Practice | A BCP RFC: guidance, not a protocol. |
| IETF working-group Internet-Draft | Adopted by an IETF working group. Work in progress; not a standard. |
| IETF Internet-Draft, RFC Editor queue | Approved for publication; not yet an RFC. Text can still change in editing. |
| Individual Internet-Draft | Submitted by its authors; no working-group standing. Not a standard. |
| OpenID Final Specification | Approved by OpenID Foundation membership as final. |
| NIST final publication | Final NIST publication. Frameworks and guidance are voluntary unless something else makes them mandatory. |
| NIST draft or concept paper | Released for public comment; not final. |
| ISO/IEC International Standard | Published by ISO/IEC. |
| Project specification | Versioned specification published by a project or foundation outside the formal standards bodies. |
| Open-source project | Software. Useful to build with; not a standard. |
| Security guidance | Lists of risks and recommended practice. Not a standard. |

**Rule for authors:** credit a document only with what its text does, and name the section. Separate what the specification guarantees, what it makes optional, what it assumes about deployment, and what it leaves open.

## The sources

Pinned text is the exact document read. For drafts, the status link shows where the document is now; re-read the pinned text before relying on a later revision.

| Name | Pinned text | Status | Date | Status link | Checked |
|---|---|---|---|---|---|
| OAuth 2.0 and Bearer Token Usage | [RFC 6749](https://www.rfc-editor.org/rfc/rfc6749.html), [RFC 6750](https://www.rfc-editor.org/rfc/rfc6750.html) | IETF Proposed Standard (updated by RFC 9700 and others) | Oct 2012 | [RFC 6749 info](https://www.rfc-editor.org/info/rfc6749) | 2026-12-10 |
| OAuth 2.0 Security Best Current Practice | [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) (BCP 240) | IETF Best Current Practice | Jan 2025 | [RFC 9700 info](https://www.rfc-editor.org/info/rfc9700) | 2026-12-10 |
| OAuth 2.0 Token Exchange | [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html) | IETF Proposed Standard | Jan 2020 | [RFC 8693 info](https://www.rfc-editor.org/info/rfc8693) | 2026-12-10 |
| OAuth 2.0 Rich Authorization Requests | [RFC 9396](https://www.rfc-editor.org/rfc/rfc9396.html) | IETF Proposed Standard | May 2023 | [RFC 9396 info](https://www.rfc-editor.org/info/rfc9396) | 2026-12-10 |
| Resource Indicators for OAuth 2.0 | [RFC 8707](https://www.rfc-editor.org/rfc/rfc8707.html) | IETF Proposed Standard | Feb 2020 | [RFC 8707 info](https://www.rfc-editor.org/info/rfc8707) | 2026-12-10 |
| OAuth 2.0 Token Revocation | [RFC 7009](https://www.rfc-editor.org/rfc/rfc7009.html) | IETF Proposed Standard | Aug 2013 | [RFC 7009 info](https://www.rfc-editor.org/info/rfc7009) | 2026-12-10 |
| Signed Syslog Messages | [RFC 5848](https://www.rfc-editor.org/rfc/rfc5848.html) | IETF Proposed Standard | May 2010 | [RFC 5848 info](https://www.rfc-editor.org/info/rfc5848) | 2026-12-10 |
| OpenID Connect Core | [1.0, errata set 2](https://openid.net/specs/openid-connect-core-1_0.html); also published as ISO/IEC 26131:2024 | OpenID Final Specification; ISO/IEC International Standard (publicly available specification) | 2023-12-15; ISO edition 2024 | [OpenID announcement of ISO publication](https://openid.net/10-years-on-openidconnect-published-as-iso-spec/) (2024-10-07) | 2026-12-10 (iso.org refused automated access; ISO status taken from the OpenID Foundation announcement) |
| SCIM 2.0 | [RFC 7643](https://www.rfc-editor.org/rfc/rfc7643.html), [RFC 7644](https://www.rfc-editor.org/rfc/rfc7644.html); updated by [RFC 9865](https://www.rfc-editor.org/rfc/rfc9865.html) (cursor pagination) and [RFC 9967](https://www.rfc-editor.org/rfc/rfc9967.html) (Security Event Token profile) | IETF Proposed Standard | Sep 2015; updates Oct 2025, May 2026 | [RFC 7643 info](https://www.rfc-editor.org/info/rfc7643) | 2026-12-10 |
| SCIM agent drafts | [draft-wahl-scim-agent-schema-01](https://datatracker.ietf.org/doc/draft-wahl-scim-agent-schema/01/), [draft-scim-agent-extension-00](https://datatracker.ietf.org/doc/draft-scim-agent-extension/00/), [draft-abbey-scim-agent-extension-00](https://datatracker.ietf.org/doc/draft-abbey-scim-agent-extension/00/), [draft-wzdk-scim-agent-resource-00](https://datatracker.ietf.org/doc/draft-wzdk-scim-agent-resource/00/), [draft-kushwaha-scim-agent-governance-00](https://datatracker.ietf.org/doc/draft-kushwaha-scim-agent-governance/00/) | Individual Internet-Drafts | posted 2025-08-19 to 2026-07-27 | each link | 2026-12-10 (abstracts and schema attributes read) |
| SPIFFE | [SPIFFE standards](https://github.com/spiffe/spiffe/tree/main/standards), including [SPIFFE Federation](https://github.com/spiffe/spiffe/blob/main/standards/SPIFFE_Federation.md) | Project specification (CNCF Graduated project) | not versioned; graduated 2022-08-23 | [CNCF: SPIFFE](https://www.cncf.io/projects/spiffe/) | 2026-12-10 |
| SPIRE | [CNCF: SPIRE](https://www.cncf.io/projects/spire/) | Open-source project (CNCF Graduated) | graduated 2022-08-22 | same | 2026-12-10 |
| OpenID AuthZEN Authorization API | [Authorization API 1.0](https://openid.net/specs/authorization-api-1_0.html) | OpenID Final Specification (header: "Status: Final") | 2026-01-11 | same | 2026-12-10 |
| OpenID Shared Signals Framework and CAEP | [SSF 1.0 final](https://openid.net/specs/openid-sharedsignals-framework-1_0-final.html), [CAEP 1.0 final](https://openid.net/specs/openid-caep-1_0-final.html) | OpenID Final Specification | approved 2025-09-02 | [OpenID announcement](https://openid.net/three-shared-signals-final-specifications-approved/) | 2026-12-10 |
| NIST Next Generation Access Control | [NIST SP 800-178 (PDF)](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-178.pdf); SP 800-178 cites the ANSI standards INCITS 499-2013 (NGAC Functional Architecture) and INCITS 526-2016 (NGAC Generic Operations and Data Structures) | NIST final publication; American National Standards (as cited by NIST) | SP 800-178: Oct 2016 | [CSRC record](https://csrc.nist.gov/pubs/sp/800/178/final) | 2026-12-10 (INCITS numbers and years from SP 800-178's references; their current ANSI status not checked) |
| NIST SP 800-53 | [Rev. 5, update 1](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) | NIST final publication | Sep 2020, updated Dec 2020; minor release 5.2.0 on 2025-08-27 | same | 2026-12-10 |
| Cedar | [cedar-policy/cedar](https://github.com/cedar-policy/cedar) | Open-source project | v4.15.0, 2026-11-16 | [releases](https://github.com/cedar-policy/cedar/releases) | 2026-12-10 |
| Model Context Protocol | [Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28): [Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), [Cancellation](https://modelcontextprotocol.io/specification/2026-07-28/basic/utilities/cancellation) | Project specification | 2026-07-28 (latest revision on 2026-12-10) | [latest](https://modelcontextprotocol.io/specification/latest) | 2026-12-10 |
| Agent2Agent (A2A) | [A2A specification](https://a2a-protocol.org/latest/specification/) | Project specification | page lists 1.0.0 as the latest released version; project release v1.0.1 on 2026-05-28 | [releases](https://github.com/a2aproject/A2A/releases) | 2026-12-10 |
| OAuth Transaction Tokens | [draft-ietf-oauth-transaction-tokens-11](https://datatracker.ietf.org/doc/draft-ietf-oauth-transaction-tokens/11/) | IETF working-group Internet-Draft | 2026-07-30 | [status](https://datatracker.ietf.org/doc/draft-ietf-oauth-transaction-tokens/) | 2026-12-10 |
| OAuth Identity and Authorization Chaining Across Domains | [draft-ietf-oauth-identity-chaining-17](https://datatracker.ietf.org/doc/draft-ietf-oauth-identity-chaining/17/) | IETF Internet-Draft, RFC Editor queue | 2026-07-19 | [status](https://datatracker.ietf.org/doc/draft-ietf-oauth-identity-chaining/) | 2026-12-10 |
| OAuth 2.1 | [draft-ietf-oauth-v2-1-17](https://datatracker.ietf.org/doc/draft-ietf-oauth-v2-1/17/) | IETF working-group Internet-Draft | 2026-10-31 | [status](https://datatracker.ietf.org/doc/draft-ietf-oauth-v2-1/) | 2026-12-10 |
| WIMSE architecture | [draft-ietf-wimse-arch-09](https://datatracker.ietf.org/doc/draft-ietf-wimse-arch/09/) | IETF working-group Internet-Draft | 2026-11-17 | [WIMSE documents](https://datatracker.ietf.org/wg/wimse/documents/) | 2026-12-10 |
| WIMSE AI Identity Management System (AIMS) | [draft-ietf-wimse-aims-01](https://www.ietf.org/archive/id/draft-ietf-wimse-aims-01.html) | IETF working-group Internet-Draft | 2026-11-02 | [status](https://datatracker.ietf.org/doc/draft-ietf-wimse-aims/) | 2026-12-10 (§10, §11 read) |
| Agent delegation, actor chain, and attenuating-token drafts | [draft-mcguinness-oauth-actor-profile-02](https://datatracker.ietf.org/doc/draft-mcguinness-oauth-actor-profile/02/), [draft-mw-oauth-actor-chain-03](https://datatracker.ietf.org/doc/draft-mw-oauth-actor-chain/03/), [draft-niyikiza-oauth-attenuating-agent-tokens-02](https://datatracker.ietf.org/doc/draft-niyikiza-oauth-attenuating-agent-tokens/02/), [draft-asor-wimse-agent-delegation-chain-04](https://datatracker.ietf.org/doc/draft-asor-wimse-agent-delegation-chain/04/) | Individual Internet-Drafts | 2026 | each link | 2026-12-10 (abstracts and the sections cited below read; other 2026 individual drafts on these topics exist and were not reviewed) |
| NIST AI Risk Management Framework | [NIST AI 100-1](https://www.nist.gov/itl/ai-risk-management-framework) | NIST final publication (voluntary framework) | released 2023-01-26 | same | 2026-12-10 |
| NIST Generative AI Profile | [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1) | NIST final publication (voluntary profile) | July 2024 (approved by the NIST Editorial Review Board 2024-07-25) | same | 2026-12-10 |
| NIST SI Risk Management Framework 2.0, initial public draft | [NIST SP 2400-101 ipd (PDF)](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.2400-101.ipd.pdf) | NIST draft (comments due 2027-02-08) | 2026-12-09 | [resources](https://www.nist.gov/itl/si-risk-management-framework/si-risk-management-framework-resources) | 2026-12-10 |
| NCCoE agent identity and authorization project | [Concept paper (PDF, marked draft)](https://www.nccoe.nist.gov/sites/default/files/2026-02/accelerating-the-adoption-of-software-and-ai-agent-identity-and-authorization-concept-paper.pdf), [project hub](https://pages.nist.gov/nccoe-ai-identity/), [summary of comments](https://pages.nist.gov/nccoe-ai-identity/summary-of-comments.html) | NIST concept paper (draft; comment period closed 2026-04-02) and comment summary | 2026-02-05 | [CSRC record](https://csrc.nist.gov/pubs/other/2026/02/05/accelerating-the-adoption-of-software-and-ai-agent/ipd) | 2026-12-10 |
| OWASP Top 10 for LLM Applications | [2026 edition](https://genai.owasp.org/llm-top-10/) | Security guidance | release announced 2026-09-01 | [OWASP announcement](https://genai.owasp.org/2026/09/01/owasp-genai-security-project-unveils-2026-top-10-for-llm-applications-new-agent-control-standard-and-sponsors-as-community-tops-30000-members/) | 2026-12-10 |
| OWASP Top 10 for Agentic Applications | [2026 edition](https://genai.owasp.org/top-10-for-agentic-applications-2026/) (ASI01 to ASI10) | Security guidance | Version 2026, December 2025 (released 2025-12-09) | same | 2026-12-10 |
| OWASP Agentic AI Threats and Mitigations | [v1.0](https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/) | Security guidance | 2025-02-17 | same | 2026-12-10 (the publisher's page shows the 2025-02-17 release; other OWASP pages refer to a v1.1 taxonomy, but no v1.1 document was found on the publisher's page) |
| ISO/IEC 42001 | [42001:2023](https://www.iso.org/standard/42001) | ISO/IEC International Standard | Dec 2023 | same | 2026-12-09 (iso.org refused automated access on 2026-12-10; not re-checked) |
| ISO/IEC 27001 | [27001:2022](https://www.iso.org/standard/27001) | ISO/IEC International Standard | 2022 | same | 2026-12-09 (iso.org refused automated access on 2026-12-10; not re-checked) |
| EU AI Act | [Regulation (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) | EU regulation | 2024 | same | 2026-12-09 (EUR-Lex returned a bot challenge on 2026-12-10; not re-checked) |

**Not yet verified from a primary page** (do not cite these as fact until checked): the exact ISO/IEC 27001:2022 Annex A control wording (the text is paywalled); the current editions of ISO/IEC 42001 and 27001 and the EU AI Act text as of 2026-12-10 (both sites refused automated access); the current ANSI status of INCITS 499 and 526; whether OWASP has published Agentic Threats and Mitigations v1.1 as a document.

## What each one does for agents, and where it stops

Each entry separates what the text requires, what it leaves optional, and what it leaves open. Section numbers point to the pinned text.

**RFC 9700 §2.3, access token privilege restriction.** Access tokens "SHOULD be restricted to the minimum required." They "SHOULD be audience-restricted to a specific resource server," and every resource server must check, for every request, that the token was meant for it. Tokens "SHOULD be restricted to certain resources and actions," and the resource server checks that the token was meant for that action on that resource. So OAuth does restrict what a valid token's holder can do, to the audience, resources and actions bound to the token. What it does not do is know which agent run, task, or delegation step is using the token, or decide whether this particular call serves the task. Those decisions are left to the deployment.

**RFC 9396 §9, rich authorization requests at the resource server.** The authorization server "MUST make this data available to the RS" so the resource server can enforce the approved `authorization_details` (for example a payment of a stated amount to a stated creditor), either in a JWT access token (§9.1) or through introspection. This gives the resource server structured, per-transaction limits to enforce on each request. It checks a request against what was approved when the token was issued. It does not reassess the agent's whole task, track a budget across several tokens, or notice that the task has changed since approval.

**RFC 8693 §4.1 and §4.4, token exchange and the actor claim.** The `act` claim says that delegation has occurred and names the current actor. Nesting `act` claims records prior actors: "The outermost 'act' claim represents the current actor while nested 'act' claims represent prior actors." For access control, the consumer "MUST only consider the token's top-level claims and the party identified as the current actor"; prior actors "are informational only." `may_act` (§4.4) states who may become the actor for a subject. RFC 8693 therefore represents delegation history and lets an authorization server decide each exchange. It does not require each hop to narrow authority, and a resource server does not use prior actors to decide. Enforcing narrowing at each hop is left to the authorization server's policy.

**RFC 7009, token revocation.** Implementations "MUST support the revocation of refresh tokens and SHOULD support the revocation of access tokens" (§2). After revocation, "the token cannot be used again," but "there could be a propagation delay" between servers (§2.1). For self-contained access tokens, the resource server may need "(currently non-standardized) backend interaction" to learn of a revocation, or the design relies on short token lifetimes (§3). Revocation stops new use of a credential where it is checked. It does not stop work already accepted by a resource, and it does not reach a token that a resource server validates locally until it expires.

**RFC 5848, signed syslog.** Adds "origin authentication, message integrity, replay resistance, message sequencing, and detection of missing messages" to syslog (Abstract). These show that the records came from the holder of a key, were not altered, and arrived complete and in order. They do not show that the recorded events are true: "Any party that controls a private key can sign anything it pleases" (§8.1). To connect a run to an actual resource change, the evidence also needs the resource's own record of the operation, correlated to the decision by shared identifiers (see [evidence and outcomes](agentic-iam-reference-architecture.md#cross-cutting-evidence-and-outcomes)).

**RFC 8707, resource indicators.** Lets a client name the resource server a token is for, so the authorization server can audience-restrict it. MCP requires it (below).

**OAuth 2.0 and the OAuth 2.1 draft.** Delegated access tokens, the client and resource roles, and how to protect them. No concept of an agent run, task, or delegation chain.

**OpenID Connect.** Authenticates the end user to a client. Nothing agent-specific.

**SCIM 2.0.** Provisioning users and groups across systems. RFC 9967 adds a Security Event Token profile for SCIM. SCIM itself defines no agent resource type. Five individual drafts propose one. draft-wahl-scim-agent-schema-01 and draft-wzdk-scim-agent-resource-00 define an agent resource type ("AgenticIdentity" and "Agent" respectively) with an `owners` attribute. draft-scim-agent-extension-00 and draft-abbey-scim-agent-extension-00 carry the same extension text under two names: an `Agent` resource type with `owners`, `parent`, `agentType` and linked `applications`, plus extensions to User and Group. draft-kushwaha-scim-agent-governance-00 extends the wzdk resource with a lifecycle state model mapped to ISO/IEC 24760-1, an autonomy level, and a validity window, and leaves authorization and credentials out of scope. None has working-group standing as of 2026-12-10, and they do not agree on one schema.

**SPIFFE and SPIRE.** Cryptographic workload identity with short-lived credentials, and federation between trust domains. Proves which workload is calling. It does not carry the delegating person, the task, or policy.

**AuthZEN Authorization API 1.0.** A standard request and response between an enforcement point and a decision point (subject, action, resource, context in; decision out). It can be called for every action. How the decision is made, delegation chains, and evidence are outside its scope.

**Shared Signals Framework and CAEP.** A standard way for systems to send each other security events such as session revoked or credential change. Useful for propagating revocation and risk changes to enforcement points. It does not define what the receiver must do with them.

**NGAC.** A relation-based access control model with obligations that change access state on events. Not agent-specific.

**Cedar.** An open-source policy language and engine (permit and forbid) with analysis tooling. A way to evaluate policy; not an identity or delegation standard.

**MCP (specification 2026-07-28).** Authorization is optional: "Authorization is OPTIONAL for MCP implementations," and STDIO transports "SHOULD NOT follow this specification, and instead retrieve credentials from the environment." Over HTTP, a protected MCP server is an OAuth resource server; clients "MUST implement Resource Indicators" (RFC 8707); servers "MUST validate that access tokens were issued specifically for them" and "MUST NOT accept or transit any other tokens" (Authorization, Token Handling). Cancellation is a notification: a server receiving one "SHOULD" stop processing and "MAY ignore" it if processing has already completed or the request cannot be cancelled, and notifications "may arrive after request processing has completed" (Cancellation). MCP decides whether a client may reach a server. Whether a particular tool call should run is left to the server or another enforcement point.

**A2A.** Agent Cards declare security schemes and can be signed (§4.4.7). Server authorization "is implementation-specific" (§7.5). In-task authorization lets an agent ask the client for a credential or a human approval through the `TASK_STATE_AUTH_REQUIRED` state (§7.6). CancelTask (§3.1.5): "The server will attempt to cancel the task, but success is not guaranteed," and cancel requests are idempotent (§3.3.1). No mechanism for carrying a delegation chain or narrowed authority between agents was found in the sections read.

**Transaction Tokens draft.** Short-lived signed tokens that carry identity and request context along a call chain inside one trust domain.

**Identity Chaining draft.** Carries identity and authorization across trust domains by combining token exchange with a JWT authorization grant at each domain boundary. Approved for publication, not yet an RFC.

**WIMSE AIMS draft.** Treats an agent as a workload and profiles existing standards for agent identity, credentials, and authorization (§4, §10). §10.8 says a user confirmation collected by an agent framework "MUST be bound to a verifiable authorization grant issued by the authorization server" (for example through CIBA), and notes that mid-execution confirmation may need further design work. §11 says deployments "MUST produce durable audit logs covering authorization decisions and subsequent remediations" and that "Audit records MUST be tamper-evident," with a minimum field list that includes the agent identifier, the delegated subject, the action and decision, and remediation events. It does not specify a record format or how tamper evidence is achieved. It is a working-group draft, so these are proposed requirements.

**Individual delegation and attenuation drafts.** Four 2026 individual drafts were read for this revision; none has working-group standing. draft-mcguinness-oauth-actor-profile-02 profiles the RFC 8693 `act` claim across assertion grants, access tokens and Transaction Tokens, and §13.11 notes that RFC 7009 revocation "does not by itself revoke a delegation relationship or propagate revocation to downstream tokens." draft-mw-oauth-actor-chain-03 defines verifiable actor-chain evidence, with each actor step proven and accepted by an authorization server. draft-niyikiza-oauth-attenuating-agent-tokens-02 defines tokens that list permitted tools and argument constraints and can be derived offline "with equal or narrower authority"; it "defines no revocation mechanism" (§9.8). draft-asor-wimse-agent-delegation-chain-04 profiles JWT access tokens so a verifier can check offline that each hop carries no more authority than the last; it adds per-token and per-subtree cumulative limits (§4.2), subtree revocation through a token status list (§8), and states that "A signed ceiling alone provides none of the protection an aggregate budget needs" because verifying a chain reserves nothing against the limit (§9.4).

**NIST AI RMF and AI 600-1.** Voluntary risk management (Govern, Map, Measure, Manage). No technical identity controls.

**NIST SP 2400-101 ipd.** An initial public draft released 2026-12-09, open for comment until 2027-02-08. Not final; not yet mapped to controls here.

**NCCoE project.** Concept stage. The summary of comments reports more than 600 responses to the February 2026 concept paper. Nothing final.

**OWASP.** Named risks and mitigations. The Agentic Top 10 includes Agent Goal Hijack (ASI01), Tool Misuse and Exploitation (ASI02), Identity and Privilege Abuse (ASI03), and Rogue Agents (ASI10).

**ISO/IEC 42001 and 27001.** Certifiable management systems. 27001 access, identity, privileged access, and logging controls apply to agents as to any identity; 42001 governs the AI management process.

## Summary

Within the documents above and the sections cited, as checked on 2026-12-10. Documents checked for status only are not counted as reviewed for content:

- **Covered by IETF RFCs and OpenID Final specifications:** authentication, workload identity, audience, resource and action restrictions on tokens (RFC 9700 §2.3), structured transaction details enforced at the resource server (RFC 9396 §9), recording a delegation history (RFC 8693 §4.1), token revocation with a known propagation limit (RFC 7009), signed and sequenced logs (RFC 5848), a standard decision API (AuthZEN), and security event sharing (SSF, CAEP).
- **In working-group drafts:** context propagation within a trust domain (Transaction Tokens), identity across trust domains (Identity Chaining, approved for publication), and agent identity profiles with tamper-evident audit requirements and a requirement to bind user confirmation to an authorization grant (WIMSE AIMS).
- **Proposed only in individual drafts:** agent resource types for SCIM (five drafts, not aligned with one another); enforced narrowing of authority at each delegation hop, verifiable offline (draft-niyikiza, draft-asor); per-subtree cumulative limits and subtree revocation (draft-asor §4.2, §8).
- **Not found in the sections read:** stopping an agent's run and its descendants when the agents do not cooperate (draft-asor revokes a subtree's tokens, which stops new authorized actions but not work already running), a defined record that binds a human approval to one action's exact parameters (AIMS §10.8 requires binding to an authorization grant but leaves the mechanism mid-execution open), atomically reserving against an aggregate budget across concurrent delegated work (draft-asor §9.4 names the limit and says verification alone does not reserve against it), and connecting a decision record to the resource's confirmed outcome. Protocol-level cancellation exists in MCP and A2A, and both say it may not take effect.

The architecture treats the last group as capabilities an implementation must provide and test, using the [control catalog](control-catalog.md).

## Capability matrix

Columns: the capability, its controls, what helps today, the implementation patterns that can provide it, and the remaining gap. Patterns are functional descriptions. Named implementations are listed separately in [implementations/](implementations/README.md), under identical rules for everyone.

| Plane | Capability | Controls | Standards and specifications that help | Implementation patterns | Gap |
|---|---|---|---|---|---|
| Ownership | Accountable owner, custodian, sponsor per agent | OWN-01, OWN-02, OWN-03 | none specific; NIST SP 800-53 AC-2 (account management); ISO/IEC 27001 access control | IGA owner attributes, CMDB, agent registry | No standard attribute set for agent ownership |
| Identity foundation | Distinct agent identity | IDF-01 | OIDC, OAuth client identity, SPIFFE | IdP application or workload identities | No standard agent identity type; SCIM agent schemas only in individual drafts |
| Identity foundation | Agent registry and accounts | IDF-02 | SCIM 2.0 (provisioning) | IGA, CMDB, custom registry | No standard registry schema |
| Identity foundation | Entitlements and certification | IDF-03 | none specific; ISO/IEC 27001 access rights review | IGA catalogs and campaigns | Reviewers lack runtime usage by default |
| Identity foundation | Workload authentication | IDF-01, EXE-01 | SPIFFE, mTLS, WIMSE drafts, OAuth client authentication | Workload identity from the platform or a SPIFFE implementation | Cross-domain workload identity still in drafts |
| Identity foundation | Short-lived credentials and brokering | IDF-04 | RFC 8693, RFC 9700 §2.3, RFC 7009, Transaction Tokens draft | Secrets managers, PAM, credential brokers | Binding a credential to one action is not standardized |
| Identity foundation | Delegated user context without personal credentials | IDF-05 | RFC 8693 `act` and `may_act`, Identity Chaining draft | Token exchange at the IdP or token service | Prior actors are informational only for access control |
| Identity foundation | Lifecycle and definition change | IDF-06 | SCIM 2.0 | IGA workflows, change management | No standard agent lifecycle states |
| Execution | Run identity and lineage | EXE-01, EXE-02 | Transaction Tokens draft (context within a domain) | Run IDs issued by the orchestrator, propagated in headers | No standard run identifier |
| Execution | Agent-to-agent and MCP calls carry context | EXE-03 | A2A security schemes and §7.6, MCP authorization, RFC 8707 | Per-server tokens, gateways, framework-native auth | No standard for carrying narrowed authority between agents |
| Delegation | Grants, non-amplification, aggregate limits | DEL-01, DEL-02, DEL-03, DEL-04 | RFC 8693, RFC 9396 | Grant store, authorization-server policy, budget ledger | Per-hop narrowing and subtree limits proposed only in individual drafts; atomic reservation against an aggregate limit left to the deployment |
| Runtime governance | Per-action authorization | RTG-01, RTG-02, RTG-03 | AuthZEN API 1.0, RFC 9396 §9, NGAC, Cedar | Policy engines at framework hooks, gateways, MCP servers, APIs | Task scope is not a standardized input |
| Runtime governance | Human approval bound to one action | APR-01, APR-02 | RFC 9396 (structured details); A2A §7.6 (request path only) | Workflow approvals, step-up, approval records hashed over action details | No standard approval record bound to action details; WIMSE AIMS §10.8 (draft) requires binding confirmation to an authorization grant |
| Runtime governance | Drift and anomaly detection | RTG-04 | OWASP guidance; SSF and CAEP to carry signals | UEBA, SIEM rules | No standard |
| Runtime governance | Containment | CON-01, CON-02, CON-03, CON-04 | RFC 7009; SSF and CAEP; MCP and A2A cancellation (best effort) | Deny by run ID at enforcement points, credential revocation, workload termination, SOAR | No standard for non-cooperative subtree containment |
| Resources | Resource-side enforcement and outcomes | RES-01, RES-02 | RFC 9700 §2.3, RFC 8707, RFC 9396 §9, AuthZEN | API gateways, database and SaaS controls, resource audit logs | Resources rarely see the delegating person or task |
| Cross-cutting | Evidence integrity and reconciliation | EVD-01, EVD-02, EVD-03, EVD-04 | RFC 5848; WIMSE AIMS §11 (draft); EU AI Act Art. 12 logging | Append-only or signed logs, SIEM correlation | No standard event schema for agent decisions and outcomes |
| Cross-cutting | Discovery and reconciliation | DSC-01, DSC-02, DSC-03 | none specific | Network, identity, SaaS and code inventories compared with the registry | No standard agent inventory format |
