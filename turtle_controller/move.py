import random
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class TurtleController(Node):

    def __init__(self):
        super().__init__('turtle_controller')

        self.publisher = self.create_publisher(
            Twist,
            '/turtle1/cmd_vel',
            10
        )

        self.timer = self.create_timer(1.5, self.move_turtle)
        self.declare_parameter('linear_speed', 4.0)
        self.declare_parameter('angular_speed', 3.0)

    def move_turtle(self):
        msg = Twist()

        linX = float(random.randint(1, 10))
        angZ = float(random.randint(1, 10))
        msg.linear.x = self.get_parameter('linear_speed').value
        msg.angular.z = self.get_parameter('angular_speed').value

        self.publisher.publish(msg)
        self.get_logger().info('Moving turtle')


def main(args=None):
    rclpy.init(args=args)

    node = TurtleController()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
