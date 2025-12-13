---
sidebar_position: 4
toc:
  minHeadingLevel: 2
  maxHeadingLevel: 4
---

# Advanced Topics in ROS 2 Nodes and Topics

In the first chapter, we introduced the basic concepts of ROS 2 nodes and topics. Now, we'll explore some more advanced features that will allow you to build more complex and efficient robotic systems. This chapter will take a deep dive into the intricacies of nodes and topics, providing you with the knowledge to design and debug sophisticated ROS 2 applications. Our goal here is to move beyond the simple "hello world" examples and into the realm of professional robotics development.

## Node Lifecycle (Managed Nodes)

In complex robotic systems, it's often necessary to have fine-grained control over the state of your nodes. A simple node starts running its logic as soon as it's launched, which can lead to race conditions and unpredictable behavior during system startup. For example, a motion planning node might start before the robot's localization system is ready, causing it to plan with incorrect information. **Lifecycle nodes** (or managed nodes) solve this problem by introducing a state machine that allows you to control their startup, shutdown, and transitions between different states.

The main states of a lifecycle node are:
-   `unconfigured`: The initial state. The node has been created but has not yet allocated resources or configured itself. Think of this as the node being "off."
-   `inactive`: The node is configured and has allocated its resources, but is not processing data. In this state, you can make changes to its configuration. It's a "ready" state, waiting for the signal to start.
-   `active`: The node is running and processing data. This is the main operational state where the node performs its primary function.
-   `finalized`: The final state before the node is shut down. Here, the node should release any resources it has acquired.

This state machine allows you to build systems that are more robust and fault-tolerant. For example, you can design a startup sequence that ensures all your sensor drivers are in the `active` state before you start your motion planning nodes, preventing errors caused by missing data.

## Node Composition and Intra-Process Communication

In ROS 2, it's common to have many small, single-purpose nodes. While this is great for modularity and reusability, it can be inefficient to run each node in a separate process due to the overhead of context switching and the cost of serializing and deserializing messages for inter-process communication.

**Node composition** is a powerful feature that allows you to combine multiple nodes into a single process. Nodes that are designed to be composable are called **components**.

When components run in the same process, they can use **intra-process communication**. This is a highly optimized communication path that allows nodes to pass messages to each other by simply passing a pointer, completely avoiding the costly serialization and deserialization steps. This results in a significant performance boost for your system, especially for high-bandwidth data like images and point clouds.

### Creating a Component

Here is an example of a simple publisher node written as a component.

```python title="static/code/ros2-nodes-topics/publisher_component.py"
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class PublisherComponent(Node):
    def __init__(self, *args, **kwargs):
        super().__init__('publisher_component', *args, **kwargs)
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        self.timer = self.create_timer(0.5, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = f'Hello from component: {self.i}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')
        self.i += 1
```

### Launching Components

Components are loaded into a **component container** process using a launch file.

```python title="static/code/ros2-nodes-topics/composition_launch.py"
from launch import LaunchDescription
from launch_ros.actions import ComposableNodeContainer
from launch_ros.descriptions import ComposableNode

def generate_launch_description():
    container = ComposableNodeContainer(
            name='my_container',
            namespace='',
            package='rclcpp_components',
            executable='component_container',
            composable_node_descriptions=[
                ComposableNode(
                    package='my_python_pkg',
                    plugin='my_python_pkg.publisher_component.PublisherComponent',
                    name='publisher_component'),
            ],
            output='screen',
    )
    return LaunchDescription([container])
```

## Quality of Service (QoS) In-Depth

QoS policies are crucial for tuning the communication between nodes.

-   **History & Depth**: `KEEP_LAST` with a small depth is for state-like data. `KEEP_ALL` is for event-like data where you don't want to miss any messages.
-   **Reliability**: `BEST_EFFORT` for non-critical, high-frequency data. `RELIABLE` for critical data where loss is unacceptable.
-   **Durability**: `VOLATILE` for data that is not needed by late-joining subscribers. `TRANSIENT_LOCAL` for configuration or map data that should be available to any node that joins the network.

Here is an example of a publisher with a custom QoS profile.

```python title="static/code/ros2-nodes-topics/qos_publisher.py"
import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy
from std_msgs.msg import String

class QoSPublisher(Node):
    def __init__(self):
        super().__init__('qos_publisher')
        qos_profile = QoSProfile(
            reliability=ReliabilityPolicy.RELIABLE,
            history=HistoryPolicy.KEEP_LAST,
            depth=10
        )
        self.publisher_ = self.create_publisher(String, 'qos_topic', qos_profile)
        self.timer = self.create_timer(1, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = f'Hello QoS: {self.i}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')
        self.i += 1
```

## Debugging Nodes and Topics

Debugging distributed systems can be challenging. ROS 2 provides a set of tools to help you inspect and debug your nodes and topics.

-   **`rqt_graph`**: This is a graphical tool that visualizes the ROS 2 graph, showing the nodes and the topics that connect them. It's an excellent way to get a high-level overview of your system.
-   **`ros2 topic echo`**: This command allows you to see the messages that are being published on a topic in real-time.
-   **`ros2 node info`**: This command gives you detailed information about a specific node, including its publications, subscriptions, services, and actions.
-   **Logging**: ROS 2 has a flexible logging system that allows you to print messages from your nodes with different severity levels (DEBUG, INFO, WARN, ERROR, FATAL).

## Best Practices for Node and Topic Design

-   **Keep nodes focused**: Each node should have a single, well-defined purpose. This makes them easier to debug, test, and reuse.
-   **Use meaningful names**: Node and topic names should be descriptive and easy to understand. Avoid generic names like `my_node` or `topic1`.
-   **Define clear interfaces**: The topics, services, and actions that a node provides should be well-documented. This is crucial for building large systems with multiple developers.
-   **Choose appropriate QoS settings**: The QoS settings you choose can have a big impact on the performance and reliability of your system.

## Mini-Exercises

1.  **Lifecycle Subscriber**: Create a subscriber node that is a lifecycle node and transitions through the states.
2.  **Experiment with QoS**: Create a publisher and subscriber with different `Durability` settings and observe the behavior.
3.  **Complex Custom Message**: Create a custom message that includes an array of another custom message type.

This chapter has given you a deeper understanding of nodes and topics in ROS 2. In the next chapter, we'll do a similar deep dive into services and actions.
