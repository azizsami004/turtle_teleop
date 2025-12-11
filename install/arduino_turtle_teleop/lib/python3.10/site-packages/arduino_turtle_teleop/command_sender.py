import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import serial
import time

PORT = '/dev/ttyACM0'
BAUD_RATE = 9600

arduino = serial.Serial(PORT, BAUD_RATE, timeout=1)


class CommandSender(Node):
    def __init__(self):
        super().__init__('command_sender')
        self.publisher_ = self.create_publisher(String, 'controller', 10)
        self.get_logger().info('Publisher has started...')

    def publish_commands(self):
        while rclpy.ok():
            cmnd = str(arduino.readline().decode().strip())
            msg = String()
            msg.data = cmnd
            self.publisher_.publish(msg)
            self.get_logger().info(f'publishing : {msg.data}')
            # command = input('Enter command: ')
            # if command == 'q':
            #     break
            # if command in ('w', 'a', 's', 'd'):
            #     msg = String()
            #     msg.data = command
            #     self.publisher_.publish(msg)
            #     self.get_logger().info(f'publishing: {msg}')
            # else:
            #     self.get_logger().info('Enter w, a, s, d')


def main(args=None):
    rclpy.init(args=args)
    node = CommandSender()
    node.publish_commands()

    #rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

