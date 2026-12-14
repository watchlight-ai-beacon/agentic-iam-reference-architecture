# Contributing

Thank you for helping shape the Enterprise Agentic IAM Reference Architecture. The most useful contributions come from people who run identity, security, and platform programs and can say where the architecture matches what they see, and where it does not.

## Ways to contribute

New to GitHub, or want step-by-step instructions for your role? See the [guides](guides/README.md).

| You have | Use | Effort |
|---|---|---|
| Experience from your organization, anonymized | "Field experience" issue template. Short answers are fine; the editor turns them into text and credits you as you choose | A few minutes |
| A correction (a wrong claim, an inconsistent term, a standard that moved) | "Correction" or "Standards status update" issue, or a small pull request | Small |
| A proposal (a missing responsibility, a control, a test, a change to the planes) | "Proposal" issue first, then a pull request | Medium |
| An implementation that meets some controls | "Implementation submission" issue, or a pull request adding a file to [implementations/](implementations/README.md) from [the template](implementations/TEMPLATE.md) | Medium |

## How a change is made

1. **Open an issue first** for anything beyond a small correction. Agreeing on the change before writing it saves everyone time.
2. **Send a pull request** for the change. Keep it to one topic.
3. The editor reviews every pull request and gives a public reason for accepting or declining it. See [GOVERNANCE.md](GOVERNANCE.md) for disclosure, recusal, dissent, and appeals.
4. Accepted changes go into the next version and are listed in the changelog.

## Credit

You are credited in the README and in the changelog, using the attribution you choose: your name, your name and organization, your GitHub username only, or anonymous. Your employer is never named without your say-so.

## Rules for content

- **Vendor neutral in the architecture.** The architecture, controls, scenarios, and tests describe responsibilities, outcomes, and functional patterns. Product names belong only in [implementations/](implementations/README.md). Standards, protocols, and cited publications are named.
- **Disclose affiliations.** Say if you or your employer builds or sells something the change affects.
- **Cite primary sources.** Cite the specification, standard, or official publication, with the section. A precise paraphrase is fine. Use exact wording only inside quotation marks, and when you quote, quote word for word.
- **Status from the publisher.** Use the status the publisher gives (see the [standards mapping](standards-mapping.md#how-to-read-the-status-column)), with the date you checked. Do not advance a check date without re-reading the source.
- **Say what is proven.** Label an element Proposed, Demonstrated, or Validated using the definitions in the [architecture](agentic-iam-reference-architecture.md#1-scope-and-status). Do not present a proposal as established practice.
- **Use the glossary.** Use terms with the meanings in [the glossary](agentic-iam-glossary.md). If a new term is needed, add it there first.
- **Use control IDs.** Refer to controls by their IDs in the [control catalog](control-catalog.md). Never reuse or renumber an ID.
- **Nothing confidential.** No customer names, internal system names, real credentials, personal data, or anything covered by an agreement with your employer, in examples or in submissions. Use synthetic data.

## Terms

The architecture is licensed under [CC BY 4.0](LICENSE). By contributing, you agree that your contribution is licensed under CC BY 4.0 as part of the architecture, and you confirm you have the right to contribute it (it is your own work, or you have permission, and it does not include anything your employer or anyone else has not cleared for publication).

## Conduct

Be direct, specific, and respectful. Critique the architecture, not the people discussing it.

## Checking consistency

Before opening a pull request, run the consistency check from the repository root:

```
python3 scripts/validate_architecture.py
```

It needs only Python 3.9 or later, with no packages to install. It reports **errors** (which fail the check: unknown or duplicate IDs, a control with no validation case, broken links or anchors, invalid classifications, missing implementation fields, mismatched versions, product names in the core documents) and **warnings** (worth a look, but not failures). The same check runs on every pull request.
