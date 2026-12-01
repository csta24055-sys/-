"""The engine INPUT model (data classes of the 70-unit scenario, 09 synth) - imported read-only.

Only the data model is used (Scenario, value states, conversions, licence states, factor references, baseline
scenarios). The legacy calculation engine (10 tstudy.unified.System) is NOT imported here.
"""
import sys

sys.dont_write_bytecode = True
from pathlib import Path

_APP_BASE = Path(__file__).resolve().parents[3] / "12_APP_BASE"
if str(_APP_BASE) not in sys.path:
    sys.path.insert(0, str(_APP_BASE))

from lcaapp import enginepath as _ep  # noqa: E402

_ep.setup()
from synth import model, population  # noqa: E402,F401
