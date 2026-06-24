from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_INPUT_DIR = BASE_DIR / "sample_data" / "messy_files"
OUTPUT_DIR = BASE_DIR / "output"
BACKUP_DIR = OUTPUT_DIR / "backup"
ORG_DIR = OUTPUT_DIR / "organized_files"

PRESETS = {
    "generic": {
        "extensions_map": {".csv": "CSVs", ".pdf": "PDFs", ".png": "Images", ".jpg": "Images", ".txt": "TextFiles"},
        "rename_prefix": "file",
    },
    "reports": {
        "extensions_map": {".csv": "Reports", ".pdf": "Reports", ".xlsx": "Reports"},
        "rename_prefix": "report",
    },
    "media_assets": {
        "extensions_map": {".png": "Images", ".jpg": "Images", ".jpeg": "Images", ".mp4": "Videos"},
        "rename_prefix": "asset",
    },
    "client_deliverables": {
        "extensions_map": {".csv": "ClientFiles", ".pdf": "ClientFiles", ".docx": "ClientFiles", ".xlsx": "ClientFiles"},
        "rename_prefix": "deliverable",
    },
    "archive_prep": {
        "extensions_map": {".zip": "Archives", ".pdf": "Documents", ".csv": "Data"},
        "rename_prefix": "archive",
    },
}
