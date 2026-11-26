from PySide6.QtWidgets import QPlainTextEdit, QLabel

class TextPanel(QPlainTextEdit):
    def __init__(self, placeholder, parent=None):
        super().__init__(parent); self.setPlaceholderText(placeholder)

class SectionLabel(QLabel):
    def __init__(self, text, parent=None):
        super().__init__(text,parent); self.setStyleSheet("font-weight:600;color:#93c5fd")
