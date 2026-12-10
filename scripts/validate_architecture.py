#!/usr/bin/env python3
"""Consistency checks for the Enterprise Agentic IAM Reference Architecture.

Run from anywhere:

    python3 scripts/validate_architecture.py

Standard library only (Python 3.9+). Exit status 1 if any ERROR is found; WARNINGs never fail the run.

Checks:
  - duplicate control IDs and validation case IDs
  - references to unknown control IDs or validation case IDs
  - active controls with no validation case; traceability table agrees with the cases
  - validation cases with empty pass criteria or limits
  - broken relative Markdown links and in-repo anchors
  - coverage, evidence, maturity, and review-status values in implementation entries
  - required fields in implementation entries
  - version metadata in each document's status line agrees with the architecture document
  - product names in the core architecture documents (outside allowed contexts)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "control-catalog.md"
CASES = ROOT / "validation-cases.md"
ARCH = ROOT / "agentic-iam-reference-architecture.md"
IMPL_DIR = ROOT / "implementations"

CONTROL_RE = re.compile(r"\b(?:OWN|IDF|EXE|DEL|RTG|APR|CON|RES|EVD|DSC)-\d{2}\b")
CASE_RE = re.compile(r"\bVC-\d{2}\b")
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")

COVERAGE = {"Supported by design", "Partially supported", "Conditional", "Unsupported", "Not applicable", "Not assessed"}
EVIDENCE = {"Public documentation", "Public, reproducible evidence", "Maintainer assertion", "Private evidence", "No evidence available"}
MATURITY = {"Proposed", "Demonstrated", "Validated", "n/a"}
REVIEW = {"Unreviewed", "Maintainer-reviewed", "Independently reviewed", "Verification pending", "Stale"}
NO_MATURITY_COVERAGE = {"Unsupported", "Not applicable", "Not assessed"}
REQUIRED_FIELDS = ["Name", "Category", "Maintained by", "Version or revision", "License or availability", "Public materials",
                   "Submitted by", "Submitted on", "Affiliation disclosure", "Review status", "Verified on", "Reviewer",
                   "Reviewer affiliation", "Independent of the implementation?", "What the reviewer checked"]

# Core documents: vendor neutral. Product names are allowed only in the contexts below (attribution, stewardship,
# license and trademark notices, the web edition URL, links to implementations/).
CORE = ["agentic-iam-reference-architecture.md", "agentic-iam-glossary.md", "control-catalog.md", "enforcement-coverage.md",
        "ownership-raci.md", "scenarios.md", "validation-cases.md", "implementation-pattern-existing-iam.md",
        "standards-mapping.md"]
PRODUCT_RE = re.compile(r"\b(Beacon|Developer Edition|Watchlight)\b")
PRODUCT_ALLOWED = re.compile(r"Editor|editor|Maintained by|maintains|employ|steward|trademark|Watchlight AI and contributors|"
                             r"watchlight\.ai/resources|GOVERNANCE\.md|implementations/|published by Watchlight AI")

errors: list[str] = []
warnings: list[str] = []


def rel(p: Path) -> str:
    return str(p.relative_to(ROOT))


def md_files() -> list[Path]:
    return sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts)


def strip_code(text: str) -> str:
    """Blank out fenced code blocks and inline code, keeping line numbers."""
    text = re.sub(r"```.*?```", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", text)


def slug(heading: str) -> str:
    """GitHub's heading anchor: lowercase, drop punctuation except hyphens and underscores, spaces to hyphens."""
    h = re.sub(r"[*_`]|\[([^\]]*)\]\([^)]*\)", lambda m: m.group(1) or "", heading.strip())
    h = h.lower()
    h = re.sub(r"[^\w\- ]", "", h)
    return h.replace(" ", "-")


def anchors(path: Path) -> set[str]:
    found: set[str] = set()
    seen: dict[str, int] = {}
    for line in strip_code(path.read_text(encoding="utf-8")).splitlines():
        m = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
        if not m:
            continue
        a = slug(m.group(1))
        if a in seen:
            seen[a] += 1
            a = f"{a}-{seen[a]}"
        else:
            seen[a] = 0
        found.add(a)
    return found


