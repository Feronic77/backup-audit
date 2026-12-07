import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
import audit as audit



def run_demo(tool, data):
    if tool != "backup" or not isinstance(data, dict):
        raise ValueError("Invalid input or endpoint.")
    alternative = {"same": "original", "changed": "restored"}.get(data.get("sample"))
    if alternative is None:
        raise ValueError("Choose a sample restore.")
    folder = ROOT
    return audit.compare(audit.snapshot(folder / "original"), audit.snapshot(folder / alternative))
