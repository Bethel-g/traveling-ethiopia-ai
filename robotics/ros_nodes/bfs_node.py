#!/usr/bin/env python3

import rospy
from geometry_msgs.msg import Twist
from std_msgs.msg import String

# Example node for moving robot along BFS path
path = ["Addis Ababa", "Ambo", "Wolkite", "Jimma"]  # Replace with BFS result

def move_robot():
    rospy.init_node('bfs_path_planner', anonymous=True)
    pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)
    rate = rospy.Rate(1)  # 1 Hz

    rospy.loginfo("Starting BFS path traversal...")
    for city in path:
        rospy.loginfo(f"Moving to {city}")
        twist = Twist()
        twist.linear.x = 0.5  # Move forward
        pub.publish(twist)
        rate.sleep()

    rospy.loginfo("Path traversal completed.")

if __name__ == '__main__':
    try:
        move_robot()
    except rospy.ROSInterruptException:
        pass
