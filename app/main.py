import argparse
from pathlib import Path
from app.config import DEFAULT_INPUT_DIR, OUTPUT_DIR, BACKUP_DIR, PRESETS
from app.utils import ensure_dirs, write_json
from app.automation import (
    list_files,
    build_preview,
    export_preview_csv,
    execute_plan,
    export_operation_log_csv,
    build_file_size_summary,
)
from app.reporting import write_summary, write_html_report

def run(preset_name: str = "generic", input_dir: Path = DEFAULT_INPUT_DIR) -> dict:
    preset = PRESETS[preset_name]
    ensure_dirs(OUTPUT_DIR, BACKUP_DIR)

    files = list_files(input_dir)
    preview = build_preview(files, preset["extensions_map"], preset["rename_prefix"])

    preview_csv = OUTPUT_DIR / "preview_operations.csv"
    export_preview_csv(preview, preview_csv)

    execution_summary, operation_log, undo_manifest = execute_plan(input_dir, OUTPUT_DIR, BACKUP_DIR, preview)

    export_operation_log_csv(operation_log, OUTPUT_DIR / "operation_log.csv")
    write_json(operation_log, OUTPUT_DIR / "operation_log.json")
    write_json(undo_manifest, OUTPUT_DIR / "undo_manifest.json")
    write_json(build_file_size_summary(operation_log), OUTPUT_DIR / "file_size_summary.json")

    summary = {"preset": preset_name, "preview_file": str(preview_csv), **execution_summary}
    write_summary(summary, OUTPUT_DIR / "summary.json")
    write_html_report(preview, summary, OUTPUT_DIR / "report.html")
    return summary

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--preset", default="generic")
    parser.add_argument("--input-dir", default=str(DEFAULT_INPUT_DIR))
    args = parser.parse_args()
    result = run(args.preset, Path(args.input_dir))
    print("FileFlow Automation Pro completed.")
    print(result)

if __name__ == "__main__":
    main()
