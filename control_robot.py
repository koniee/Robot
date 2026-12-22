#!/usr/bin/env python3

import rospy
from geometry_msgs.msg import Twist
from std_msgs.msg import Float32

#Table 1 values
velocities = [
	{'linear': 0.0, 'angular': -15.0},	#[m/s, deg/s]
	{'linear': 0.1, 'angular': 10.0}
]

durations = [10.0, 15.0]

#ROS node setup
rospy.init_node('control_robot')

#Publisher for cmd_vel topic
velocity_pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)

def send_velocity_command(linear_vel, angular_vel, duration):
	twist_msg = Twist()
	twist_msg.linear.x = linear_vel 
	twist_msg.angular.z = angular_vel * (3.14 / 180) #convert from deg/s to rad/s 
	
	rospy.sleep(0.0) #wait for a single msg to be puslished, otherwise rospy.Time.now() returns 0
	
	rate = rospy.Rate(10) #Publish rate 
	end_time = rospy.Time.now() + rospy.Duration(duration)
	
	while rospy.Time.now() < end_time:
		velocity_pub.publish(twist_msg)
		rospy.loginfo(f"Sending velocity command: linear = {linear_vel} m/s, angular = {angular_vel * (3.14 / 180)} deg/s")
		rate.sleep()
	
def control_robot():
	#Get speed and duration values from table 1 (velocities) 
	for i, command in enumerate(velocities):
		linear_vel = command['linear']
		angular_vel = command['angular']
		duration = durations[i]
		 
		send_velocity_command(linear_vel, angular_vel, duration)	

if __name__ == '__main__':
	try: 
		control_robot()
	except rospy.ROSInterruptException:
		rospy.loginfo("Stopping robot control...")
