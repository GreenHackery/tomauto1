#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray


class CameraCommander(Node):
    """
    Programmatic camera control node.
    Exposes simple methods to set pan/tilt, which get published
    to /camera_controller/commands for the JointGroupPositionController.
    """

    def __init__(self):
        super().__init__('greenhackery_camera_commander')
        self.pub = self.create_publisher(
            Float64MultiArray, '/camera_controller/commands', 10)
        self.pan = 0.0
        self.tilt = 0.0
        self.tilt_min = -0.785
        self.tilt_max = 0.785

        # Subscribe to external commands: [pan, tilt] in radians
        self.sub = self.create_subscription(
            Float64MultiArray, '/camera_teleop/set_position',
            self.on_set_position, 10)

    def on_set_position(self, msg: Float64MultiArray):
        if len(msg.data) != 2:
            self.get_logger().warn('Expected [pan, tilt], got: %s' % str(msg.data))
            return
        self.set_position(msg.data[0], msg.data[1])

    def set_position(self, pan: float, tilt: float):
        self.pan = pan
        self.tilt = max(self.tilt_min, min(self.tilt_max, tilt))
        self._publish()

    def pan_by(self, delta: float):
        self.pan += delta
        self._publish()

    def tilt_by(self, delta: float):
        self.tilt = max(self.tilt_min, min(self.tilt_max, self.tilt + delta))
        self._publish()

    def _publish(self):
        msg = Float64MultiArray()
        msg.data = [self.pan, self.tilt]
        self.pub.publish(msg)
        self.get_logger().info(f'pan={self.pan:.2f} tilt={self.tilt:.2f}')


def main():
    rclpy.init()
    node = CameraCommander()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()