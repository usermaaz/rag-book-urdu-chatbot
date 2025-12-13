---
sidebar_position: 5
toc:
  minHeadingLevel: 2
  maxHeadingLevel: 4
---

# Services and Actions in ROS 2

In the previous chapters, we've focused on the one-way communication of topics. Now, we'll explore the two-way communication patterns in ROS 2: services and actions. These are essential tools for building interactive and goal-oriented robotic systems. Where topics are like a broadcast, services and actions are like a conversation, allowing for a direct exchange of information between nodes. This chapter will provide a comprehensive guide to using services and actions effectively in your robotics applications.

## Services: Synchronous Request/Response

A **service** is a request/response communication pattern. A client node sends a request to a server node, and the server node processes the request and sends back a response. This is a synchronous communication pattern, meaning the client waits for the response before continuing its execution. Services are ideal for short, transactional tasks where you need to get a result back before you can proceed. Think of it as asking a question and waiting for an answer.

### Synchronous vs. Asynchronous Clients

In the `python-agents` chapter, we looked at an asynchronous client. While async clients are generally preferred because they don't block the execution of your node, a **synchronous** client can be useful in situations where the node has nothing else to do but wait for the response. For example, a command-line tool that calls a service and then exits would be a perfect use case for a synchronous client.

Here is an example of a synchronous service client. Notice the use of `self.cli.call()` instead of `self.cli.call_async()`. This call will block until the service server has responded.

```python title="static/code/ros2-services-actions/sync_client.py"
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class SyncClient(Node):
    def __init__(self):
        super().__init__('sync_client')
        self.cli = self.create_client(AddTwoInts, 'add_two_ints')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('service not available, waiting again...')
        self.req = AddTwoInts.Request()

    def send_request(self, a, b):
        self.req.a = a
        self.req.b = b
        self.future = self.cli.call(self.req)
        return self.future

def main(args=None):
    rclpy.init(args=args)
    sync_client = SyncClient()
    response = sync_client.send_request(5, 3)
    sync_client.get_logger().info(f'Result: {response.sum}')
    sync_client.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### Service Introspection

The `ros2 service` command-line tools are invaluable for debugging.
-   `ros2 service list`: Lists all the available services.
-   `ros2 service type <service_name>`: Shows the type of a service.
-   `ros2 service call <service_name> <service_type> <request>`: Calls a service from the command line. This is a great way to test your services without writing a client node.

## Actions: For Long-Running, Asynchronous Tasks

**Actions** are used for long-running tasks that provide feedback during their execution. They are composed of a goal, feedback, and a result. Think of ordering a pizza:
-   **Goal**: You tell the pizza place what you want.
-   **Feedback**: The pizza place tells you when they are making your pizza and when it's out for delivery.
-   **Result**: You get your pizza.

### Goal Cancellation

A key feature of actions is the ability to cancel a goal. The action server receives a cancellation request and can choose to accept or reject it. This is crucial for robotic applications where you might need to stop a task midway through, for example, if an obstacle appears in the robot's path.

Here is an updated `execute_callback` for our countdown action server that handles cancellation.

```python title="static/code/ros2-services-actions/cancellable_action_server.py"
import time
import rclpy
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.node import Node
from example_interfaces.action import Countdown

class CancellableActionServer(Node):
    def __init__(self):
        super().__init__('cancellable_action_server')
        self._action_server = ActionServer(
            self,
            Countdown,
            'countdown',
            execute_callback=self.execute_callback,
            goal_callback=self.goal_callback,
            cancel_callback=self.cancel_callback)

    def goal_callback(self, goal_request):
        self.get_logger().info('Received goal request')
        return GoalResponse.ACCEPT

    def cancel_callback(self, goal_handle):
        self.get_logger().info('Received cancel request')
        return CancelResponse.ACCEPT

    def execute_callback(self, goal_handle):
        self.get_logger().info('Executing goal...')
        feedback_msg = Countdown.Feedback()
        feedback_msg.remaining_time = goal_handle.request.duration

        for i in range(goal_handle.request.duration, 0, -1):
            if goal_handle.is_cancel_requested:
                goal_handle.canceled()
                self.get_logger().info('Goal canceled')
                return Countdown.Result()

            feedback_msg.remaining_time = i
            self.get_logger().info(f'Feedback: {feedback_msg.remaining_time}')
            goal_handle.publish_feedback(feedback_msg)
            time.sleep(1)

        goal_handle.succeed()
        result = Countdown.Result()
        result.finished = True
        return result
```

### Error Handling in Actions

What happens if something goes wrong during the execution of an action? The action server can **abort** the goal. This signals to the client that the goal could not be completed successfully. It's important to provide a clear reason for the abortion in the result message.

## Best Practices and When to Use Each

-   Use a **service** when the task is short-lived, atomic, and you just need a single response.
-   Use an **action** when the task is long-running, you need feedback, and you might want to cancel it.
-   Design your service and action interfaces to be clear and concise.
-   Always handle errors gracefully.

## Mini-Exercises

1.  **Cancellable Client**: Create a client for the `CancellableActionServer`.
2.  **Custom Action**: Create a custom action for a robot to move to a specific location.
3.  **Command-line Interaction**: Use the `ros2 service call` and `ros2 action send_goal` commands.

This chapter has provided a detailed look at services and actions in ROS 2. With these tools, you can build complex, interactive robotic behaviors.
