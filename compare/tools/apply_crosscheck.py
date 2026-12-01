#!/usr/bin/env python3
"""apply_crosscheck.py: apply compare/crosscheck_decisions.tsv to established/text.json (run after establish.py).
Each row replaces one word in the named unit, adds its id to 'decisions' and a note. Stops if a word is not found exactly
once. Relative paths only."""
import csv, json
rows = list(csv.DictReader(open('compare/crosscheck_decisions.tsv', encoding='utf-8'), delimiter='\t'))
recs = json.load(open('established/text.json', encoding='utf-8')); by = {r['n']: r for r in recs}
for x in rows:
    r = by[int(x['n'])]
    if r['deva'].count(x['established']) != 1:
        if r['deva'].count(x['corrected_to']) == 1: continue   # already applied
        raise SystemExit(f"{x['id']}: word not found exactly once in unit {x['n']}")
    r['deva'] = r['deva'].replace(x['established'], x['corrected_to'])
    r.setdefault('decisions', []).append(x['id'])
    r.setdefault('settled', []).append(x['id'])
    r.setdefault('notes', []).append(f"[X] {x['id']}: {x['page_shows']}")
json.dump(recs, open('established/text.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('applied', len(rows))
