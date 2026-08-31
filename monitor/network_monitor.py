import psutil
import time


class NetworkMonitor:

    def __init__(self):

        counters = psutil.net_io_counters()

        self.last_recv = counters.bytes_recv
        self.last_sent = counters.bytes_sent

        self.last_time = time.time()

    def get_speed(self):

        counters = psutil.net_io_counters()

        current_time = time.time()

        elapsed = current_time - self.last_time

        if elapsed <= 0:
            elapsed = 1

        # -------------------------
        # Bytes transferred
        # -------------------------

        download_bytes = counters.bytes_recv - self.last_recv

        upload_bytes = counters.bytes_sent - self.last_sent

        # -------------------------
        # Speed
        # -------------------------

        download_speed = download_bytes / elapsed

        upload_speed = upload_bytes / elapsed

        # -------------------------
        # Update counters
        # -------------------------

        self.last_recv = counters.bytes_recv
        self.last_sent = counters.bytes_sent

        self.last_time = current_time

        return {
            "interface": "All Interfaces",
            "download": download_speed,
            "upload": upload_speed,
            "download_bytes": download_bytes,
            "upload_bytes": upload_bytes,
            "total_download": counters.bytes_recv,
            "total_upload": counters.bytes_sent,
        }
