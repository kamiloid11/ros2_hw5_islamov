cmake_minimum_required(VERSION 3.8)
project(hw3_islamov_cpp)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)
find_package(rclcpp REQUIRED)
find_package(std_msgs REQUIRED)

rosidl_generate_interfaces(${PROJECT_NAME}
  "srv/CheckPalindrome.srv"
)

add_executable(palindrome_server src/palindrome_server.cpp)

ament_target_dependencies(palindrome_server 
  rclcpp 
  std_msgs
)

rosidl_get_typesupport_target(cpp_typesupport_target "${PROJECT_NAME}" "rosidl_typesupport_cpp")
target_link_libraries(palindrome_server "${cpp_typesupport_target}")

add_dependencies(palindrome_server ${PROJECT_NAME}__rosidl_typesupport_cpp)

ament_export_dependencies(rosidl_default_runtime)

install(TARGETS
  palindrome_server
  DESTINATION lib/${PROJECT_NAME})

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  set(ament_cmake_copyright_FOUND TRUE)
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

if(BUILD_TESTING)
  find_package(ament_cmake_pytest REQUIRED)
  ament_add_pytest_test(test_palindrome_logic test/test_palindrome_logic.py)
endif()

ament_package()
