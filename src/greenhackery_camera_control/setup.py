from setuptools import find_packages, setup

package_name = 'greenhackery_camera_control'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='daniel',
    maintainer_email='foodlikeair@icloud.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'greenhackery_camera_teleop = greenhackery_camera_control.greenhackery_camera_teleop:main',
            'greenhackery_camera_py_publisher = greenhackery_camera_control.greenhackery_camera_py_publisher:main',
        ],
    },
)
