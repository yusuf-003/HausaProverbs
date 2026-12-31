# Duplicate and variant review guide

The file `data/processed/duplicate_review.csv` contains automatically identified candidate pairs. Similarity is only a screening aid; it does not establish that two proverbs are duplicates.

For each pair, set `review_decision` to one of:
- `same_proverb`: same proverb with only spelling, punctuation, or minor transcription differences.
- `variant`: recognisably related wording, but a meaningful lexical or structural variation.
- `different`: distinct proverbs; retain both.
- `uncertain`: requires another Hausa speaker or expert.

Use `review_notes` to explain the decision. Do not delete or edit records in `data/raw/proverbs.jsonl`. Keep all source records and IDs. Any corrected or preferred wording belongs in a separate reviewed/processed dataset with a record of the decision and reviewer.

Recommended procedure:
1. Review in pairs, preferably with at least one fluent Hausa speaker familiar with the relevant community.
2. Compare meaning and usage, not just character similarity.
3. Do not assume a spelling difference is a dialect variant.
4. Do not infer dialect from the proverb's alphabetic section or source location.
5. Escalate uncertain cases for adjudication.
