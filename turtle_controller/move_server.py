import math

import rclpy
import asyncio
from rclpy.node import Node
from rclpy.action import ActionServer
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose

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

    self.pos_subscription = self.create_subscription(
      Pose,
      'turtle1/pose',
      self.pose_callback,
      10
    )

    self.x: float
    self.y: float
    self.theta: float
    self.pose_recieved = False

  def pose_callback(self, msg):
    self.x = msg.x
    self.y = msg.y
    self.theta = msg.theta

    self.pose_recieved = True

  async def execute_callback(self, goal_handle):
    self.get_logger().info('Executing goal...')

    feedback_msg = MoveToTarget.Feedback()
    feedback_msg.distance_remaining = 0.0

    while not self.pose_recieved:
      await asyncio.sleep(0.1)

    x1 = round(goal_handle.request.x, 1)
    y1 = round(goal_handle.request.y, 1)

    x2 = round(self.x, 1)
    y2 = round(self.y, 1)

    # for i in range(2, 4):
    #   feedback_msg.distance_remaining = goal_handle.request.x*i + goal_handle.request.y*i
    #   self.get_logger().info('Feedback: {0}'.format(feedback_msg.distance_remaining))
    #   goal_handle.publish_feedback(feedback_msg)
    #   time.sleep(1)

    dist = math.sqrt(((x1-x2)*(x1-x2)) + ((y1-y2)*(y1-y2)))

    self.get_logger().info(f"(x1 - x2): {x1} - {x2} = {x1-x2} \n (y1 - y2): {y1} - {y2} = {y1-y2} \n Dist: {dist}")

    

    velocity = Twist()
    velocity.linear.x = 2.0
    velocity.angular.z = 0.0 # move in straight line

    self.velocity_publisher.publish(velocity)

    goal_handle.succeed()

    result = MoveToTarget.Result()
    result.message = feedback_msg.distance_remaining
    return result

def main(args=None):
  rclpy.init(args=args)
  turtle_action_server = MoveServer()

  rclpy.spin(turtle_action_server)

if __name__ == '__main__':
  main()