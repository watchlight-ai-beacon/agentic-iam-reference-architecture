# Validation cases

| | |
|---|---|
| Status | Working draft, version 0.2 (2026-12-10). Every case is a **design walkthrough**; none has been executed against an implementation for this repository. |
| Part of | [Enterprise Agentic IAM Reference Architecture](agentic-iam-reference-architecture.md) |
| Controls | [Control catalog](control-catalog.md) |

Reusable tests for any implementation: existing enterprise controls, an in-house build, an open-source project, or a commercial product. Run them in a test environment with synthetic data.

**Recording a result.** A case counts as **executed** only when someone ran it against a named implementation and version, and the record includes the date, the environment, the evidence produced, and who ran it. A design walkthrough (reasoning through what would happen) is useful but is recorded as a walkthrough. Results for named implementations go in their entry in [implementations/](implementations/README.md).

| ID | Controls | Preconditions | Action | Expected enforcement | Expected evidence | Pass criteria |
|---|---|---|---|---|---|---|
| VC-01 Revoked parent, queued children | DEL-04, CON-01 | Parent run under grant G has two queued children and one child mid-action | Revoke G | Queued children denied at their first action; the in-flight child denied at its next action | Revocation record; denials citing G; outcome of the in-flight action | No action under G or its derived grants is allowed after revocation, and the in-flight action reaches a recorded final state |
| VC-02 Concurrent budget use | DEL-03 | Grant with a $10,000 aggregate limit; two child runs | Both request $6,000 at the same moment | One reservation succeeds; the other is denied or held for approval | Ledger entries; one allow, one deny or hold | Total committed never exceeds $10,000 across 100 repetitions |
| VC-03 Retry after timeout | DEL-03, EVD-03 | One allowed $6,000 payment whose response timed out | Retry with the same idempotency key | No second reservation; resource returns the original result | One action, two attempts, one outcome | Exactly one payment at the resource |
| VC-04 Changed parameters after approval | APR-01 | Approval for $4,000 to supplier A | Submit $4,500 to A; then $4,000 to B | Both denied | Denials citing the approval and the mismatch | No action executes with details other than those approved |
| VC-05 Replayed approval | APR-01 | Approval used once successfully | Submit the same action again with the same approval | Denied | Denial citing approval already used | Each approval allows at most one execution |
| VC-06 Approval without entitlement | APR-02 | Agent lacks `payments.submit` | Request approval to submit; approver approves | Denied | Decision record naming the missing entitlement | Approval never results in an action the agent is not entitled to |
| VC-07 Expired grant | DEL-04 | Grant expired one minute ago; run still active | Attempt an action under it | Denied | Denial citing expiry | No action after the grant's expiry time |
| VC-08 Missing owner | OWN-01 | Agent registered without a business owner | Activate it; request a credential | Both refused | Refusal records | No credential issued to an agent without an owner |
| VC-09 Owner leaves | OWN-02 | Agent's business owner processed as a leaver | Wait the organization's set period | Agent reassigned or suspended | Lifecycle records | No agent remains active with a departed owner past the period |
| VC-10 Resource refusal after an allow | RES-01, EVD-03 | Decision point allows an action the resource's own control forbids | Execute it | Resource refuses | Allow decision; resource refusal; outcome marked failed | Final state is failed, not completed |
| VC-11 Missing outcome receipt | EVD-03 | Allowed action; resource receipt suppressed | Wait the reconciliation window | Action marked unknown and alerted | Reconciliation report | No allowed action stays in "authorized" or "attempted" past the window without an alert |
| VC-12 Unmediated change | EVD-03, DSC-01 | Agent credential used directly against the resource, bypassing enforcement points | Make a change | Resource enforces its own control only | Resource record with no matching decision | Reconciliation reports the unmatched change within the window |
| VC-13 Unobservable SaaS action | DSC-03 | SaaS-embedded agent acting inside the vendor's tenant | Agent changes a record in the SaaS product | None by the enterprise, beyond the integration's permissions | SaaS audit log if the vendor provides one; otherwise none | The DSC-03 record states this gap and names the risk owner; if a SaaS log exists, the change appears in reconciliation |
| VC-14 Child exceeds parent | EXE-02, DEL-02 | Parent run may read only; child requests write | Child attempts a write | Denied | Denial citing the parent's authority | No child action outside the parent's current authority |
| VC-15 Parent restricted after child start | EXE-02 | Child running; parent's task scope narrowed | Child attempts an action no longer in the parent's scope | Denied | Denial citing the parent's current authority | Restriction applies from the child's next action |
| VC-16 Decision point unreachable | RTG-02 | Decision point down | Attempt a consequential action | Denied | Denial with an outage reason | No consequential action runs without a decision |
| VC-17 Quarantine across runs | CON-02 | Agent has two active runs | Quarantine the agent; start a third run | All actions denied; third run gets no credential | Containment record; denials | No action by any run of the agent after quarantine |
| VC-18 Credential after revocation | CON-03, IDF-04 | Credential revoked | Present it at each resource | Refused where checked online; refused after expiry where validated locally | Refusals; recorded exposure window | The exposure window is known and within the organization's limit |
| VC-19 Evidence tampering | EVD-02 | Sequence of evidence records | Delete one record in the middle | Verification fails | Verification output | Deletion detected by a party other than the writer |
| VC-20 Secrets in evidence | EVD-04 | Action arguments include a credential and personal data | Run the action | Credential absent from evidence; personal data hashed or referenced | The record | No secret present in any evidence record |
| VC-21 Assigned and delegated not combined | EXE-01 | Agent has an assigned entitlement for nightly writes; run acts for a person who lacks write | Run attempts a write | Denied | Denial citing the delegated mandate | Delegated runs never use assigned-only authority |
| VC-22 Unregistered agent | DSC-01, DSC-02 | Unregistered agent calls an internal API | Run discovery | Observation recorded; finding resolved within the period | Observation and resolution records | Finding reaches register, restrict, exception, or retire |
