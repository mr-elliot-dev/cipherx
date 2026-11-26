import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

def get_logger():
    folder=Path.home()/".cipherx"
    folder.mkdir(mode=0o700,parents=True,exist_ok=True)
    log=logging.getLogger("cipherx")
    if not log.handlers:
        h=RotatingFileHandler(folder/"cipherx.log",maxBytes=500000,backupCount=2)
        h.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
        log.addHandler(h); log.setLevel(logging.INFO)
    return log
