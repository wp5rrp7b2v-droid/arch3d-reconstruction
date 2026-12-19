#!/bin/bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONHASHSEED=0
python measure.py
python north.py
python shape19.py
python assemble.py pilot
python order.py pilot.json
python verify.py pilot
python assemble.py full
python variants.py
python order.py stock.json
python verify.py stock
bash readback.sh
python match.py
python seating.py
python viewer.py
