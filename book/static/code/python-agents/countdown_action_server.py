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
