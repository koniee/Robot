# ROS Trajectory & Control Scripts

Coursework Python scripts for ROS (`rospy`) covering mobile-base velocity commands and 2-DOF manipulator joint trajectory planning.

## Contents
- `roboticc.py`: `RobotTrajectory` node publishing `Twist` messages to `/cmd_vel` (rotation, acceleration, variable/constant velocity, deceleration, trajectory rotation) and subscribing to `/odom` with quaternion-to-yaw conversion. Commented `rosbag` and plotting hooks are present.
- `control_robot.py`: `control_robot` node sending predefined linear/angular velocity commands from a table to `/cmd_vel` (converting `deg/s` to `rad/s`).
- `hash.py`: `rrbot_control` node computing cubic position trajectories for `rrbot` joints (`joint1_position_controller/command`, `joint2_position_controller/command`) with `numpy` and plotting angles/angular velocities with `matplotlib`.

## Requirements & Notes
- Built for ROS (`rospy`, `geometry_msgs`, `nav_msgs`, `std_msgs`, `tf`), `numpy`, and `matplotlib`.
- Intended for a ROS environment / robot or simulation setup; live execution is not required to inspect the control logic.
- Minor coursework quirks remain (e.g., `control_robot.py` logs radians with a `deg/s` label, `odom_callback` in `roboticc.py` collects data without downstream use, and `hash.py` uses a non-descriptive filename).