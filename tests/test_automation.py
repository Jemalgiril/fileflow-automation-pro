from pathlib import Path
from app.automation import build_preview, execute_plan
from app.utils import ensure_dirs

def test_build_preview(tmp_path: Path):
    f1 = tmp_path / "A File.csv"
    f2 = tmp_path / "Doc.pdf"
    f1.write_text("x")
    f2.write_text("y")
    preview = build_preview([f1, f2], {".csv": "CSVs", ".pdf": "PDFs"}, "file")
    assert len(preview) == 2
    assert preview[0]["target_folder"] in {"CSVs", "PDFs"}

def test_execute_plan(tmp_path: Path):
    source = tmp_path / "src"
    output = tmp_path / "out"
    backup = tmp_path / "backup"
    ensure_dirs(source, output, backup)
    file_path = source / "sample.csv"
    file_path.write_text("a,b\n1,2")
    preview = [{
        "original_name": "sample.csv",
        "extension": ".csv",
        "target_folder": "CSVs",
        "new_name": "file_001.csv",
        "file_size_bytes": file_path.stat().st_size,
    }]
    summary, operation_log, undo_manifest = execute_plan(source, output, backup, preview)
    assert summary["files_processed"] == 1
    assert (output / "organized_files" / "CSVs" / "file_001.csv").exists()
    assert (backup / "sample.csv").exists()
    assert len(operation_log) == 1
    assert len(undo_manifest) == 1
