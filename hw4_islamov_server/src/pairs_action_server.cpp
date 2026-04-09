#include <rclcpp/rclcpp.hpp>
#include <rclcpp_action/rclcpp_action.hpp>
#include <hw4_islamov_server/action/find_pairs.hpp>
#include <vector>
#include <algorithm>
#include <thread>

using namespace std::chrono_literals;

class PairsActionServer : public rclcpp::Node
{
public:
    using FindPairs = hw4_islamov_server::action::FindPairs;
    using GoalHandleFindPairs = rclcpp_action::ServerGoalHandle<FindPairs>;

    explicit PairsActionServer(const rclcpp::NodeOptions & options = rclcpp::NodeOptions())
    : Node("pairs_action_server", options)
    {
        action_server_ = rclcpp_action::create_server<FindPairs>(
            this,
            "find_pairs",
            std::bind(&PairsActionServer::handle_goal, this, std::placeholders::_1, std::placeholders::_2),
            std::bind(&PairsActionServer::handle_cancel, this, std::placeholders::_1),
            std::bind(&PairsActionServer::handle_accepted, this, std::placeholders::_1));
        RCLCPP_INFO(this->get_logger(), "Action Server Ready");
    }

private:
    rclcpp_action::Server<FindPairs>::SharedPtr action_server_;

    rclcpp_action::GoalResponse handle_goal(
        const rclcpp_action::GoalUUID &,
        std::shared_ptr<const FindPairs::Goal> goal)
    {
        RCLCPP_INFO(this->get_logger(), "Received goal request with %zu numbers", goal->input_numbers.size());
        return rclcpp_action::GoalResponse::ACCEPT_AND_EXECUTE;
    }

    rclcpp_action::CancelResponse handle_cancel(
        const std::shared_ptr<GoalHandleFindPairs>)
    {
        RCLCPP_INFO(this->get_logger(), "Received request to cancel goal");
        return rclcpp_action::CancelResponse::ACCEPT;
    }

    void handle_accepted(const std::shared_ptr<GoalHandleFindPairs> goal_handle)
    {
        std::thread{std::bind(&PairsActionServer::execute, this, std::placeholders::_1), goal_handle}.detach();
    }

    void execute(const std::shared_ptr<GoalHandleFindPairs> goal_handle)
    {
        const auto goal = goal_handle->get_goal();
        auto result = std::make_shared<FindPairs::Result>();
        auto feedback = std::make_shared<FindPairs::Feedback>();

        std::vector<int64_t> numbers = goal->input_numbers;
        std::sort(numbers.rbegin(), numbers.rend());

        while (!numbers.empty()) {
            if (goal_handle->is_canceling()) {
                goal_handle->canceled(result);
                RCLCPP_INFO(this->get_logger(), "Goal canceled");
                return;
            }

            int64_t n1 = numbers.front();
            numbers.erase(numbers.begin());
            
            int64_t n2 = 0;
            if (!numbers.empty()) {
                n2 = numbers.front();
                numbers.erase(numbers.begin());
            }

            feedback->first_num = n1;
            feedback->second_num = n2;
            goal_handle->publish_feedback(feedback);
            RCLCPP_INFO(this->get_logger(), "Feedback: Pair (%ld, %ld)", n1, n2);

            result->pairs.push_back(n1);
            result->pairs.push_back(n2);

            rclcpp::sleep_for(500ms);
        }

        goal_handle->succeed(result);
        RCLCPP_INFO(this->get_logger(), "Goal succeeded");
    }
};

int main(int argc, char ** argv)
{
    rclcpp::init(argc, argv);
    auto node = std::make_shared<PairsActionServer>();
    rclcpp::spin(node);
    rclcpp::shutdown();
    return 0;
}

