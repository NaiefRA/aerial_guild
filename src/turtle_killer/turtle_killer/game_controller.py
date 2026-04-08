import rclpy
from rclpy.node import Node

from turtlesim.msg import Pose
from turtlesim.srv import Spawn, TeleportAbsolute, SetPen

import math
import random

class GameController(Node):
    def __init__(self):
        super().__init__("game_logic")

        self.player_position = None
        self.prey_position = Pose()
        self.distance = 0
        self.is_caught = False

        self.update_timer = 0.1

        self.kill_counter = 0

        self.prey_respawn_time = 6.0
        self.game_time = 30.0


        self.subscription = self.create_subscription(Pose, "/turtle1/pose", self.update_player_position, 10)


        self.spawning_client = self.create_client(Spawn, "/spawn") # create initial spawner
        self.teleporting_client = self.create_client(TeleportAbsolute, "/prey/teleport_absolute") # teleporter

        self.player_pen_client = self.create_client(SetPen, "/turtle1/set_pen")
        self.prey_pen_client = self.create_client(SetPen, "/prey/set_pen")

        self.spawn_prey()
        self.unset_pen()

        self.game_timer = self.create_timer(self.update_timer, self.game_loop)




    def update_player_position(self, msg):
        self.player_position = msg

    def game_loop(self):
        if(self.game_time > 0.0):
            self.game_time -= self.update_timer
            self.handle_catch()
            if(round(self.game_time, 1) % 1 == 0.0):
                self.get_logger().info(f"{round(self.game_time)}")  
            
        else:
            self.get_logger().info(f"Times Up! Final Kill Count = {self.kill_counter}")


    def handle_catch(self):
        self.distance = math.hypot((self.player_position.x - self.prey_position.x), (self.player_position.y - self.prey_position.y))
        self.is_caught = self.distance < 1.0 
        self.prey_respawn_time -= self.update_timer


        if(self.is_caught):
            self.kill_counter += 1
            self.prey_respawn_time = 6.0
            self.respawn_prey()
            self.get_logger().info("Caught Prey before Time")
            self.get_logger().info(f"Kill Count = {self.kill_counter}")


        if(self.prey_respawn_time <= 0.0):
            self.respawn_prey()
            self.prey_respawn_time = 6.0
            self.get_logger().info("Did Not Catch Prey In Time")

            

    def spawn_prey(self):
        while not self.spawning_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info("Waiting for spawn client")


        request = Spawn.Request()

        request.name = "prey"
        request.x = random.random() * 10
        request.y = random.random() * 10
        request.theta = 0.0

        self.prey_position.x = request.x
        self.prey_position.y = request.y


        self.spawning_client.call_async(request)

    def respawn_prey(self):
        request = TeleportAbsolute.Request()

        # set request body
        request.x = random.random() * 10
        request.y = random.random() * 10
        request.theta = 0.0

        self.prey_position.x = request.x
        self.prey_position.y = request.y

        # send request
        self.teleporting_client.call_async(request)





    def unset_pen(self):
        while not self.prey_pen_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info("Waiting for pen")

        request = SetPen.Request()

        request.off = 1

        self.prey_pen_client.call_async(request)
        self.player_pen_client.call_async(request)


        self.get_logger().info("Pen Unset")




def main(args = None):
    rclpy.init(args=args)

    game_logic = GameController()

    rclpy.spin(game_logic)

    rclpy.shutdown()

if __name__ == "__main__":
    main()