import json
from core.validators import validate_file
from core.exceptions import FileOperationError

def read_text(path: str) -> str:
    try: return validate_file(path).read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc: raise FileOperationError("Unable to read UTF-8 text file.") from exc

def read_json(path: str) -> str:
    try:
        obj=json.loads(read_text(path))
        if isinstance(obj,str): return obj
        if isinstance(obj,dict) and isinstance(obj.get("ciphertext"),str): return obj["ciphertext"]
        raise FileOperationError("JSON must be a string or contain a string ciphertext field.")
    except json.JSONDecodeError as exc: raise FileOperationError("Invalid JSON.") from exc

def read_bytes(path: str) -> bytes:
    return validate_file(path).read_bytes()
