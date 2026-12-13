"""
prototype_path.py -- locate the existing prototype (src/prototypes/zero_test)
from the note folder notes/zero_test_exp_log/code without copying it.

The prototype is treated as frozen reference code. Everything new lives here
and imports it through add_prototype_to_path().
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
PROTO_DIR = os.path.join(REPO, "src", "prototypes", "zero_test")


def add_prototype_to_path() -> str:
    if not os.path.isdir(PROTO_DIR):
        raise ImportError(f"prototype directory not found: {PROTO_DIR}")
    if PROTO_DIR not in sys.path:
        sys.path.insert(0, PROTO_DIR)
    return PROTO_DIR
