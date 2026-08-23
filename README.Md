## Dependencies
ROS2 Jazzy

## Useful commands
```
colcon build
source ~/.bashrc
ros2 launch tomauto1_bringup tomauto1_growtent.launch.py
pkill -9 -f "ros2|gzserver|gzclient|rviz2|robot_state_publisher|component_container"

```
### Publish a message to position the camera
```
ros2 topic pub --once /camera_teleop/set_position std_msgs/msg/Float64MultiArray "{data: [0, 1]}"
```

