from PySide6.QtWidgets import *
from PySide6.QtGui import QGuiApplication
from core.decrypt_engine import DecryptEngine
from core.detector import detect
from core.key_manager import KeyManager
from core.exceptions import CipherXError
from gui.widgets import TextPanel, SectionLabel
from gui.styles import DARK_STYLE
from utils import file_handler, exporter
from utils.logger import get_logger

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__(); self.setWindowTitle("CipherX – Advanced Decryption Toolkit"); self.resize(1100,760)
        self.history=[]; self.logger=get_logger(); self.build(); self.setStyleSheet(DARK_STYLE)
    def build(self):
        w=QWidget(); self.setCentralWidget(w); layout=QVBoxLayout(w)
        title=QLabel("CipherX"); title.setObjectName("heading"); layout.addWidget(title)
        layout.addWidget(QLabel("Explicit decoding and key-based decryption. Detection is heuristic, not proof."))
        grid=QGridLayout(); self.input=TextPanel("Paste ciphertext or encoded text…"); self.output=TextPanel("Plaintext output…"); self.output.setReadOnly(True)
        grid.addWidget(SectionLabel("INPUT"),0,0); grid.addWidget(SectionLabel("OUTPUT"),0,1)
        grid.addWidget(self.input,1,0); grid.addWidget(self.output,1,1); layout.addLayout(grid,1)
        row=QGridLayout(); self.alg=QComboBox()
        for label,val in [("Select algorithm",""),("Base64","base64"),("Hex","hex"),("URL","url"),("ROT13","rot13"),("Caesar","caesar"),("XOR","xor"),("Fernet","fernet"),("AES-GCM","aes-gcm"),("AES-CBC","aes-cbc"),("RSA-OAEP","rsa")]: self.alg.addItem(label,val)
        self.secret=QLineEdit(); self.secret.setEchoMode(QLineEdit.EchoMode.Password); self.secret.setPlaceholderText("Key / password (masked)")
        self.nonce=QLineEdit(); self.nonce.setPlaceholderText("GCM nonce hex"); self.iv=QLineEdit(); self.iv.setPlaceholderText("CBC IV hex")
        self.tag=QLineEdit(); self.tag.setPlaceholderText("Optional GCM tag hex")
        self.shift=QSpinBox(); self.shift.setRange(0,25); self.shift.setPrefix("Caesar shift ")
        self.pem=QLineEdit(); self.pem.setPlaceholderText("RSA private-key PEM path")
        row.addWidget(self.alg,0,0); row.addWidget(self.secret,0,1); row.addWidget(self.shift,0,2)
        row.addWidget(self.nonce,1,0); row.addWidget(self.iv,1,1); row.addWidget(self.tag,1,2); row.addWidget(self.pem,2,0,1,3); layout.addLayout(row)
        buttons=QHBoxLayout()
        actions=[("Import",self.import_file),("Import PEM",self.import_pem),("Detect Format",self.detect),("Decrypt",self.decrypt),("Copy",self.copy),("Export TXT",self.export_txt),("Export JSON",self.export_json),("Clear",self.clear)]
        for name,fn in actions:
            b=QPushButton(name); b.clicked.connect(fn); buttons.addWidget(b)
        layout.addLayout(buttons); self.progress=QProgressBar(); self.progress.setRange(0,1); layout.addWidget(self.progress)
        self.status=QLabel("Ready"); layout.addWidget(self.status)
    def import_file(self):
        path,_=QFileDialog.getOpenFileName(self,"Import","","Text/JSON (*.txt *.json);;All files (*)")
        if path:
            try: self.input.setPlainText(file_handler.read_json(path) if path.endswith(".json") else file_handler.read_text(path))
            except Exception as e: QMessageBox.warning(self,"CipherX",str(e))
    def import_pem(self):
        path,_=QFileDialog.getOpenFileName(self,"Private key","","PEM (*.pem *.key)")
        if path: self.pem.setText(path)
    def detect(self):
        QMessageBox.information(self,"Format detection","\n\n".join(f"{x.format} ({x.confidence:.0%})\n{x.explanation}\n{x.limitations}" for x in detect(self.input.toPlainText())))
    def decrypt(self):
        try:
            a=self.alg.currentData(); p={}
            if a in ("xor","fernet"): p["key"]=self.secret.text()
            elif a in ("aes-gcm","aes-cbc"):
                p["key"]=KeyManager.parse_key(self.secret.text())
                if a=="aes-gcm":
                    p["nonce"]=bytes.fromhex(self.nonce.text()); p["tag"]=bytes.fromhex(self.tag.text()) if self.tag.text() else None
                else: p["iv"]=bytes.fromhex(self.iv.text())
            elif a=="caesar": p["shift"]=self.shift.value()
            elif a=="rsa": p["private_key_pem"]=file_handler.read_bytes(self.pem.text()); p["scheme"]="oaep"
            result=DecryptEngine.run(a,self.input.toPlainText(),**p); self.output.setPlainText(result)
            self.history.append({"algorithm":a,"status":"success"}); self.history=self.history[-100:]; self.status.setText("Completed.")
        except Exception as e:
            self.logger.warning("Operation failed (%s)",type(e).__name__); self.history.append({"algorithm":self.alg.currentData(),"status":"failed"})
            QMessageBox.warning(self,"CipherX",str(e) if isinstance(e,(CipherXError,ValueError,KeyError)) else "Operation failed; check input and parameters.")
            self.status.setText("Failed.")
    def copy(self):
        QGuiApplication.clipboard().setText(self.output.toPlainText()); self.status.setText("Copied.")
    def export_txt(self):
        path,_=QFileDialog.getSaveFileName(self,"Export plaintext","plaintext.txt","Text (*.txt)")
        if path:
            try: exporter.export_text(path,self.output.toPlainText()); self.status.setText("Exported.")
            except Exception as e: QMessageBox.warning(self,"CipherX",str(e))
    def export_json(self):
        path,_=QFileDialog.getSaveFileName(self,"Export report","cipherx-report.json","JSON (*.json)")
        if path:
            try: exporter.export_report(path,{"history":self.history,"algorithm":self.alg.currentData()})
            except Exception as e: QMessageBox.warning(self,"CipherX",str(e))
    def clear(self):
        self.input.clear(); self.output.clear(); self.secret.clear(); self.nonce.clear(); self.iv.clear(); self.tag.clear(); self.status.setText("Cleared.")
