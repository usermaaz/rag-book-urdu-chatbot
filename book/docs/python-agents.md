---
sidebar_position: 2
toc:
  minHeadingLevel: 2
  maxHeadingLevel: 4
---

# Python Agents in ROS 2

In the previous chapter, we learned about the basics of ROS 2 and the publish/subscribe model. Now, we'll dive deeper into how to create more complex Python agents that can interact with a ROS 2 system using services, actions, and parameters. A "Python agent" in this context is an intelligent, autonomous ROS 2 node that can perform tasks, make decisions, and communicate with other parts of the robot.

## Object-Oriented Programming for ROS 2 Nodes

As your ROS 2 nodes become more complex, organizing them into classes is a good practice. This allows you to encapsulate the node's functionality, making your code cleaner, more reusable, and easier to debug. All our examples will follow this object-oriented approach.

## Services: In-Depth Request/Response

While the publish/subscribe model is great for continuous data streams, it's not ideal for request/response interactions. For this, ROS 2 provides **services**.

A service is a communication pattern where a **client** node sends a request to a **server** node, and the server node processes the request and sends back a response. This is a one-to-one communication pattern, unlike the one-to-many nature of topics.

### Service Server

Here is a simple service server that adds two integers.

```python title="static/code/python-agents/service_server.py"
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class AdderService(Node):
    def __init__(self):
        super().__init__('adder_service')
        self.srv = self.create_service(AddTwoInts, 'add_two_ints', self.add_two_ints_callback)
        self.get_logger().info('Service server started. Ready to add.')

    def add_two_ints_callback(self, request, response):
        response.sum = request.a + request.b
        self.get_logger().info(f'Incoming request: a={request.a}, b={request.b}')
        self.get_logger().info(f'Sending response: sum={response.sum}')
        return response

def main(args=None):
    rclpy.init(args=args)
    adder_service = AdderService()
    rclpy.spin(adder_service)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```
You can find the full code for this example at [`static/code/python-agents/service_server.py`](/code/python-agents/service_server.py).

### Asynchronous Service Client

Service clients can be either synchronous or asynchronous. An **asynchronous** client sends a request and continues its execution without waiting for the response. It uses a "future" object to handle the response when it arrives. This is the recommended approach for most applications as it doesn't block the node's execution.

```python title="static/code/python-agents/service_client.py"
import sys
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class AdderClientAsync(Node):
    def __init__(self):
        super().__init__('adder_client_async')
        self.cli = self.create_client(AddTwoInts, 'add_two_ints')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('service not available, waiting again...')
        self.req = AddTwoInts.Request()

    def send_request(self, a, b):
        self.req.a = a
        self.req.b = b
        self.future = self.cli.call_async(self.req)
        rclpy.spin_until_future_complete(self, self.future)
        return self.future.result()

def main(args=None):
    rclpy.init(args=args)
    adder_client = AdderClientAsync()
    if len(sys.argv) != 3:
        adder_client.get_logger().info('Usage: python3 service_client.py <a> <b>')
        sys.exit(1)
    a = int(sys.argv[1])
    b = int(sys.argv[2])
    adder_client.get_logger().info(f'Requesting to add {a} and {b}')
    response = adder_client.send_request(a, b)
    adder_client.get_logger().info(f'Result of add_two_ints: {a} + {b} = {response.sum}')
    adder_client.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```
You can find the full code for this example at [`static/code/python-agents/service_client.py`](/code/python-agents/service_client.py).

### Custom Service Types

You are not limited to the built-in service types. You can create your own custom service types by defining a `.srv` file. A `.srv` file is a simple text file that defines the request and response data structures. The request and response parts are separated by a `---`.

For example, `MyCustomSrv.srv`:
```
string request_data
---
bool success
string response_data
```

## Actions for Long-Running Tasks

Actions are used for long-running, asynchronous tasks that provide feedback during their execution. They are composed of three parts: a **goal**, **feedback**, and a **result**.

-   **Goal**: The client sends a goal to the action server (e.g., "navigate to position X").
-   **Feedback**: The server provides regular feedback on the goal's progress (e.g., "distance to X is now Y meters").
-   **Result**: Once the goal is complete, the server sends a final result (e.g., "succeeded in reaching X").

```text
[Diagram: An action client sends a goal to an action server. The action server sends a stream of feedback messages back to the client. Finally, the action server sends a single result message to the client.]
```

### Action Server Example

Here is an example of an action server that performs a countdown.

```python title="static/code/python-agents/countdown_action_server.py"
import time
import rclpy
from rclpy.action import ActionServer
from rclpy.node import Node
from example_interfaces.action import Countdown

class CountdownActionServer(Node):
    def __init__(self):
        super().__init__('countdown_action_server')
        self._action_server = ActionServer(
            self,
            Countdown,
            'countdown',
            self.execute_callback)

    def execute_callback(self, goal_handle):
        self.get_logger().info('Executing goal...')

        feedback_msg = Countdown.Feedback()
        feedback_msg.remaining_time = goal_handle.request.duration

        for i in range(goal_handle.request.duration, 0, -1):
            feedback_msg.remaining_time = i
            self.get_logger().info(f'Feedback: {feedback_msg.remaining_time}')
            goal_handle.publish_feedback(feedback_msg)
            time.sleep(1)

        goal_handle.succeed()

        result = Countdown.Result()
        result.finished = True
        return result

def main(args=None):
    rclpy.init(args=args)
    countdown_action_server = CountdownActionServer()
    rclpy.spin(countdown_action_server)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### Action Client Example

And here is the corresponding action client.

```python title="static/code/python-agents/countdown_action_client.py"
import rclpy
from rclpy.action import ActionClient
from rclpy.node import Node
from example_interfaces.action import Countdown

class CountdownActionClient(Node):
    def __init__(self):
        super().__init__('countdown_action_client')
        self._action_client = ActionClient(self, Countdown, 'countdown')

    def send_goal(self, duration):
        goal_msg = Countdown.Goal()
        goal_msg.duration = duration

        self._action_client.wait_for_server()

        self._send_goal_future = self._action_client.send_goal_async(goal_msg, feedback_callback=self.feedback_callback)

        self._send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected :(')
            return

        self.get_logger().info('Goal accepted :)')

        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f'Result: {result.finished}')
        rclpy.shutdown()

    def feedback_callback(self, feedback_msg):
        self.get_logger().info(f'Received feedback: {feedback_msg.feedback.remaining_time}')

def main(args=None):
    rclpy.init(args=args)
    action_client = CountdownActionClient()
    action_client.send_goal(10)
    rclpy.spin(action_client)

if __name__ == '__main__':
    main()
```

## Launching Multiple Nodes with Launch Files

A **launch file** is a script that allows you to start and configure multiple ROS 2 nodes at once. This is extremely useful for complex robotic systems. Launch files can be written in Python or XML.

Here's a simple Python launch file that starts our service server and client.

```python title="static/code/python-agents/adder_launch.py"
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
```

## Mini-Exercises

1.  **Custom Service**: Create your own `.srv` file for a service that takes a string and returns its length. Implement the server and client.
2.  **Fibonacci Action**: Create an action that calculates the Fibonacci sequence up to a given number, providing feedback on each new number in the sequence.
3.  **Configurable Publisher**: Modify the simple publisher from the previous chapter to use a parameter for the topic name.
4.  **Create a Launch File**: Write a launch file to start your custom service server and client.

This chapter has armed you with the tools to build much more sophisticated Python agents in ROS 2. In the next chapter, we'll look at how to model a robot's physical structure using URDF.
