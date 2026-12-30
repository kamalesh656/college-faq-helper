from pathlib import Path

REQ_PATH = Path(__file__).parent / "docs" / "requirements.md"
EXPECTED_IDS = ["R1", "R2", "R3", "R4", "R5", "R6"]

text = REQ_PATH.read_text(encoding="utf-8")
lines = text.splitlines()

# Check every table line has the same number of "|" characters
table_lines = [line.strip() for line in lines if line.strip().startswith("|")]
assert len(table_lines) >= 3, "docs/requirements.md is missing a complete markdown table."
pipe_counts = {line.count("|") for line in table_lines}
assert len(pipe_counts) == 1, f"Inconsistent '|' counts in docs/requirements.md: {pipe_counts}"

# Check data rows: IDs R1..R6 appear exactly once and Pass test column is non-empty
data_rows = [
    [cell.strip() for cell in line.strip("|").split("|")]
    for line in table_lines[2:]
]
ids = [row[0] for row in data_rows]
for req_id in EXPECTED_IDS:
    assert ids.count(req_id) == 1, f"Expected '{req_id}' to appear exactly once, found {ids.count(req_id)}."
for row in data_rows:
    assert len(row) == 3, f"Expected 3 columns in row: {row}"
    assert row[2], f"Pass test column is empty for {row[0]}."

# Check exactly three user story lines starting with "- As a"
story_lines = [line for line in lines if line.strip().startswith("- As a")]
assert len(story_lines) == 3, f"Expected 3 lines starting with '- As a', found {len(story_lines)}."

print("Requirements format OK.")
