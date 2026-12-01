#!/usr/bin/env python3
"""establish.py: build established/text.json (Devanagari) from pass B's unit division plus every decision in compare/decisions.tsv.

Pass B's units are kept (its boundaries follow the printed layout: title and author line of the title page as separate units,
'अथ' and 'अमरौघशासनम् ।' as separate heading lines, as printed). For each decision the pass-B word sequence is located in
unit_B (word stream normalised exactly as compare/diff_passes.py does) and replaced by the decided reading.
Stops with an error if: a difference in compare/differences.tsv has no decision; a decision is 'unresolved'; a target word
sequence is not found; or, after applying, a fresh diff against pass B does not reproduce exactly the decided changes.
Run from the repository root. Relative paths only."""
import csv, json, re, sys, os, difflib

def norm(s): return ' '.join(re.sub(r'\s*([।॥])\s*', r' \1 ', s or '').split())
def die(msg): sys.exit('establish.py: ERROR: ' + msg)

diffs = list(csv.DictReader(open('compare/differences.tsv', encoding='utf-8'), delimiter='\t'))
decs = {r['id']: r for r in csv.DictReader(open('compare/decisions.tsv', encoding='utf-8'), delimiter='\t')}
missing = [d['id'] for d in diffs if d['id'] not in decs]
if missing: die('no decision for ' + ', '.join(missing))
extra = sorted(set(decs) - {d['id'] for d in diffs})
if extra: die('decisions for unknown differences ' + ', '.join(extra))

def reading(d):
    dec = decs[d['id']]['decision'].strip()
    if dec == 'A': return d['passA']
    if dec == 'B': return d['passB']
    if dec.startswith('other:'): return dec[len('other:'):].strip()
    die(f"{d['id']}: decision '{dec}' is not applicable (unresolved differences must be settled by the proofreader first)")

B = sorted(json.load(open('passB/text.json', encoding='utf-8')), key=lambda r: r['n'])
units = {r['n']: r for r in B}
words = {n: norm(r['deva']).split() for n, r in units.items()}
cursor = {n: 0 for n in units}
applied = {}
for d in sorted(diffs, key=lambda d: d['id']):
    new = reading(d)
    if new == d['passB']: continue                      # pass B already has the decided reading
    n = int(d['unitB']); W = words[n]; old = d['passB'].split(); rep = new.split()
    if not old: die(f"{d['id']}: insertion into pass B is not supported")
    pos = next((i for i in range(cursor[n], len(W) - len(old) + 1) if W[i:i + len(old)] == old), None)
    if pos is None: die(f"{d['id']}: '{d['passB']}' not found in pass B unit {n} after word {cursor[n]}")
    W[pos:pos + len(old)] = rep; cursor[n] = pos + len(rep)
    applied.setdefault(n, []).append(d['id'])

settled = {}
for d in sorted(diffs, key=lambda d: d['id']): settled.setdefault(int(d['unitB']), []).append(d['id'])
out = []
for n, r in units.items():
    r = dict(r)
    if n in settled: r['settled'] = settled[n]          # every decision taken on this unit, including those where pass B stood
    if n in settled and r.get('uncertain'):           # an uncertainty about a word that a decision has settled is no longer open
        done = {decs[i]['passB'].strip() for i in settled[n]}
        r['uncertain'] = [u for u in r['uncertain'] if u.split(':')[0].strip() not in done]
    if n in applied:
        r['deva'] = ' '.join(words[n])
        r['decisions'] = applied[n]
        r['notes'] = list(r.get('notes') or []) + ['Established text: compare/decisions.tsv ' + ', '.join(applied[n]) +
            ' applied to pass B; where pass B notes or uncertain entries above conflict with a decision, the decision governs.']
    out.append(r)

# verification: a fresh word diff of the result against pass B must show exactly the decided changes
def stream(rs): return [w for r in rs for w in norm(r['deva']).split()]
SB, SE = stream(B), stream(out)
got = []
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, SB, SE, autojunk=False).get_opcodes():
    if op != 'equal': got.append((' '.join(SB[i1:i2]), ' '.join(SE[j1:j2])))
want = [(d['passB'], reading(d)) for d in sorted(diffs, key=lambda d: d['id']) if reading(d) != d['passB']]
def minimal(pairs):   # reduce each (old, new) pair to its changed words only, so both sides are compared at the same granularity
    res = []
    for a, b in pairs:
        A, Bw = a.split(), b.split()
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, Bw, autojunk=False).get_opcodes():
            if op != 'equal': res.append((A[i1:i2], Bw[j1:j2]))
    return res
if minimal(got) != minimal(want): die(f'verification failed: diff vs pass B {got} differs from decided changes {want}')
# and every difference vs pass A whose decision is not A must remain, every decision A must be gone
SA = [w for r in sorted(json.load(open('passA/text.json', encoding='utf-8')), key=lambda r: r['n']) for w in norm(r['deva']).split()]
leftA = [' '.join(SA[i1:i2]) for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, SA, SE, autojunk=False).get_opcodes() if op != 'equal']
for d in diffs:
    if decs[d['id']]['decision'].strip() == 'A' and d['passA'] and any(d['passA'] == x for x in leftA):
        die(f"{d['id']}: decided A but pass A's reading still differs in the result")

os.makedirs('established', exist_ok=True)
json.dump(out, open('established/text.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'established/text.json: {len(out)} units (pass B division); {sum(map(len, applied.values()))} decisions applied to pass B '
      f'in {len(applied)} units; {len(diffs)} differences all decided; verification against pass B and pass A passed')
