import pytest
import rclpy
from rclpy.node import Node
from hw3_islamov_cpp.srv import CheckPalindrome

class TestClient(Node):
    def __init__(self):
        super().__init__('test_client')
        self.cli = self.create_client(CheckPalindrome, 'check_palindrome')

    def check(self, number, expected):
        while not self.cli.wait_for_service(timeout_sec=1.0):
            pass
        req = CheckPalindrome.Request()
        req.number = number
        future = self.cli.call_async(req)
        rclpy.spin_until_future_complete(self, future)
        result = future.result()
        assert result.is_palindrome == expected, f"Failed for {number}"

def test_palindrome_service():
    rclpy.init()
    node = TestClient()
    try:
        # 121 - палиндром (True)
        node.check(121, True)
        # 123 - не палиндром (False)
        node.check(123, False)
        # 1 - палиндром (True)
        node.check(1, True)
    finally:
        node.destroy_node()
        rclpy.shutdown()
