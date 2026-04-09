import rclpy
from rclpy.action import ActionClient
from rclpy.node import Node
from hw4_islamov_server.action import FindPairs
import sys

class PairsClient(Node):
    def __init__(self):
        super().__init__('pairs_client')
        self._action_client = ActionClient(self, FindPairs, 'find_pairs')

    def send_goal(self, numbers):
        self._action_client.wait_for_server()
        goal_msg = FindPairs.Goal()
        goal_msg.input_numbers = numbers
        
        self._send_goal_future = self._action_client.send_goal_async(
            goal_msg,
            feedback_callback=self.feedback_callback)
        self._send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected')
            return
        
        self.get_logger().info('Goal accepted')
        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f'Final Result Pairs: {result.pairs}')
        rclpy.shutdown()

    def feedback_callback(self, feedback_msg):
        feedback = feedback_msg.feedback
        self.get_logger().info(f'Feedback: Pair ({feedback.first_num}, {feedback.second_num})')

def main(args=None):
    rclpy.init(args=args)
    client = PairsClient()
    
    # Пример массива: можно передать аргументами или использовать дефолтный
    if len(sys.argv) > 1:
        # Преобразование аргументов строки в список чисел
        nums = [int(x) for x in sys.argv[1:]]
    else:
        nums = [1, 5, 3, 9, 2, 8, 4] # Дефолтный тест
    
    client.get_logger().info(f'Sending numbers: {nums}')
    client.send_goal(nums)
    rclpy.spin(client)

if __name__ == '__main__':
    main()
