"""Generate a human-review list of exact and near-duplicate proverb pairs.
Run: python scripts/find_duplicate_candidates.py
"""
import csv, difflib, json, re, unicodedata
from collections import defaultdict
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'data/raw/proverbs.jsonl'
OUTPUT = ROOT / 'data/processed/duplicate_review.csv'

def normalize(text):
    text = unicodedata.normalize('NFKC', text).casefold()
    text = re.sub(r'[^\w\s]', ' ', text)
    return ' '.join(text.split())

records = [json.loads(line) for line in SOURCE.read_text(encoding='utf-8').splitlines() if line.strip()]
buckets = defaultdict(list)
for record in records:
    value = normalize(record['proverb'])
    words = value.split()
    key = (words[0][:3] if words else '', len(value) // 12)
    buckets[key].append((record, value))

pairs = {}
for bucket in buckets.values():
    for (a, na), (b, nb) in combinations(bucket, 2):
        score = difflib.SequenceMatcher(None, na, nb).ratio()
        if na == nb or (score >= 0.82 and min(len(na), len(nb)) >= 12):
            ids = tuple(sorted((a['proverb_id'], b['proverb_id'])))
            pairs[ids] = {
                'proverb_id_1': a['proverb_id'], 'proverb_1': a['proverb'],
                'proverb_id_2': b['proverb_id'], 'proverb_2': b['proverb'],
                'similarity': round(score, 3),
                'review_decision': 'pending', 'review_notes': ''
            }

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
fields = ['proverb_id_1','proverb_1','proverb_id_2','proverb_2','similarity','review_decision','review_notes']
with OUTPUT.open('w', newline='', encoding='utf-8-sig') as handle:
    writer = csv.DictWriter(handle, fieldnames=fields)
    writer.writeheader()
    writer.writerows(sorted(pairs.values(), key=lambda row: (row['proverb_id_1'], row['proverb_id_2'])))
print(f'Wrote {len(pairs)} candidate pairs to {OUTPUT}')
print('These are candidates for human review, not confirmed duplicates.')
