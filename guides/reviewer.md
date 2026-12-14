# Reviewer guide

For anyone who reads a proposed change and says, in public, whether it is right. You need a GitHub account and nothing else. Reviews from practitioners who run identity, security, and platform programs are the most useful thing this project can get.

## What a review is for here

Until the independent review group in [GOVERNANCE.md](../GOVERNANCE.md#proposed-independent-review) exists, public comment is the review. Your comments are part of the record: the editor answers material objections publicly before merging, and links substantive dissent from the changelog.

Two situations need a reviewer who is **unaffiliated**, meaning neither you nor your employer builds, sells, or is otherwise tied to the implementation the change describes:

- A change to the entry of an implementation tied to the editor's employer that raises a maturity label, raises a coverage classification, or adds a claim backed by anything other than public, reproducible evidence. It waits until an unaffiliated reviewer comments in support. See [affiliated changes and recusal](../GOVERNANCE.md#affiliated-changes-and-recusal).
- A move to **Demonstrated** for such an implementation, which needs an unaffiliated reviewer to confirm the run record in public. See [who may approve a maturity increase](../GOVERNANCE.md#who-may-approve-a-maturity-increase).

## How to review a pull request

1. Open the pull request and read its description: what changes, why, the related issue, and the disclosure.
2. Open the **Files changed** tab to see exactly what is added (green) and removed (red).
3. Press the **+** beside a line to comment on it. Use **Start a review** to collect several comments and send them together.
4. When you are done, press **Review changes** (or **Submit review**) and choose:
   - **Comment** for questions or general remarks,
   - **Approve** if you support the change as written,
   - **Request changes** if something must change before it should be merged.
5. Write a short summary in the review box. Say what you checked.

GitHub's help: [reviewing proposed changes](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/reviewing-proposed-changes-in-a-pull-request) and [commenting on a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/commenting-on-a-pull-request).

An approval from someone without code-owner rights does not by itself let a pull request merge, but it is recorded and it counts under the governance rules.

## What to check

- **Is it true?** Follow each citation to the primary source and check the section says what the text claims. Check that quotations are word for word.
- **Is it proven to the level claimed?** Proposed, Demonstrated, and Validated have [fixed meanings](../agentic-iam-reference-architecture.md#1-scope-and-status). For a run record, check that the run used the stated validation cases, that the evidence is reproducible from public materials if it says so, and that limits and failed attempts are reported.
- **Is it neutral?** No product names or marketing language outside [implementations/](../implementations/README.md). Implementation entries follow [the same rules for everyone](../implementations/README.md).
- **Is it consistent?** Terms match the [glossary](../agentic-iam-glossary.md); controls are named by ID; nothing contradicts another document.
- **Would it work where you are?** This is where practitioners add the most. Say if a control would not hold in your environment, and why.

## Disclose, and say where you stand

Start your review with one line of disclosure: "No affiliation with any implementation this affects", or what the relationship is. If you are reviewing as an unaffiliated reviewer and support the change, say so plainly, for example: "Unaffiliated. I checked the run record against VC-41 and support this change." If you support only part of it, say which part.

## Good manners

Critique the text, not the person. Be specific: "This section of the specification says X, the text says Y" is more useful than "this seems wrong". You do not have to review a whole pull request; one careful comment on the part you know is welcome.
