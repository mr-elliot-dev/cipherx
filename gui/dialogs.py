from PySide6.QtWidgets import QMessageBox

def show_error(parent, message): QMessageBox.warning(parent,"CipherX",message)
def show_info(parent, message): QMessageBox.information(parent,"CipherX",message)
