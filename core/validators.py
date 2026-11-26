from pathlib import Path
from config import MAX_TEXT_BYTES, MAX_FILE_BYTES
from core.exceptions import ValidationError

def validate_text(value: str, allow_empty: bool = False) -> str:
    if not isinstance(value, str) or (not allow_empty and not value.strip()):
        raise ValidationError("Input must be non-empty text.")
    if len(value.encode("utf-8")) > MAX_TEXT_BYTES:
        raise ValidationError("Text exceeds the 5 MiB limit.")
    return value

def validate_file(path: str) -> Path:
    p = Path(path).expanduser()
    if not p.is_file() or p.stat().st_size > MAX_FILE_BYTES:
        raise ValidationError("File is missing, invalid, or exceeds 50 MiB.")
    return p
