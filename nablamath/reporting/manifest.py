"""Manifest helpers for generated outputs."""

import json
from pathlib import Path
from typing import Any, Dict


def write_manifest(output_path: Path, payload: Dict[str, Any]) -> Path:
    output_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return output_path
