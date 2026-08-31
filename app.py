import sys
from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow
from database.database import engine
from database.models import Base

app = QApplication(sys.argv)

window = MainWindow()
window.show()

with open("assets/style.qss", "r", encoding="utf-8") as f:
    app.setStyleSheet(f.read())
    
Base.metadata.create_all(bind=engine)
sys.exit(app.exec())