#!/bin/bash
set -eu
cd "$(dirname "$0")"
python export.py
python report.py
pdftoppm -f 1 -l 1 -r 180 -png -singlefile ../Wanfo_A04_R02_Check.pdf ../Wanfo_A04_R02
pdftoppm -f 2 -l 2 -r 180 -png -singlefile ../Wanfo_A04_R02_Check.pdf ../Wanfo_A04_R02_Bay
