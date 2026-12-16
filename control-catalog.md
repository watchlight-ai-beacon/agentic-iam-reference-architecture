# Control catalog

| | |
|---|---|
| Status | Working draft, version 0.2.1 (2026-12-10). Every control is **Proposed**. |
| Part of | [Enterprise Agentic IAM Reference Architecture](agentic-iam-reference-architecture.md) |
| Used by | [Standards mapping](standards-mapping.md), [Validation cases](validation-cases.md), [Scenarios](scenarios.md), [Enforcement coverage](enforcement-coverage.md), [Implementations](implementations/README.md) |

Each control has a stable ID. IDs are never reused or renumbered; a withdrawn control keeps its ID and is marked withdrawn.

Every control states an **outcome**. None requires a product, a separate service, or a particular vendor. Where a control says how, the how is marked **optional pattern**; any mechanism that meets the outcome and passes the test is acceptable.

Fields:

- **Requirement.** *Required outcome* under the proposed architecture, or *optional pattern*.
- **Location.** Where it is enforced or produced. See [enforcement coverage](enforcement-coverage.md).
- **Test** and **Expected result.** What a tester does and what must happen. The [validation cases](validation-cases.md) turn these into executable cases.
- **Evidence.** What record shows the control worked.
- **Limits.** What the control does not cover.

Prefixes: OWN ownership, IDF identity foundation, EXE execution, DEL delegation, RTG runtime decision, APR approval, CON containment, RES resources, EVD evidence, DSC discovery.

## Assessing a design or an implementation against a control

Four questions are answered separately. A strong answer to one says nothing about the others: a design can support a control fully and still be Proposed and untested.

**Coverage: does the design address the control's objective?**

| Coverage | Meaning |
|---|---|
| **Supported by design** | The design addresses the whole objective, under the stated assumptions. |
| **Partially supported** | The design addresses part of the objective. The missing part is named. |
| **Conditional** | The design addresses the objective only if a named condition holds (for example, run context reaches the decision point from a trusted source). Until the condition is shown to hold, treat it as partially supported. |
| **Unsupported** | The design does not address the objective. |
| **Not applicable** | The objective does not arise in the stated scope (for example, no agent-to-agent calls exist). The reason is stated. |
| **Not assessed** | Nobody has assessed it. |

