#include <moveit/planning_request_adapter/planning_request_adapter.h>
#include <class_loader/class_loader.hpp>
#include <rclcpp/logger.hpp>
#include <rclcpp/logging.hpp>
#include <rclcpp/node.hpp>
#include <rclcpp/parameter_value.hpp>

#include <moveit_msgs/msg/motion_plan_response.hpp>

namespace moveit_toolkit_planner_adapters
{
    class RecordTrajectory : public planning_request_adapter::PlanningRequestAdapter
    {
    public:
        rclcpp::Publisher<moveit_msgs::msg::MotionPlanResponse>::SharedPtr trajectory_publisher_;

        std::string trajectory_topic_;
        void initialize(const rclcpp::Node::SharedPtr &node, const std::string &parameter_namespace) override
        {
            node_ = node;

            trajectory_publisher_ = node_->create_publisher<moveit_msgs::msg::MotionPlanResponse>(trajectory_topic_, 1);
        }

        std::string getDescription() const override
        {
            return std::format("Shipping planned trajectory on {} topic", trajectory_topic_);
        }

        bool adaptAndPlan(const PlannerFn &planner,
                          const planning_scene::PlanningSceneConstPtr &planning_scene,
                          const planning_interface::MotionPlanRequest &req,
                          planning_interface::MotionPlanResponse &res,
                          std::vector<std::size_t> & /*added_path_index*/) const override
        {
            bool planner_res = planner(planning_scene, req, res);
            moveit_msgs::msg::MotionPlanResponse latest_response;
            res.getMessage(latest_response);
            trajectory_publisher_->publish(latest_response);
            return planner_res;
        }

    private:
        rclcpp::Node::SharedPtr node_;
        double workspace_extent_;
    };

}

CLASS_LOADER_REGISTER_CLASS(moveit_toolkit_planner_adapters::RecordTrajectory,
                            planning_request_adapter::PlanningRequestAdapter)
