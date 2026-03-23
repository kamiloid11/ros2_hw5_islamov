import sys
import rclpy
from rclpy.node import Node
from hw3_islamov_cpp.srv import CheckPalindrome

class PalindromeClient(Node):
    def __init__(self):
        super().__init__('palindrome_client')
        self.cli = self.create_client(CheckPalindrome, 'check_palindrome')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Service not available, waiting again...')

    def send_request(self, number):
        req = CheckPalindrome.Request()
        req.number = number
        future = self.cli.call_async(req)
        rclpy.spin_until_future_complete(self, future)
        return future.result()

def main(args=None):
    rclpy.init(args=args)
    client = PalindromeClient()
    
    num = int(sys.argv[1]) if len(sys.argv) > 1 else 121
    
    response = client.send_request(num)
    client.get_logger().info(f'Number: {num}, Is Palindrome: {response.is_palindrome}')
    
    client.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
