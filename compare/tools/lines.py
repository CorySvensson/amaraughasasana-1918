#!/usr/bin/env python3
"""lines.py PAGE: print text-line y-ranges (150-dpi coords) of compare/pages/p150-PAGE.png by horizontal ink projection."""
import sys
from PIL import Image
im = Image.open(f'compare/pages/p150-{sys.argv[1]}.png').convert('L'); w, h = im.size; px = im.load()
rows = [sum(1 for x in range(0, w, 2) if px[x, y] < 128) for y in range(h)]
ink = [r > 3 for r in rows]; out = []; y = 0
while y < h:
    if ink[y]:
        s = y
        while y < h and ink[y]: y += 1
        if y - s > 6: out.append((s, y))
    y += 1
# merge fragments separated by <8 px (matras above headline)
m = []
for s, e in out:
    if m and s - m[-1][1] < 8: m[-1] = (m[-1][0], e)
    else: m.append((s, e))
for i, (s, e) in enumerate(m): print(i, s, e)
