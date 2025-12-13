---
sidebar_position: 1
toc:
  minHeadingLevel: 2
  maxHeadingLevel: 4
---

# ROS 2 Basics & Middleware

Welcome to the Robotic Nervous System! This first chapter introduces you to the fundamental concepts of the Robot Operating System (ROS 2). We'll explore the core ideas behind ROS 2, its history, and its Data Distribution Service (DDS) middleware, which allows different parts of your robot to communicate.

## What is ROS 2?

ROS 2 is an open-source framework for building robot software. It provides a set of tools, libraries, and conventions to help you create complex and robust robot behaviors. Think of it as the glue that connects all the different software components of your robot, from low-level hardware drivers to high-level planning and control.

ROS 2 is a complete rewrite of its predecessor, ROS 1, with the goal of supporting a wider range of applications, including real-time systems, embedded platforms, and multi-robot systems. It's designed to be more reliable, secure, and easier to use than ROS 1.

At its core, ROS 2 is a distributed system. This means that your robot's software can be spread across multiple processes and even multiple computers, and ROS 2 will handle the communication between them. This is made possible by the underlying middleware, DDS.

## The ROS 2 Graph

The entire ROS 2 system can be visualized as a **graph**, which is a network of interconnected ROS 2 nodes. The graph represents the communication flow within your robotic application. Understanding the graph is key to debugging and managing your ROS 2 system.

```text
[Diagram: A simple ROS 2 graph with two nodes, "Camera Driver" and "Image Processor", connected by a topic called "/image_data". An arrow points from the Camera Driver to the topic, and another arrow points from the topic to the Image Processor.]
```

## Core ROS 2 Concepts

Let's dive into the fundamental building blocks of a ROS 2 application.

### Nodes: The Building Blocks of ROS 2

In ROS 2, a **node** is the smallest unit of execution. You can think of a node as a small program that performs a single task. For example, you might have a node that reads data from a camera sensor, another node that processes that data to detect faces, and a third node that controls a motor to track the detected faces.

Nodes are independent and can be written in different programming languages (we'll be using Python). They communicate with each other using ROS 2's communication patterns. Each node has a unique name within the ROS 2 graph, which helps in identifying and debugging.

### Communication Patterns

Nodes communicate with each other using a few key patterns.

#### Topics and Publish/Subscribe

The most common communication pattern is **publish/subscribe**. In this model, nodes can publish messages to a **topic**, and other nodes can subscribe to that topic to receive the messages. A topic is simply a named channel for communication.

This model is very flexible and allows for decoupled communication. A publisher doesn't need to know who is subscribing, and a subscriber doesn't need to know who is publishing. This makes it easy to add new functionality to your system without modifying existing code.

```text
[Diagram: A publisher node on the left, a subscriber node on the right, and a topic in the middle. An arrow goes from the publisher to the topic, and another from the topic to the subscriber.]
```

##### Message Types

Every topic has a specific **message type**. This is the data structure of the messages that are sent over the topic. ROS 2 comes with a rich set of predefined message types for common robotics tasks. Some common ones include:

-   `std_msgs`: Basic data types like strings, integers, and booleans.
-   `geometry_msgs`: For representing geometric primitives like points, vectors, and poses.
-   `sensor_msgs`: For sensor data such as images, laser scans, and IMU data.

You can also define your own custom message types to suit your application's needs.

#### Services: Request/Response

While topics are great for continuous data streams, they are not suitable for request/response interactions. For this, ROS 2 provides **services**. A service allows a **client** node to send a request to a **server** node and wait for a response.

Services are ideal for tasks that have a clear beginning and end, like "capture an image" or "calculate a path."

#### Actions: For Long-Running Tasks

For tasks that take a long time to complete and require feedback during execution, ROS 2 provides **actions**. An action is similar to a service, but it provides continuous feedback on the task's progress and allows the client to cancel the task.

Actions are perfect for tasks like "navigate to a goal location," where you want to receive updates on the robot's progress and have the ability to stop the navigation at any time.

#### Parameters: Node Configuration

**Parameters** are used to configure nodes without changing their code. They are key-value pairs that can be set at runtime. For example, you could have a parameter to set the speed of a motor or the name of a topic to subscribe to.

## DDS: The Middleware Behind ROS 2

ROS 2 is built on top of the **Data Distribution Service (DDS)**, which is an industry-standard middleware for real-time and embedded systems. DDS provides the publish/subscribe communication that ROS 2 relies on.

One of the key features of DDS is its **Quality of Service (QoS)** policies. QoS allows you to fine-tune the communication between nodes, specifying things like reliability, durability, and deadlines. This gives you a great deal of control over how your system behaves.

## Hands-on with the `ros2` CLI

ROS 2 comes with a powerful command-line interface (CLI) called `ros2` that allows you to inspect and interact with your running system.

-   `ros2 node list`: Lists all the running nodes in the ROS 2 graph.
-   `ros2 topic list`: Lists all the active topics.
-   `ros2 topic echo <topic_name>`: Prints the messages being published on a specific topic.
-   `ros2 service list`: Lists all the available services.

## Publisher/Subscriber Example in Detail

Let's revisit our simple publisher and subscriber example and break down the code.

### Publisher Code Explained

```python title="static/code/ros2-basics/publisher.py"
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SimplePublisher(Node):
    def __init__(self):
        # 1. Initialize the node with the name 'simple_publisher'
        super().__init__('simple_publisher')
        # 2. Create a publisher for the 'topic' with message type String and a queue size of 10
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        timer_period = 0.5  # seconds
        # 3. Create a timer that calls the timer_callback function every 0.5 seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = f'Hello World: {self.i}'
        # 4. Publish the message
        self.publisher_.publish(msg)
        # 5. Log the published message to the console
        self.get_logger().info(f'Publishing: "{msg.data}"')
        self.i += 1

def main(args=None):
    # 6. Initialize the rclpy library
    rclpy.init(args=args)
    simple_publisher = SimplePublisher()
    # 7. Spin the node to keep it alive and processing callbacks
    rclpy.spin(simple_publisher)
    # 8. Clean up
    simple_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### Subscriber Code Explained

```python title="static/code/ros2-basics/subscriber.py"
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SimpleSubscriber(Node):
    def __init__(self):
        # 1. Initialize the node with the name 'simple_subscriber'
        super().__init__('simple_subscriber')
        # 2. Create a subscription to the 'topic' with message type String
        self.subscription = self.create_subscription(
            String,
            'topic',
            self.listener_callback, # 3. The function to call when a message is received
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        # 4. Log the received message
        self.get_logger().info(f'I heard: "{msg.data}"')

def main(args=None):
    rclpy.init(args=args)
    simple_subscriber = SimpleSubscriber()
    rclpy.spin(simple_subscriber)
    simple_subscriber.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Mini-Exercises

Now it's your turn to play with the code!

1.  **Modify the Message**: Change the publisher to send a different message. For example, "ROS 2 is fun!".
2.  **Create a New Topic**: Modify both the publisher and subscriber to use a new topic name, like `my_custom_topic`.
3.  **Inspect with the CLI**: While the nodes are running, use `ros2 topic echo <your_topic_name>` to see the messages being published.
4.  **Change the Frequency**: Modify the `timer_period` in the publisher to make it publish messages faster or slower.

This chapter has provided a solid foundation in ROS 2 basics. In the next chapter, we will dive deeper into creating Python agents that can interact with a ROS 2 system in more complex ways.
