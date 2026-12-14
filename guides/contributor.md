# Contributor guide

For anyone who wants to share experience, correct something, propose a change, or submit an implementation. You need a GitHub account and nothing else. The rules for content are in [CONTRIBUTING.md](../CONTRIBUTING.md); this guide is the step-by-step version.

## Pick the smallest thing that works

| You have | Do this | Time |
|---|---|---|
| Something you have seen in your organization | Open a **Field experience** issue. Short, anonymized answers are fine; the editor writes them up and credits you as you choose. | A few minutes |
| A mistake: a wrong claim, a broken link, a standard whose status changed | Open a **Correction** or **Standards status update** issue, or edit the file directly (see below) | Small |
| An idea for a new control, test, term, or a change to the planes | Open a **Proposal** issue first. Write the change once people agree on it. | Medium |
| An implementation that meets some controls | Open an **Implementation submission** issue, or add a file to [implementations/](../implementations/README.md) from [the template](../implementations/TEMPLATE.md) | Medium |

## Open an issue

1. Go to the **Issues** tab and press **New issue**.
2. Choose the template that fits. Each one asks only what the editor needs.
3. Say whether you or your employer has any relationship to an implementation the issue affects. Disclosure is required, not disqualifying.
4. Say how you want to be credited: your name, your name and organization, your GitHub username only, or anonymous.

GitHub's help: [creating an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-an-issue).

## Change a file yourself, in the browser

1. Open the file on GitHub and press the pencil icon (**Edit this file**).
2. GitHub makes your own copy (a fork) automatically. Make the change.
3. Press **Commit changes**, then **Propose changes**, then **Create pull request**.
4. Fill in the pull request template: what changes and why, the related issue, your disclosure, and how you want to be credited. Tick only the checklist items that are true.

GitHub's help: [editing files](https://docs.github.com/en/repositories/working-with-files/managing-files/editing-files).

## After you send it

- The consistency check runs on your pull request automatically. If it fails, the details link shows which line and why. To run it yourself first: `python3 scripts/validate_architecture.py` (Python 3.9 or later, nothing to install).
- The editor reviews every pull request and gives a public reason for accepting or declining it.
- Some changes have a public comment period before they can be merged: 7 days for substantive changes, 14 days for architectural, affiliated, and governance changes. See [GOVERNANCE.md](../GOVERNANCE.md#kinds-of-change-and-the-review-each-needs). A pull request staying open for that time is normal, not a sign of a problem.
- If you are asked for changes, edit the same pull request; do not open a new one. GitHub's help: [incorporating feedback](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/incorporating-feedback-in-your-pull-request).
- If you disagree with a decision, you may add a dissent comment, or open an issue with the `appeal` label.

## The rules that most often come up

- No product names outside [implementations/](../implementations/README.md).
- Cite the primary source with its section. Quote only word for word, inside quotation marks.
- Use the glossary's terms and the catalog's control IDs.
- Nothing confidential: no customer names, internal system names, real credentials, or personal data. Use made-up examples.
