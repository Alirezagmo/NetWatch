from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout
)

from PySide6.QtCore import QTimer

from ui.widgets.info_card import InfoCard
from ui.widgets.realtime_chart import RealtimeChart

from monitor.network_monitor import NetworkMonitor
from utils.formatter import format_speed


class DashboardPage(QWidget):

    def __init__(self):
        super().__init__()

        self.monitor = NetworkMonitor()

        layout = QVBoxLayout(self)

        # ---------- Title ----------

        title = QLabel("Dashboard")
        title.setObjectName("pageTitle")

        layout.addWidget(title)

        # ---------- Cards ----------

        cardsLayout = QHBoxLayout()

        self.downloadCard = InfoCard(
            "Download Speed",
            "0 B/s"
        )

        self.uploadCard = InfoCard(
            "Upload Speed",
            "0 B/s",
            "#A6E3A1"
        )

        self.todayCard = InfoCard(
            "Today's Usage",
            "0 B",
            "#F9E2AF"
        )

        self.totalCard = InfoCard(
            "Total Usage",
            "0 B",
            "#F38BA8"
        )

        cardsLayout.addWidget(self.downloadCard)
        cardsLayout.addWidget(self.uploadCard)
        cardsLayout.addWidget(self.todayCard)
        cardsLayout.addWidget(self.totalCard)

        layout.addLayout(cardsLayout)

        # ---------- Chart ----------

        self.chart = RealtimeChart()

        layout.addWidget(self.chart)

        layout.addStretch()

        # ---------- Timer ----------

        self.timer = QTimer()

        self.timer.timeout.connect(self.update_network)

        self.timer.start(1000)

    def update_network(self):

        data = self.monitor.get_speed()

        # بروزرسانی کارت ها

        self.downloadCard.setValue(
            format_speed(data["download"])
        )

        self.uploadCard.setValue(
            format_speed(data["upload"])
        )

        self.todayCard.setValue(
            format_speed(data["total_download"])
        )

        total = (
            data["total_download"] +
            data["total_upload"]
        )

        self.totalCard.setValue(
            format_speed(total)
        )

        # بروزرسانی نمودار

        self.chart.update_chart(
            data["download"] / (1024 * 1024),
            data["upload"] / (1024 * 1024)
        )