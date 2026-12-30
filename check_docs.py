from pathlib import Path

DOCS_DIR = Path(__file__).parent / "docs"
TEAM_PATH = DOCS_DIR / "team.md"
AI_USE_PATH = DOCS_DIR / "ai-use.md"
INTENT_PATH = DOCS_DIR / "intent.md"
UNITS_PATH = DOCS_DIR / "units.md"

EXPECTED_ROLES = [
    "Product owner",
    "Developer",
    "Reviewer",
    "Tester",
    "Operator",
]
PLACEHOLDERS = (
    "(name)",
    "(date)",
    "(tool)",
    "(what i asked)",
    "(what i checked)",
    "(what i changed)",
)


def parse_table_rows(text, filename):
    """Return data rows (excluding header and separator) and verify pipe counts."""
    table_lines = [line.strip() for line in text.splitlines() if line.strip().startswith("|")]
    assert len(table_lines) >= 3, f"{filename} is missing a complete markdown table."

    pipe_counts = {line.count("|") for line in table_lines}
    assert len(pipe_counts) == 1, f"{filename} has inconsistent '|' counts: {pipe_counts}"

    # Skip header row (index 0) and separator row (index 1)
    data_lines = table_lines[2:]
    return [[cell.strip() for cell in line.strip("|").split("|")] for line in data_lines]


# Check docs/team.md
team_text = TEAM_PATH.read_text(encoding="utf-8")
team_rows = parse_table_rows(team_text, "docs/team.md")
assert len(team_rows) == 5, f"Expected 5 role rows in docs/team.md, found {len(team_rows)}."
roles = [row[0] for row in team_rows]
assert roles == EXPECTED_ROLES, f"Roles mismatch in docs/team.md: {roles}"
for role, name, _desc in team_rows:
    assert name and name.lower() != "(name)", f"Missing Name for role '{role}' in docs/team.md."

# Check docs/ai-use.md
ai_text = AI_USE_PATH.read_text(encoding="utf-8")
ai_rows = parse_table_rows(ai_text, "docs/ai-use.md")
assert len(ai_rows) >= 1, "docs/ai-use.md must have at least one data row."
for row in ai_rows:
    for cell in row:
        assert cell, "docs/ai-use.md contains an empty cell."
        assert cell.lower() not in PLACEHOLDERS, f"Placeholder still present in docs/ai-use.md: {cell}"

# Check docs/intent.md if it exists
if INTENT_PATH.exists():
    intent_text = INTENT_PATH.read_text(encoding="utf-8")
    for heading in (
        "# Intent",
        "## Problem",
        "## Users",
        "## What we want",
        "## Success",
        "## Not in this version",
        "## Limits",
    ):
        assert heading in intent_text, f"Missing heading '{heading}' in docs/intent.md."
    assert any(
        line.strip().startswith("Approved by") for line in intent_text.splitlines()
    ), "Missing 'Approved by' line in docs/intent.md."

# Check docs/units.md if it exists
if UNITS_PATH.exists():
    units_text = UNITS_PATH.read_text(encoding="utf-8")
    units_rows = parse_table_rows(units_text, "docs/units.md")
    unit_ids = [row[0] for row in units_rows]
    assert unit_ids == ["U1", "U2", "U3", "U4"], (
        f"Expected units U1, U2, U3, U4 in order in docs/units.md, found {unit_ids}."
    )
    all_reqs_text = " ".join(row[2] for row in units_rows)
    for req_id in ("R1", "R2", "R3", "R4", "R5", "R6"):
        assert req_id in all_reqs_text.replace(",", " ").split(), (
            f"Requirement '{req_id}' is missing from docs/units.md."
        )
    for row in units_rows:
        assert row[4], f"Empty 'Done when' cell for {row[0]} in docs/units.md."
    assert any(
        line.strip().startswith("Order matters") for line in units_text.splitlines()
    ), "Missing 'Order matters' line in docs/units.md."
    assert any(
        line.strip().startswith("Approved by") for line in units_text.splitlines()
    ), "Missing 'Approved by' line in docs/units.md."

print("Documents OK.")
