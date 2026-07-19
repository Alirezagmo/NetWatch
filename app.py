import sys
from PySide6.QtWidgets import QApplication

from ui.main_window import MainWindow

app = QApplication(sys.argv)

window = MainWindow()
window.show()

with open("assets/style.qss", "r", encoding="utf-8") as f:
    app.setStyleSheet(f.read())
    
sys.exit(app.exec())