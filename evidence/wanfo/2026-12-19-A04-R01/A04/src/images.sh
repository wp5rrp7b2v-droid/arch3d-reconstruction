#!/bin/bash
set -eu
cd "$(dirname "$0")"
bash render.sh 06:../Wanfo_A04_Frame:2020:1474:16 02:../renders/South:2140:1080:16 03:../renders/Infill:1404:1080:20 01:../Wanfo_A04:2130:1500:16 09:../renders/Inner:1404:1080:18
