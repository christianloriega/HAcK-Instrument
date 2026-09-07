import sys
import math
import time

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QGridLayout,
    QVBoxLayout,
    QLabel
)

import pyqtgraph as pg


class JointPlot(QWidget):

    def __init__(self, joint_name):
        super().__init__()

        self.joint_name = joint_name

        layout = QVBoxLayout()
        self.setLayout(layout)

        self.title = QLabel(joint_name)
        layout.addWidget(self.title)

        self.angle_label = QLabel("Angle: 0.0 deg")
        layout.addWidget(self.angle_label)

        self.graph = pg.PlotWidget()
        self.graph.setLabel("left", "Angle", units="deg")
        self.graph.setLabel("bottom", "Time", units="s")
        self.graph.showGrid(x=True, y=True)

        layout.addWidget(self.graph)

        self.curve = self.graph.plot()

        self.time_data = []
        self.angle_data = []

    def update_plot(self, current_time, angle):

        self.time_data.append(current_time)
        self.angle_data.append(angle)

        self.time_data = self.time_data[-200:]
        self.angle_data = self.angle_data[-200:]

        self.curve.setData(self.time_data, self.angle_data)

        self.angle_label.setText(f"Angle: {angle:.1f} deg")


class ArmDashboard(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Robotic Arm Dashboard")
        self.resize(1200, 800)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QGridLayout()
        central_widget.setLayout(layout)

        self.base_plot = JointPlot("Base Joint")
        self.shoulder_plot = JointPlot("Shoulder Joint")
        self.elbow_plot = JointPlot("Elbow Joint")
        self.wrist_rotate_plot = JointPlot("Wrist Rotate Joint")
        self.wrist_pitch_plot = JointPlot("Wrist Pitch Joint")
        self.gripper_plot = JointPlot("Gripper Joint")

        layout.addWidget(self.base_plot, 0, 0)
        layout.addWidget(self.shoulder_plot, 0, 1)

        layout.addWidget(self.elbow_plot, 1, 0)
        layout.addWidget(self.wrist_rotate_plot, 1, 1)

        layout.addWidget(self.wrist_pitch_plot, 2, 0)
        layout.addWidget(self.gripper_plot, 2, 1)

        self.start_time = time.time()

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_data)
        self.timer.start(50)

    def update_data(self):

        current_time = time.time() - self.start_time

        # Simulated ROS joint angles in degrees.
        # 0 degrees represents each joint's ROS home position.
        angles = {
            "base_joint": 90 * math.sin(current_time),
            "shoulder_joint": 45 * math.sin(current_time + 0.5),
            "elbow_joint": 60 * math.sin(current_time + 1.0),
            "wrist_rotate_joint": 70 * math.sin(current_time + 1.5),
            "wrist_pitch_joint": 45 * math.sin(current_time + 2.0),
            "gripper_joint": 30 * math.sin(current_time + 2.5)
        }

        self.update_joint_angles(angles)

    def update_joint_angles(self, angles):

        current_time = time.time() - self.start_time

        self.base_plot.update_plot(
            current_time,
            angles["base_joint"]
        )

        self.shoulder_plot.update_plot(
            current_time,
            angles["shoulder_joint"]
        )

        self.elbow_plot.update_plot(
            current_time,
            angles["elbow_joint"]
        )

        self.wrist_rotate_plot.update_plot(
            current_time,
            angles["wrist_rotate_joint"]
        )

        self.wrist_pitch_plot.update_plot(
            current_time,
            angles["wrist_pitch_joint"]
        )

        self.gripper_plot.update_plot(
            current_time,
            angles["gripper_joint"]
        )


app = QApplication(sys.argv)

window = ArmDashboard()
window.show()

sys.exit(app.exec())