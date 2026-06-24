# FileFlow Automation Pro

**A premium Python tool for organizing, previewing, renaming, backing up, undoing, and reporting on messy file workflows.**

![Workflow Preview](assets/workflow_preview.svg)
![Before After Preview](assets/before_after_preview.svg)

## Project Overview
FileFlow Automation Pro is a file workflow automation product. Its purpose is to transform messy folders into structured output with safer, preview-first operations.

## Why It Matters
Manual file operations are repetitive, error-prone, and hard to reverse. This project helps with:
- organizing mixed file folders
- batch renaming files safely
- previewing operations before execution
- backing up source files before changes
- generating workflow reports for client-facing delivery
- undo-ready manifest generation

## Core Features
- Smart organization by extension
- Bulk renaming with conflict-safe logic
- Preview-first workflow
- Backup copies before processing
- Undo manifest export
- Operation log CSV and JSON
- File size summary
- Rule presets
- Config file support
- CLI preset and input support
- Streamlit web UI

## Category Focus
This project is strictly a **file workflow automation tool**.
It is not a data cleaning tool, product extractor, or lead formatter.

## Example Use Cases
- organizing downloaded files
- cleaning delivery folders
- renaming report batches
- preparing client deliverables
- sorting media assets into structured outputs

## Deliverables
This project produces:
- organized output folders
- preview CSV
- operation log CSV
- summary JSON
- undo manifest JSON
- file size summary JSON
- styled HTML report
- backup folder

## Outputs
- `output/preview_operations.csv`
- `output/operation_log.csv`
- `output/summary.json`
- `output/undo_manifest.json`
- `output/file_size_summary.json`
- `output/report.html`
- `output/organized_files/`
- `output/backup/`

## How to Run (CLI)
```bash
pip install -r requirements.txt
python -m app.main --preset client_deliverables --input-dir sample_data/messy_files
```

## How to Run (Web UI)
```bash
streamlit run app/ui.py
```

## Presets
- `generic`
- `reports`
- `media_assets`
- `client_deliverables`
- `archive_prep`

## Future Improvements
- drag and drop UI
- scheduled automation
- archive compression flow
- advanced rule builder
