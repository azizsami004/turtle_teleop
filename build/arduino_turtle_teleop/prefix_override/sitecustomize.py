import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/abdul/Desktop/ros/arduino_turtle_ws/install/arduino_turtle_teleop'
