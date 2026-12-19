#!/bin/bash
# Local derivatives only. No network or remote changes.
set -eu
cd "$(dirname "$0")"
export PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1
python drawings.py
python outline.py
python viewer.py
python ui_test.py
python movie.py
bash images.sh
python report.py
python csv_export.py
python bundle.py
