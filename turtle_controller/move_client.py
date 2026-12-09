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
    return self._action_client.send_goal_async(goal_msg)
    

  # def goal_response_callback(self, future):
  #   goal_handle = future.result()

  #   if not goal_handle.accepted:
  #     self.get_logger().info('Goal Rejected.')
  #     return

  #   self.get_logger().info('Goal Accepted')

  #   self._get_result_future = goal_handle.get_result_async()
  #   self._get_result_future.add_done_callback(self.get_result_callback)

  # def get_result_callback(self, future):
  #   result = future.result().result
  #   self.get_logger().info('Result: {0}'.format(result))
  #   rclpy.shutdown()

def main(args=None):
  rclpy.init(args=args)

  turtle_action_client = MoveClient()

  future = turtle_action_client.send_goal(2.0, 3.0)

  rclpy.spin_until_future_complete(turtle_action_client, future)

if __name__ == '__main__':
  main()