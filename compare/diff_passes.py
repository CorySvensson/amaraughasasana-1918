#!/usr/bin/env python3
"""diff_passes.py: compare passA/text.json and passB/text.json. The passes may cut the text into units differently, so the
comparison is made on the WHOLE text as one word stream (whitespace and daṇḍa spacing normalised only), aligned word by word.
Each difference is reported with the unit numbers and scan pages on both sides. Unit-boundary differences are reported
separately (boundaries.tsv). Writes compare/differences.tsv. Run from the repository root. Relative paths only."""
import json, re, difflib
def norm(s): return ' '.join(re.sub(r'\s*([।॥])\s*', r' \1 ', s or '').split())
def stream(path):
    W, U = [], []
    for r in sorted(json.load(open(path, encoding='utf-8')), key=lambda r: r['n']):
        for w in norm(r['deva']).split(): W.append(w); U.append((r['n'], r.get('scan_page')))
    return W, U
WA, UA = stream('passA/text.json'); WB, UB = stream('passB/text.json')
out = open('compare/differences.tsv', 'w', encoding='utf-8'); out.write('id\top\tpassA\tpassB\tunitA\tunitB\tscan_page\n'); k = 0
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, WA, WB, autojunk=False).get_opcodes():
    if op == 'equal': continue
    k += 1
    ua = UA[i1] if i1 < len(UA) else UA[-1]; ub = UB[j1] if j1 < len(UB) else UB[-1]
    out.write(f"d{k:03d}\t{op}\t{' '.join(WA[i1:i2])}\t{' '.join(WB[j1:j2])}\t{ua[0]}\t{ub[0]}\t{ua[1] or ub[1]}\n")
# boundaries: word positions where a unit ends, compared on the aligned stream
def ends(U): return {i for i in range(len(U) - 1) if U[i][0] != U[i + 1][0]}
m = {}
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, WA, WB, autojunk=False).get_opcodes():
    if op == 'equal':
        for x in range(i2 - i1): m[i1 + x] = j1 + x
ea, eb = ends(UA), ends(UB); inv = {v: kk for kk, v in m.items()}
bo = open('compare/boundaries.tsv', 'w', encoding='utf-8'); bo.write('side\tafter_word\tunitA\tunitB\n'); nb = 0
for i in sorted(ea):
    if i in m and m[i] not in eb: bo.write(f"A_only\t{WA[i]}\t{UA[i][0]}\t{UB[m[i]][0]}\n"); nb += 1
for j in sorted(eb):
    if j in inv and inv[j] not in ea: bo.write(f"B_only\t{WB[j]}\t{UA[inv[j]][0]}\t{UB[j][0]}\n"); nb += 1
print('words A', len(WA), 'B', len(WB), 'differences', k, 'boundary differences', nb)
