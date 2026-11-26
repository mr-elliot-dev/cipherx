import argparse, json, sys
from pathlib import Path
from core.decrypt_engine import DecryptEngine
from core.detector import detect
from core.key_manager import KeyManager
from core.exceptions import CipherXError

def parser():
    p=argparse.ArgumentParser(description="CipherX CLI")
    p.add_argument("--cli",action="store_true"); p.add_argument("--detect")
    p.add_argument("--algorithm",choices=["base64","hex","url","rot13","caesar","xor","fernet","aes-gcm","aes-cbc"])
    p.add_argument("--input"); p.add_argument("--key"); p.add_argument("--shift",type=int,default=0)
    p.add_argument("--nonce"); p.add_argument("--iv"); p.add_argument("--tag"); p.add_argument("--output")
    return p

def run_cli(a):
    if a.detect is not None:
        print(json.dumps([x.to_dict() for x in detect(a.detect)],indent=2)); return 0
    if not a.algorithm or a.input is None: raise ValueError("--algorithm and --input are required.")
    data=Path(a.input[1:]).read_text(encoding="utf-8") if a.input.startswith("@") else a.input
    p={}
    if a.algorithm in ("xor","fernet"):
        if a.key is None: raise ValueError("--key is required.")
        p["key"]=a.key
    elif a.algorithm in ("aes-gcm","aes-cbc"):
        p["key"]=KeyManager.parse_key(a.key or "")
        if a.algorithm=="aes-gcm":
            p["nonce"]=bytes.fromhex(a.nonce or ""); p["tag"]=bytes.fromhex(a.tag) if a.tag else None
        else: p["iv"]=bytes.fromhex(a.iv or "")
    elif a.algorithm=="caesar": p["shift"]=a.shift
    result=DecryptEngine.run(a.algorithm,data,**p)
    if a.output:
        from utils.exporter import export_text
        export_text(a.output,result)
    else: print(result)
    return 0

def main():
    a=parser().parse_args()
    try:
        if a.cli or a.detect is not None: return run_cli(a)
        from PySide6.QtWidgets import QApplication
        from gui.main_window import MainWindow
        app=QApplication(sys.argv); win=MainWindow(); win.show(); return app.exec()
    except (CipherXError,ValueError,OSError,KeyError) as e:
        print(f"CipherX: {e}",file=sys.stderr); return 2

if __name__=="__main__": raise SystemExit(main())
