import rclpy
from rclpy.node import Node
from rclpy.parameter_client import AsyncParameterClient
from geometry_msgs.msg import Twist
import random



class ChangeColor(Node):
  def __init__(self):
    super().__init__('bg_color')

    self.publisher = self.create_publisher(Twist, 'bg_color', 10)
    self.timer = self.create_timer(0.5, self.change_bg)

  def change_bg(self):
    client = AsyncParameterClient(self, '/turtlesim')
    r_val = random.randint(1, 255)

    client.set_parameters([
      rclpy.parameter.Parameter(
        'background_r',
        value=r_val
      )
    ])

def main(args=None):
  rclpy.init(args=args)

  node = ChangeColor()
  rclpy.spin(node)
  node.destroy_node()
  rclpy.shutdown()

if __name__=='__main__':
  main()



