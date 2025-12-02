#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
import math

class ScanFix(Node):
    def __init__(self):
        super().__init__("scan_fix_node")

        self.subscription = self.create_subscription(
            LaserScan,
            "/scan",
            self.callback,
            10
        )

        self.publisher = self.create_publisher(
            LaserScan,
            "/scan_fixed",
            10
        )

        self.get_logger().info("Scan Fix Node started (publishing /scan_fixed)")

    def callback(self, msg):
        new_msg = LaserScan()
        new_msg = msg

        fixed_ranges = []
        for r in msg.ranges:
            if r == 0.0 or math.isnan(r):
                fixed_ranges.append(float("inf"))
            else:
                fixed_ranges.append(r)

        new_msg.ranges = fixed_ranges
        self.publisher.publish(new_msg)


def main(args=None):
    rclpy.init(args=args)
    node = ScanFix()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
