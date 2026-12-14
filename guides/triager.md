# Triager guide

For people invited with the **Triage** role. Triagers keep incoming issues and pull requests sorted, so the editor and reviewers can find what needs them. You can label, assign, and close or reopen issues and pull requests. You cannot push changes or merge.

Accept the invitation within 7 days of receiving it. Then press **Watch** on the repository and choose **All activity**, so you see new issues and pull requests as they arrive.

## What triage means here

Triage sorts and prepares; it does not decide. Under [GOVERNANCE.md](../GOVERNANCE.md), the editor gives the public reason for accepting or declining every issue and pull request. So:

- **Do** label, ask for missing information, link related items, and point people to the right template or guide.
- **Do** close spam, and close an exact duplicate with a link to the original.
- **Do not** close an issue or pull request because you disagree with it, and do not decline anything on the editor's behalf. Leave a comment with your view instead.
- **Do not** edit or hide anyone's objection or dissent. These are removed only for conduct reasons, by the editor.

## Labels

| Label | Use it for |
|---|---|
| `correction` | Something in the architecture, glossary, or standards mapping is wrong or unclear |
| `standards` | A referenced standard or draft changed status |
| `proposal` | A new control, test, term, enforcement point, or plane change |
| `rfc` | The editor is asking practitioners for comment |
| `implementation` | A submission describing how an implementation meets controls |
| `field-experience` | Anonymized practitioner experience |
| `affiliated` | Anything that affects how an implementation tied to the editor's employer, or the contributor's employer, is described. **Always add this when it applies**: it starts the 14-day comment period and the recusal rules. If you are unsure, add it and say why in a comment. |
| `appeal` | An appeal of an editorial decision |
| `duplicate`, `question`, `good first issue`, `help wanted` | The usual GitHub meanings |

GitHub's help: [managing labels](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/managing-labels).

## A weekly pass

1. Open issues and pull requests with no label: add labels.
2. Check each new pull request has the template filled in, especially the **affiliation disclosure**. If it is missing, ask for it.
3. Check the consistency check result. If it failed, point the author to the line in the check output.
4. Link issues and pull requests that are about the same thing.
5. For pull requests in a comment period, note the earliest merge date in a comment if nobody has, using the periods in [GOVERNANCE.md](../GOVERNANCE.md#kinds-of-change-and-the-review-each-needs).
6. If something has waited more than two weeks for a reply from the editor, mention it in a comment.

## Disclosure applies to you too

If you or your employer is tied to an implementation an item affects, say so in your first comment on it. Triage is not a reason to stop doing it.
