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

        layout = QVBoxLayout(self)
        layout.setContentsMargins(15, 20, 15, 20)
        layout.setSpacing(10)

        logo = QLabel("🌐 NetWatch")

        logo.setAlignment(Qt.AlignCenter)
        logo.setStyleSheet("""
                           font-size:22px;
                           font-weight:bold;
                           color:#89B4FA;
                           margin-bottom:20px;
                           """)
        layout.addWidget(logo)

        menus = [
            ("🏠 Dashboard"),
            ("📊 Reports"),
            ("📈 Statistics"),
            ("📤 Exports"),
            ("⚙️ Settings"),
            ("! About"),
        ]

        for menu in menus:
            button = QPushButton(menu)

            button.setCursor(Qt.PointingHandCursor)

            button.setStyleSheet("""
                              QPushButton{
                              background-color:#313244;
                              color:#CDD6F4;
                              border: none
                              border-radius: 10px;
                              padding: 10px;
                              text-align: left;
                              font-size:14px;
                              }
                              QPushButton:hover {
                              background-color:#45475A;
                              }
                              QPushButton: pressed {
                              background:#89B4FA;
                              color: black;
                              }
                              """)
            layout.addWidget(button)
        layout.addStretch()
        self.setStyleSheet("""
                background:#181825
                                 """)
