#!/bin/sh
# Print a copy of a golfed source whose /input and /output can be redirected by MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR
# (for local evaluation only; the shipped file hardcodes the paths).   sh entry/min/devcopy.sh entry/min/src.js > x.js
sed -e "s#readdirSync('/input')#readdirSync(I=process.env.MAKEFUN_INPUT_DIR||'/input')#" -e 's#`/input/${p}#`${I}/${p}#' -e "s#p='/output/'+p#p=(process.env.MAKEFUN_OUTPUT_DIR||'/output')+'/'+p#" "$1"
