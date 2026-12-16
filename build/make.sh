#!/bin/bash
# usage: make.sh OUTDIR [preview]
set -e; O=$1; rm -rf $O; mkdir -p $O
python3 /home/claude/build/build.py $O $2
cp -r /home/claude/digiwork-site/assets $O/assets; cp /home/claude/digiwork-site/favicon.svg $O/
