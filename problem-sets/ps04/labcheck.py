"""Load the shared checks while preserving existing notebook imports."""
from pathlib import Path as _Path
from runpy import run_path as _run_path

_shared = _Path(__file__).resolve().parents[2] / "shared" / "checks" / "v3.py"
globals().update({name: value for name, value in _run_path(str(_shared)).items()
                  if not name.startswith("__")})
