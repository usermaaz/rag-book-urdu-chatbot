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
        # Note: this is a synchronous call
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
