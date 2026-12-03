import os
import sys

# Make backend/ importable when pytest runs from the repo root or from backend/
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
