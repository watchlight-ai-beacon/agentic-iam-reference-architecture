# Governance

| | |
|---|---|
| Status | Working draft, version 0.2 (2026-12-10). Describes how the project works today and what is proposed. |
| Applies to | Everything in this repository |

## Current editorial authority

- **Editor:** Aldo Pietropaolo, founder of Watchlight AI.
- **Steward and funding:** Watchlight AI maintains this repository and pays for the editor's time. No other organization funds the work.
- **Merge authority:** the editor is the only code owner (see `.github/CODEOWNERS`). Every change to `main` needs a pull request and the editor's approval.
- **Independent oversight:** **none exists today.** Nobody outside Watchlight AI has authority to approve, block, or overturn a change. This document does not claim otherwise.

## Proposed independent review

Status: **proposed, not formed.**

- A review group of at least three practitioners from at least three organizations, with no more than one member from any vendor of agent governance, identity, or security products.
- Members disclose affiliations publicly.
- The group would review changes to the planes, the control catalog, and maturity labels, and decide appeals.
- Until it exists, the interim rules below apply, and they are not a substitute for it.

## Disclosure

- Every contributor discloses, in the pull request or issue, any relationship between them (or their employer) and an implementation the change affects.
- The editor discloses the same for every change the editor makes.
- Disclosure is required, not disqualifying.

## Recusal and affiliated changes

A change is **affiliated** when it affects how an implementation maintained by the editor's employer, or by the contributor's employer, is described, mapped, or labeled. Under the interim rules:

- Affiliated changes are labeled as such and stay open for public comment for at least 14 days before merging.
- The editor states in the pull request how the change meets the same rules as any other submission (see [implementations/README.md](implementations/README.md)).
- The editor does not approve an affiliated change to the editor's employer's entry that raises its maturity label or adds a claim with evidence type other than "Public, reproducible" unless an unaffiliated reviewer has commented in support. With no such comment, the change waits.
- Architecture changes (planes, controls, tests) that happen to favor one implementation's design are reviewed as architecture changes, and the pull request names the implementations that already work that way.

## Decisions and reasons

- Every accepted or declined pull request and issue gets a short public reason from the editor.
- Significant decisions (a plane change, a new or withdrawn control, a maturity change) are listed in the changelog with a link to the discussion.

## Dissent

- A contributor who disagrees with a decision may add a dissent comment to the pull request or issue. The editor links substantive dissents from the changelog entry for that change.
- Dissent is not removed or edited except for conduct reasons.

## Appeals

- Anyone may appeal a decision by opening an issue that links the decision and explains why it should change.
- Until the review group exists, the editor responds publicly within 30 days. This is not an independent appeal, and the response says so.
- Once the review group exists, it decides appeals; the editor does not vote on appeals of the editor's own decisions.

## Changes to this document

Changes to governance follow the same process as other changes, with at least 14 days of public comment.
