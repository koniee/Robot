#!/usr/bin/env python3

import rospy
from std_msgs.msg import Float64
import numpy as np
import matplotlib.pyplot as plt 

def compute_trajectory_cubic(theta_i, theta_f, tf):
    t = np.linspace(0, tf, int(tf * 100))
    theta = np.zeros_like(t)

    a0 = theta_i
    a1 = 0
    a2 = (3 * (theta_f - theta_i)) / tf**2
    a3 = (-2 * (theta_f - theta_i)) / tf**3

    for i in range(len(t)):
        theta[i] = a0 + a1 * t[i] + a2 * t[i]**2 + a3 * t[i]**3

    return t, theta


joint1_pub = None
joint2_pub = None

rospy.init_node('rrbot_control', anonymous=True)
joint1_pub = rospy.Publisher('/rrbot/joint1_position_controller/command', Float64, queue_size=10)
joint2_pub = rospy.Publisher('/rrbot/joint2_position_controller/command', Float64, queue_size=10)


rate = rospy.Rate(10)  


theta_i1_cubic = 0
theta_f1_cubic = np.deg2rad(61)
theta_i2_cubic = 0
theta_f2_cubic = -np.deg2rad(40)

tf=11

t1_cubic, theta1_cubic = compute_trajectory_cubic(theta_i1_cubic, theta_f1_cubic, tf)
t2_cubic, theta2_cubic = compute_trajectory_cubic(theta_i2_cubic, theta_f2_cubic, tf)

start_time = rospy.Time.now().to_sec()

while not rospy.is_shutdown() and (rospy.Time.now().to_sec() - start_time) < tf:
    current_time = rospy.Time.now().to_sec() - start_time
    index1 = min(int(current_time * 100), len(t1_cubic) - 1)
    index2 = min(int(current_time * 100), len(t2_cubic) - 1)

    joint1_pub.publish(Float64(theta1_cubic[index1]))
    joint2_pub.publish(Float64(theta2_cubic[index2]))
    
    rate.sleep()


plt.figure()
plt.plot(t1_cubic, np.rad2deg(theta1_cubic), label='Joint 1')
plt.plot(t2_cubic, np.rad2deg(theta2_cubic), label='Joint 2')
plt.xlabel('Time (s)')
plt.ylabel('Angle (degrees)')
plt.title('Trajectories')
plt.legend()
plt.grid(True)


omega1 = np.gradient(theta1_cubic, t1_cubic)
omega2 = np.gradient(theta2_cubic, t2_cubic)

plt.figure()
plt.plot(t1_cubic, np.rad2deg(omega1), label='Joint 1')
plt.plot(t2_cubic, np.rad2deg(omega2), label='Joint 2')
plt.xlabel('Time (s)')
plt.ylabel('Angular Velocity (deg/s)')
plt.title('Angular Velocities')
plt.legend()
plt.grid(True)

plt.show()