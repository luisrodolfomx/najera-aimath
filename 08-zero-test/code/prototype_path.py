"""
prototype_path.py -- locate the frozen prototype without copying it.

Two layouts are supported: the private research repository (src/prototypes/zero_test,
three levels up) and the public repository (../zero_test next to this code folder).
The prototype is treated as frozen reference code. Everything new lives here and
imports it through add_prototype_to_path().
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CANDIDATES = [
    os.path.abspath(os.path.join(HERE, "..", "zero_test")),                        # public repo layout
    os.path.abspath(os.path.join(HERE, "..", "..", "..", "src", "prototypes", "zero_test")),  # private repo layout
]
PROTO_DIR = next((d for d in CANDIDATES if os.path.isfile(os.path.join(d, "zero_test.py"))), CANDIDATES[0])


def add_prototype_to_path() -> str:
    if not os.path.isdir(PROTO_DIR):
        raise ImportError(f"prototype directory not found; tried: {CANDIDATES}")
    if PROTO_DIR not in sys.path:
        sys.path.insert(0, PROTO_DIR)
    return PROTO_DIR
