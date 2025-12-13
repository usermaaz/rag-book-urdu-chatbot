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
