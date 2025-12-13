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
