cmake_minimum_required(VERSION 3.8)
project(moveit_toolkit)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

set(PACKAGE_DEPENDS
    ament_cmake
    ament_cmake_python 
    moveit_msgs
    pluginlib
    rclcpp
    rclpy
    Boost
    moveit_core
    moveit_ros
)

foreach(DEPEND ${PACKAGE_DEPENDS})
    find_package(${DEPEND} REQUIRED)
endforeach()

ament_python_install_package(${PROJECT_NAME})

set(PLUGIN_LIB_NAME moveit_toolkit_plugins)
set(SOURCE_FILES
    src/record_trajectory.cpp
)

add_library(${PLUGIN_LIB_NAME} SHARED ${SOURCE_FILES})
ament_target_dependencies(${PLUGIN_LIB_NAME} ${PACKAGE_DEPENDS})

install(PROGRAMS
  ${PROJECT_NAME}/plot_test.py
  DESTINATION lib/${PROJECT_NAME}
)

install(
  TARGETS ${PLUGIN_LIB_NAME}
  EXPORT export_${PROJECT_NAME}
  LIBRARY DESTINATION lib
  ARCHIVE DESTINATION lib
  RUNTIME DESTINATION bin
  INCLUDES DESTINATION include
)
pluginlib_export_plugin_description_file(moveit_core "moveit_toolkit_plugin_description.xml")

ament_export_targets(export_${PROJECT_NAME} HAS_LIBRARY_TARGET)
ament_export_dependencies(${PACKAGE_DEPENDS})

ament_package()
