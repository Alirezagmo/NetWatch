import psutil
import time


class NetworkMonitor:
    def __init__(self):
        capture_net_stat = psutil.net_io_counters()

        self.last_recv = capture_net_stat.bytes_recv
        self.last_sent = capture_net_stat.bytes_sent

        self.last_time = time.time()

    def get_speed(self):
            capture_net_stat = psutil.net_io_counters()
            current_time = time.time()

            elapsed = current_time - self.last_time

            download_speed = (capture_net_stat.bytes_recv - self.last_recv) / elapsed
            upload_speed = (capture_net_stat.bytes_sent - self.last_sent) / elapsed

            self.last_recv = capture_net_stat.bytes_recv
            self.last_sent = capture_net_stat.bytes_sent
            self.last_time = current_time

            return {
                "download": download_speed,
                "upload": upload_speed,
                "total_download": capture_net_stat.bytes_recv,
                "total_upload": capture_net_stat.bytes_sent,
            }
