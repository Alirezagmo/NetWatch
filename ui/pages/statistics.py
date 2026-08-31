from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton
)

from database.repository import TrafficRepository
from utils.formatter import format_speed


class StatisticsPage(QWidget):

    def __init__(self):

        super().__init__()

        self.repository = TrafficRepository()

        # =================================
        # Main Layout
        # =================================

        layout = QVBoxLayout(self)

        # =================================
        # Title
        # =================================

        title = QLabel("Statistics")

        title.setObjectName("pageTitle")

        layout.addWidget(title)

        # =================================
        # Refresh Button
        # =================================

        self.refreshButton = QPushButton(
            "🔄 Refresh"
        )

        self.refreshButton.clicked.connect(
            self.load_statistics
        )

        layout.addWidget(
            self.refreshButton
        )

        # =================================
        # Cards Row 1
        # =================================

        row1 = QHBoxLayout()

        self.totalDownload = self.create_card(
            "Total Download",
            "0 B",
            "#89B4FA"
        )

        self.totalUpload = self.create_card(
            "Total Upload",
            "0 B",
            "#A6E3A1"
        )

        row1.addWidget(
            self.totalDownload
        )

        row1.addWidget(
            self.totalUpload
        )

        layout.addLayout(row1)

        # =================================
        # Cards Row 2
        # =================================

        row2 = QHBoxLayout()

        self.avgDownload = self.create_card(
            "Average Download",
            "0 B/s",
            "#F9E2AF"
        )

        self.avgUpload = self.create_card(
            "Average Upload",
            "0 B/s",
            "#F5C2E7"
        )

        row2.addWidget(
            self.avgDownload
        )

        row2.addWidget(
            self.avgUpload
        )

        layout.addLayout(row2)

        # =================================
        # Cards Row 3
        # =================================

        row3 = QHBoxLayout()

        self.maxDownload = self.create_card(
            "Maximum Download",
            "0 B/s",
            "#F38BA8"
        )

        self.maxUpload = self.create_card(
            "Maximum Upload",
            "0 B/s",
            "#FAB387"
        )

        row3.addWidget(
            self.maxDownload
        )

        row3.addWidget(
            self.maxUpload
        )

        layout.addLayout(row3)

        layout.addStretch()

        # =================================
        # Initial Load
        # =================================

        self.load_statistics()

    # =====================================
    # Create Card
    # =====================================

    def create_card(
        self,
        title,
        value,
        color
    ):

        card = QWidget()

        card.setObjectName(
            "statisticsCard"
        )

        cardLayout = QVBoxLayout(
            card
        )

        titleLabel = QLabel(title)

        titleLabel.setStyleSheet("""
            font-size:14px;
            color:#A6ADC8;
        """)

        valueLabel = QLabel(value)

        valueLabel.setStyleSheet(f"""
            font-size:24px;
            font-weight:bold;
            color:{color};
        """)

        cardLayout.addWidget(
            titleLabel
        )

        cardLayout.addWidget(
            valueLabel
        )

        # نگهداری reference
        card.valueLabel = valueLabel

        return card

    # =====================================
    # Load Statistics
    # =====================================

    def load_statistics(self):

        data = self.repository.get_statistics(
            days=1
        )

        # Total

        self.totalDownload.valueLabel.setText(
            self.format_bytes(
                data["total_download"]
            )
        )

        self.totalUpload.valueLabel.setText(
            self.format_bytes(
                data["total_upload"]
            )
        )

        # Average

        self.avgDownload.valueLabel.setText(
            format_speed(
                data["avg_download"]
            )
        )

        self.avgUpload.valueLabel.setText(
            format_speed(
                data["avg_upload"]
            )
        )

        # Maximum

        self.maxDownload.valueLabel.setText(
            format_speed(
                data["max_download"]
            )
        )

        self.maxUpload.valueLabel.setText(
            format_speed(
                data["max_upload"]
            )
        )

    # =====================================
    # Format Bytes
    # =====================================

    def format_bytes(self, value):

        units = [
            "B",
            "KB",
            "MB",
            "GB",
            "TB"
        ]

        index = 0

        while (
            value >= 1024
            and index < len(units) - 1
        ):

            value /= 1024

            index += 1

        return f"{value:.2f} {units[index]}"