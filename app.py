import sys
from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow
from database.database import engine
from database.models import Base

# create database
Base.metadata.create_all(bind=engine)

# QApplication
app = QApplication(sys.argv)

# Main Window
window = MainWindow()
window.show()

# Load Styles
with open("assets/style.qss", "r", encoding="utf-8") as f:
    app.setStyleSheet(f.read())
    
# Run
sys.exit(app.exec())