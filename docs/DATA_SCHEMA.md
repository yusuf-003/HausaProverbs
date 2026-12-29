# HausaProverbs Dataset Schema

## 1. Overview

This document defines the standard structure for recording Hausa proverbs in the HausaProverbs dataset.

The schema is designed to preserve the original form of each proverb while documenting its linguistic, semantic, cultural, and geographical information.

Each proverb will have a unique identifier and a structured record.

## 2. Data Fields

| Field | Type | Description |
|---|---|---|
| `proverb_id` | String | Unique identifier assigned to each proverb. |
| `proverb` | String | Original Hausa proverb as contributed or documented. |
| `normalized_proverb` | String | Standardized spelling, where necessary. |
| `literal_meaning` | String | Direct or literal interpretation. |
| `figurative_meaning` | String | Intended or implied meaning. |
| `hausa_explanation` | String | Explanation of the proverb in Hausa. |
| `english_explanation` | String | Explanation in English. |
| `theme` | Array | One or more themes associated with the proverb. |
| `usage_context` | String | Situation in which the proverb is commonly used. |
| `region` | Array | Known geographical or community associations. |
| `variants` | Array | Other documented forms of the proverb. |
| `source_type` | String | Origin of the contribution. |
| `source_reference` | String | Book, publication, contributor code, or other source reference. |
| `validation_status` | String | Current verification status. |
| `annotator_notes` | String | Additional observations from reviewers. |

## 3. Field Descriptions

### Proverb identification
- `proverb_id`: A unique code, for example `HP0001`.
- `proverb`: The original wording must be preserved.
- `normalized_proverb`: A standardized form may be added without replacing the original.

### Meaning and interpretation
- `literal_meaning`: Explains what the words mean directly.
- `figurative_meaning`: Explains the intended message or wisdom.
- `hausa_explanation`: Provides a detailed explanation in Hausa.
- `english_explanation`: Provides an English explanation.

### Linguistic and cultural information
- `theme`: Examples include wisdom, patience, family, morality, leadership, work, and social relationships.
- `usage_context`: Explains when and why the proverb is used.
- `region`: Records the community or geographical area where the proverb is known.
- `variants`: Records alternative expressions and their associated regions where known.

### Source and validation
- `source_type`: Examples include `oral`, `book`, `academic_publication`, `website`, and `other`.
- `source_reference`: Records the available source information without exposing private contributor details.
- `validation_status`: Indicates whether the entry has been reviewed and verified.
- `annotator_notes`: Records corrections, uncertainties, and additional observations.

## 4. Validation Status

The following values will be used:

| Status | Meaning |
|---|---|
| `pending` | Newly collected and awaiting review. |
| `under_review` | Currently being checked by annotators. |
| `verified` | Reviewed and accepted. |
| `needs_revision` | Requires correction or additional information. |
| `rejected` | Not accepted as a valid dataset entry. |

## 5. Example Record

The following is an illustrative example of the data structure. Its linguistic interpretation must be independently verified before inclusion as a validated entry.

```json
{
  "proverb_id": "HP0001",
  "proverb": "Komai nisan dare, gari zai waye.",
  "normalized_proverb": "",
  "literal_meaning": "",
  "figurative_meaning": "",
  "hausa_explanation": "",
  "english_explanation": "",
  "theme": [],
  "usage_context": "",
  "region": [],
  "variants": [],
  "source_type": "oral",
  "source_reference": "",
  "validation_status": "pending",
  "annotator_notes": ""
}
```

## 6. Data Storage Format

The project will use:

- **JSONL:** Main format for NLP research and model evaluation. Each line represents one proverb record.
- **CSV:** Convenient format for manual review, annotation, and spreadsheet applications.

All files must use UTF-8 encoding to preserve Hausa characters such as Ɓ, Ɗ, Ƙ, and Ƴ.

## 7. Important Data Principles

1. Preserve the original proverb wording.
2. Do not invent meanings or cultural interpretations.
3. Keep regional variants rather than automatically treating them as duplicates.
4. Record sources wherever possible.
5. Allow unknown information to remain empty until verified.
6. Assign each distinct proverb a unique identifier.
7. Keep private contributor information outside the public dataset.

---

**Project:** HausaProverbs  
**Document:** Dataset Schema  
**Version:** 1.0