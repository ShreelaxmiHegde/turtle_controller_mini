import math
import time
import rclpy
import asyncio
from rclpy.node import Node
from rclpy.action import ActionServer
from rclpy.executors import MultiThreadedExecutor
from rclpy.callback_groups import ReentrantCallbackGroup
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose

from turtle_interfaces.action import MoveToTarget


class MoveServer(Node):
  def __init__(self):
    super().__init__('move_server')

    self.callback_group = ReentrantCallbackGroup()

    self._action_server = ActionServer(
      self,
      MoveToTarget,
      'move_to_target',
      self.execute_callback,
      callback_group=self.callback_group
    )

    self.velocity_publisher = self.create_publisher(
      Twist,
      'turtle1/cmd_vel',
      10
    )

    self.pose_subscription = self.create_subscription(
      Pose,
      'turtle1/pose',
      self.pose_callback,
      10,
      callback_group=self.callback_group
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

    while not self.pose_recieved:
      await asyncio.sleep(0.1)

    target_x = round(goal_handle.request.x, 1)
    target_y = round(goal_handle.request.y, 1)

    feedback_msg = MoveToTarget.Feedback()
    velocity = Twist()

    self.get_logger().info('calculating... running..')

    while True:
      dx = target_x - self.x
      dy = target_y - self.y

      distance = math.hypot(dx, dy)
      desired_angle = math.atan2(dy, dx)
      angular_err = math.atan2(
        math.sin(desired_angle - self.theta),
        math.cos(desired_angle - self.theta)
      )

      # reached target
      if distance < 0.1:
        break

      # velocity calculation
      if abs(angular_err) > 0.15:
        velocity.linear.x = 0.0
        velocity.angular.z = max(-2.0, 4.0*angular_err)
      else:
        velocity.linear.x = min(2.0, 1.5*distance)
        velocity.angular.z = max(-2.0, min(2.0, 3.0*angular_err))

      # publish velocity
      self.velocity_publisher.publish(velocity)

      # send feedback
      feedback_msg.distance_remaining = distance
      goal_handle.publish_feedback(feedback_msg)

      self.get_logger().info(f"\nx: {self.x}, y: {self.y} \nDist: {distance}")

      time.sleep(0.05)

    # stop turtle
    velocity.linear.x = 0.0
    velocity.angular.z = 0.0
    self.velocity_publisher.publish(velocity)

    goal_handle.succeed()

    result = MoveToTarget.Result()
    result.message = f"Turtle reached the goal"
    result.success = True
    return result

def main(args=None):
  rclpy.init(args=args)
  node = MoveServer()

  executor = MultiThreadedExecutor(num_threads=2)
  executor.add_node(node)

  try:
    executor.spin()
  finally:
    executor.shutdown()
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
  main()