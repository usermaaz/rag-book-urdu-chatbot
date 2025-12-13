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
