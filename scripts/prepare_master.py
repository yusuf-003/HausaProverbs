"""Extract the alphabetic proverb list from the source PDF into raw JSONL and CSV.

Usage:
    python scripts/prepare_master.py path/to/Karin-Magana.pdf

The script preserves source wording. It does not normalize, deduplicate, translate,
or infer meanings. Review its output against the PDF before research use.
"""
from __future__ import annotations
import argparse
import csv
import json
import re
from pathlib import Path
import fitz  # PyMuPDF

SOURCE_TITLE = "Karin Magana - HausaDictionary.PDF"
SOURCE_TYPE = "online compilation"
COLLECTION_METHOD = "document extraction"
FIRST_SOURCE_PAGE = 2
LAST_SOURCE_PAGE = 38  # alphabetic list; later pages contain category-index material
EXPECTED_TOTAL = 1267


def extract_records(pdf_path: Path) -> list[dict]:
    doc = fitz.open(pdf_path)
    current_letter = None
    section_counts: dict[str, int] = {}
    records: list[dict] = []

    for page_index in range(FIRST_SOURCE_PAGE - 1, min(LAST_SOURCE_PAGE, len(doc))):
        page_number = page_index + 1  # physical, 1-indexed PDF page
        page_text = doc[page_index].get_text("text")
        for line in page_text.splitlines():
            line = line.strip()
            if re.fullmatch(r"[A-Z]", line):
                current_letter = line
                section_counts.setdefault(current_letter, 0)
                continue

            match = re.match(r"^(\d+)\.\s+(.+?)\s*$", line)
            if not match or current_letter is None:
                continue

            section_counts[current_letter] += 1
            records.append({
                "proverb_id": f"HP{len(records) + 1:05d}",
                "proverb": match.group(2),
                "alphabet_section": current_letter,
                "source_title": SOURCE_TITLE,
                "source_type": SOURCE_TYPE,
                "source_page": page_number,
                "source_sequence": len(records) + 1,
                "section_entry_number": section_counts[current_letter],
                "collection_method": COLLECTION_METHOD,
                "validation_status": "pending",
                "duplicate_status": "not_reviewed",
                "notes": "",
            })

    doc.close()
    if not records:
        raise RuntimeError("No proverb entries were extracted. Check the PDF and page range.")
    if EXPECTED_TOTAL and len(records) != EXPECTED_TOTAL:
        raise RuntimeError(
            f"Expected {EXPECTED_TOTAL} entries from this source version, found {len(records)}. "
            "Inspect the PDF/parser before accepting the output."
        )
    return records


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("pdf", type=Path, help="Path to the source PDF")
    parser.add_argument("--out", type=Path, default=Path("data/raw"))
    args = parser.parse_args()

    records = extract_records(args.pdf)
    args.out.mkdir(parents=True, exist_ok=True)
    jsonl_path = args.out / "proverbs.jsonl"
    csv_path = args.out / "proverbs.csv"

    with jsonl_path.open("w", encoding="utf-8", newline="\n") as f:
        for record in records:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")

    with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0].keys()))
        writer.writeheader()
        writer.writerows(records)

    print(f"Extracted {len(records)} proverb entries")
    print(f"JSONL: {jsonl_path}")
    print(f"CSV:   {csv_path}")
    print("Note: entries are not deduplicated, corrected, translated, or validated.")


if __name__ == "__main__":
    main()
