# Implementation entry template

Copy this file to `implementations/<short-name>.md` and fill every field. Write "not stated" rather than leaving a field out. Remove these instructions. The rules are in [README.md](README.md); they are the same for every entry.

## Implementation

| | |
|---|---|
| Name | |
| Category | Existing enterprise control / Native framework feature / In-house system / Open-source project / Commercial product |
| Maintained by | Organization or project |
| Version or revision | Version, release, or commit the claims apply to |
| License or availability | How someone can obtain it |
| Public materials | Links to code, documentation, or examples |
| Submitted by | Name or handle, and affiliation |
| Submitted on | YYYY-MM-DD |
| Affiliation disclosure | Relationship between the submitter and the implementation, and between the submitter and the repository's maintainers |

## Scope and deployment assumptions

What the implementation covers, where it runs, and what it assumes about the environment (for example: one trust domain; the agent runs in a supported framework; traffic is routed through a gateway).

## Claims

One row per control. Use the control IDs from the [control catalog](../control-catalog.md).

| Control | Coverage | How | Evidence classification | Evidence | Limits | Maturity |
|---|---|---|---|---|---|---|
| e.g. RTG-01 | Supported by design / Partially supported / Conditional / Unsupported / Not applicable / Not assessed | One or two sentences, functional. For a maintainer's statement not assessed by the reviewer, start with "Maintainer states:" | Public documentation / Public, reproducible evidence / Maintainer assertion / Private evidence / No evidence available | Link and version, or "not available to reviewers" | What it does not cover | Proposed / Demonstrated / Validated / n/a |

## Validation runs

Validation cases executed, if any. Leave empty if none.

| Case | Date | Version | Environment | Result | Run by (affiliation) | Record |
|---|---|---|---|---|---|---|

## Review

| | |
|---|---|
| Review status | Unreviewed / Maintainer-reviewed / Independently reviewed / Verification pending / Stale |
| Verified on | YYYY-MM-DD, or "Not verified" |
| Reviewer | Name or handle, or "None" |
| Reviewer affiliation | |
| Independent of the implementation? | Yes / No |
| What the reviewer checked | For example: read the public documentation at commit X; ran validation cases Y; did not inspect private code |
