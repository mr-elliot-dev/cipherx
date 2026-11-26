import json
from pathlib import Path
from datetime import datetime, timezone
from core.exceptions import FileOperationError

def _new_file(path: str, data: bytes) -> str:
    p=Path(path).expanduser()
    if p.exists(): raise FileOperationError("File exists; choose another path. No overwrite performed.")
    try:
        p.parent.mkdir(parents=True,exist_ok=True)
        with p.open("xb") as f: f.write(data)
        return str(p)
    except OSError as exc: raise FileOperationError("Export failed.") from exc

def export_text(path: str, value: str) -> str:
    return _new_file(path,value.encode("utf-8"))

def export_report(path: str, report: dict) -> str:
    safe=dict(report); safe.pop("password",None); safe.pop("private_key",None)
    safe["exported_at"]=datetime.now(timezone.utc).isoformat()
    return _new_file(path,json.dumps(safe,indent=2,ensure_ascii=False).encode())
