"""I/O program: classify every <id>.in in MAKEFUN_INPUT_DIR (default /input) into <id>.out in MAKEFUN_OUTPUT_DIR."""
import glob
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vt_full import classify  # noqa: E402

CHANGES = ('sustained_rise', 'step_stable', 'spike_recovery')


def answer(path):
    try:
        with open(path, encoding='utf-8') as f:
            d = json.loads(f.readline() or f.read())
        T = [float(x) for x in d['timestamps']]
        V = [float(x) for x in d['values']]
        label, onset = classify(T, V)
        if label in CHANGES:
            if onset is None or not math.isfinite(onset):
                onset = T[len(T) // 2]
            return label, min(max(float(onset), T[0]), T[-1])
        if label in ('no_change', 'insufficient_data'):
            return label, None
    except Exception:
        pass
    return 'no_change', None


def main():
    src = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    dst = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(dst, exist_ok=True)
    for p in sorted(glob.glob(os.path.join(src, '*.in'))):
        label, onset = answer(p)
        stem = os.path.splitext(os.path.basename(p))[0]
        with open(os.path.join(dst, stem + '.out'), 'w', encoding='utf-8') as f:
            f.write(json.dumps({'label': label, 'onset_time': onset}) + '\n')


if __name__ == '__main__':
    main()
