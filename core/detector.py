import base64, re
from dataclasses import dataclass, asdict

@dataclass
class Detection:
    format: str
    confidence: float
    explanation: str
    limitations: str
    def to_dict(self): return asdict(self)

def detect(data: str) -> list[Detection]:
    s = data.strip()
    if not s: return [Detection("Empty input", 1.0, "No input supplied.", "Provide data.")]
    out = []
    for name, n in [("MD5-like hash",32),("SHA-1-like hash",40),("SHA-256-like hash",64),("SHA-512-like hash",128)]:
        if re.fullmatch(r"[0-9a-fA-F]{%d}" % n, s):
            out.append(Detection(name,.90,"Digest length and alphabet match.", "Hashes are one-way and are not decryptable."))
    if s.startswith("-----BEGIN "):
        out.append(Detection("PEM",.99,"PEM boundary detected.","Inspect PEM label to identify key/certificate type."))
    if s.startswith("gAAAAA"):
        try:
            raw=base64.urlsafe_b64decode(s + "="*(-len(s)%4))
            if len(raw)>=57: out.append(Detection("Possible Fernet token",.92,"Fernet-like prefix and structure.","Only authentication with the correct key confirms it."))
        except Exception: pass
    if re.search(r"%[0-9a-fA-F]{2}",s):
        out.append(Detection("URL encoding",.85,"Percent escape detected.","May occur in ordinary text."))
    compact="".join(s.split())
    if compact and len(compact)%2==0 and re.fullmatch(r"[a-fA-F0-9]+",compact):
        out.append(Detection("Hexadecimal",.80,"Even-length hex alphabet.","Hashes and binary data can also look like hex."))
    if compact and len(compact)%4==0 and re.fullmatch(r"[A-Za-z0-9+/]*={0,2}",compact):
        try:
            base64.b64decode(compact,validate=True)
            out.append(Detection("Base64",.75,"Strict Base64 syntax is valid.","Base64 is encoding, not encryption."))
        except Exception: pass
    if not out: out.append(Detection("Unknown / plain text",.25,"No known structure found.","Algorithm and key cannot be inferred reliably."))
    return sorted(out,key=lambda x:x.confidence,reverse=True)
