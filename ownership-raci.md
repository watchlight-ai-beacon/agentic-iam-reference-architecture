# Ownership RACI

| | |
|---|---|
| Status | Working draft, version 0.2.1 (2026-12-10). **Proposed.** |
| Part of | [Enterprise Agentic IAM Reference Architecture](agentic-iam-reference-architecture.md), plane 1 |
| Series | The RACI matrix is Part 1's deliverable. The Part 1 article (published 2026-12-09) did not include it; this is the first draft, and the article stays as published. |
| Controls | OWN-01 to OWN-03, IDF-03, IDF-06, DEL-01, CON-01 to CON-05, DSC-02, DSC-03 |

R: responsible (does the work). A: accountable (decides; exactly one per row). C: consulted. I: informed.

Roles, as defined in the [glossary](agentic-iam-glossary.md):

- **BO**: business owner
- **TC**: technical custodian
- **DP**: delegating principal
- **RO**: risk owner
- **IAM**: identity and access management team (IdP, IGA, PAM)
- **SEC**: security operations
- **RES**: owner of the resource the agent acts on

| Decision | BO | TC | DP | RO | IAM | SEC | RES |
|---|---|---|---|---|---|---|---|
| Onboard an agent: register identity, owner, classification | A | R | | C | R | I | I |
| Accept for production (definition version, residual risk) | C | R | | A | C | C | C |
| Change the definition (new tool, new resource, new model) | C | R | | A | C | C | C |
| Assign or increase an entitlement | A | R | | C | R | I | C |
| Grant delegated authority for a task | I | | A/R | | | | |
| Amend a delegation grant (higher limit, later expiry, other resources), within the amending principal's own authority | I | | A/R | C | | | |
| Certify access (periodic review) | A | C | | I | R | C | C |
| Grant an exception (shared account, standing secret, uninspectable agent) | C | R | | A | C | C | C |
| Emergency containment (stop, quarantine, revoke) | I | C | I | I | R | A | I |
| Restore after containment | C | R | | A | C | C | I |
| Change runtime policy or containment rules that govern agents | C | C | | A | R | C | I |
| Transfer ownership | A (new owner) | C | | I | R | | I |
| Retire an agent | A | R | | I | R | I | I |
| Resolve a discovery finding (register, restrict, exception, retire) | A | R | | C | R | C | I |

## Separation of duties

- The technical custodian who changes a definition cannot also accept it for production. Acceptance is the risk owner's.
- An entitlement increase is approved by the business owner, never by the custodian alone.
- A delegating principal can grant only authority they currently hold (non-amplification), and cannot approve an action that their own grant's approval rule requires someone else to approve.
- Nobody approves an exception to a control that they are the subject of.
- No agent identity holds a role in this table. An agent cannot change its own policy, grants, or containment (CON-05).
- The technical custodian of an agent cannot change the runtime policy or containment rules that govern that agent; the change is made by IAM and decided by the risk owner.
- Restoration after a security containment needs the risk owner's decision, with security operations consulted, so the person who would benefit from restoring is not the one deciding alone.

## Emergency authority

- Security operations may stop, quarantine, or revoke without the business owner's prior approval. Containment never grants authority; it can only remove it.
- Security operations informs the business owner and the risk owner promptly (the organization sets the time), and records the reason.
- Containment stays in place until restoration is decided under the row above. The emergency authority does not include restoring.

## Open questions

- Should the risk owner and the business owner be allowed to be the same person for low-risk agents?
- Who is accountable for an agent built by one business unit and used by another?
