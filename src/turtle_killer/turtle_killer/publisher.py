import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class PublisherNode(Node): # this creates a new class, starting with the base of Node (like forking Node in a way)
    def __init__(self): # we are overriding the base __init__ function of Node with our own
        super().__init__('publisher_node') # we still want the __init__ of the Node, just with our own additions so we run the original __init__ code first

        self.get_logger().info("Initializing the publisher")

        self.publisher_ = self.create_publisher(String, "onlyfans", 10) # create_publisher(DataType, "connection string", some QoS bs) 

        self.count = 0

        self.timer = self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        msg_array = ["Never", "Gonna", "Give", "You", "Up"]

        publish_value = String()

        publish_value.data = msg_array[self.count%5]

        self.get_logger().info(f"This is the timer callback No.{self.count} with message {publish_value.data}")
        self.count += 1

        self.publisher_.publish(publish_value)


def main(args=None):
    rclpy.init(args=args)

    my_node = PublisherNode() # create

    rclpy.spin(my_node)

    my_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()