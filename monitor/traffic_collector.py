from datetime import datetime

from monitor.network_monitor import NetworkMonitor
from database.repository import TrafficRepository


class TrafficCollector:

    def __init__(self):

        self.monitor = NetworkMonitor()

        self.repository = TrafficRepository()

    def collect(self):

        data = self.monitor.get_speed()

        traffic_data = {
            "timestamp": datetime.now(),
            "interface": data.get("interface", "Unknown"),
            "download_bytes": data["download_bytes"],
            "upload_bytes": data["upload_bytes"],
            "download_speed": data["download"],
            "upload_speed": data["upload"],
            "total_download": data["total_download"],
            "total_upload": data["total_upload"],
        }

        record = self.repository.add(traffic_data)

        return record
