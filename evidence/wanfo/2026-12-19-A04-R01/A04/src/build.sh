#!/bin/bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONHASHSEED=0
python make.py pilot
python order.py pilot.json
python check.py pilot
python make.py
python order.py stock.json
python check.py stock
bash readback.sh
