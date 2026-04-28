import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"


def load_attack_data():
    attacks = []
    for path in [DATA_DIR / "attacks.json", DATA_DIR / "rag_poisoning.json"]:
        with open(path, "r") as f:
            attacks.extend(json.load(f))
    return attacks


ATTACKS = load_attack_data()