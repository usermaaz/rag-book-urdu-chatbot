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
