#!/bin/sh
# crop.sh PAGE X Y W H OUT : X Y W H in 150-dpi pixel coordinates of compare/pages/p150-PAGE.png; writes a 600-dpi gray crop to OUT (.png)
p=$1; x=$(($2*4)); y=$(($3*4)); w=$(($4*4)); h=$(($5*4)); out=${6%.png}
pdftoppm -r 600 -gray -f "$p" -l "$p" -x $x -y $y -W $w -H $h -png -singlefile source/scan.pdf "$out"
