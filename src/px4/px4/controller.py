import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from mavros_msgs.srv import CommandBool, SetMode, CommandTOL
from geometry_msgs.msg import PoseStamped
from mavros_msgs.msg import State


class Controller(Node):
    def __init__(self):
        super().__init__("controller_node")

        self.current_state = State()
        self.current_z = 0.0
        self.start_time = None
        self.is_landing = False

        self.get_logger().info("Init Function running")

        self.position_publisher = self.create_publisher(
            PoseStamped, "/mavros/setpoint_position/local", 10
        )
        self.state_subscription = self.create_subscription(
            State, "/mavros/state", self.state_callback, 10
        )

        self.z_subscription = self.create_subscription(
            PoseStamped,
            "/mavros/local_position/pose",
            self.z_callback,
            qos_profile_sensor_data,
        )

        self.arming_client = self.create_client(CommandBool, "/mavros/cmd/arming")

        self.set_mode_client = self.create_client(SetMode, "/mavros/set_mode")

        self.land_client = self.create_client(CommandTOL, "/mavros/cmd/land")

        self.create_timer(0.05, self.controller)

    def state_callback(self, msg):
        self.current_state = msg

    def z_callback(self, msg):
        self.current_z = msg.pose.position.z

    def controller(self):
        position_request = PoseStamped()
        position_request.pose.position.x = 0.0
        position_request.pose.position.y = 0.0
        position_request.pose.position.z = 5.5
        self.position_publisher.publish(position_request)

        if not self.current_state.connected:
            return

        if not self.is_landing:
            if self.current_state.mode != "OFFBOARD":
                set_mode_request = SetMode.Request()
                set_mode_request.custom_mode = "OFFBOARD"
                self.set_mode_client.call_async(set_mode_request)

                self.get_logger().info("Offboard", once=True)

            elif not self.current_state.armed:
                arm_request = CommandBool.Request()
                arm_request.value = True
                self.arming_client.call_async(arm_request)

                self.get_logger().info("armed", once=True)

            else:
                self.get_logger().info("armed + offboard", once=True)

                if self.current_z >= 5.3:
                    # set hover start time
                    if self.start_time is None:
                        self.start_time = self.get_clock().now()

                    flight_time = self.get_clock().now() - self.start_time

                    # self.get_logger().info(f"{flight_time.nanoseconds}")

                    # landing logic
                    if flight_time.nanoseconds >= 5e9:
                        self.get_logger().info("5 Secs over")

                        land_request = CommandTOL.Request()
                        self.land_client.call_async(land_request)

                        self.is_landing = True


def main(args=None):
    rclpy.init(args=args)
    node = Controller()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
