from pathlib import Path
import json

def write_summary(summary: dict, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

def write_html_report(preview: list[dict], summary: dict, path: Path) -> None:
    rows = "".join(
        f"<tr><td>{r['original_name']}</td><td>{r['target_folder']}</td><td>{r['new_name']}</td><td>{r['file_size_bytes']}</td></tr>"
        for r in preview
    )
    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>FileFlow Automation Report</title>
<style>
body {{ font-family: Arial, sans-serif; margin: 24px; background: #f8fafc; color: #111827; }}
.card {{ background: white; padding: 20px; border-radius: 12px; box-shadow: 0 2px 10px rgba(0,0,0,0.08); margin-bottom: 20px; }}
table {{ border-collapse: collapse; width: 100%; background: white; }}
th, td {{ border: 1px solid #e5e7eb; padding: 10px; text-align: left; }}
th {{ background: #f3f4f6; }}
</style>
</head>
<body>
<div class="card">
<h1>FileFlow Automation Pro Report</h1>
<p>Premium file workflow automation summary.</p>
</div>
<div class="card">
<h2>Summary</h2>
<pre>{json.dumps(summary, indent=2)}</pre>
</div>
<div class="card">
<h2>Preview Operations</h2>
<table>
<thead><tr><th>Original Name</th><th>Target Folder</th><th>New Name</th><th>File Size (bytes)</th></tr></thead>
<tbody>{rows}</tbody>
</table>
</div>
</body>
</html>"""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8")
