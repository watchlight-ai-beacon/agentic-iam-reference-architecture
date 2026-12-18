# Implementation entry: mcp-authscan

## Implementation

| | |
|---|---|
| Name | mcp-authscan (with mcp-siu, its deterministic forensics companion) |
| Category | Open-source project |
| Maintained by | Leroy H. Mason |
| Version or revision | mcp-authscan 1.1.61; mcp-siu 0.22.2 |
| License or availability | MIT; installable from PyPI and GitHub |
| Public materials | https://github.com/LHMisme420/mcp-authscan · https://github.com/LHMisme420/mcp-siu · https://mcpauth-scan.com/verify |
| Submitted by | Leroy H. Mason, maintainer |
| Submitted on | 2026-12-18 |
| Affiliation disclosure | Submitter is the maintainer of the implementation. No relationship with the repository's maintainers. |

## Scope and deployment assumptions

mcp-authscan is an assessment tool, not a runtime enforcement point. It probes a live MCP server's authorization boundary from outside — discovery metadata, OAuth issuer binding, client registration, token handling, and per-tool authorization responses — and produces a signed, recomputable report of what the boundary actually did. mcp-siu analyzes the resulting records (and gateway logs) with fixed deterministic rules: same input, same verdict; intent is reported as UNDETERMINED rather than inferred.

Assumptions: the operator has written permission to test the named endpoint; probing is unauthenticated by default, with credential-bearing checks only where the owner supplies a test credential. It does not sit in the action path, decide actions, or stop runs.

## Claims

| Control | Coverage | How | Evidence classification | Evidence | Limits | Maturity |
|---|---|---|---|---|---|---|
| EVD-02 | Supported by design | Maintainer states: reports are Ed25519-signed over a canonical envelope and can be recomputed and verified independently at mcpauth-scan.com/verify, so alteration of a report after issuance is detectable by someone other than the party that produced it. | Public, reproducible evidence | Public verifier and signed sample reports at https://mcpauth-scan.com/verify; source at the version above | Covers assessment reports, not runtime decision records. A signature proves the report was not altered after signing; it cannot prove the underlying events were complete or true. | Proposed |
| EVD-03 | Partially supported | Maintainer states: mcp-siu reconciles authorized scope against exercised actions in gateway/report records with deterministic rules, flagging exercised actions with no authorization basis and authorized scope never exercised. | Public documentation | https://github.com/LHMisme420/mcp-siu | Reconciliation is over records supplied to it; it does not observe resources directly and cannot detect changes made outside the records it is given. | Proposed |
| DSC-01 | Partially supported | Maintainer states: discovers MCP servers, their published tools, and authorization posture from independent observation of live endpoints rather than self-registration; the maintainer measured auth and discovery posture across 16,047 public MCP endpoints. | Public, reproducible evidence | Scanner source and methodology at https://github.com/LHMisme420/mcp-authscan | Covers MCP servers reachable by the scanner. Agents using channels the operator cannot observe remain invisible; it does not discover agents inside SaaS products. | Proposed |
| EVD-01 | Partially supported | Maintainer states: each probe produces a record of the request class, target, response, and verdict, bound into the signed report. | Public documentation | Report schema and samples in the repository | Records describe assessment probes, not production agent decisions; fields such as delegating principal and grant ID do not apply. | Proposed |
| EVD-04 | Partially supported | Maintainer states: mcp-siu hashes IP addresses with a salt and stores no raw IPs; reports exclude credentials by design. | Public documentation | https://github.com/LHMisme420/mcp-siu | Minimization applies to the tool's own records; retention of reports is the operator's responsibility. | Proposed |
| RTG-01 | Not applicable | The tool measures an authorization boundary; it does not decide consequential actions before they run and is not on the action path. | No evidence available | Not applicable | Runtime decisioning must come from an enforcement point; this tool can test whether that boundary holds. | n/a |
| CON-01 | Not applicable | The tool cannot stop a run or quarantine an agent. | No evidence available | Not applicable | Containment must come from the platform or gateway. | n/a |

## Validation runs

None yet. The maintainer is willing to run the relevant validation cases (EVD-02, EVD-03, DSC-01) from public materials and record the runs.

| Case | Date | Version | Environment | Result | Run by (affiliation) | Record |
|---|---|---|---|---|---|---|

## Review

| | |
|---|---|
| Review status | Unreviewed |
| Verified on | Not verified |
| Reviewer | None |
| Reviewer affiliation | not stated |
| Independent of the implementation? | No |
| What the reviewer checked | Nothing yet; submitted for review |
