import rclpy
from rclpy.node import Node

from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint

from math import radians


class JointCommandPublisher(Node):

    def __init__(self):
        super().__init__('joint_command_publisher')

        self.joint_command_publisher = self.create_publisher(
            JointTrajectory,
            'joint_targets',
            10
        )

        # Wait briefly for subscriber connection, then publish once
        self.timer = self.create_timer(
            1.0,
            self.publish_joint_commands
        )

    def publish_joint_commands(self):

        joint_commands = JointTrajectory()

        joint_commands.joint_names = [
            'base_joint',
            'shoulder_joint',
            'elbow_joint',
            'wrist_rotate_joint',
            'wrist_pitch_joint',
            'gripper_joint'
        ]

        point = JointTrajectoryPoint()

        # ROS joint coordinates relative to HOME
        point.positions = [
            radians(10),   # base: 10 deg from home
            radians(0),    # shoulder
            radians(0),    # elbow
            radians(0),    # wrist rotate
            radians(0),    # wrist pitch
            radians(0)     # gripper
        ]

        joint_commands.points = [point]

        self.joint_command_publisher.publish(joint_commands)

        self.get_logger().info('Published joint target')

        # Stop publishing repeatedly
        self.timer.cancel()


def main(args=None):

    rclpy.init(args=args)

    node = JointCommandPublisher()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()