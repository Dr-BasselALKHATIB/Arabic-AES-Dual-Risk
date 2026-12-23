from pathlib import Path
import hashlib, json
root = Path(__file__).resolve().parents[1]
m = json.loads((root / "config/Publication_Manifest.json").read_text())
for item in m["included"]:
    path = root / item["path"]
    assert hashlib.sha256(path.read_bytes()).hexdigest() == item["sha256"], path
print(f"Verified {len(m['included'])} published files for {m['run_id']}")
