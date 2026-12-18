# Implementations

| | |
|---|---|
| Status | Working draft, version 0.2.1 (2026-12-10) |
| Part of | [Enterprise Agentic IAM Reference Architecture](../agentic-iam-reference-architecture.md) |
| Optional | The architecture is complete without this directory. Nothing here is required, recommended, or endorsed by the architecture. |

This directory records how specific implementations meet controls in the [control catalog](../control-catalog.md). It welcomes, on identical terms:

- existing enterprise controls (how an IdP, IGA, PAM, or API gateway feature you already run meets a control),
- native agent framework features,
- in-house systems (described without confidential details),
- open-source projects,
- commercial products.

## Rules for every entry

1. **One template.** Every entry uses [TEMPLATE.md](TEMPLATE.md). No other format.
2. **Claims map to control IDs.** Each claim names one control and states its coverage, using the classifications below.
3. **Limits are required.** Each claim states what it does not cover. Unfavorable findings are not removed; they are corrected only with evidence.
4. **Evidence is classified.** Each claim names one evidence classification (below) and links or describes the evidence.
5. **Maturity follows the architecture's definitions.** A claim is **Demonstrated** only when the relevant [validation cases](../validation-cases.md) were executed from public, reproducible materials and the run is recorded, by the submitter or a reviewer. Otherwise it is **Proposed**. Nothing is **Validated** without review of a production deployment by someone independent of the implementer. Claims with coverage Unsupported, Not applicable, or Not assessed carry no maturity (n/a).
6. **Review is stated, and dated separately from submission.** Each entry records when it was submitted, its review status, the verification date (or "Not verified"), the reviewer and their affiliation, and exactly what the reviewer checked. Reading documentation is recorded as reading documentation, never as running a test. A verification date is never estimated or carried over.
7. **Stale after 12 months.** An entry whose last verification is more than 12 months old, or whose version is no longer current, is marked Stale.
8. **No ranking.** Entries are listed alphabetically within each category. No featured entries, scores, badges, logos, or comparisons between entries. Nobody pays to be listed or to be reviewed.
9. **No marketing.** Plain functional statements only.

### Coverage

Supported by design, Partially supported, Conditional, Unsupported, Not applicable, or Not assessed, as defined in the [control catalog](../control-catalog.md#assessing-a-design-or-an-implementation-against-a-control). A claim the reviewer has not assessed is **Not assessed**, even when the maintainer states it is supported; the maintainer's statement goes in the "How" column and its evidence classification says it is an assertion.

### Evidence

| Classification | Meaning | Counts as |
|---|---|---|
| **Public documentation** | A public description of the capability, without enough to reproduce the behavior independently | A description, not proof of execution |
| **Public, reproducible evidence** | Public materials with enough instructions, versions, configuration, expected results, and artifacts for an independent party to reproduce the claim | Reproducible; Demonstrated once a recorded run exists |
| **Maintainer assertion** | Claimed by the maintainer without evidence others can check | An assertion, not validation |
| **Private evidence** | Evidence exists but is not public | Not checked, unless a named reviewer inspected it and says what they saw |
| **No evidence available** | Nothing currently supports the claim | Nothing |

Source code that is not public is not evidence either way. A commercial implementation can provide reviewable evidence, such as recorded validation runs or an independent reviewer's report, without publishing its source.

### Review status

Unreviewed, Maintainer-reviewed, Independently reviewed, Verification pending, or Stale, as defined in the [control catalog](../control-catalog.md#assessing-a-design-or-an-implementation-against-a-control). These describe who checked the claims; they are independent of coverage, evidence, and maturity.

### Containment claims

A policy that denies an action is evidence of action denial only. It is not evidence that a run was stopped, an agent quarantined, or a delegation subtree contained. A claim for CON-01 or CON-02 states which outcomes in [containment semantics](../agentic-iam-reference-architecture.md#containment-semantics) it achieves.

The same rules apply to entries submitted by the editor's own employer. See [GOVERNANCE.md](../GOVERNANCE.md) for disclosure and recusal.

## How to submit

Open an issue with the "Implementation submission" template, or a pull request adding one file to this directory based on [TEMPLATE.md](TEMPLATE.md). Entries are reviewed against the rules above and nothing else.

## Entries

### Existing enterprise controls

None yet.

### Native framework features

None yet.

### In-house systems

None yet.

### Open-source projects

- [mcp-authscan](mcp-authscan.md): MCP authorization-boundary assessment with signed, recomputable reports, and mcp-siu deterministic forensics. Submitted by the maintainer.

### Commercial products

- [Watchlight AI](watchlight-ai.md): Watchlight Developer Edition and Watchlight AI Beacon. Submitted by the editor's employer; see the disclosure in the entry.