def table_rows(text: str, header_start: str) -> list[list[str]]:
    """Rows of the first table whose header line starts with header_start."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith(header_start):
            rows = []
            for row in lines[i + 2:]:
                if not row.startswith("|"):
                    break
                rows.append([c.strip() for c in row.strip().strip("|").split("|")])
            return rows
    return []


def all_tables(text: str, header_start: str) -> list[list[list[str]]]:
    lines = text.splitlines()
    out = []
    for i, line in enumerate(lines):
        if line.startswith(header_start):
            rows = []
            for row in lines[i + 2:]:
                if not row.startswith("|"):
                    break
                rows.append([c.strip() for c in row.strip().strip("|").split("|")])
            out.append(rows)
    return out


# --- controls and cases ---------------------------------------------------------------------------------------------

catalog_text = CATALOG.read_text(encoding="utf-8")
headings = re.findall(r"^### ((?:OWN|IDF|EXE|DEL|RTG|APR|CON|RES|EVD|DSC)-\d{2})\b(.*)$", catalog_text, re.M)
controls = [cid for cid, _ in headings]
withdrawn = {cid for cid, rest in headings if "withdrawn" in rest.lower()}
for cid in sorted({c for c in controls if controls.count(c) > 1}):
    errors.append(f"control-catalog.md: duplicate control ID {cid}")
known_controls = set(controls)
active_controls = known_controls - withdrawn

cases_text = CASES.read_text(encoding="utf-8")
case_rows = [r for r in table_rows(cases_text, "| ID | Controls |") if r and CASE_RE.match(r[0])]
case_ids = [CASE_RE.match(r[0]).group(0) for r in case_rows]
for cid in sorted({c for c in case_ids if case_ids.count(c) > 1}):
    errors.append(f"validation-cases.md: duplicate validation case ID {cid}")
known_cases = set(case_ids)

case_controls: dict[str, set[str]] = {}
for r in case_rows:
    vc = CASE_RE.match(r[0]).group(0)
    if len(r) < 8:
        errors.append(f"validation-cases.md: {vc} has {len(r)} columns, expected 8")
        continue
    case_controls[vc] = set(CONTROL_RE.findall(r[1]))
    if not case_controls[vc]:
        errors.append(f"validation-cases.md: {vc} names no control")
    if not r[6]:
        errors.append(f"validation-cases.md: {vc} has no pass criteria")
    if not r[7]:
        errors.append(f"validation-cases.md: {vc} has no limits (write 'None' if there are none)")

covered = set().union(*case_controls.values()) if case_controls else set()
for cid in sorted(active_controls - covered):
    errors.append(f"validation-cases.md: active control {cid} has no validation case")

trace = table_rows(cases_text, "| Control ID |")
if not trace:
    errors.append("validation-cases.md: traceability table not found")
else:
    traced = {}
    for r in trace:
        if not r or not CONTROL_RE.fullmatch(r[0]):
            continue
        traced[r[0]] = set(CASE_RE.findall(r[1]))
    for cid in sorted(active_controls - set(traced)):
        errors.append(f"validation-cases.md: {cid} missing from the traceability table")
    for cid, vcs in traced.items():
        actual = {vc for vc, cs in case_controls.items() if cid in cs}
        if vcs != actual:
            errors.append(f"validation-cases.md: traceability for {cid} lists {sorted(vcs)}, cases name {sorted(actual)}")

# --- references and links across all Markdown --------------------------------------------------------------------------

anchor_cache: dict[Path, set[str]] = {}
for path in md_files():
    raw = path.read_text(encoding="utf-8")
    text = strip_code(raw)
    for n, line in enumerate(text.splitlines(), 1):
        for cid in CONTROL_RE.findall(line):
            if cid not in known_controls:
                errors.append(f"{rel(path)}:{n}: unknown control {cid}")
        for vc in CASE_RE.findall(line):
            if vc not in known_cases:
                errors.append(f"{rel(path)}:{n}: unknown validation case {vc}")
        for target in LINK_RE.findall(line):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                continue  # external URL or mailto
            file_part, _, frag = target.partition("#")
            dest = path if not file_part else (path.parent / file_part).resolve()
            if file_part and not dest.exists():
                errors.append(f"{rel(path)}:{n}: broken link {target}")
                continue
            if frag and dest.suffix == ".md":
                if dest not in anchor_cache:
                    anchor_cache[dest] = anchors(dest)
                if frag not in anchor_cache[dest]:
                    errors.append(f"{rel(path)}:{n}: missing anchor #{frag} in {rel(dest)}")

# --- version metadata ----------------------------------------------------------------------------------------------------

STATUS_VERSION = re.compile(r"\|\s*Status\s*\|[^\n]*?[Vv]ersion (\d+\.\d+(?:\.\d+)?)")
m = STATUS_VERSION.search(ARCH.read_text(encoding="utf-8"))
if not m:
    errors.append("agentic-iam-reference-architecture.md: no version in the status line")
else:
    version = m.group(1)
    for path in md_files():
        if path == ARCH:
            continue
        mm = STATUS_VERSION.search(path.read_text(encoding="utf-8"))
        if mm and mm.group(1) != version:
            errors.append(f"{rel(path)}: status line says version {mm.group(1)}, the architecture says {version}")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if f"version {version}" not in readme:
        errors.append(f"README.md: does not mention version {version}")

# --- implementation entries ----------------------------------------------------------------------------------------------

for path in sorted(IMPL_DIR.glob("*.md")):
    if path.name in ("README.md", "TEMPLATE.md"):
        continue
    text = path.read_text(encoding="utf-8")
    fields: dict[str, list[str]] = {}
    for line in text.splitlines():
        mm = re.match(r"^\|\s*([^|]+?)\s*\|\s*(.*?)\s*\|$", line)
        if mm and mm.group(1) not in ("", "---"):
            fields.setdefault(mm.group(1), []).append(mm.group(2))
    sections = max(1, len(fields.get("Name", [])))
    for f in REQUIRED_FIELDS:
        got = [v for v in fields.get(f, []) if v]
        if len(got) < sections:
            errors.append(f"{rel(path)}: field '{f}' missing or empty ({len(got)} of {sections} implementations)")
    for status in fields.get("Review status", []):
        if status not in REVIEW:
            errors.append(f"{rel(path)}: invalid review status '{status}'")
    for v in fields.get("Verified on", []):
        if not (re.match(r"^\d{4}-\d{2}-\d{2}\b", v) or v.startswith("Not verified")):
            errors.append(f"{rel(path)}: 'Verified on' must be a date or 'Not verified', got '{v}'")
    tables = all_tables(text, "| Control | Coverage |")
    if not tables:
        errors.append(f"{rel(path)}: no claims table with the template's columns")
    for rows in tables:
        for r in rows:
            if len(r) != 7:
                errors.append(f"{rel(path)}: claims row has {len(r)} columns, expected 7: {r[:1]}")
                continue
            control, coverage, _how, evidence, _ev, _limits, maturity = r
            if not CONTROL_RE.search(control):
                errors.append(f"{rel(path)}: claim row names no control: '{control}'")
            if coverage not in COVERAGE:
                errors.append(f"{rel(path)}: {control}: invalid coverage '{coverage}'")
            if evidence not in EVIDENCE:
                errors.append(f"{rel(path)}: {control}: invalid evidence classification '{evidence}'")
            if maturity not in MATURITY:
                errors.append(f"{rel(path)}: {control}: invalid maturity '{maturity}'")
            if coverage in NO_MATURITY_COVERAGE and maturity != "n/a":
                errors.append(f"{rel(path)}: {control}: coverage '{coverage}' carries no maturity (use n/a)")
            if maturity in ("Demonstrated", "Validated") and evidence != "Public, reproducible evidence":
                errors.append(f"{rel(path)}: {control}: {maturity} requires public, reproducible evidence")
            if evidence in ("Maintainer assertion", "No evidence available") and coverage not in ("Not assessed", "Unsupported"):
                warnings.append(f"{rel(path)}: {control}: coverage '{coverage}' rests on '{evidence}'")

# --- vendor neutrality of the core documents -----------------------------------------------------------------------------

for name in CORE:
    path = ROOT / name
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        hits = set(PRODUCT_RE.findall(line))
        if not hits or PRODUCT_ALLOWED.search(line):
            continue
        products = sorted(hits & {"Beacon", "Developer Edition"})
        if products:
            errors.append(f"{name}:{n}: product name {', '.join(products)} in a core document")
        else:
            warnings.append(f"{name}:{n}: 'Watchlight' outside an attribution or stewardship context")

# --- report -----------------------------------------------------------------------------------------------------------------

for e in errors:
    print(f"ERROR   {e}")
for w in warnings:
    print(f"WARNING {w}")
print(f"\n{len(active_controls)} active controls, {len(known_cases)} validation cases, "
      f"{len(active_controls & covered)} controls with at least one case. {len(errors)} errors, {len(warnings)} warnings.")
sys.exit(1 if errors else 0)
