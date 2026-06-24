import json
from pathlib import Path
from app.config import PRESETS

def load_custom_config(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))

def merge_with_preset(preset_name: str, config_data: dict) -> dict:
    base = PRESETS[preset_name].copy()
    base.update(config_data)
    return base
