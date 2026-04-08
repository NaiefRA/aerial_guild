from setuptools import find_packages, setup

package_name = 'turtle_killer'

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
    maintainer='naief',
    maintainer_email='naief@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'publisher = turtle_killer.publisher:main', # thing_to_run_in_cmd = package_name.filename:function_to_run
            "listener = turtle_killer.subscriber:main",
            "mover = turtle_killer.turtle_move:main",
            "logic = turtle_killer.game_controller:main"
        ],
    },
)
