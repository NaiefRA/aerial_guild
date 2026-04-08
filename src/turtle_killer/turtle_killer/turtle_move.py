import rclpy
from rclpy.node import Node

from geometry_msgs.msg import Twist

class TurtleController(Node):
    def __init__(self):
        super().__init__("turtle_controller")

        self.publisher_ = self.create_publisher(Twist, "/turtle1/cmd_vel", 10)

        # create timer that runs the callback
        self.timer = self.create_timer(0.01, self.move_turtle)

        self.get_logger().info("Turtle Controller Starting...")

    def move_turtle(self):
        msg = Twist()

        msg.linear.x = 2.0
        msg.angular.z = 1.5

        self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)

    turtle_mover = TurtleController()

    rclpy.spin(turtle_mover)

    rclpy.shutdown()


if __name__ == "__main__":
    main()
    