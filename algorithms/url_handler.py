from urllib.parse import unquote_to_bytes

def decode(data: str) -> bytes:
    return unquote_to_bytes(data)
