from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'arduino_turtle_teleop'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/turtle_launch.py'))
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='abdul',
    maintainer_email='abdul@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'command_sender = arduino_turtle_teleop.command_sender:main',
            'command_receiver = arduino_turtle_teleop.command_receiver:main'
        ],
    },
)
