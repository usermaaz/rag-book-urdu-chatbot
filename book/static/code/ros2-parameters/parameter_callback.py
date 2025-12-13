import rclpy
from rclpy.node import Node
from rcl_interfaces.msg import SetParametersResult

class ParameterCallback(Node):
    def __init__(self):
        super().__init__('parameter_callback')
        self.declare_parameter('my_parameter', 'world')
        self.add_on_set_parameters_callback(self.parameters_callback)

    def parameters_callback(self, params):
        for param in params:
            if param.name == 'my_parameter':
                self.get_logger().info(f'Parameter {param.name} changed to {param.value}')
        return SetParametersResult(successful=True)

def main(args=None):
    rclpy.init(args=args)
    node = ParameterCallback()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
