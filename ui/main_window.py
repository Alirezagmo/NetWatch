from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QStackedWidget
)

from ui.sidebar import Sidebar
from ui.pages.dashboard import DashboardPage


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("NetWatch")

        self.resize(1450,850)

        central = QWidget()

        self.setCentralWidget(central)

        layout = QHBoxLayout(central)

        self.sidebar = Sidebar()

        layout.addWidget(self.sidebar)

        self.pages = QStackedWidget()

        layout.addWidget(self.pages,1)

        self.dashboard = DashboardPage()

        self.pages.addWidget(self.dashboard)