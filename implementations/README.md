# Implementations

| | |
|---|---|
| Status | Working draft, version 0.2 (unreleased) |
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
2. **Claims map to control IDs.** Each claim names the control it meets, fully or partly, and says which.
3. **Limits are required.** Each claim states what it does not cover.
4. **Evidence is typed.** Each claim names one evidence type:
   - **Public, reproducible:** anyone can reproduce it from public materials (code, tests, documentation, a runnable example). Give the link and the version or commit.
   - **Maintainer assertion:** stated by the people who build it; public materials may describe it, but it cannot be reproduced from them.
   - **Private evidence:** evidence exists but is not available to reviewers. Recorded as such; reviewers do not treat it as checked.
5. **Maturity follows the architecture's definitions.** A claim is **Demonstrated** only when the relevant [validation cases](../validation-cases.md) were executed from public materials and the run is recorded, by the submitter or a reviewer. Otherwise it is **Proposed**. Nothing is **Validated** without review of a production deployment by someone other than the implementer.
6. **Reviewer and affiliation are stated.** Who reviewed the entry, their affiliation, and the date. An entry reviewed only by people affiliated with the implementation says so.
7. **Dated.** Every entry has a verification date. Entries not re-verified for 12 months are marked stale.
8. **No ranking.** Entries are listed alphabetically within each category. No featured entries, scores, badges, logos, or comparisons between entries. Nobody pays to be listed or to be reviewed.
9. **No marketing.** Plain functional statements only.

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

None yet.

### Commercial products

- [Watchlight AI](watchlight-ai.md): Watchlight Developer Edition and Watchlight AI Beacon. Submitted by the editor's employer; see the disclosure in the entry.
