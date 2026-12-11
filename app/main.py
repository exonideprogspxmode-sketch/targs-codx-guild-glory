# -*- coding: utf-8 -*-
"""
EXONIDE CODEX — Professional Entry Point
"""
import asyncio
import sys
import os

# Ensure project root is on path
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from app.web.server import main

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("EXONIDE CODEX stopped.")
