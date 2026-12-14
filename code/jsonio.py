"""Strict JSON output: non-finite numbers are written as null, so every results file parses with a standard
JSON parser. Unbounded interval ends are flagged by the caller (for example `ci_unbounded`)."""
import json
import math

import numpy as np


def clean(o):
    if isinstance(o, dict):
        return {str(k): clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, np.ndarray):
        return clean(o.tolist())
    if isinstance(o, (np.floating, float)):
        o = float(o)
        return o if math.isfinite(o) else None
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.bool_,)):
        return bool(o)
    return o


def write_json(path, obj):
    path.write_text(json.dumps(clean(obj), indent=2, allow_nan=False))
