import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from server import FraudCallHandler  # noqa: E402


class handler(FraudCallHandler):
    pass
