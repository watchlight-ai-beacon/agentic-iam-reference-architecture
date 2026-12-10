# Governance

| | |
|---|---|
| Status | Working draft, version 0.2.1, unreleased (prepared 2026-12-10; the last released version is 0.2 of 2026-12-10). Describes how the project works today and what is proposed. |
| Applies to | Everything in this repository |

## Current editorial authority

- **Editor:** Aldo Pietropaolo, founder of Watchlight AI. The editor decides what is merged and released.
- **Steward and funding:** Watchlight AI maintains this repository and pays for the editor's time. No other organization funds the work.
- **Independent oversight:** **none exists today.** Nobody outside Watchlight AI has authority to approve, block, or overturn a change. This document does not claim otherwise.

## Editorial policy and repository settings

These are different things. The policy is what the editor commits to; the settings are what GitHub enforces.

**Repository settings, as checked on 2026-12-10.** A ruleset on the default branch requires a pull request, one approving review from a code owner, and resolved review threads, and blocks force pushes and branch deletion. `.github/CODEOWNERS` names one code owner, the editor's organization account. Organization administrators, which include the editor's account, can bypass the ruleset. GitHub does not let the author of a pull request approve it, so a pull request the editor authors can only be merged through that bypass. These settings can change; this paragraph is updated when they do, with the date checked.

**What follows from that.** Until a second, independent reviewer has code-owner rights, the review requirement is editorial policy kept by the editor, not something GitHub enforces against the editor. Every bypass merge is therefore explained in a public comment on the pull request.

## Kinds of change and the review each needs

| Change | Examples | Public comment before merge | Who may merge |
|---|---|---|---|
| **Editorial** | Typos, broken links, formatting, a check date updated after re-reading the source | None | Editor, with a one-line reason |
| **Substantive** | A correction to a claim or a standard's status; a new or changed validation case; new text explaining a control | At least 7 days | Editor, after the period, with a public reason |
| **Architectural** | A plane change; a new, changed, or withdrawn control; a change to a maturity, coverage, or evidence definition | At least 14 days | Editor, after the period, with a public reason; listed in the changelog with a link to the discussion |
| **Affiliated** | Anything affecting how an implementation maintained by the editor's employer, or by the contributor's employer, is described, mapped, or labeled | At least 14 days | See below |
| **Governance** | Changes to this document | At least 14 days | Editor, after the period |

**Editor-authored changes** follow the same table. Because no independent reviewer exists, the comment period is the review: the pull request is labeled, linked from an open issue or discussion, and left open for the full period before the editor merges it by bypass with a public reason.

**Waivers.** The editor may shorten the period only for editorial and substantive changes, and must say why in the pull request. Affiliated, architectural, and governance changes are not waived.

**Record of exceptions.**

- Version 0.2 (pull request #7) was merged the same day, without the 14-day period for affiliated changes. The reasons are recorded on the pull request.
- Version 0.2.1 (pull request #13) was merged the same day by administrator bypass, without the 14-day period its affiliated, architectural, and governance changes call for. It introduced the waiver rule above, which applies from the next change. The reasons are recorded on the pull request. Comment on every part of it remains open through issues, and any change that comments lead to ships in a later version.

## Proposed independent review

Status: **proposed, not formed.**

- A review group of at least three practitioners from at least three organizations, with no more than one member from any vendor of agent governance, identity, or security products.
- Members disclose affiliations publicly.
- The group would review architectural changes and maturity changes, and decide appeals.
- Once formed, at least one member would receive code-owner rights, so that review is enforced by the repository and not only by policy.
- Until it exists, the interim rules in this document apply, and they are not a substitute for it.

## Disclosure

- Every contributor discloses, in the pull request or issue, any relationship between them (or their employer) and an implementation the change affects.
- The editor discloses the same for every change the editor makes.
- Disclosure is required, not disqualifying.

## Affiliated changes and recusal

Under the interim rules:

- Affiliated changes are labeled `affiliated` and stay open for public comment for at least 14 days before merging.
- The pull request states how the change meets the same rules as any other submission (see [implementations/README.md](implementations/README.md)).
- The editor does not merge an affiliated change to the editor's employer's entry that raises a maturity label, raises a coverage classification, or adds a claim whose evidence is anything other than public, reproducible evidence, unless an unaffiliated reviewer has commented in support. With no such comment, the change waits.
- Changes that only lower a claim, add a limitation, or correct the entry to the shared rules still take the 14-day period.
- Architecture changes that happen to favor one implementation's design are reviewed as architectural changes, and the pull request names the implementations that already work that way.

## Who may approve a maturity increase

| Increase | Requires |
|---|---|
| To **Demonstrated** | A recorded run of the relevant validation cases from public, reproducible materials, linked in the entry. Anyone may run the cases. For an implementation affiliated with the editor's employer, an unaffiliated reviewer must also confirm the run record in public. |
| To **Validated** | Review of a production deployment by a reviewer independent of the implementer, who states what was reviewed. For an implementation affiliated with the editor's employer, the editor cannot approve this at all until the review group exists. |

## Decisions and reasons

- Every accepted or declined pull request and issue gets a short public reason from the editor.
- Significant decisions (a plane change, a new or withdrawn control, a maturity change) are listed in the changelog with a link to the discussion.

## Objections and dissent

- A **material objection** is a written objection, on the pull request or issue, that a change is wrong, unsupported, or unfair to an implementation. The editor answers each one publicly before merging, and the changelog entry links it.
- A contributor who disagrees with a decision may add a dissent comment. The editor links substantive dissents from the changelog entry for that change.
- Dissent and objections are not removed or edited except for conduct reasons.

## Appeals

- Anyone may appeal a decision by opening an issue with the `appeal` label that links the decision and explains why it should change.
- Until the review group exists, the editor responds publicly within 30 days. This is not an independent appeal, and the response says so.
- Once the review group exists, it decides appeals; the editor does not vote on appeals of the editor's own decisions.
