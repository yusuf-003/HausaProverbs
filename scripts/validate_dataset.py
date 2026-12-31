"""Basic integrity checks for the raw HausaProverbs JSONL file."""
import json
import sys
from pathlib import Path

path = Path(sys.argv[1] if len(sys.argv) > 1 else "data/raw/proverbs.jsonl")
required = {
    "proverb_id", "proverb", "alphabet_section", "source_title", "source_type",
    "source_page", "source_sequence", "section_entry_number", "collection_method",
    "validation_status", "duplicate_status", "notes",
}
records = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
errors = []
ids = [r.get("proverb_id") for r in records]
if len(ids) != len(set(ids)):
    errors.append("Duplicate proverb_id values found")
for i, r in enumerate(records, 1):
    missing = required - r.keys()
    if missing:
        errors.append(f"Record {i}: missing fields {sorted(missing)}")
    if not str(r.get("proverb", "")).strip():
        errors.append(f"Record {i}: empty proverb")
    if r.get("validation_status") != "pending":
        errors.append(f"Record {i}: unexpected validation status")
if errors:
    print("VALIDATION FAILED")
    print("\n".join(errors[:30]))
    raise SystemExit(1)
print(f"VALIDATION PASSED: {len(records)} records; {len(set(ids))} unique IDs")
print("Reminder: unique IDs do not mean the proverb texts are unique.")
