#!/bin/bash
set -eu
cd "$(dirname "$0")"
python export.py
python report.py
pdftoppm -f 1 -l 1 -r 180 -png -singlefile ../Wanfo_A04_R01_Check.pdf ../Wanfo_A04_R01
