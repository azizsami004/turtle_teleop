from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='turtle_sim'
        ),
        Node(
            package='arduino_turtle_teleop',
            executable='command_sender',
            name='sender'
        ),
        Node(
            package='arduino_turtle_teleop',
            executable='command_receiver',
            name='receiver'
        )
    ])