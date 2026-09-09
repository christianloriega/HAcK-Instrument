import rclpy
from rclpy.node import Node

from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from std_msgs.msg import Float64MultiArray

from math import radians


class MotionController(Node):

    def __init__(self):
        super().__init__('motion_controller')

        # Publishes smooth joint commands to the servo controller
        self.publisher = self.create_publisher(
            JointTrajectory,
            'joint_targets',
            10
        )

        # Receives desired joint targets from dashboard
        self.target_subscriber = self.create_subscription(
            Float64MultiArray,
            'joint_target_request',
            self.receive_target_request,
            10
        )

        self.joint_names = [
            'base_joint',
            'shoulder_joint',
            'elbow_joint',
            'wrist_rotate_joint',
            'wrist_pitch_joint',
            'gripper_joint'
        ]

        # Current ROS joint positions in degrees
        self.current_positions = [
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0
        ]

        # Desired ROS joint positions in degrees
        self.target_positions = self.current_positions.copy()

        # Max movement per timer update
        self.step_size = 1.0

        # 50 Hz motion update
        self.timer = self.create_timer(
            0.02,
            self.update_motion
        )

        self.get_logger().info('Motion controller started')


    def receive_target_request(self, msg):

        if len(msg.data) != 6:
            self.get_logger().warning(
                f'Expected 6 joint targets, received {len(msg.data)}'
            )
            return

        self.target_positions = list(msg.data)

        self.get_logger().info(
            f'New target: {self.target_positions}'
        )


    def move_toward_target(self, current, target):

        difference = target - current

        if abs(difference) <= self.step_size:
            return target

        if difference > 0:
            return current + self.step_size

        return current - self.step_size


    def update_motion(self):

        moving = False

        for i in range(6):

            current = self.current_positions[i]
            target = self.target_positions[i]

            new_position = self.move_toward_target(
                current,
                target
            )

            if new_position != current:
                moving = True

            self.current_positions[i] = new_position

        if moving:
            self.publish_positions()


    def publish_positions(self):

        msg = JointTrajectory()

        msg.joint_names = self.joint_names

        point = JointTrajectoryPoint()

        point.positions = [
            radians(angle)
            for angle in self.current_positions
        ]

        msg.points = [point]

        self.publisher.publish(msg)


def main(args=None):

    rclpy.init(args=args)

    node = MotionController()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()