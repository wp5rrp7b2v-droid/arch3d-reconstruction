#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
sha256sum -c W01/inputs.sha256
blender -b prior/deliver13/Wanfo_A13.blend -t 4 --python-exit-code 1 -P W01/src/open.py
python W01/src/impact.py
python W01/src/verify.py
echo W01_READ_ONLY_RECHECK_PASS
