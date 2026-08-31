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
from monitor.traffic_collector import TrafficCollector

from utils.formatter import format_speed


class DashboardPage(QWidget):

    def __init__(self):
        super().__init__()

        # =========================
        # Network Monitor
        # =========================

        self.monitor = NetworkMonitor()

        # =========================
        # Database Collector
        # =========================

        self.collector = TrafficCollector()

        # =========================
        # Main Layout
        # =========================

        layout = QVBoxLayout(self)

        # =========================
        # Title
        # =========================

        title = QLabel("Dashboard")
        title.setObjectName("pageTitle")

        layout.addWidget(title)

        # =========================
        # Cards
        # =========================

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

        cardsLayout.addWidget(
            self.downloadCard
        )

        cardsLayout.addWidget(
            self.uploadCard
        )

        cardsLayout.addWidget(
            self.todayCard
        )

        cardsLayout.addWidget(
            self.totalCard
        )

        layout.addLayout(cardsLayout)

        # =========================
        # Realtime Chart
        # =========================

        self.chart = RealtimeChart()

        layout.addWidget(self.chart)

        # =========================
        # UI Timer
        # =========================

        self.uiTimer = QTimer()

        self.uiTimer.timeout.connect(
            self.update_network
        )

        self.uiTimer.start(1000)

        # =========================
        # Database Timer
        # =========================

        self.databaseTimer = QTimer()

        self.databaseTimer.timeout.connect(
            self.save_traffic
        )

        self.databaseTimer.start(30000)

    # =====================================
    # Update UI
    # =====================================

    def update_network(self):

        data = self.monitor.get_speed()

        # Download

        self.downloadCard.setValue(
            format_speed(data["download"])
        )

        # Upload

        self.uploadCard.setValue(
            format_speed(data["upload"])
        )

        # Realtime Chart

        self.chart.update_chart(
            data["download"] / (1024 * 1024),
            data["upload"] / (1024 * 1024)
        )

    # =====================================
    # Save Traffic
    # =====================================

    def save_traffic(self):

        try:

            self.collector.collect()

            print("Traffic saved to database.")

        except Exception as error:

            print(
                "Database error:",
                error
            )