from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView
)

from database.repository import TrafficRepository
from utils.formatter import format_speed


class HistoryPage(QWidget):
    def __init__(self):
        super().__init__()

        self.repository = TrafficRepository()

        layout = QVBoxLayout(self)

        # [Title] #
        title = QLabel("Traffic History")

        title.setObjectName("pageTitle")

        layout.addWidget(title)

        # [Table] #

        self.table = QTableWidget()

        self.table.setColumnCount(5)

        self.table.setHorizontalHeaderLabels(
            ["Date", "Time", "Interface", "Download", "Upload"]
        )

        # [Header Sizing] #
        header = self.table.horizontalHeader()

        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

        self.table.verticalHeader().setVisible(False)

        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)

        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)

        layout.addWidget(self.table)

        # [Load Data] #

        self.load_data()

        # [Load Database Records] #

    def load_data(self):
        records = self.repository.get_recent(limit=200)

        self.table.setRowCount(len(records))

        for row, record in enumerate(records):
            timestamp = record.timestamp

            # Date
            self.table.setItem(row, 0, QTableWidgetItem(timestamp.strftime("%Y-%m-%d")))

            # Time
            self.table.setItem(row, 1, QTableWidgetItem(timestamp.strftime("%H:%M:%S")))
            # Interface

            self.table.setItem(row, 2, QTableWidgetItem(record.interface))

            # Download
            self.table.setItem(
                row, 3, QTableWidgetItem(format_speed(record.download_speed) + "/s")
            )

            # Upload
            self.table.setItem(
                row, 4, QTableWidgetItem(format_speed(record.upload_speed) + "/s")
            )
