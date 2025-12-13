---
sidebar_position: 8
toc:
  minHeadingLevel: 2
  maxHeadingLevel: 4
---

# Robot Navigation with Nav2

Once you have a model of your robot and can simulate it in Gazebo, the next step is to make it move autonomously. For this, we use the ROS 2 Navigation Stack, also known as **Nav2**.

## What is Nav2?

Nav2 is a powerful and flexible framework for autonomous navigation. It allows your robot to move from a starting point to a goal, avoid obstacles, and even perform more complex tasks like following a person or exploring an unknown environment.

Nav2 uses a **Behavior Tree** to orchestrate the different tasks involved in navigation. This makes it highly customizable and extensible.

## Core Concepts of Nav2

-   **Behavior Trees**: Instead of a monolithic state machine, Nav2 uses Behavior Trees to switch between different tasks like planning a path, controlling the robot, and recovering from errors.
-   **Servers**: Nav2 is composed of several independent servers, each responsible for a specific task (e.g., `planner_server`, `controller_server`).
-   **Costmaps**: A costmap is a 2D grid that represents the robot's environment. Each cell in the grid has a value that corresponds to the "cost" of traversing that cell. Obstacles have a high cost, while open space has a low cost. Nav2 uses costmaps to plan paths that avoid obstacles.

## SLAM: Creating a Map

Before your robot can navigate, it needs a map of its environment. **SLAM (Simultaneous Localization and Mapping)** is the process of creating a map while simultaneously keeping track of the robot's location within that map.

ROS 2 provides a package called `slam_toolbox` that makes it easy to perform SLAM with your robot.

### Running SLAM

To run SLAM, you'll typically start your robot in a Gazebo world and then launch the `slam_toolbox`.

```bash
ros2 launch slam_toolbox online_async_launch.py params_file:=./mapper_params_online_async.yaml use_sim_time:=True
```

You will then need to drive your robot around the environment using a teleoperation node to build the map.

### Saving the Map

Once you have a complete map, you can save it using the `nav2_map_server` package.

```bash
ros2 run nav2_map_server map_saver_cli -f my_map
```

This will create two files: `my_map.pgm` (the map image) and `my_map.yaml` (the map metadata).

## Autonomous Navigation with a Saved Map

Once you have a map, you can use Nav2 to navigate your robot autonomously.

### Launching Nav2

You'll use a launch file to start the Nav2 stack. This launch file will load your map and start all the necessary Nav2 servers.

```python title="static/code/robot-navigation/navigation_launch.py"
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='nav2_map_server',
            executable='map_server',
            name='map_server',
            output='screen',
            parameters=[{'yaml_filename': 'my_map.yaml'}]
        ),
        Node(
            package='nav2_amcl',
            executable='amcl',
            name='amcl',
            output='screen',
            parameters=[{'use_sim_time': True}]
        ),
        Node(
            package='nav2_lifecycle_manager',
            executable='lifecycle_manager',
            name='lifecycle_manager_navigation',
            output='screen',
            parameters=[{'autostart': True},
                        {'node_names': ['map_server', 'amcl']}]
        )
    ])
```

### Setting the Initial Pose

Before Nav2 can navigate, it needs to know the robot's starting position and orientation on the map. You can set the initial pose in RViz using the "2D Pose Estimate" tool.

### Sending a Navigation Goal

To send a navigation goal, use the "Navigation2 Goal" tool in RViz. Click and drag on the map to set the desired goal position and orientation. Nav2 will then plan a path to the goal and start moving the robot.

## Mini-Exercises

1.  **Create a map**: Use the SLAM toolbox to create a map of a new Gazebo world.
2.  **Navigate to a goal**: Use RViz to send navigation goals to your robot.
3.  **Command-line navigation**: Use the `ros2 action send_goal` command to send a navigation goal from the command line.

Nav2 is a complex but powerful system. This chapter has provided a brief introduction to its capabilities. To learn more, be sure to check out the official Nav2 documentation.