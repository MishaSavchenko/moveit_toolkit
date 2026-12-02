#include <moveit/planning_interface/planning_response_adapter.hpp>

#include <class_loader/class_loader.hpp>
#include <rclcpp/logger.hpp>
#include <rclcpp/logging.hpp>
#include <rclcpp/node.hpp>
#include <rclcpp/parameter_value.hpp>

#include <moveit_msgs/msg/motion_plan_response.hpp>

#include <iostream>
#include <set>
#include <string>
#include <string_view>

namespace moveit_toolkit_planner_adapters
{
    class RecordTrajectory : public planning_interface::PlanningResponseAdapter
    {
    public:
        RecordTrajectory() : logger_(rclcpp::get_logger("record_trajectory_logger")) {}
        ~RecordTrajectory() override = default;
        rclcpp::Publisher<moveit_msgs::msg::MotionPlanResponse>::SharedPtr trajectory_publisher_;

        std::string trajectory_topic_ = "recorderd_trajectory";

        void initialize(const rclcpp::Node::SharedPtr &node, const std::string & /*parameter_namespace*/) override
        {
            node_ = node;
            trajectory_publisher_ = node_->create_publisher<moveit_msgs::msg::MotionPlanResponse>(trajectory_topic_, 1);
        }

        [[nodiscard]] std::string getDescription() const override
        {
            return "Shipping planned trajectory on [ " + trajectory_topic_ + " ] topic.";
        }

        void adapt(const planning_scene::PlanningSceneConstPtr & /*planning_scene*/,
                   const planning_interface::MotionPlanRequest & /*req*/,
                   planning_interface::MotionPlanResponse &res) const override
        {
            moveit_msgs::msg::MotionPlanResponse latest_response;
            res.getMessage(latest_response);
            trajectory_publisher_->publish(latest_response);
        }

    private:
        rclcpp::Node::SharedPtr node_;
        double workspace_extent_;
        rclcpp::Logger logger_;
    };

}

CLASS_LOADER_REGISTER_CLASS(moveit_toolkit_planner_adapters::RecordTrajectory,
                            planning_interface::PlanningResponseAdapter)
