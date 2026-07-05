#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray
import sys, termios, tty

class CameraTeleop(Node):
    def __init__(self):
        super().__init__('camera_teleop')
        self.pub = self.create_publisher(Float64MultiArray, '/camera_controller/commands', 10)
        self.pan = 0.0
        self.tilt = 0.0
        self.step = 0.1

    def publish(self):
        msg = Float64MultiArray()
        msg.data = [self.pan, self.tilt]
        self.pub.publish(msg)

def get_key():
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    tty.setraw(fd)
    key = sys.stdin.read(1)
    termios.tcsetattr(fd, termios.TCSADRAIN, old)
    return key

def main():
    rclpy.init()
    node = CameraTeleop()
    print("a/d: pan left/right | w/s: tilt up/down | q: quit")
    try:
        while True:
            key = get_key()
            if key == 'a':
                node.pan += node.step
            elif key == 'd':
                node.pan -= node.step
            elif key == 'w':
                node.tilt = min(node.tilt + node.step, 0.785)
            elif key == 's':
                node.tilt = max(node.tilt - node.step, -0.785)
            elif key == 'q':
                break
            node.publish()
            print(f"pan={node.pan:.2f} tilt={node.tilt:.2f}")
    finally:
        rclpy.shutdown()

if __name__ == '__main__':
    main()