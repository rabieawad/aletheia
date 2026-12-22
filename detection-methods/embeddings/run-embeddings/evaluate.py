#!/usr/bin/env python3
"""Evaluate: choose the versions from the similarity cache and score them with Aletheia's own metric.

Runs match-and-score/eval_aletheia.py (the shared code, this method's copy) with the same arguments, e.g.
  python evaluate.py --root <run> --aletheia <aletheia detections> --matched --tau 0.8   (functions >= 20 tokens, intersection)
"""
import runpy
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "match-and-score" / "eval_aletheia.py"
sys.path.insert(0, str(SCRIPT.parent))
sys.argv[0] = str(SCRIPT)
runpy.run_path(str(SCRIPT), run_name="__main__")
