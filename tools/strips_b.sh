#!/bin/sh
# Pass B helper: cut a 300-dpi page image into overlapping horizontal strips for reading.
# Usage: tools/strips_b.sh PAGE [STRIPHEIGHT]   (reads passB/pages/h-PAGE.png, writes passB/pages/s-PAGE-K.png)
set -e
P="$1"; H="${2:-520}"
IN="passB/pages/h-$P.png"
convert "$IN" -fuzz 30% -trim +repage passB/pages/t-$P.png
W=$(identify -format %w passB/pages/t-$P.png); T=$(identify -format %h passB/pages/t-$P.png)
k=0; y=0
while [ $y -lt $T ]; do
  convert passB/pages/t-$P.png -crop ${W}x$((H+60))+0+$y +repage passB/pages/s-$P-$k.png
  k=$((k+1)); y=$((y+H))
done
echo "$P: $W x $T, $k strips"
