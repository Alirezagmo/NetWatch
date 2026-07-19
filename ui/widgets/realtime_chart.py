from PySide6.QtWidgets import QWidget, QVBoxLayout
import pyqtgraph as pg


class RealtimeChart(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        self.graph = pg.PlotWidget()

        layout.addWidget(self.graph)

        self.graph.setBackground("#313244")
        self.graph.showGrid(x=True, y=True)

        self.graph.hideButtons()

        self.graph.setMenuEnabled(False)

        axis_pen = pg.mkPen("#CDD6F4")

        self.graph.getAxis("left").setPen(axis_pen)
        self.graph.getAxis("bottom").setPen(axis_pen)

        self.graph.setLabel(
            "left",
            "Speed (Mbps)",
        )

        self.graph.setLabel(
            "bottom",
            "Time (s)",
        )

        self.download_curve = self.graph.plot(
            pen=pg.mkPen("#89B4FA", width=3), name="Download"
        )

        self.upload_curve = self.graph.plot(
            pen=pg.mkPen("#A6E3A1", width=3), name="Upload"
        )
    
        self.download_data = []
        self.upload_data = []

        def update_chart(self, download_speed, upload_speed):
            self.download_data.append(download_speed)
            self.upload_data.append(upload_speed)

            if len(self.download_data) > 60:
                self.download_data.pop(0)

            if len(self.upload_data) > 60:
                self.upload_data.pop(0)
                
            self.download_curve.setData(self.download_data)
            self.upload_curve.setData(self.upload_data)
