#!/usr/bin/env python3
# scan_throttle.py
# subscribes to /scan and republishes at target_hz (/scan_throttled)

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
import time

class ScanThrottler(Node):
    def __init__(self):
        super().__init__('scan_throttler')
        self.target_hz = 8.0
        self.min_period = 1.0 / self.target_hz
        self.pub = self.create_publisher(LaserScan, '/scan_throttled', 10)
        self.sub = self.create_subscription(LaserScan, '/scan', self.cb, 100)
        self._last_pub_time = 0.0

    def cb(self, msg: LaserScan):
        now = time.time()
        if now - self._last_pub_time >= self.min_period:
            # forward message (stamp preserved)
            self.pub.publish(msg)
            self._last_pub_time = now

def main(args=None):
    rclpy.init(args=args)
    node = ScanThrottler()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

