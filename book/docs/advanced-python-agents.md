---
sidebar_position: 9
toc:
  minHeadingLevel: 2
  maxHeadingLevel: 4
---

# Advanced Python Agents

In the previous chapters, we've built a solid foundation for creating Python agents in ROS 2. Now, it's time to explore some of the more advanced features of `rclpy` that will allow you to build truly sophisticated and efficient robotic applications.

## Executors In-Depth

An **executor** is responsible for managing the execution of callbacks in your nodes. When you call `rclpy.spin(node)`, you are using the default `SingleThreadedExecutor`.

### `SingleThreadedExecutor`

This is the simplest executor. It runs all the callbacks for a node in a single thread. This means that only one callback can be running at a time. If you have a long-running callback, it will block all other callbacks from executing.

### `MultiThreadedExecutor`

This executor uses a thread pool to execute callbacks in parallel. This can provide a significant performance boost, especially on multi-core processors. However, you need to be careful about thread safety when using a `MultiThreadedExecutor`.

Here is an example of how to use a `MultiThreadedExecutor` with two nodes.

```python title="static/code/advanced-python-agents/multi_threaded_executor.py"
import rclpy
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node

class MyNode(Node):
    def __init__(self, name):
        super().__init__(name)
        self.create_timer(1, self.timer_callback)

    def timer_callback(self):
        self.get_logger().info(f'Hello from {self.get_name()}')

def main(args=None):
    rclpy.init(args=args)
    node1 = MyNode('node1')
    node2 = MyNode('node2')
    executor = MultiThreadedExecutor()
    executor.add_node(node1)
    executor.add_node(node2)
    executor.spin()
    executor.shutdown()
    node1.destroy_node()
    node2.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Callback Groups

**Callback groups** give you fine-grained control over how your callbacks are executed. You can group callbacks together and specify whether they can be executed concurrently or if they must be executed one at a time.

-   **Mutually Exclusive**: Callbacks in a mutually exclusive group will never be executed in parallel.
-   **Reentrant**: Callbacks in a reentrant group can be executed in parallel.

This is especially useful with a `MultiThreadedExecutor`, as it allows you to protect shared resources from race conditions.

## Integrating with other Python Libraries

One of the great strengths of ROS 2 is that it's easy to integrate with the rich ecosystem of Python libraries. You can use libraries like NumPy for numerical computation, OpenCV for computer vision, and TensorFlow or PyTorch for machine learning.

Here is a conceptual example of a node that uses OpenCV to process images from a ROS 2 topic.

```python
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2

class ImageProcessor(Node):
    def __init__(self):
        super().__init__('image_processor')
        self.subscription = self.create_subscription(
            Image,
            'image_topic',
            self.image_callback,
            10)
        self.bridge = CvBridge()

    def image_callback(self, msg):
        cv_image = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        # Process the image with OpenCV
        # ...
```

## Best Practices for Advanced Python Agents

-   **Use classes**: Organize your nodes into classes to keep your code clean and maintainable.
-   **Choose the right executor**: Use a `MultiThreadedExecutor` when you need to execute callbacks in parallel, but be mindful of thread safety.
-   **Use callback groups**: Use callback groups to protect shared resources and control concurrency.
-   **Write efficient callbacks**: Avoid long-running or blocking operations in your callbacks. If you have a task that will take a long time, consider using an action instead.

## Mini-Exercises

1.  **Reentrant Callback Group**: Create a node with a `MultiThreadedExecutor` and a reentrant callback group. Have two timers in the group and observe that they can run in parallel.
2.  **Image Processing Node**: Create a complete image processing node that subscribes to an image topic, converts the image to grayscale using OpenCV, and publishes the grayscale image to another topic.
3.  **Performance Comparison**: Write a benchmark to compare the performance of the `SingleThreadedExecutor` and the `MultiThreadedExecutor` for a specific workload.

This chapter has introduced you to some of the advanced features of `rclpy`. By mastering these concepts, you can build powerful, efficient, and robust Python agents for your robotic systems.