#!/usr/bin/env python3
"""Score the detection results with the authors' own real_version_detection() (read from their notebook).

  python detection-methods/aletheia/run-aletheia/evaluate.py --config detection-methods/aletheia/configs/top-50/aletheia.yaml

Output: <work>/results/metrics.json (+ per-instance CSV), and the table printed.
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aletheia_runner.config import load_config  # noqa: E402
from aletheia_runner.evaluate import evaluate, format_table  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", required=True)
    a = ap.parse_args()
    cfg = load_config(a.config)
    cfg.ensure_dirs()
    print(format_table(evaluate(cfg)))


if __name__ == "__main__":
    main()
