import rospy
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
import rosbag
import matplotlib.pyplot as plt
import time
import subprocess  

class RobotTrajectory:
    def __init__(self):
        rospy.init_node('robot_trajectory_node')
        self.pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)
        self.sub = rospy.Subscriber('/odom', Odometry, self.odom_callback)
        self.rate = rospy.Rate(10)  # 10 Hz

        self.positions = {'x': [], 'y': [], 'theta': []}
        self.velocities = {'linear': [], 'angular': []}
        self.times = []

       # with rosbag.Bag('robot_trajectory.bag', 'w') as self.bag:
        self.execute_trajectory()

        #self.plot_data()

    def odom_callback(self, msg):
        position = msg.pose.pose.position
        orientation = msg.pose.pose.orientation
        linear_velocity = msg.twist.twist.linear.x
        angular_velocity = msg.twist.twist.angular.z

        self.positions['x'].append(position.x)
        self.positions['y'].append(position.y)
        self.positions['theta'].append(self.quaternion_to_euler(orientation))
        self.velocities['linear'].append(linear_velocity)
        self.velocities['angular'].append(angular_velocity)
        self.times.append(rospy.Time.now().to_sec())

    def quaternion_to_euler(self, orientation):
        import tf.transformations
        quaternion = [orientation.x, orientation.y, orientation.z, orientation.w]
        euler = tf.transformations.euler_from_quaternion(quaternion)
        return euler[2]  # Return the yaw angle

    def execute_trajectory(self):
        try:
            self.rotate(0.1, 10)
            self.accelerate(0.04, 5)
            self.variable_velocity(0.5)
            self.constant_velocity(0.5, 31.9)
            self.decelerate(0.5, -0.04, 5)
            self.rotate_with_trajectory(3)
        except rospy.ROSInterruptException:
            pass

    def rotate(self, angular_velocity, duration):
        start_time = time.time()
        while time.time() - start_time < duration and not rospy.is_shutdown():
            msg = Twist()
            msg.angular.z = angular_velocity
            self.pub.publish(msg)
            #self.bag.write('/cmd_vel', msg)
            self.rate.sleep()

    def accelerate(self, linear_acceleration, duration):
        t = 0
        while t < duration and not rospy.is_shutdown():
            linear_velocity = linear_acceleration * t
            msg = Twist()
            msg.linear.x = linear_velocity
            self.pub.publish(msg)
            #self.bag.write('/cmd_vel', msg)
            t += self.rate.sleep_dur.to_sec()
            self.rate.sleep()

    def variable_velocity(self, max_distance):
        t = 0
        distance_covered = 0
        while distance_covered < max_distance and not rospy.is_shutdown():
            linear_velocity = 0.04 * t
            msg = Twist()
            msg.linear.x = linear_velocity
            self.pub.publish(msg)
            #self.bag.write('/cmd_vel', msg)
            t += self.rate.sleep_dur.to_sec()
            distance_covered += linear_velocity * self.rate.sleep_dur.to_sec()
            self.rate.sleep()

    def constant_velocity(self, linear_velocity, duration):
        start_time = time.time()
        while time.time() - start_time < duration and not rospy.is_shutdown():
            msg = Twist()
            msg.linear.x = linear_velocity
            self.pub.publish(msg)
            #self.bag.write('/cmd_vel', msg)
            self.rate.sleep()

    def decelerate(self, initial_linear_velocity, linear_acceleration, duration):
        t = 0
        while t < duration and not rospy.is_shutdown():
            linear_velocity = initial_linear_velocity + linear_acceleration * t
            msg = Twist()
            msg.linear.x = linear_velocity
            self.pub.publish(msg)
            #self.bag.write('/cmd_vel', msg)
            t += self.rate.sleep_dur.to_sec()
            self.rate.sleep()

    def rotate_with_trajectory(self, duration):
        t = 0
        while t < duration and not rospy.is_shutdown():
            if 0 <= t <= 0.3:
                angular_velocity = 0.38 + 0.63 * (t ** 2)
            elif 0.3 < t <=             2.7:
                angular_velocity = 0.4367 + 0.378 * (t - 0.3)
            elif 2.7 < t <= 3:
                angular_velocity = 1.4 - 0.63 * ((3 - t) ** 2)
            else:
                angular_velocity = 0

            msg = Twist()
            msg.angular.z = angular_velocity
            self.pub.publish(msg)
            #self.bag.write('/cmd_vel', msg)
            t += self.rate.sleep_dur.to_sec()
            self.rate.sleep()

    

if __name__ == '__main__':
    RobotTrajectory()

