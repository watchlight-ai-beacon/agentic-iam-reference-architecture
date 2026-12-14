# Collaborator guide (write access)

For people invited with the **Write** role, usually because they are writing a larger change with the editor. Write access lets you push branches to this repository instead of working from a fork. It does not change how changes get in: every change still goes through a pull request, the same review, and the same comment periods as anyone else's.

Accept the invitation within 7 days of receiving it.

## How you work

1. **Agree on the change in an issue first**, unless it is a small correction.
2. **Make a branch** for one topic, named for what it does, for example `fix/standards-status-oauth`. In the browser: the branch menu at the top of the file list, then type a new name. GitHub's [Hello World exercise](https://docs.github.com/en/get-started/start-your-journey/hello-world) shows each step.
3. **Commit to your branch, never to `main`.** The default branch is protected: changes reach it only through a reviewed pull request.
4. **Run the consistency check** before you open the pull request: `python3 scripts/validate_architecture.py` from the repository root. It runs again on the pull request.
5. **Open the pull request** and fill in the whole template, including your affiliation disclosure and how you want to be credited.
6. **Do not merge**, even if GitHub offers you the button. The editor merges, after the comment period that applies and with a public reason. See [GOVERNANCE.md](../GOVERNANCE.md#kinds-of-change-and-the-review-each-needs).

## Rules that apply with extra force

- Keep each pull request to one topic. Smaller pull requests get reviewed sooner.
- Do not rewrite history on a branch someone else is reviewing; add commits instead, so their comments still point at the right lines.
- Do not change repository settings, workflow files in `.github/`, `CODEOWNERS`, or [GOVERNANCE.md](../GOVERNANCE.md) except in a pull request that says so in its title. Governance changes take a 14-day comment period.
- Everything in [CONTRIBUTING.md](../CONTRIBUTING.md#rules-for-content) applies: vendor neutral outside `implementations/`, primary sources with sections, honest maturity labels, nothing confidential.

## Reviewing others' work

Write access makes you a natural reviewer. Use the [reviewer guide](reviewer.md). Your approval is recorded but does not by itself let a pull request merge: the branch rules require a code owner's approval, as [GOVERNANCE.md](../GOVERNANCE.md#editorial-policy-and-repository-settings) describes.
