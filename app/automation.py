from pathlib import Path
import csv
from collections import defaultdict
from app.utils import ensure_dir, safe_copy, write_json

def list_files(folder: Path) -> list[Path]:
    return [p for p in folder.iterdir() if p.is_file()]

def build_preview(files: list[Path], extensions_map: dict[str, str], rename_prefix: str) -> list[dict]:
    preview = []
    counters = defaultdict(int)
    for file_path in files:
        ext = file_path.suffix.lower()
        target_folder = extensions_map.get(ext, "Other")
        counters[target_folder] += 1
        new_name = f"{rename_prefix}_{counters[target_folder]:03d}{ext}"
        preview.append({
            "original_name": file_path.name,
            "extension": ext,
            "target_folder": target_folder,
            "new_name": new_name,
            "file_size_bytes": file_path.stat().st_size,
        })
    return preview

def export_preview_csv(preview: list[dict], path: Path) -> None:
    ensure_dir(path.parent)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["original_name", "extension", "target_folder", "new_name", "file_size_bytes"]
        )
        writer.writeheader()
        writer.writerows(preview)

def execute_plan(source_folder: Path, output_root: Path, backup_root: Path, preview: list[dict]) -> tuple[dict, list[dict]]:
    organized_root = output_root / "organized_files"
    ensure_dir(organized_root)
    ensure_dir(backup_root)

    moved = 0
    renamed = 0
    conflicts_resolved = 0
    created_folders = set()
    operation_log = []
    undo_manifest = []

    for row in preview:
        src = source_folder / row["original_name"]
        target_folder = organized_root / row["target_folder"]
        ensure_dir(target_folder)
        created_folders.add(row["target_folder"])

        backup_dst = backup_root / row["original_name"]
        safe_copy(src, backup_dst)

        final_name = row["new_name"]
        final_path = target_folder / final_name

        if final_path.exists():
            stem = Path(final_name).stem
            suffix = Path(final_name).suffix
            counter = 1
            while (target_folder / f"{stem}_{counter}{suffix}").exists():
                counter += 1
            final_name = f"{stem}_{counter}{suffix}"
            final_path = target_folder / final_name
            conflicts_resolved += 1

        safe_copy(src, final_path)
        moved += 1
        if final_name != row["original_name"]:
            renamed += 1

        operation_log.append({
            "original_name": row["original_name"],
            "final_name": final_name,
            "target_folder": row["target_folder"],
            "backup_path": str(backup_dst),
            "output_path": str(final_path),
            "file_size_bytes": row["file_size_bytes"],
        })

        undo_manifest.append({
            "restore_from": str(backup_dst),
            "created_copy": str(final_path),
            "original_name": row["original_name"],
        })

    summary = {
        "files_processed": moved,
        "files_renamed": renamed,
        "conflicts_resolved": conflicts_resolved,
        "folders_created": sorted(created_folders),
    }
    return summary, operation_log, undo_manifest

def export_operation_log_csv(operation_log: list[dict], path: Path) -> None:
    ensure_dir(path.parent)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["original_name", "final_name", "target_folder", "backup_path", "output_path", "file_size_bytes"]
        )
        writer.writeheader()
        writer.writerows(operation_log)

def build_file_size_summary(operation_log: list[dict]) -> dict:
    total_bytes = sum(item["file_size_bytes"] for item in operation_log)
    avg_bytes = total_bytes / len(operation_log) if operation_log else 0
    return {
        "files_count": len(operation_log),
        "total_size_bytes": total_bytes,
        "average_size_bytes": round(avg_bytes, 2),
    }
