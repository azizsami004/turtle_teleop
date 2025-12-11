import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Twist

class CommandReceiver(Node):
    def __init__(self):
        super().__init__('command_receiver')
        self.sub = self.create_subscription(String, 'controller', self.clbk, 10)
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.get_logger().info('Subscriber & turtle controller has started...')

    def clbk(self, msg):
        self.get_logger().info(f'received command is: {msg.data}')
        cmnd = msg.data
        message = Twist()
        if cmnd == 'w':
            message.linear.x = 2.0
        elif cmnd == 's':
            message.linear.x = -2.0
        elif cmnd == 'd':
            message.angular.z = -1.0
        elif cmnd == 'a':
            message.angular.z = 1.0

        self.pub.publish(message)
        self.get_logger().info(f'Publishing to control: linear.x={message.linear.x}, angular.z={message.angular.z}')




def main(args=None):
    rclpy.init(args=args)
    node = CommandReceiver()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()