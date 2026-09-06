import sys
import math
import time

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel

import pyqtgraph as pg

class ArmDashboard(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Robotic Arm Dashboard")
        self.resize(900, 600)

        # Main widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout()
        central_widget.setLayout(layout)

        # Title
        title = QLabel("Base Joint Telemetry")
        layout.addWidget(title)

        self.angle_label = QLabel("Angle: 0.0 deg")
        layout.addWidget(self.angle_label)

        # Graph
        self.graph = pg.PlotWidget()
        self.graph.setTitle("Base Joint Angle vs Time")
        self.graph.setLabel("left", "Angle", units="deg")
        self.graph.setLabel("bottom", "Time", units="s")
        self.graph.showGrid(x=True, y=True)

        layout.addWidget(self.graph)

        # Line on graph
        self.curve = self.graph.plot()

        # Data storage
        self.time_data = []
        self.angle_data = []

        self.start_time = time.time()

        # Timer controls how often graph updates
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_data)
        self.timer.start(50) # in milliseconds

    def update_data(self):

        current_time = time.time() - self.start_time

        # Simulated servo angle
        angle = 135 + 90 * math.sin(current_time)

        self.time_data.append(current_time)
        self.angle_data.append(angle)

        # Use only the latest 200 points
        self.time_data = self.time_data[-200:]
        self.angle_data = self.angle_data[-200:]

        # Update graph
        self.curve.setData(self.time_data, self.angle_data)

        # Update displated angle
        self.angle_label.setText(f"Angle: {angle:.1f} deg")

app = QApplication(sys.argv)

window = ArmDashboard()
window.show()

sys.exit(app.exec())