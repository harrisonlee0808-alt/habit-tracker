# tests/conftest.py
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]  # habit-tracker/
sys.path.insert(0, str(ROOT))
