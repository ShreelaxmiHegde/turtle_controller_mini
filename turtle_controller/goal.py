import rclpy
from rclpy.action.client import ActionClient
from rclpy.action.server import ActionServer
from rclpy.node import Node


class MoveToTarget(Node):
  def __init__(self):
    super().__init__('move_to_target')

    self.action_client = ActionClient(
      self, 
      action_type, 
      'move_to_target'
    )
