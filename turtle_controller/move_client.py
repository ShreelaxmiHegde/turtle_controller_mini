import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient

from turtle_interfaces.action import MoveToTarget

class MoveClient(Node):
  def __init__(self):
    super().__init__('move_client')

    self._action_client = ActionClient(
      self,
      MoveToTarget,
      'move_to_target'
    )

  def send_goal(self, x, y):
    goal_msg = MoveToTarget.Goal()
    goal_msg.x = x
    goal_msg.y = y

    self._action_client.wait_for_server()
    self._send_goal_future = self._action_client.send_goal_async(goal_msg, feedback_callback=self.feedback_callback)
    return self._send_goal_future.add_done_callback(self.goal_response_callback)

  def feedback_callback(self, feedback_msg):
    feedback = feedback_msg.feedback
    self.get_logger().info('Recieved feedback: {0}'.format(feedback.distance_remaining))

  def goal_response_callback(self, future):
    goal_handle = future.result()

    if not goal_handle.accepted:
      self.get_logger().info('Goal Rejected.')
      return

    self.get_logger().info('Goal Accepted')

    self._get_result_future = goal_handle.get_result_async()
    self._get_result_future.add_done_callback(self.get_result_callback)

  def get_result_callback(self, future):
    result = future.result().result
    self.get_logger().info('Result: {0}'.format(result))
    rclpy.shutdown()

def main(args=None):
  rclpy.init(args=args)

  action_client = MoveClient()

  target_x = float(input("X coordinate: "))
  target_y = float(input("Y coordinate: "))
  action_client.send_goal(target_x, target_y)

  rclpy.spin(action_client)

if __name__ == '__main__':
  main()