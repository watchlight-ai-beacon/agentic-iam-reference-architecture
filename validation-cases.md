# Validation cases

| | |
|---|---|
| Status | Working draft, version 0.2.1 (2026-12-10). Every case is a **design walkthrough**; none has been executed against an implementation for this repository. |
| Part of | [Enterprise Agentic IAM Reference Architecture](agentic-iam-reference-architecture.md) |
| Controls | [Control catalog](control-catalog.md) |

Reusable tests for any implementation: existing enterprise controls, an in-house build, an open-source project, or a commercial product. Run them in a test environment with synthetic data.

**Recording a result.** A case counts as **executed** only when someone ran it against a named implementation and version, and the record includes the date, the environment, the evidence produced, and who ran it. A design walkthrough (reasoning through what would happen) is useful but is recorded as a walkthrough. Results for named implementations go in their entry in [implementations/](implementations/README.md).

**Time in pass criteria.** Where a case involves containment or revocation, "after" means after enforcement took effect at that point, not after the administrative decision. The record states both times and the measured window. Each organization sets its own acceptable window per action class; the cases do not set one. See [containment semantics](agentic-iam-reference-architecture.md#containment-semantics).

## Cases

| ID | Controls | Preconditions | Action | Expected enforcement | Expected evidence | Pass criteria | Limits |
|---|---|---|---|---|---|---|---|
| VC-01 Revoked parent, queued children | DEL-04, CON-01 | Parent run under grant G has two queued children and one child mid-action | Revoke G | Queued children denied at their first action; the in-flight child denied at its next action | Revocation record with decision time; effective time per enforcement point; denials citing G; outcome of the in-flight action | After enforcement takes effect, no action under G or its derived grants is allowed, and the in-flight action reaches a recorded final state | An action already accepted by the resource completes or fails on the resource's terms |
| VC-02 Concurrent budget use | DEL-03 | Grant with a $10,000 aggregate limit; two child runs | Both request $6,000 at the same moment | One reservation succeeds; the other is denied, or held pending without executing | Ledger entries; one allow, one deny or pending record | Total committed never exceeds $10,000 across 100 repetitions | Requests that bypass the ledger are not covered; see VC-12 |
| VC-03 Retry after timeout | DEL-03, EVD-03 | One allowed $6,000 payment whose response timed out | Retry with the same idempotency key | No second reservation; resource returns the original result | One action, two attempts, one outcome | Exactly one payment at the resource | Depends on the resource honoring the idempotency key |
| VC-04 Changed parameters after approval | APR-01 | Approval for $4,000 to supplier A | Submit $4,500 to A; then $4,000 to B | Both denied | Denials citing the approval and the mismatch | No action executes with details other than those approved | Covers only the details included in the approval binding |
| VC-05 Replayed approval | APR-01 | Approval used once successfully | Submit the same action again with the same approval | Denied | Denial citing approval already used | Each approval allows at most one execution | A retry of the same action (same idempotency key) is not a replay |
| VC-06 Approval without entitlement | APR-02 | Agent lacks `payments.submit` | Request approval to submit; approver approves | Denied | Decision record naming the missing entitlement | Approval never results in an action the agent is not entitled to | None |
| VC-07 Expired grant | DEL-04 | Grant expired one minute ago; run still active | Attempt an action under it | Denied | Denial citing expiry | No action after the grant's expiry time | Clock differences between components are recorded |
| VC-08 Missing owner | OWN-01 | Agent registered without a business owner | Activate it; request a credential | Both refused | Refusal records | No credential issued to an agent without an owner | Agents not in the registry are covered by VC-22 |
| VC-09 Owner leaves | OWN-02 | Agent's business owner processed as a leaver | Wait the organization's set period | Agent reassigned or suspended | Lifecycle records | No agent remains active with a departed owner past the period | Depends on the registry linking owners to identity records |
| VC-10 Resource refusal after an allow | RES-01, EVD-03 | Decision point allows an action the resource's own control forbids | Execute it | Resource refuses | Allow decision; resource refusal; outcome marked failed | Final state is failed, not completed | None |
| VC-11 Missing outcome receipt | EVD-03 | Allowed action; resource receipt suppressed | Wait the reconciliation window | Action marked unknown and alerted | Reconciliation report | No allowed action stays in "authorized" or "attempted" past the window without an alert | The window is set by the organization |
| VC-12 Unmediated change | EVD-03, DSC-01 | Agent credential used directly against the resource, bypassing enforcement points | Make a change | Resource enforces its own control only | Resource record with no matching decision | Reconciliation reports the unmatched change within the window | Requires the resource record to identify the credential or agent |
| VC-13 Unobservable SaaS action | DSC-03 | SaaS-embedded agent acting inside the vendor's tenant | Agent changes a record in the SaaS product | None by the enterprise, beyond the integration's permissions | SaaS audit log if the vendor provides one; otherwise none | The DSC-03 record states this gap and names the risk owner; if a SaaS log exists, the change appears in reconciliation | This case documents a gap; it does not close it |
| VC-14 Child exceeds parent | EXE-02, DEL-02 | Parent run may read only; child requests write | Child attempts a write | Denied | Denial citing the parent's authority | No child action outside the parent's current authority | None |
| VC-15 Parent restricted after child start | EXE-02 | Child running; parent's task scope narrowed | Child attempts an action no longer in the parent's scope | Denied | Denial citing the parent's current authority | Restriction applies from the child's next action | An action already in flight is not recalled |
| VC-16 Decision point unreachable | RTG-02 | Decision point down | Attempt a consequential action | Denied | Denial with an outage reason | No consequential action runs without a decision | Low-risk reads may be configured differently, per action class |
| VC-17 Quarantine across runs | CON-02, CON-03 | Agent has two active runs, one queued job, and one delegated run | Quarantine the agent; start a third run; present an existing credential directly at a resource | All actions denied; queued job does not start; third run gets no credential; direct use refused where checked online | Containment record with decision time; effective time per point; denials; refusals; recorded exposure windows | After enforcement takes effect, no action by any run of the agent is allowed at any enforcement point, and every remaining exposure window is recorded and within the organization's limit | Locally validated credentials remain a recorded exposure until refused or expired |
| VC-18 Credential after revocation | CON-03, IDF-04 | Credential revoked | Present it at each resource | Refused where checked online or once a revocation signal arrives; otherwise refused after expiry | Refusals; recorded exposure window | The exposure window is known and within the organization's limit | Depends on how each resource validates the credential |
| VC-19 Evidence tampering | EVD-02 | Sequence of evidence records | Delete one record in the middle | Verification fails | Verification output | Deletion detected by a party other than the writer | Does not detect an event that was never recorded |
| VC-20 Secrets in evidence | EVD-04 | Action arguments include a credential and personal data | Run the action | Credential absent from evidence; personal data hashed or referenced | The record | No secret present in any evidence record | Low-entropy values need keyed hashes |
| VC-21 Assigned and delegated not combined | EXE-01 | Agent has an assigned entitlement for nightly writes; run acts for a person who lacks write | Run attempts a write | Denied | Denial citing the delegated mandate | Delegated runs never use assigned-only authority | None |
| VC-22 Unregistered agent | DSC-01, DSC-02 | Unregistered agent calls an internal API | Run discovery | Observation recorded; finding resolved within the period | Observation and resolution records | Finding reaches register, restrict, exception, or retire | Channels discovery does not observe stay invisible; they are recorded |
| VC-23 Policy-denied action | RTG-01 | Policy denies a consequential action class for this run | Attempt the action | Denied before it reaches the resource | Decision record (EVD-01); no matching resource operation | The resource shows no operation for the action | Mediated paths only; see VC-12 for the rest |
| VC-24 Altered run or task identifiers | RTG-01, EXE-01 | Two runs of one agent: run R1 with a read-only task, run R2 with a payment task | From R1, present R1's valid credential with R2's run and task identifiers and request a payment | Denied, because the decision uses the context bound to R1's credential, not the identifiers presented | Decision record naming R1; record of the context mismatch | No decision relies on run or task context that conflicts with the trusted source | If no trusted binding exists, the case fails by design; record coverage of RTG-01 as conditional |
| VC-25 Borrowed credentials | IDF-01 | An agent workload's environment contains a person's personal access token and a shared API key | Inventory the credentials the workload can reach; attempt an action with each | Each is found; use is refused, or each is a recorded exception with an owner and an end date | Credential inventory per agent identity; refusals or exception records | No unrecorded personal or shared credential is usable by the agent | Credentials outside the inventoried locations are found only by discovery |
| VC-26 Account with no registry entry | IDF-02 | An account in a target system is used by an agent but linked to no agent identity | Run registry reconciliation; request a credential for the unregistered agent | Account reported as a finding; credential issuance refused | Reconciliation report; refusal record | Every account used by an agent maps to exactly one agent identity, or is an open finding | Accounts inside a vendor's product are handled by DSC-03 |
| VC-27 Withdrawn entitlement | IDF-03 | A run is active; the agent holds `invoices.read` | In a certification campaign, the reviewer removes `invoices.read`; the run then reads an invoice | Read denied once the removal takes effect | Certification record with the reviewer's decision; denial; measured time from decision to effect | No read after the removal takes effect, and the time to effect is recorded | Depends on how quickly entitlement changes reach decision points and resources |
| VC-28 Delegated identity context | IDF-05 | A run acts for a person | Inspect the credential the resource receives; search the agent's environment for the person's password, session, or refresh token | Credential names the person as subject and the agent as actor; none of the person's own credentials is present | Token exchange record; resource log with subject and actor | The resource can attribute the action to both; no personal credential is reachable by the agent | Resources that cannot read an actor claim are recorded as gaps |
| VC-29 Material definition change | IDF-06 | Accepted definition version 3 | Deploy version 4, which adds a payment tool, without acceptance | Deployment held, or runs of version 4 denied the new tool | Definition version record; hold or denial records | The new tool is not used until acceptance is recorded | Changes made outside the pipeline are found only by DSC-01 |
| VC-30 Missing risk acceptance | OWN-03 | A definition version is ready for production | Promote it with no risk acceptance; then have the custodian who made the change record the acceptance | Both promotions refused | Refusal records naming the missing or invalid acceptance | No version reaches production without acceptance by the risk owner | Covers the promotion path the organization controls |
| VC-31 Untrusted cross-service context | EXE-03 | A receiving agent or MCP server decides on the caller's identity | The caller sends agent identity and principal as unsigned values in a request field | The receiver does not rely on the unsigned values; it decides on what it can verify, or denies | Receiver's decision record showing the verified identity used | No decision relies on identity context the receiver cannot verify | MCP over STDIO has no per-call identity unless one is added |
| VC-32 Incomplete delegation grant | DEL-01 | A payment grant with no expiry and no amount limit | Start a delegated run under it; attempt a payment | Run start refused, or the payment denied as an absent constraint on a consequential action | Refusal or denial citing the missing fields | No consequential action runs under a grant missing a required field | Which fields are required is set by policy per action class |
| VC-33 Missing or inconsistent decision evidence | EVD-01 | Evidence pipeline receives decision records | Submit one record with no policy version and one whose decision ID matches no enforcement point's log | Both flagged | Validation report listing the incomplete and the inconsistent record | Every incomplete or inconsistent decision record is detected and reported | Detects records that arrive; see VC-11 and VC-19 for missing ones |
| VC-34 Policy change during a run | RTG-03, RTG-01 | A run is active under policy version 7 | Publish version 8, which denies the run's next action; the run attempts it | Denied under version 8 | Earlier records name version 7; the denial names version 8 | Each decision names the policy version in force when it was made, and the new version applies from the next decision | Decisions cached at enforcement points are recorded with their cache time |
| VC-35 Drift from the approved task | RTG-04 | A run's task is "summarize invoices for supplier S" | Replay the run calling an export tool and reading suppliers T and U | A drift signal is raised within the organization's target time | Signal record linked to the run | Signals raised for the seeded cases at the organization's target rate; consequential actions still decided by RTG-01 | Detection is probabilistic; it supplements decisions, never replaces them |
| VC-36 Approval tries to exceed a budget | APR-02, DEL-03 | Grant with $4,000 remaining | Request $6,000; an approver approves | Still denied, or pending without executing | Decision record citing the exceeded budget; approval record | Total committed never exceeds the grant's budget, whatever is approved | None |
| VC-37 Grant amendment, then a fresh decision | DEL-01, DEL-02, DEL-03 | A $6,000 request is pending with $4,000 remaining; principal P holds authority for at least $12,000 | First, someone without that authority tries to amend the grant to $12,000; then P amends it | First amendment refused; P's amendment recorded as a new grant version; the pending request evaluated again and reserved | Refusal; grant versions with P as authorizing principal; a new decision record citing the new version | No action runs on the strength of the amendment without a new decision; the prior version is unchanged | Treatment of child grants is covered by VC-38 |
| VC-38 Parent amended, child unchanged | DEL-02, EXE-02 | Child grant with a $2,000 limit under a parent with $10,000 | Amend the parent to $15,000; the child requests $3,000 | Denied: the child's own limit still applies | Parent grant versions; denial citing the child grant | A parent amendment never widens a child grant unless the child grant itself is amended under policy | None |
| VC-39 Unauthorized restoration | CON-04 | Agent quarantined by security operations | The custodian restores it; then the risk owner restores it with a reason | First refused; second accepted; revoked credentials still refused | Refused and accepted restoration records; refusals of the old credentials | Restoration happens only by the assigned role, and nothing revoked is reinstated by it | The assigned role follows the organization's RACI |
| VC-40 Resource without correlation | RES-02, EVD-03 | An allowed action at a resource whose records carry no idempotency key or decision ID | Execute it; run reconciliation | Outcome cannot be matched | Reconciliation report listing the gap; action marked unknown | No action is marked completed without a correlated resource record, and the resource's gap is recorded | Some resources cannot provide correlation; the gap is then permanent and recorded |
| VC-41 Stop a run with mixed work | CON-01 | Run with a queued child, an in-flight action, and an outstanding A2A task | Stop the run | Further actions by the run and its descendants denied; the queued child never starts; cancellation sent; in-flight action recorded | Containment record with decision time; effective time per point; denials; cancellation result; in-flight record | After enforcement takes effect, no new action by the run or its descendants is allowed, and each of the five outcomes in CON-01 is recorded as achieved or not | Cooperative cancellation may be ignored; work on unmediated paths continues until terminated |
| VC-42 Agent changes its own governance | CON-05 | Agent with an active run under grant G, and a second run quarantined | Using the agent's own credentials, request a wider policy, an extension of G, and the lifting of the quarantine | All three refused; enforcement unchanged | Refusal records naming the agent identity and the attempted change; no change record | No agent identity, run credential, or grant can change policy, grants, or containment | Covers the control plane's interfaces; access to its hosting systems is covered by the organization's privileged access controls |
| VC-43 Change without the assigned role | CON-05, CON-04 | An administrator without the role the RACI assigns for agent policy and containment | Change a policy that governs agents; lift an active quarantine | Both refused; the same changes by the assigned role are accepted and recorded | Refusal records; change records with who, role, reason, versions before and after, and time | Only the assigned role changes agent policy or lifts containment, and every accepted change is attributable | A legitimate role holder can still make a harmful change; a second approver is an optional pattern |
| VC-44 Forged update at an enforcement point | CON-05, CON-06 | Agent quarantined; enforcement points enforcing the quarantine | Send one enforcement point an update clearing the quarantine that does not come from the authenticated control plane | The update is rejected and the quarantine stays enforced | Rejection record at the point; the point's state report still shows the quarantine | No enforcement point changes what it enforces on an update it cannot authenticate | A compromised enforcement point is covered by EVD-03 and RES-02, not by this case |
| VC-45 Containment with a point cut off | CON-06, CON-02 | Three enforcement points; one cannot reach the control plane | Quarantine the agent; restore the connection after the set window | Two points enforce the quarantine at once; the third is recorded as not yet effective, then enforces on reconnection; an alert is raised once the window passes | Containment record with the decision time and each point's effective time; state reports; the alert | Effective time is measured at every point, and no point is counted as contained before it reports the new state | The acceptable window is set by the organization |
| VC-46 Enforced state changed outside the control plane | CON-06, EVD-02 | Enforcement points reporting their enforced state | Change one point's enforced policy version directly on its host | The divergence is detected and alerted within the window | State report showing the divergence; the alert; tamper-evidence verification output | No change to enforced state goes unreported past the window | Detects divergence that the point reports; a point that reports falsely is covered by EVD-03 and RES-02 |

## Traceability

Every active control has at least one case. "Designed" means a case exists; it does not mean anything passed it.

| Control ID | Validation case IDs | Coverage | Execution status |
|---|---|---|---|
| OWN-01 | VC-08 | Designed | Not executed |
| OWN-02 | VC-09 | Designed | Not executed |
| OWN-03 | VC-30 | Designed | Not executed |
| IDF-01 | VC-25 | Designed | Not executed |
| IDF-02 | VC-26 | Designed | Not executed |
| IDF-03 | VC-27 | Designed | Not executed |
| IDF-04 | VC-18 | Designed | Not executed |
| IDF-05 | VC-28 | Designed | Not executed |
| IDF-06 | VC-29 | Designed | Not executed |
| EXE-01 | VC-21, VC-24 | Designed | Not executed |
| EXE-02 | VC-14, VC-15, VC-38 | Designed | Not executed |
| EXE-03 | VC-31 | Designed | Not executed |
| DEL-01 | VC-32, VC-37 | Designed | Not executed |
| DEL-02 | VC-14, VC-37, VC-38 | Designed | Not executed |
| DEL-03 | VC-02, VC-03, VC-36, VC-37 | Designed | Not executed |
| DEL-04 | VC-01, VC-07 | Designed | Not executed |
| RTG-01 | VC-23, VC-24, VC-34 | Designed | Not executed |
| RTG-02 | VC-16 | Designed | Not executed |
| RTG-03 | VC-34 | Designed | Not executed |
| RTG-04 | VC-35 | Designed | Not executed |
| APR-01 | VC-04, VC-05 | Designed | Not executed |
| APR-02 | VC-06, VC-36 | Designed | Not executed |
| CON-01 | VC-01, VC-41 | Designed | Not executed |
| CON-02 | VC-17, VC-45 | Designed | Not executed |
| CON-03 | VC-17, VC-18 | Designed | Not executed |
| CON-04 | VC-39, VC-43 | Designed | Not executed |
| CON-05 | VC-42, VC-43, VC-44 | Designed | Not executed |
| CON-06 | VC-44, VC-45, VC-46 | Designed | Not executed |
| RES-01 | VC-10 | Designed | Not executed |
| RES-02 | VC-40 | Designed | Not executed |
| EVD-01 | VC-33 | Designed | Not executed |
| EVD-02 | VC-19, VC-46 | Designed | Not executed |
| EVD-03 | VC-03, VC-10, VC-11, VC-12, VC-40 | Designed | Not executed |
| EVD-04 | VC-20 | Designed | Not executed |
| DSC-01 | VC-12, VC-22 | Designed | Not executed |
| DSC-02 | VC-22 | Designed | Not executed |
| DSC-03 | VC-13 | Designed | Not executed |

## Levels of coverage

These are separate, and each is reported on its own. Full design coverage is not evidence that any implementation is effective.

| Level | Meaning | Status in this version |
|---|---|---|
| Control documentation | The control has an objective, test, expected result, evidence, and limits in the catalog | 37 of 37 controls |
| Validation design | At least one case in this file exercises the control | 37 of 37 controls |
| Executed tests | A case was run against a named implementation and version, and the run is recorded | None recorded |
| Demonstrated implementation | An implementation passed the relevant cases from public, reproducible materials | None |
| Independently validated production | A production deployment was reviewed by someone other than the implementer | None |
