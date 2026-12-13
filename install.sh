#!/bin/bash
# AlphaNex IP Changer installer
if command -v pkg >/dev/null; then pkg install tor python -y; else sudo apt install -y tor python3 python3-pip; fi
pip install PySocks
echo "Done. Run: tor & python ip_changer.py 30"
