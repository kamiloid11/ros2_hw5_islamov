#include "rclcpp/rclcpp.hpp"
#include "hw3_islamov_cpp/srv/check_palindrome.hpp"
#include <string>
#include <algorithm>

using namespace std::chrono_literals;

class PalindromeServer : public rclcpp::Node
{
public:
    PalindromeServer()
    : Node("palindrome_server")
    {
        service_ = this->create_service<hw3_islamov_cpp::srv::CheckPalindrome>(
            "check_palindrome",
            std::bind(&PalindromeServer::handle_request, this, std::placeholders::_1, std::placeholders::_2));
        RCLCPP_INFO(this->get_logger(), "Server ready. Waiting for requests...");
    }

private:
    void handle_request(
        const std::shared_ptr<hw3_islamov_cpp::srv::CheckPalindrome::Request> request,
        std::shared_ptr<hw3_islamov_cpp::srv::CheckPalindrome::Response> response)
    {
        // Преобразуем число в строку
        std::string num_str = std::to_string(request->number);
        std::string rev_str = num_str;
        std::reverse(rev_str.begin(), rev_str.end());

        // Проверяем, является ли палиндромом
        response->is_palindrome = (num_str == rev_str);

        RCLCPP_INFO(this->get_logger(), "Received: %ld, Is Palindrome: %s", 
                    request->number, response->is_palindrome ? "true" : "false");
    }

    rclcpp::Service<hw3_islamov_cpp::srv::CheckPalindrome>::SharedPtr service_;
};

int main(int argc, char ** argv)
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<PalindromeServer>());
    rclcpp::shutdown();
    return 0;
}
