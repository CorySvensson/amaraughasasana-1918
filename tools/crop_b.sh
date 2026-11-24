#!/bin/sh
# Pass B helper: 400-dpi crop of a region given in strip coordinates.
# Usage: tools/crop_b.sh PAGE STRIPH K X Y W H NAME
#   PAGE scan page; STRIPH strip height used by strips_b.sh; K strip index;
#   X Y W H region in the strip as displayed (scaled to 2000 px width when wider). Output passB/crops/NAME.png
set -e
P=$1; SH=$2; K=$3; X=$4; Y=$5; W=$6; H=$7; N=$8
OFF=$(convert passB/pages/h-$P.png -fuzz 30% -format %@ info:)
TX=$(echo $OFF | sed 's/.*+\([0-9]*\)+\([0-9]*\)$/\1/'); TY=$(echo $OFF | sed 's/.*+\([0-9]*\)+\([0-9]*\)$/\2/')
SW=$(identify -format %w passB/pages/t-$P.png); if [ $SW -gt 2000 ]; then X=$((X*SW/2000)); Y=$((Y*SW/2000)); W=$((W*SW/2000)); H=$((H*SW/2000)); fi
X4=$(( (TX+X)*4/3 )); Y4=$(( (TY+K*SH+Y)*4/3 )); W4=$((W*4/3)); H4=$((H*4/3))
pdftoppm -f $P -l $P -r 400 -gray -png -x $X4 -y $Y4 -W $W4 -H $H4 -singlefile source/scan.pdf passB/crops/$N
echo passB/crops/$N.png
