from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QStackedWidget,
)

from ui.sidebar import Sidebar

from ui.pages.dashboard import DashboardPage
from ui.pages.history import HistoryPage


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        # =========================
        # Window
        # =========================

        self.setWindowTitle("NetWatch")

        self.resize(1400, 850)

        # =========================
        # Central Widget
        # =========================

        centralWidget = QWidget()

        self.setCentralWidget(
            centralWidget
        )

        # =========================
        # Main Layout
        # =========================

        mainLayout = QHBoxLayout(
            centralWidget
        )

        mainLayout.setContentsMargins(
            0, 0, 0, 0
        )

        mainLayout.setSpacing(0)

        # =========================
        # Sidebar
        # =========================

        self.sidebar = Sidebar()

        mainLayout.addWidget(
            self.sidebar
        )

        # =========================
        # Pages
        # =========================

        self.pages = QStackedWidget()

        mainLayout.addWidget(
            self.pages,
            1
        )

        # =========================
        # Dashboard
        # =========================

        self.dashboard = DashboardPage()

        self.pages.addWidget(
            self.dashboard
        )

        # =========================
        # History
        # =========================

        self.history = HistoryPage()

        self.pages.addWidget(
            self.history
        )

        # =========================
        # Sidebar Connections
        # =========================

        self.sidebar.dashboardButton.clicked.connect(
            self.show_dashboard
        )

        self.sidebar.historyButton.clicked.connect(
            self.show_history
        )

        # =========================
        # Default Page
        # =========================

        self.pages.setCurrentWidget(
            self.dashboard
        )

    # =====================================
    # Dashboard
    # =====================================

    def show_dashboard(self):

        self.pages.setCurrentWidget(
            self.dashboard
        )

    # =====================================
    # History
    # =====================================

    def show_history(self):

        # Refresh database records
        self.history.load_data()

        self.pages.setCurrentWidget(
            self.history
        )