import rclpy
import asyncio
from rclpy.node import Node
from rclpy.action import ActionServer
from rclpy.executors import ExternalShutdownException
from geometry_msgs.msg import Twist

from turtle_interfaces.action import MoveToTarget


class MoveServer(Node):
  def __init__(self):
    super().__init__('move_server')

    self._action_server = ActionServer(
      self,
      MoveToTarget,
      'move_to_target',
      self.execute_callback
    )

    self.velocity_publisher = self.create_publisher(
      Twist,
      'turtle1/cmd_vel',
      10
    )

    self.pos_subscriber = self.create_subscription(
      Twist,
      'turtle1/pos',
      self.position_check,
      10
    )

  def position_check(self, ac):
    msg = Twist()

  async def execute_callback(self, goal_handle):
    self.get_logger().info('Executing goal...')

    print(goal_handle.request)

    velocity = Twist()
    velocity.linear.x = 2.0
    velocity.angular.z = 0.0 # move in straight line

    for _ in range(30):
      self.velocity_publisher.publish(velocity)
      await asyncio.sleep(0.1)

    velocity.linear.x = 0.0
    velocity.angular.z = 0.0

    self.velocity_publisher.publish(velocity)

    result = MoveToTarget.Result()
    goal_handle.succeed()
    return result

def main(args=None):
  rclpy.init(args=args)
  turtle_action_server = MoveServer()

  rclpy.spin(turtle_action_server)

if __name__ == '__main__':
  main()