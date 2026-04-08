import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SubscriberNode(Node):
    def __init__(self):
        super().__init__("subscriber_node")

        self.get_logger().info("Initializing Subscriber Node")

        self.subscriber_ = self.create_subscription(String, "onlyfans", self.listener_callback, 10) # (DataType, "connection string", callback on msg recieve, QoS bs)

        self.get_logger().info("Listener Ready")

    def listener_callback(self, msg):
        self.get_logger().info(f"{msg.data}")

def main(args=None):
    rclpy.init(args=args)
    
    listener = SubscriberNode()

    rclpy.spin(listener)

    rclpy.shutdown()


if __name__ == "__main__":
    main()