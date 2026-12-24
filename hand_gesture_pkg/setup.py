from setuptools import find_packages, setup
import os                  #追加。OSの機能のパッケージ
from glob import glob      #追加。グロブ（ワイルドカード）を扱う関数

package_name = 'hand_gesture_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),  #追加
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='keiji',
    maintainer_email='keiji.sleep@gmail.com',
    description='a package to see hand gestures',
    license='BSD-3-Clause',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'hand_gesture_node = hand_gesture_pkg.hand_gesture_node:main',
        ],
    },
)
