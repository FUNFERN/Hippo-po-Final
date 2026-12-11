import json
from pathlib import Path

RECORD_FILE = Path(__file__).with_name("record.json")


def load_best():
    """คืนสถิติเป็นมิลลิวินาที ถ้าไม่มีไฟล์หรือไฟล์เสียให้คืน 0"""
    try:
        data = json.loads(RECORD_FILE.read_text(encoding="utf-8"))
        return max(0, int(data["best_ms"]))
    except (OSError, ValueError, KeyError, TypeError):
        return 0


def save_best(ms):
    try:
        RECORD_FILE.write_text(json.dumps({"best_ms": ms}), encoding="utf-8")
    except OSError as error:
        print("Cannot save record:", error)