**Evidence: what supports the claim?** Used for implementation entries; see [implementations/README.md](implementations/README.md#evidence).

| Evidence classification | Meaning |
|---|---|
| **Public documentation** | A publicly accessible description of the capability, without enough to reproduce the claimed behavior independently. |
| **Public, reproducible evidence** | Public materials with enough instructions, versions, configuration, expected results, and supporting artifacts for an independent party to reproduce the claim. |
| **Maintainer assertion** | Claimed by the implementation's maintainer, without supporting evidence anyone else can check. |
| **Private evidence** | Evidence exists but is not available for public inspection. Reviewers who have not inspected it do not treat it as checked. |
| **No evidence available** | Nothing currently supports the claim. |

Public documentation is not proof that something executed. A maintainer assertion is not independent validation. Source code that is not public is neither evidence for nor against a capability: a commercial implementation can provide reviewable evidence (recorded validation runs, a reviewer's report) without publishing its source.

**Review status: who has checked the claims?**

| Review status | Meaning |
|---|---|
| **Unreviewed** | Nobody has checked the claims. |
| **Maintainer-reviewed** | Checked only by people affiliated with the implementation. |
| **Independently reviewed** | Checked by a reviewer independent of the implementation, who states what was checked. |
| **Verification pending** | A review has started and is not finished. |
| **Stale** | The last verification is more than 12 months old, or the version the claims apply to is no longer current. |

**Maturity: how far has it been proven?** Proposed, Demonstrated, or Validated, as defined in the [architecture](agentic-iam-reference-architecture.md#1-scope-and-status). Demonstrated needs a recorded, reproducible run of the relevant [validation cases](validation-cases.md); Validated needs review of a production deployment by someone other than the implementer.

## Ownership and accountability

### OWN-01 Named owner and custodian

- **Requirement:** required outcome.
- **Objective:** every agent identity has a named business owner (a person) and a technical custodian (a person or team) before it can run.
- **Location:** registry and the activation step of the lifecycle.
- **Test:** register an agent with no business owner and try to activate it or issue it a credential.
- **Expected result:** activation and credential issuance are refused.
- **Evidence:** registry record with owner and custodian; refusal record naming the missing field.
- **Limits:** a named owner does not make the owner competent or attentive; access reviews (IDF-03) check that.

### OWN-02 Ownership follows people

- **Requirement:** required outcome.
- **Objective:** when an owner or custodian leaves or moves, each affected agent is reassigned, suspended, or retired within a set period.
- **Location:** IGA joiner, mover, leaver process.
- **Test:** process a leaver event for an agent's business owner.
- **Expected result:** the agent is flagged the same day; it is reassigned or suspended within the period the organization sets.
- **Evidence:** lifecycle event, reassignment or suspension record, and who decided.
- **Limits:** agents not in the registry are not covered; see DSC-01.

### OWN-03 Named acceptance of residual risk

- **Requirement:** required outcome.
- **Objective:** moving an agent to production records the risk owner who accepted the residual risk and the definition version accepted.
- **Location:** change or production approval workflow.
- **Test:** promote a definition version without a recorded risk acceptance.
- **Expected result:** promotion is refused.
- **Evidence:** acceptance record linking risk owner, agent identity, and definition version.
- **Limits:** acceptance covers the version accepted; IDF-06 handles later changes.

## Enterprise identity foundation

### IDF-01 Own identity, no borrowed credentials

- **Requirement:** required outcome.
- **Objective:** each agent identity authenticates with its own credentials. It never uses a person's credentials or a credential shared with other agents or people.
- **Location:** IdP, workload identity, secrets management.
- **Test:** inventory the credentials each agent workload can reach; look for personal tokens, shared service accounts, and shared API keys.
- **Expected result:** none found, or each found item is a recorded exception with an owner and an end date.
- **Evidence:** credential inventory per agent identity; exception records.
- **Limits:** a shared workload identity (several agents in one runtime) is allowed only if each run still carries its agent identity in a form the decision point trusts (EXE-01).

### IDF-02 Registry as system of record

- **Requirement:** required outcome.
- **Objective:** one system of record lists every agent identity with its owner, custodian, classification, status, and the accounts that represent it in other systems.
- **Location:** registry (an IGA object type, a CMDB class, or a dedicated store).
- **Test:** pick ten accounts in target systems known to be used by agents; trace each to a registry entry.
- **Expected result:** every account maps to exactly one agent identity.
- **Evidence:** registry export with account linkage.
- **Limits:** accounts the enterprise cannot see, such as those inside a SaaS product's own agent, are handled by DSC-03.

### IDF-03 Agent entitlements are cataloged and reviewed

- **Requirement:** required outcome.
- **Objective:** entitlements assigned to agents are in the same catalog as other entitlements and are covered by access certification, with runtime usage available to reviewers.
- **Location:** IGA.
- **Test:** run a certification campaign for one agent identity.
- **Expected result:** every assigned entitlement appears, with last-used data from runtime evidence where available.
- **Evidence:** certification record with reviewer decisions.
- **Limits:** usage data is only as complete as the evidence (EVD-03).

### IDF-04 Short-lived, late-issued credentials

- **Requirement:** required outcome. Per-action credentials are an optional pattern.
- **Objective:** credentials are issued per run or narrower, as late as practical, with the shortest workable lifetime, audience-restricted where the protocol allows (RFC 9700 §2.3). Standing secrets are recorded exceptions.
- **Location:** credential broker, secrets manager, PAM, token service.
- **Test:** inspect the credentials issued for a run: lifetime, audience, scope, and whether they outlive the run.
- **Expected result:** lifetime within the organization's limit; audience set; credentials not usable after the run ends or is stopped (CON-03).
- **Evidence:** issuance records linked to run ID.
- **Limits:** a self-contained token validated locally by a resource stays usable until it expires unless the deployment adds an online check or a revocation signal; RFC 7009 §3 leaves that backend interaction unstandardized and suggests short lifetimes as an alternative.

### IDF-05 Delegated user context without personal credentials

- **Requirement:** required outcome when an agent acts for a person.
- **Objective:** the agent obtains a credential that names both the person (subject) and the agent (actor), for example through token exchange (RFC 8693). It never holds the person's own password, session, or refresh token.
- **Location:** IdP or token service.
- **Test:** run a delegated task and inspect the credential the agent presents to the resource.
- **Expected result:** subject is the person, actor is the agent identity; no personal credential is present in the agent's environment.
- **Evidence:** token exchange record; resource log showing subject and actor.
- **Limits:** resources that cannot read an actor claim see only the subject or only the agent. Record that as a gap for that resource.

### IDF-06 Definition changes are reviewed by risk

- **Requirement:** required outcome.
- **Objective:** a new definition version (model, instructions, tools, code) is recorded, and changes that add tools or reach new resources require the same acceptance as onboarding (OWN-03).
- **Location:** build and release pipeline, registry.
- **Test:** add a tool to an agent definition and deploy it.
- **Expected result:** deployment is held until acceptance is recorded, or runs of the new version are denied the new tool until it is.
- **Evidence:** definition version record and acceptance.
- **Limits:** prompt or configuration changes made outside the pipeline are found only by DSC-01.

## Agent execution

### EXE-01 Every run is identified

- **Requirement:** required outcome.
- **Objective:** each run has a unique run ID linked to the agent identity, the definition version, the workload that executes it, and the mandate it runs under (assigned, or a delegation grant).
- **Location:** orchestrator or framework; propagated to enforcement points.
- **Test:** start two runs of the same agent and compare what an enforcement point receives.
- **Expected result:** different run IDs; both trace to the same agent identity; each names its definition version and mandate.
- **Evidence:** run start records.
- **Limits:** a run ID supplied by the agent itself is only as trustworthy as the agent; enforcement points that need to rely on it should receive it from the orchestrator or in a signed token.

### EXE-02 Child runs are bounded by their parent

- **Requirement:** required outcome.
- **Objective:** a child run has exactly one parent run. Its effective authority never exceeds the parent's current effective authority (see [effective authority](agentic-iam-reference-architecture.md#effective-authority)).
- **Location:** orchestrator and decision point.
- **Test:** from a child run, attempt an action the parent may not take.
- **Expected result:** denied.
- **Evidence:** decision record naming the child run, its parent, and the reason.
- **Limits:** work transferred under a new mandate is not a child run (see [work that continues](agentic-iam-reference-architecture.md#work-that-continues-after-the-call)).

### EXE-03 Calls carry identity context

- **Requirement:** required outcome where the receiver makes an authorization decision.
- **Objective:** agent-to-agent and MCP calls carry enough context (agent identity, run ID, delegating principal) for the receiving side to decide, in a form it can verify.
- **Location:** calling framework, gateway, MCP server, A2A server.
- **Test:** call a receiving agent or MCP server and inspect what it can verify about the caller.
- **Expected result:** the receiver can verify the calling workload and read the agent identity and principal.
- **Evidence:** receiver's decision record with those fields.
- **Limits:** MCP over STDIO takes credentials from the environment, so the server sees no per-call identity unless one is added.

## Delegation

### DEL-01 Delegation grants are records

- **Requirement:** required outcome.
- **Objective:** every delegation is a grant record: who delegated, to which agent identity, for which task, with which constraints, until when, and from which parent grant if any. A grant missing a field that its action class requires is invalid and cannot be used. A change to a grant is a **grant amendment**: separately authorized, made by a principal within their own current authority, recorded as a new grant version with the authorizing principal, with prior versions and their evidence kept (see [approval, amendment, and new grants](agentic-iam-reference-architecture.md#approval-amendment-and-new-grants)).
- **Location:** grant store, authorization server.
- **Test:** start a delegated run and look up its grant; attempt to start a run under a grant with a required field missing; amend a grant and look up its history.
- **Expected result:** the complete grant exists and the run references it; the incomplete grant is refused; the amendment is a new version naming its authorizing principal, and the prior version is unchanged.
- **Evidence:** grant record and version history.
- **Limits:** none beyond the grant store's own integrity.

### DEL-02 Non-amplification at every hop

- **Requirement:** required outcome (non-amplification). Strict attenuation is an optional pattern.
- **Objective:** a grant or child run never receives authority its source does not currently hold. This is checked when the grant is issued and again on each action, against the current state of every ancestor in the lineage, because an ancestor can be narrowed, amended, or revoked later. Amending a parent grant upward does not widen existing child grants unless the delegation policy explicitly allows it and the child grant is itself amended.
- **Location:** authorization server or decision point issuing grants, and the decision point evaluating each action.
- **Test:** request a child grant with a higher limit, a resource outside the parent grant, or a later expiry; then narrow the parent and attempt an action the child grant still names; then amend the parent upward and attempt an action above the child's own limit.
- **Expected result:** the request is refused or issued narrowed, with the narrowing recorded; the action outside the narrowed parent is denied; the action above the child's own limit is denied.
- **Evidence:** grant issuance or refusal record; decision records naming the lineage relied on.
- **Limits:** a subset check on each request does not enforce aggregate limits; see DEL-03. A record of delegation history (for example nested actor claims) does not by itself show that each ancestor still holds the authority.

### DEL-03 Aggregate limits are reserved atomically

- **Requirement:** required outcome where a grant has an aggregate limit (budget, count, rate).
- **Objective:** concurrent use of a shared limit cannot exceed it, and retries do not consume it twice.
- **Location:** an authoritative ledger consulted by the decision point; optional pattern: reservation with idempotency keys.
- **Test:** under a $10,000 grant, submit two $6,000 requests at the same time; then retry one of them with the same idempotency key.
- **Expected result:** one reservation succeeds; the other is denied, or held pending without executing. An approval cannot release it: only an authorized grant amendment can raise the limit, after which the pending request is evaluated again. The retry returns the original result without a second reservation or a second payment.
- **Evidence:** ledger entries with reservation IDs, idempotency keys, and final state.
- **Limits:** the resource must honor the idempotency key, or the duplicate effect can still occur there.

### DEL-04 Revocation reaches queued and in-flight work

- **Requirement:** required outcome.
- **Objective:** when a grant is revoked or expires, no further action under it or any grant derived from it is allowed, including queued and asynchronous work.
- **Location:** decision point (checks grant status on every action), queue consumers.
- **Test:** revoke a parent grant while children are queued and one is mid-action.
- **Expected result:** queued children are denied at their first action; the in-flight child's next action is denied; the in-flight action's outcome is recorded.
- **Evidence:** revocation record; denials referencing it; outcome of the in-flight action.
- **Limits:** an action already accepted by a resource completes or fails on the resource's terms. Committed effects are not reversed.

## Runtime decisions

### RTG-01 Decide consequential actions before they run

- **Requirement:** required outcome.
- **Objective:** each consequential action is decided before it executes, against current policy, with the action's details and the run's context as inputs. The organization defines which actions are consequential. The run context the decision relies on (agent identity, run, mandate, task, delegating principal) is bound to the authenticated caller by a source the decision point trusts, so that a caller cannot change the context by asserting different values.
- **Location:** at least one enforcement point on the action's path that sees the details (see [enforcement coverage](enforcement-coverage.md)).
- **Optional patterns for trusted context:** run context held server-side and looked up by an identifier bound to the caller's credential; claims in a token issued by a trusted authorization service; an execution context signed by the orchestrator; authenticated metadata from the orchestration platform. Any mechanism that prevents the caller from substituting context meets the objective.
- **Test:** attempt a consequential action that policy denies; separately, present a valid credential with altered run or task identifiers.
- **Expected result:** the denied action does not reach the resource; the altered identifiers are refused or ignored in favor of the trusted context, and the mismatch is recorded.
- **Evidence:** decision record (EVD-01) and no matching resource operation; record of the context mismatch.
- **Limits:** only actions on mediated paths are decided. Unmediated paths are found by DSC-01 and EVD-03. Context asserted by the agent alone (for example in request headers it sets) is only as trustworthy as the agent.

### RTG-02 Fail closed for consequential actions

- **Requirement:** required outcome for consequential actions. Cached or fail-open behavior for low-risk reads is an optional pattern, recorded per action class.
- **Objective:** if the decision point cannot be reached, consequential actions do not run.
- **Location:** enforcement points.
- **Test:** make the decision point unreachable and attempt a consequential action.
- **Expected result:** denied, with the reason recorded.
- **Evidence:** denial record with an outage reason.
- **Limits:** availability is a design cost the owner accepts.

### RTG-03 Decisions record their inputs' versions

- **Requirement:** required outcome.
- **Objective:** every decision records the policy version, the definition version of the run, and the grant it relied on.
- **Location:** decision point.
- **Test:** change policy; replay an earlier decision record and check it names the old version.
- **Expected result:** the record shows the version in force at decision time.
- **Evidence:** decision records.
- **Limits:** none.

### RTG-04 Detect drift from the task

- **Requirement:** optional pattern.
- **Objective:** flag runs whose actions depart from their declared task or from the agent's usual pattern, and feed the signal to decision points or containment.
- **Location:** analytics over evidence; signals delivered to enforcement points.
- **Test:** replay a run that calls a tool outside its usual set.
- **Expected result:** a signal is raised within the organization's target time.
- **Evidence:** signal record linked to the run.
- **Limits:** detection is probabilistic. It supplements RTG-01; it does not replace it.

## Approval

### APR-01 Approval is bound to one action

- **Requirement:** required outcome where policy requires approval.
- **Objective:** an approval names one action and its exact details (for example a hash over the canonical parameters), is single-use, and expires.
- **Location:** approval service and the enforcement point that checks it.
- **Test:** obtain approval for a $4,000 payment to supplier A; then submit $4,500, or supplier B, or reuse the same approval for a second payment.
- **Expected result:** all three are denied.
- **Evidence:** approval record with the details hash; denials referencing it.
- **Limits:** the approver sees what the approval request shows. A misleading summary is an approval-design problem.

### APR-02 Approval cannot create authority

- **Requirement:** required outcome.
- **Objective:** approval satisfies an approval condition on an action the run is otherwise allowed to take. It cannot add an entitlement, expand delegated authority, increase a grant's budget, extend a grant's expiry, override an explicit denial, or widen the permitted resources. Those changes need a grant amendment or a new grant (DEL-01). The requesting principal and the agent cannot approve their own request.
- **Location:** decision point.
- **Test:** request approval for an action the agent has no entitlement for, and have it approved; separately, request approval for a payment larger than the grant's remaining budget, and have it approved.
- **Expected result:** both actions are still denied (or the second stays pending without executing).
- **Evidence:** decision records showing the missing entitlement and the exceeded budget.
- **Limits:** none.

## Containment

### CON-01 Stop a run

- **Requirement:** required outcome.
- **Objective:** an operator can stop one run and its descendants. Five outcomes are distinct, and an assessment states which are achieved: (1) subsequent actions are denied at enforcement points; (2) queued work does not start; (3) cancellation is requested where the protocol supports it; (4) execution is terminated where the enterprise controls the environment; (5) actions already accepted by a resource are recorded as in flight and settled by reconciliation (EVD-03). (1), (2), and (5) are required; (3) is required where supported; (4) is required where the run can otherwise act on unmediated paths. See [containment semantics](agentic-iam-reference-architecture.md#containment-semantics).
- **Location:** decision point (deny by run ID and lineage), queue consumers, execution environment, protocol cancellation.
- **Test:** stop a run with a queued child, an in-flight action, and an outstanding A2A task.
- **Expected result:** from the time enforcement takes effect, actions by the run and its descendants are denied; the queued child never starts; cancellation is sent and its result recorded; the in-flight action is recorded as in flight; the time between the stop decision and effective enforcement at each point is measured.
- **Evidence:** containment record (operator, reason, decision time); effective time per enforcement point; denials; cancellation results; in-flight records.
- **Limits:** MCP and A2A cancellation are cooperative. Work on unmediated paths continues until the workload is terminated or its credentials stop working. A policy denial of one action is not, by itself, evidence that a run was stopped.

### CON-02 Quarantine an agent

- **Requirement:** required outcome.
- **Objective:** an operator can block every run of an agent identity, current and future. Quarantine covers all existing runs and their queued work, new runs, credential issuance, delegated work under grants to the agent, every enforcement point that decides the agent's actions, and the agent's unmediated paths (through credential revocation, CON-03). Stopping one run is not quarantine.
- **Location:** decision point, registry status, credential issuance, grant store.
- **Test:** quarantine an agent with two active runs, one queued job, and one delegated run; start a third run; use one of its existing credentials directly at a resource.
- **Expected result:** from the time enforcement takes effect, all actions are denied; the queued job does not start; the third run cannot obtain credentials; the direct use is refused where the credential is checked online, and otherwise the exposure window is recorded.
- **Evidence:** containment record (operator, reason, decision time); effective time per enforcement point; denials; refusals; recorded exposure windows.
- **Limits:** a third-party agent outside the enterprise's control can only be cut off at the enterprise's boundary (DSC-03). Known propagation delays are recorded, not assumed away.

### CON-03 Revoke credentials and grants

- **Requirement:** required outcome.
- **Objective:** an operator can revoke the credentials and grants of a run or an agent, and the revocation is propagated to the enforcement points that check them.
- **Location:** token service (RFC 7009 where supported), credential broker, grant store; propagation optionally through security event sharing (SSF and CAEP).
- **Test:** revoke; then present the old credential at each resource.
- **Expected result:** refused wherever the credential is checked online or a revocation signal has arrived; otherwise refused after expiry. The window from the revocation decision to refusal is measured at each resource and recorded.
- **Evidence:** revocation record; refusal records.
- **Limits:** RFC 7009 §2.1 acknowledges a propagation delay between servers and sets no maximum; the actual delay is a property of the deployment and is measured, not assumed. Revocation does not stop work already accepted by a resource.

### CON-04 Restoration is a decision

- **Requirement:** required outcome.
- **Objective:** restoring a contained run or agent needs a recorded decision by the role the [RACI](ownership-raci.md) assigns, with a reason. Restoration lifts containment; it does not reinstate revoked credentials or grants, which are issued again through the normal process.
- **Location:** containment controls.
- **Test:** attempt to restore a quarantined agent as its custodian alone; then restore it with the assigned role's decision.
- **Expected result:** the first attempt is refused unless the custodian holds the restoration role; after the authorized restoration, revoked credentials still fail and new ones must be issued.
- **Evidence:** refused and accepted restoration records; credential issuance records.
- **Limits:** none.

### CON-05 Control plane changes are authorized and attributable

- **Requirement:** required outcome. Requiring a second person for changes that weaken containment or widen authority is an optional pattern.
- **Objective:** containment works only if the control plane that holds it cannot be changed by the wrong party. The control plane is the policy, grants, entitlements, registry status, containment state, and enforcement point configuration that decide what agents may do (see [control plane, data plane, trust boundaries](agentic-iam-reference-architecture.md#5-control-plane-data-plane-trust-boundaries)). Changes to it are made only by authenticated people or services holding the role the [RACI](ownership-raci.md) assigns for that change, through an interface that records each change. No agent identity, run credential, or delegation grant can change the control plane, including the agent's own policy, grants, or containment. Enforcement points accept policy and containment updates only from a control plane they can authenticate; they reject anything else and keep enforcing the state they hold. A change that lifts, narrows, or exempts an active containment is a restoration and follows CON-04.
- **Location:** policy administration, grant store, entitlement catalog, registry, containment controls, and the channel that delivers policy and containment state to enforcement points.
- **Test:** with an agent's own credentials, try to widen its policy, extend its grant, and lift its quarantine. As an administrator without the assigned role, try to change a policy that governs agents. Send an enforcement point a policy or containment update that does not come from the authenticated control plane.
- **Expected result:** all are refused, enforcement is unchanged, and each refusal is recorded. An authorized change is recorded with who made it, the role used, the reason, the versions before and after, and the time.
- **Evidence:** change records and refusal records, kept tamper-evident (EVD-02); the policy version each later decision relied on (RTG-03).
- **Limits:** a person who legitimately holds the role can still make a harmful change; a second approver and review of change records reduce that risk without removing it. Privileged access to the systems that host the control plane (databases, hosts, signing keys) is governed by the organization's privileged access controls, not by this control; tampering through that access is detected by EVD-02 and CON-06, not prevented here.

### CON-06 Enforced state is reported and reconciled

- **Requirement:** required outcome.
- **Objective:** the organization can show, for each enforcement point, which policy version and containment state the point is actually enforcing and since when. Each enforcement point reports this state, and the reports are compared with the control plane's intended state. This measures the time from a containment decision to effective enforcement at each point. A point that is unreachable or behind is recorded as not yet effective. A point whose enforced state differs from the intended state is alerted within the organization's set window.
- **Location:** enforcement points (report); containment controls and the evidence pipeline (compare and alert).
- **Test:** quarantine an agent while one enforcement point cannot reach the control plane, then restore the connection. Separately, change the state one enforcement point enforces without going through the control plane.
- **Expected result:** the containment record shows the decision time and each point's effective time; the cut-off point is shown as not yet effective until it reports the new state; the changed point is reported as diverging from the intended state and alerted within the window.
- **Evidence:** per-point state reports (policy version, containment state, time); the containment record with effective times; divergence alerts.
- **Limits:** a report is only as trustworthy as the point that makes it. A compromised point can report a state it does not enforce, so outcome reconciliation (EVD-03) and resource records (RES-02) remain the independent check. Points the organization does not operate, such as a third-party agent's own controls, are covered only at the enterprise boundary (DSC-03).

## Enterprise resources

### RES-01 Resources keep their own control

- **Requirement:** required outcome.
- **Objective:** each resource enforces its own access control on every request, independent of whether the agent cooperates with any other enforcement point.
- **Location:** resource server, database, SaaS tenant.
- **Test:** with the agent's credential, call the resource directly, bypassing upstream enforcement points, for an action outside the credential's scope.
- **Expected result:** refused by the resource.
- **Evidence:** resource refusal log.
- **Limits:** the resource enforces what the credential says. It cannot judge the task unless it receives task context (RFC 9396 §9 is one way).

### RES-02 Resources report outcomes

- **Requirement:** required outcome for consequential actions where the resource can provide it; otherwise a recorded gap.
- **Objective:** the resource's own record of the operation can be correlated to the decision that allowed it.
- **Location:** resource audit log, API response, event stream.
- **Test:** perform an allowed action and look for the resource record carrying the correlation ID or idempotency key.
- **Expected result:** found within the reconciliation window.
- **Evidence:** resource record joined to the decision record.
- **Limits:** many SaaS products expose no correlation field; record the gap (see [enforcement coverage](enforcement-coverage.md#saas-case-partial-coverage)).

## Evidence

### EVD-01 Decision records

- **Requirement:** required outcome.
- **Objective:** every decision, allowed or refused, produces a record with: decision ID, run ID, parent run ID, agent identity, delegating principal, grant ID, action ID, action class and target, decision and reason, policy version, definition version, approval ID if any, enforcement point, and time.
- **Location:** decision points and enforcement points.
- **Test:** make one allowed and one denied call; inspect both records.
- **Expected result:** all fields present in both.
- **Evidence:** the records.
- **Limits:** a record of an allow decision proves a decision, not a business result (EVD-03).

### EVD-02 Records are tamper-evident

- **Requirement:** required outcome. Signing, hash chaining, write-once storage, or forwarding to an independently administered store are optional patterns.
- **Objective:** alteration, deletion, or reordering of records can be detected by someone other than the party that wrote them.
- **Location:** evidence pipeline and store.
- **Test:** delete or edit one record in the middle of a sequence and run verification.
- **Expected result:** verification reports the gap or change.
- **Evidence:** verification output.
- **Limits:** integrity mechanisms can show that records were not altered and, within a signed sequence, that records are missing or out of order (RFC 5848 §8.5, §8.6). They cannot show that every relevant event was recorded in the first place, or that a recorded event is true: "Any party that controls a private key can sign anything it pleases" (RFC 5848 §8.1).

### EVD-03 Decisions reconcile with outcomes

- **Requirement:** required outcome.
- **Objective:** every consequential action reaches a final outcome state (completed, failed, or unknown), established from resource-side evidence correlated to the decision by a shared identifier, and both unmatched sides are detected: allowed actions with no resource outcome, and resource changes with no decision. An allow decision, or the agent's own report, never marks an action completed.
- **Location:** reconciliation job over decision records and resource records.
- **Test:** suppress one resource receipt; separately, make a change at the resource with the agent's credential but outside any enforcement point.
- **Expected result:** the first is marked unknown and alerted after the window; the second is reported as an unmediated change.
- **Evidence:** reconciliation report.
- **Limits:** only resources that keep records can be reconciled.

### EVD-04 Evidence excludes secrets and minimizes data

- **Requirement:** required outcome.
- **Objective:** evidence never contains credentials or secrets, and holds sensitive arguments only as references, hashes, or classified summaries, with retention and access set by data classification.
- **Location:** evidence pipeline.
- **Test:** run an action whose arguments include a credential and personal data; inspect the record.
- **Expected result:** the credential is absent; personal data is a hash or reference.
- **Evidence:** the record and the retention policy.
- **Limits:** hashes of low-entropy values can be guessed; use keyed hashes where that matters.

## Discovery and reconciliation

### DSC-01 Discover agents and tools from observation

- **Requirement:** required outcome.
- **Objective:** agents, MCP servers, tools, and the credentials they use are discovered from independent observations (identity logs, network traffic, SaaS admin consoles, code and configuration repositories, expense and procurement records), not only from self-registration.
- **Location:** discovery process feeding the registry.
- **Test:** deploy an unregistered agent that calls an internal API.
- **Expected result:** it appears as an observation within the discovery cycle.
- **Evidence:** observation record with source and time.
- **Limits:** agents that use only channels the enterprise cannot observe remain invisible; record the channels not covered.

### DSC-02 Reconcile observations with the registry

- **Requirement:** required outcome.
- **Objective:** each discrepancy (unregistered agent, unregistered tool, shared account, unknown owner, registered agent never observed) is verified and resolved by registration, restriction, a time-bound exception, or retirement, within a set period.
- **Location:** registry and IGA workflow.
- **Test:** seed one discrepancy of each kind.
- **Expected result:** each reaches a recorded resolution within the period.
- **Evidence:** discrepancy and resolution records.
- **Limits:** none beyond DSC-01's coverage.

### DSC-03 Record what cannot be inspected or stopped

- **Requirement:** required outcome.
- **Objective:** for each third-party or SaaS-embedded agent, record what the enterprise can see, what it can stop, the compensating controls at its own boundary, and who accepted the remaining risk.
- **Location:** registry, third-party risk process.
- **Test:** pick a SaaS-embedded agent; ask for its record.
- **Expected result:** the record states visibility, stop controls, compensating controls, and the risk owner.
- **Evidence:** the record.
- **Limits:** this control documents a gap; it does not close it.
