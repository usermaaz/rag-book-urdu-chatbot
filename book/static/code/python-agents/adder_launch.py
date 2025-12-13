from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='my_python_pkg', # assuming your package is named my_python_pkg
            executable='service_server',
            name='adder_service'
        ),
        Node(
            package='my_python_pkg',
            executable='service_client',
            name='adder_client',
            arguments=['5', '3']
        ),
    ])
