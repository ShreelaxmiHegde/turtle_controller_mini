from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'turtle_controller'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*'))
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='shreelaxmihegde',
    maintainer_email='shreelaxmihegde9@gmail.com',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'move = turtle_controller.move:main',
            'bg_color = turtle_controller.bg_color:main',
            'move_server = turtle_controller.move_server:main',
            'move_client = turtle_controller.move_client:main'
        ],
    },
)