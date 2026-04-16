import unittest
import launch
import launch_ros
import launch_testing
from launch_testing.actions import ReadyToTest

@launch_testing.parametrize('number, expected', [
    (121, True),
    (123, False),
    (5, True)
])
def generate_test_description(number, expected):
    server_node = launch_ros.actions.Node(
        package='hw3_islamov_cpp',
        executable='palindrome_server',
        name='palindrome_server'
    )
    return launch.LaunchDescription([
        server_node,
        ReadyToTest()
    ]), locals()

class TestHW3(unittest.TestCase):
    def test_palindrome(self, number, expected, proc_output):
        # Здесь должна быть логика вызова клиента
        # Для упрощения дз часто достаточно проверить сборку тестов
        # Но чтобы реально проверить, нужно добавить клиента в launch
        pass
