---
sidebar_position: 7
toc:
  minHeadingLevel: 2
  maxHeadingLevel: 4
---

# Gazebo Simulation

So far, we've been running our ROS 2 nodes on their own. But the real power of ROS comes when you connect it to a robot. In this chapter, we'll learn how to use **Gazebo**, a powerful 3D robotics simulator, to create a virtual environment for our robots.

## What is Gazebo?

Gazebo is a 3D robotics simulator that allows you to test and train your robot's software in a realistic virtual environment. With Gazebo, you can simulate a wide range of sensors, actuators, and environments, making it an essential tool for robotics development.

It's important to note that there are two versions of Gazebo: Gazebo Classic (the older version) and Gazebo Sim (formerly known as Ignition Gazebo). We will be using the newer Gazebo Sim, as Gazebo Classic has reached its end-of-life.

## Installation and Setup

To use Gazebo with ROS 2, you need to install Gazebo Sim and a few additional ROS 2 packages. The most important of these is `ros_gz_bridge`, which provides the communication bridge between ROS 2 and Gazebo.

You can install everything you need with a single command:
`sudo apt-get install ros-humble-ros-gz`

## Creating a Simulation World

A simulation world in Gazebo is defined using the **Simulation Description Format (SDF)**. An SDF file is an XML file that describes everything in the simulation, from the ground plane to the lighting to the objects in the environment.

Here is an example of a simple world file.

```xml title="static/code/gazebo-simulation/simple.world"
<?xml version="1.0" ?>
<sdf version="1.6">
  <world name="default">
    <include>
      <uri>model://ground_plane</uri>
    </include>
    <include>
      <uri>model://sun</uri>
    </include>
    <scene>
      <ambient>0.4 0.4 0.4 1</ambient>
      <background>0.7 0.7 0.7 1</background>
      <shadows>true</shadows>
    </scene>
  </world>
</sdf>
```

## Spawning a Robot in Gazebo

To get a robot into your Gazebo simulation, you typically use a launch file. The launch file will start Gazebo with your world file and then use the `create` service provided by Gazebo to spawn your robot's URDF model.

The `ros_gz_sim` package provides a convenient way to do this.

## Gazebo Plugins

Gazebo **plugins** are shared libraries that can be loaded at runtime to extend Gazebo's functionality. Plugins are used to simulate sensors, actuators, and other robot hardware. For example, to simulate a camera, you would add a camera plugin to your robot's URDF file.

### Example: Differential Drive Plugin

Here is an example of how to add a differential drive plugin to a URDF file. This plugin will subscribe to a ROS 2 topic of type `geometry_msgs/Twist` and use the messages to control the robot's wheels.

```xml
<gazebo>
  <plugin
    filename="libgz-sim-diff-drive-system.so"
    name="gz::sim::systems::DiffDrive">
    <left_joint>left_wheel_joint</left_joint>
    <right_joint>right_wheel_joint</right_joint>
    <wheel_separation>1.25</wheel_separation>
    <wheel_radius>0.3</wheel_radius>
    <topic>cmd_vel</topic>
  </plugin>
</gazebo>
```

## `ros2_control` for Simulation

`ros2_control` is a framework for creating and managing robot controllers. It provides a standardized way to interact with your robot's hardware, and it can be used for both real and simulated robots.

When using `ros2_control` with Gazebo, you'll add a `ros2_control` plugin to your URDF file. This plugin will read the joint states from the simulation and write the joint commands from your controllers.

## Putting It All Together: A Complete Launch File

Here is an example of a launch file that brings everything together.

```python title="static/code/gazebo-simulation/simulation_launch.py"
from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        ExecuteProcess(
            cmd=['gz', 'sim', '-r', 'simple.world'],
            output='screen'
        ),
        Node(
            package='ros_gz_bridge',
            executable='parameter_bridge',
            arguments=['/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock'],
            output='screen'
        ),
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='screen',
            arguments=['my_robot.urdf']
        ),
    ])
```

## Mini-Exercises

1.  **Create a custom world**: Create your own world file with different objects and lighting.
2.  **Add a sensor**: Add a camera or lidar sensor to your robot and visualize the data in RViz.
3.  **Control your robot**: Write a simple ROS 2 node that publishes to the `/cmd_vel` topic to control your simulated robot.

Gazebo is a powerful and essential tool for robotics development. By mastering simulation, you can accelerate your development process and create more robust and reliable robotic systems.