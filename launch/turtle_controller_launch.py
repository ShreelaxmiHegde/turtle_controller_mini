import launch
from launch_ros.actions import Node


def generate_launch_description():
  return launch.LaunchDescription([
    Node(
      package='turtle_controller',
      executable='move_server',
      name='move_server'
    ),
    Node(
      package='turtlesim',
      executable='turtlesim_node',
      name='sim',
      arguments=['--ros-args', '--log-level', 'info']
    )
  ])