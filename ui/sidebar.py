from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QLabel,
)

from PySide6.QtCore import Qt


class Sidebar(QWidget):

    def __init__(self):
        super().__init__()

        self.setFixedWidth(220)
        self.setObjectName("sidebar")

        layout = QVBoxLayout(self)

        layout.setContentsMargins(15, 20, 15, 20)

        layout.setSpacing(10)

        # =========================
        # Logo
        # =========================

        logo = QLabel("🌐 NetWatch")

        logo.setAlignment(Qt.AlignCenter)

        logo.setStyleSheet("""
            font-size:22px;
            font-weight:bold;
            color:#89B4FA;
            margin-bottom:20px;
        """)

        layout.addWidget(logo)

        # =========================
        # Dashboard
        # =========================

        self.dashboardButton = QPushButton("🏠  Dashboard")

        # =========================
        # History
        # =========================

        self.historyButton = QPushButton("📊  History")

        # =========================
        # Statistics
        # =========================

        self.statisticsButton = QPushButton("📈  Statistics")

        # =========================
        # Export
        # =========================

        self.exportButton = QPushButton("📤  Export")

        # =========================
        # Settings
        # =========================

        self.settingsButton = QPushButton("⚙️  Settings")

        # =========================
        # About
        # =========================

        self.aboutButton = QPushButton("ℹ️  About")

        # =========================
        # Buttons
        # =========================

        buttons = [
            self.dashboardButton,
            self.historyButton,
            self.statisticsButton,
            self.exportButton,
            self.settingsButton,
            self.aboutButton,
        ]

        for button in buttons:

            button.setCursor(Qt.PointingHandCursor)

            button.setMinimumHeight(45)

            button.setStyleSheet("""
                QPushButton {
                    background-color: #313244;
                    color: #CDD6F4;
                    border: none;
                    border-radius: 10px;
                    padding: 10px;
                    text-align: left;
                    font-size: 14px;
                }

                QPushButton:hover {
                    background-color: #45475A;
                }

                QPushButton:pressed {
                    background-color: #89B4FA;
                    color: #11111B;
                }
            """)

            layout.addWidget(button)

        # فضای خالی پایین Sidebar

        layout.addStretch()
