# Stage 1 — Master proverb database

## Files
- `data/raw/proverbs.jsonl`: canonical machine-readable extraction.
- `data/raw/proverbs.csv`: spreadsheet-friendly copy of the same records.

## Record policy
- Preserve the proverb wording as extracted from the PDF.
- Keep possible duplicates and variants; do not delete them during Stage 1.
- Do not add meanings, dialect labels, themes, or corrections at this stage.
- Every entry receives a stable `proverb_id` (`HP00001`, `HP00002`, ...).
- `source_page` is the physical, 1-indexed page number in the PDF.
- `source_sequence` records the order in the source list.
- `validation_status` starts as `pending`; `duplicate_status` starts as `not_reviewed`.

## Source and rights
Source file: `Karin Magana - HausaDictionary.PDF` (43 pages). The alphabetic list occupies physical pages 2–38. This is a candidate collection, not verified ground truth. Check permissions and terms before publicly redistributing the extracted text.

## Rebuild
Install PyMuPDF, then run from the repository root:

```bash
pip install pymupdf
python scripts/prepare_master.py "path/to/Karin Magana - HausaDictionary.PDF"
python scripts/validate_dataset.py data/raw/proverbs.jsonl
```

The extraction script deliberately fails if the extracted count differs from the expected 1,267 entries. If the source PDF changes, inspect and update the parser and expected count rather than silently accepting a changed result.
