---
sidebar_position: 6
toc:
  minHeadingLevel: 2
  maxHeadingLevel: 4
---

# ROS 2 Parameters

In ROS 2, **parameters** are used to configure your nodes without changing their code. They are an essential tool for creating flexible and reusable robotic applications. This chapter will provide a comprehensive guide to using parameters in your Python nodes.

## What are Parameters and Why are They Useful?

Imagine you have a node that controls a robot's movement. The speed of the robot might be something you want to change depending on the environment. You could hardcode the speed in your Python code, but then you would have to edit and recompile your code every time you wanted to change it. This is where parameters come in.

A parameter is a key-value pair that is associated with a node. You can set the value of a parameter when you launch the node, and you can even change it while the node is running. This allows you to create generic, reusable nodes that can be adapted to different situations by simply changing their parameters.

## Declaring and Using Parameters

To use a parameter in your Python node, you first need to declare it. This tells the ROS 2 system that your node has a parameter with a specific name and data type.

Here is an example of a simple node that declares a parameter called `my_parameter`.

```python title="static/code/ros2-parameters/simple_parameter.py"
import rclpy
from rclpy.node import Node

class SimpleParameter(Node):
    def __init__(self):
        super().__init__('simple_parameter')
        self.declare_parameter('my_parameter', 'world')
        self.timer = self.create_timer(1, self.timer_callback)

    def timer_callback(self):
        my_param = self.get_parameter('my_parameter').get_parameter_value().string_value
        self.get_logger().info(f'Hello {my_param}!')

def main(args=None):
    rclpy.init(args=args)
    node = SimpleParameter()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### Getting Parameter Values

Once a parameter is declared, you can get its value using the `get_parameter` method. This returns a `Parameter` object, from which you can get the actual value.

### Setting Parameter Values

You can set the value of a parameter from the command line when you launch the node:

`ros2 run my_package simple_parameter_node --ros-args -p my_parameter:=earth`

You can also set parameters in a launch file.

## Parameter Callbacks

Sometimes, you want your node to react immediately when a parameter is changed. You can do this by setting a parameter callback. This is a function that will be called automatically whenever a parameter's value is changed.

```python title="static/code/ros2-parameters/parameter_callback.py"
import rclpy
from rclpy.node import Node
from rcl_interfaces.msg import SetParametersResult

class ParameterCallback(Node):
    def __init__(self):
        super().__init__('parameter_callback')
        self.declare_parameter('my_parameter', 'world')
        self.add_on_set_parameters_callback(self.parameters_callback)

    def parameters_callback(self, params):
        for param in params:
            if param.name == 'my_parameter':
                self.get_logger().info(f'Parameter {param.name} changed to {param.value}')
        return SetParametersResult(successful=True)
```

## Command-Line Tools for Parameters

ROS 2 provides a set of command-line tools for interacting with parameters.
-   `ros2 param list <node_name>`: Lists all the parameters of a node.
-   `ros2 param get <node_name> <parameter_name>`: Gets the value of a parameter.
-   `ros2 param set <node_name> <parameter_name> <value>`: Sets the value of a parameter.

## Mini-Exercises

1.  **Create a configurable publisher**: Modify the simple publisher from the first chapter to use a parameter for the publishing frequency.
2.  **Dynamic Reconfiguration**: Create a node with a parameter callback that changes the behavior of the node when the parameter is changed.
3.  **Launch File**: Create a launch file that starts a node and sets a parameter value.

Parameters are a fundamental part of writing flexible and reusable ROS 2 nodes. By mastering parameters, you can create robotic applications that are easier to configure, debug, and maintain.