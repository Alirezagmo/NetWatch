from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout

from PySide6.QtCore import Qt


class InfoCard(QFrame):

    def __init__(self, title, value, color="#89B4FA"):
        super().__init__()

        self.setObjectName("infoCard")

        layout = QVBoxLayout(self)

        self.titleLabel = QLabel(title)
        self.titleLabel.setObjectName("cardTitle")

        self.valueLabel = QLabel(value)
        self.valueLabel.setObjectName("cardValue")

        self.valueLabel.setAlignment(Qt.AlignCenter)

        # فقط رنگ مقدار را تغییر می‌دهیم
        self.valueLabel.setStyleSheet(f"""
            color:{color};
        """)

        layout.addWidget(self.titleLabel)
        layout.addStretch()
        layout.addWidget(self.valueLabel)
        layout.addStretch()

    # ===========================
    # بروزرسانی مقدار کارت
    # ===========================

    def setValue(self, value):
        self.valueLabel.setText(value)

    # ===========================
    # دریافت مقدار کارت
    # ===========================

    def value(self):
        return self.valueLabel.text()
