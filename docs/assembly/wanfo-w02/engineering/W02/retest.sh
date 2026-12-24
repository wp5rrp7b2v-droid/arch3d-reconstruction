#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
sha256sum -c W02/inputs.sha256
blender -b prior/deliver13/Wanfo_A13.blend -t 4 --python-exit-code 1 -P W02/src/open.py
python W02/src/run.py
sha256sum -c W02/inputs.sha256
