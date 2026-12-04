"""REBUILT (infrastructure only) — the dolospy process started by identify.mjs.

Reads one JSON request per line, answers with one JSON line. The logic is in dolospy_matching.py.
Run with dolospy's folder on LD_LIBRARY_PATH, as in the authors' notebooks.
"""
import json
import sys

from dolospy_matching import match

for line in sys.stdin:
    try:
        result = match(json.loads(line))
    except Exception as e:  # report the error to identify.mjs instead of hanging it
        result = {"error": f"{type(e).__name__}: {e}"}
    print(json.dumps(result), flush=True)
